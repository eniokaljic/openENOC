# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Export the single-switch integration profile from its elaborated SystemRDL."""

import argparse
from pathlib import Path

from systemrdl import RDLCompileError, RDLCompiler
from systemrdl.node import AddrmapNode


def load_profile(source: Path) -> tuple[dict[str, int], tuple[int, ...]]:
    hal_dir = Path(__file__).resolve().parents[1]
    compiler = RDLCompiler()
    compiler.compile_file(
        str(source),
        incl_search_paths=[str(hal_dir / "endpoints"), str(hal_dir / "interfaces")],
    )
    fabric = compiler.elaborate(top_def_name=source.stem).top
    switches = list(fabric.children())
    if len(switches) != 1 or not isinstance(switches[0], AddrmapNode):
        raise ValueError("single_switch must contain one switch domain")
    switch = switches[0]
    endpoints = list(switch.children())
    ports = switch.get_property("fabric_ports")
    if (
        ports is None
        or len(ports) != 2
        or sorted(port.get_path() for port in ports)
        != sorted(endpoint.get_path() for endpoint in endpoints)
        or any(port.orig_type_name != "openenoc_endpoint_full" for port in ports)
    ):
        raise ValueError("single_switch needs two full endpoints on distinct physical ports")
    controller = switch.get_property("fabric_controller")
    if controller is None or controller.get_path() != ports[0].get_path():
        raise ValueError("the switch controller must be the endpoint on port 0")

    table_depth = switch.get_property("fabric_table_depth")
    capacity = controller.find_by_path("csr").parameters
    if len(ports) > capacity["NUM_OF_INTERFACES"]:
        raise ValueError("port count exceeds the controller CSR capacity")
    if table_depth is None or not 1 <= table_depth <= capacity["TABLE_DEPTH"]:
        raise ValueError("forwarding table depth exceeds the controller CSR capacity")

    width = switch.get_property("fabric_data_width")
    fifo_depth = switch.get_property("fabric_port_fifo_depth")
    if width is None or not 8 <= width <= 512 or width % 8 or max(width, 32) % min(width, 32):
        raise ValueError("fabric width is incompatible with the 32-bit endpoint links")
    word_bytes = max(width, 32) // 8
    if fifo_depth is None or fifo_depth % word_bytes:
        raise ValueError("port FIFO depth must be a multiple of the widest word")
    words = fifo_depth // word_bytes
    if words < 2 or words & (words - 1):
        raise ValueError("port FIFO depth must hold a power of two words, at least two")

    switch_type = fabric.parameters["SWITCH_TYPE"]
    if switch_type not in (0, 1):
        raise ValueError("SWITCH_TYPE must select shared bus (0) or crossbar (1)")
    macs = tuple(port.get_property("fabric_mac") for port in ports)
    if len(set(macs)) != len(ports) or any(
        mac is None or not 0 < mac < (1 << 48) or mac & (1 << 40) for mac in macs
    ):
        raise ValueError("endpoint MAC addresses must be unique 48-bit unicast addresses")

    return {
        "SWITCH_TYPE": switch_type,
        "PORT_COUNT": len(ports),
        "CONTROL_PORT": 0,
        "TABLE_DEPTH": table_depth,
        "FABRIC_DATA_W": width,
        "PORT_FIFO_DEPTH": fifo_depth,
    }, macs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rdl", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    try:
        parameters, macs = load_profile(args.rdl)
    except (OSError, RDLCompileError, ValueError) as error:
        parser.exit(1, f"{args.rdl}: {error}\n")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    sv_path = args.output_dir / "openenoc_fabric_single_switch_pkg.sv"
    sv_body = "".join(
        f"    localparam int unsigned {name} = {value};\n"
        for name, value in parameters.items()
    )
    sv_path.write_text(
        f"// Generated from {args.rdl.name}.\n"
        "package openenoc_fabric_single_switch_pkg;\n"
        f"{sv_body}endpackage\n",
        encoding="ascii",
    )
    c_path = args.output_dir / "single_switch.h"
    c_body = "".join(
        f"#define FABRIC_{name} {parameters[name]}U\n"
        for name in ("PORT_COUNT", "CONTROL_PORT", "TABLE_DEPTH")
    )
    mac_rows = "".join(
        "    {" + ", ".join(f"0x{octet:02x}" for octet in mac.to_bytes(6, "big")) + "},\n"
        for mac in macs
    )
    c_path.write_text(
        f"/* Generated from {args.rdl.name}. */\n"
        "#ifndef OPENENOC_FABRIC_SINGLE_SWITCH_H\n"
        "#define OPENENOC_FABRIC_SINGLE_SWITCH_H\n\n"
        "#include <stdint.h>\n\n"
        f"{c_body}\n"
        "static const uint8_t fabric_mac[FABRIC_PORT_COUNT][6] = {\n"
        f"{mac_rows}}};\n\n"
        "#endif\n",
        encoding="ascii",
    )


if __name__ == "__main__":
    main()
