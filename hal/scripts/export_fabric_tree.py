# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Export the elaborated tree topology for RTL, firmware and DV."""

import argparse
from pathlib import Path

from systemrdl import RDLCompileError, RDLCompiler
from systemrdl.node import AddrmapNode, SignalNode


def integer_property(node, name, minimum, maximum):
    value = node.get_property(name)
    if value is None or not minimum <= value <= maximum:
        raise ValueError(f"{node.get_path()}: {name} must be in {minimum}..{maximum}")
    return value


def read_domains(fabric):
    domains = []
    endpoints = []
    periods = {}
    for switch in (node for node in fabric.children() if isinstance(node, AddrmapNode)):
        ports = switch.get_property("fabric_ports")
        controller = switch.get_property("fabric_controller")
        if (
            not ports
            or sorted(port.get_path() for port in ports)
            != sorted(endpoint.get_path() for endpoint in switch.children())
            or any(port.orig_type_name != "openenoc_endpoint_full" for port in ports)
            or controller is None
            or controller.get_path() != ports[0].get_path()
        ):
            raise ValueError(f"{switch.get_path()}: expected full endpoints with EP0 as controller")

        capacity = controller.find_by_path("csr").parameters
        depth = integer_property(switch, "fabric_table_depth", 1, capacity["TABLE_DEPTH"])
        width = integer_property(switch, "fabric_data_width", 8, 512)
        if width % 8 or max(width, 32) % min(width, 32):
            raise ValueError(f"{switch.get_path()}: incompatible width for 32-bit fabric links")
        fifo_bytes = integer_property(switch, "fabric_port_fifo_depth", 1, 65536)
        words, remainder = divmod(fifo_bytes, max(width, 32) // 8)
        if remainder or words < 2 or words & (words - 1):
            raise ValueError(f"{switch.get_path()}: FIFO must contain a power of two words")
        clock = integer_property(switch, "fabric_clock_domain", 0, 31)
        period = integer_property(switch, "fabric_clock_period_ns", 2, 1000000)
        if periods.setdefault(clock, period) != period:
            raise ValueError(f"{switch.get_path()}: inconsistent period for clock domain {clock}")

        domains.append({
            "path": switch.get_path(),
            "base": len(endpoints),
            "local_count": len(ports),
            "port_limit": min(32, capacity["NUM_OF_INTERFACES"]),
            "clock": clock,
            "width": width,
            "fifo": fifo_bytes,
            "depth": depth,
            "type": integer_property(switch, "fabric_switch_type", 0, 1),
        })
        for port_index, endpoint in enumerate(ports):
            mac = integer_property(endpoint, "fabric_mac", 1, (1 << 48) - 1)
            if mac & (1 << 40):
                raise ValueError(f"{endpoint.get_path()}: expected a unicast MAC")
            endpoints.append((f"{switch.inst_name}{port_index}".upper(), len(domains) - 1, mac))

    if len({mac for _, _, mac in endpoints}) != len(endpoints):
        raise ValueError("endpoint MAC addresses must be unique")
    if sorted(periods) != list(range(len(periods))):
        raise ValueError("clock domains must be numbered consecutively from zero")
    return domains, endpoints, [periods[i] for i in range(len(periods))]


def read_links(fabric, domains):
    domain_ids = {domain["path"]: index for index, domain in enumerate(domains)}
    neighbors = [set() for _ in domains]
    links = []
    for node in (child for child in fabric.children() if isinstance(child, SignalNode)):
        ends = node.get_property("fabric_link_switches")
        if not ends or len(ends) != 2 or any(end.get_path() not in domain_ids for end in ends):
            raise ValueError(f"{node.get_path()}: expected two switch references")
        a, b = sorted(domain_ids[end.get_path()] for end in ends)
        if a == b or b in neighbors[a]:
            raise ValueError(f"{node.get_path()}: self-link or duplicate link")
        neighbors[a].add(b)
        neighbors[b].add(a)
        links.append((a, b))
    if len(domains) < 2 or len(links) != len(domains) - 1:
        raise ValueError("a tree with N switches must have N-1 links")
    reachable = {0}
    pending = [0]
    while pending:
        for neighbor in neighbors[pending.pop()] - reachable:
            reachable.add(neighbor)
            pending.append(neighbor)
    if len(reachable) != len(domains):
        raise ValueError("tree links must connect all switches")

    ports = [
        {neighbor: domain["local_count"] + offset
         for offset, neighbor in enumerate(sorted(neighbors[index]))}
        for index, domain in enumerate(domains)
    ]
    for index, domain in enumerate(domains):
        domain["port_count"] = domain["local_count"] + len(ports[index])
        if not 2 <= domain["port_count"] <= domain["port_limit"]:
            raise ValueError(f"{domain['path']}: port count exceeds the switch or CSR limits")
        domain["side"] = (1 << domain["port_count"]) - 1
        for neighbor, port in ports[index].items():
            if index < neighbor:
                domain["side"] &= ~(1 << port)
    return links, ports


def route_ports(domains, endpoints, ports):
    result = []
    for source, domain in enumerate(domains):
        next_port = {source: None}
        pending = [source]
        while pending:
            current = pending.pop()
            for neighbor, port in ports[current].items():
                if neighbor not in next_port:
                    next_port[neighbor] = port if current == source else next_port[current]
                    pending.append(neighbor)
        result.append([
            index - domain["base"] if target == source else next_port[target]
            for index, (_, target, _) in enumerate(endpoints)
        ])
    return result


def write_outputs(source, output, domains, endpoints, periods, links, ports):
    scalars = {
        "DOMAIN_COUNT": len(domains),
        "CLOCK_COUNT": len(periods),
        "ENDPOINT_COUNT": len(endpoints),
        "LINK_COUNT": len(links),
    }
    arrays = {
        "CLOCK_PERIOD_NS": ("CLOCK_COUNT", periods),
        "LINK_DOMAIN_A": ("LINK_COUNT", [a for a, _ in links]),
        "LINK_DOMAIN_B": ("LINK_COUNT", [b for _, b in links]),
        "LINK_PORT_A": ("LINK_COUNT", [ports[a][b] for a, b in links]),
        "LINK_PORT_B": ("LINK_COUNT", [ports[b][a] for a, b in links]),
        "LINK_CLOCK": ("LINK_COUNT", [domains[a]["clock"] for a, _ in links]),
    }
    for name, key in (
        ("DOMAIN_CLOCK", "clock"), ("ENDPOINT_BASE", "base"), ("LOCAL_ENDPOINTS", "local_count"),
        ("PORT_COUNT", "port_count"), ("PORT_SIDE", "side"), ("TABLE_DEPTH", "depth"),
        ("FABRIC_DATA_W", "width"), ("PORT_FIFO_DEPTH", "fifo"), ("SWITCH_TYPE", "type"),
    ):
        arrays[name] = ("DOMAIN_COUNT", [domain[key] for domain in domains])

    def joined(values):
        return ", ".join(map(str, values))

    sv = [f"// Generated from {source.name}.", f"package {source.stem}_pkg;"]
    for name, value in scalars.items():
        sv.append(f"    localparam int unsigned {name} = {value};")
    for name, (size, values) in arrays.items():
        sv.append(f"    localparam int unsigned {name}[{size}] = '{{{joined(values)}}};")
    output.mkdir(parents=True, exist_ok=True)
    (output / f"{source.stem}_pkg.sv").write_text("\n".join([*sv, "endpackage", ""]), encoding="ascii")

    header = [
        f"/* Generated from {source.name}. */", "#ifndef OPENENOC_FABRIC_TREE_H",
        "#define OPENENOC_FABRIC_TREE_H", "", "#include <stdint.h>", "",
        *(f"#define FABRIC_{name} {value}U" for name, value in scalars.items()),
        *(f"#define FABRIC_{name} {index}U" for index, (name, _, _) in enumerate(endpoints)),
        "", "static const uint8_t fabric_mac[FABRIC_ENDPOINT_COUNT][6] = {",
        *("    {" + ", ".join(f"0x{x:02x}" for x in mac.to_bytes(6, "big")) + "},"
          for _, _, mac in endpoints),
        "};",
    ]
    for name, key in (("controller", "base"), ("port_count", "port_count"), ("depth", "depth")):
        header.append(
            f"static const uint8_t fabric_{name}[FABRIC_DOMAIN_COUNT] = "
            f"{{{joined(domain[key] for domain in domains)}}};"
        )
    header.extend([
        "static const uint8_t fabric_domain[FABRIC_ENDPOINT_COUNT] = "
        f"{{{joined(domain for _, domain, _ in endpoints)}}};",
        "static const uint8_t fabric_route_port[FABRIC_DOMAIN_COUNT][FABRIC_ENDPOINT_COUNT] = {",
        *(f"    {{{joined(row)}}}," for row in route_ports(domains, endpoints, ports)),
        "};", "", "#endif", "",
    ])
    (output / "tree.h").write_text("\n".join(header), encoding="ascii")
    (output / "endpoint_ids").write_text(
        " ".join(map(str, range(len(endpoints)))) + "\n", encoding="ascii"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rdl", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    hal = Path(__file__).resolve().parents[1]
    try:
        compiler = RDLCompiler()
        compiler.compile_file(
            str(args.rdl), incl_search_paths=[str(hal / "endpoints"), str(hal / "interfaces")]
        )
        fabric = compiler.elaborate(top_def_name=args.rdl.stem).top
        domains, endpoints, periods = read_domains(fabric)
        links, ports = read_links(fabric, domains)
        write_outputs(args.rdl, args.output_dir, domains, endpoints, periods, links, ports)
    except (OSError, RDLCompileError, ValueError) as error:
        parser.exit(1, f"{args.rdl}: {error}\n")


if __name__ == "__main__":
    main()
