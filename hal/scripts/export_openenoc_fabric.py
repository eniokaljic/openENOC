# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Export an elaborated fabric profile for RTL, firmware and DV."""

import argparse
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

from systemrdl import RDLCompileError, RDLCompiler
from systemrdl.node import AddrmapNode, SignalNode


@dataclass(frozen=True)
class Endpoint:
    symbol: str
    instance: str
    domain: int
    mac: int
    endpoint_type: str


@dataclass(frozen=True)
class ExternalLink:
    name: str
    domain: int
    port: int


def integer_property(node, name, minimum, maximum):
    value = node.get_property(name)
    if value is None or not minimum <= value <= maximum:
        raise ValueError(f"{node.get_path()}: {name} must be in {minimum}..{maximum}")
    return value


def read_domains(fabric):
    domains = []
    endpoints = []
    endpoint_ids = {}
    periods = {}
    for switch in (node for node in fabric.children() if isinstance(node, AddrmapNode)):
        children = switch.children(unroll=True)
        ports = switch.get_property("fabric_ports")
        if ports is None:
            ports = children
        controller = switch.get_property("fabric_controller")
        if (
            not ports
            or sorted(port.get_path() for port in ports)
            != sorted(endpoint.get_path() for endpoint in children)
            or any(port.orig_type_name != "openenoc_endpoint_full" for port in ports)
            or any(port.is_array and len(port.current_idx) != 1 for port in ports)
            or controller is None
            or controller.get_path() != ports[0].get_path()
        ):
            raise ValueError(f"{switch.get_path()}: expected full endpoints with EP0 as controller")
        minimum = switch.get_property("fabric_min_local_endpoints")
        if minimum is not None and len(ports) < minimum:
            raise ValueError(f"{switch.get_path()}: expected at least {minimum} local endpoints")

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
            # Each endpoint array specifies the base MAC for its consecutive elements.
            offset = endpoint.current_idx[0] if endpoint.is_array else 0
            mac = integer_property(endpoint, "fabric_mac", 1, (1 << 48) - 1 - offset) + offset
            if mac & (1 << 40):
                raise ValueError(f"{endpoint.get_path()}: expected a unicast MAC")
            instance = endpoint.get_path(array_suffix="{index:d}")
            endpoint_ids[endpoint.get_path()] = len(endpoints)
            endpoints.append(Endpoint(
                f"{switch.inst_name}{port_index}".upper(),
                instance.removeprefix(f"{fabric.get_path()}."),
                len(domains) - 1,
                mac,
                endpoint.orig_type_name,
            ))

    if len({ep.mac for ep in endpoints}) != len(endpoints):
        raise ValueError("endpoint MAC addresses must be unique")
    if len({ep.symbol for ep in endpoints}) != len(endpoints):
        raise ValueError("endpoint names must produce unique C identifiers")
    if len({ep.instance for ep in endpoints}) != len(endpoints):
        raise ValueError("endpoint names must produce unique firmware directories")
    if sorted(periods) != list(range(len(periods))):
        raise ValueError("clock domains must be numbered consecutively from zero")
    return domains, endpoints, endpoint_ids, [periods[i] for i in range(len(periods))]


def read_links(signals, external_signals, domains):
    if not external_signals:
        raise ValueError("fabric requires at least one external Ethernet link")

    domain_ids = {domain["path"]: index for index, domain in enumerate(domains)}
    neighbors = [set() for _ in domains]
    links = {}
    for node in signals:
        ends = node.get_property("fabric_link_switches")
        if not ends or len(ends) != 2 or any(end.get_path() not in domain_ids for end in ends):
            raise ValueError(f"{node.get_path()}: expected two switch references")
        a, b = sorted(domain_ids[end.get_path()] for end in ends)
        if a == b or b in neighbors[a]:
            raise ValueError(f"{node.get_path()}: self-link or duplicate link")
        neighbors[a].add(b)
        neighbors[b].add(a)
        links[node.get_path()] = (a, b)

    ports = [
        {neighbor: domain["local_count"] + offset
         for offset, neighbor in enumerate(sorted(neighbors[index]))}
        for index, domain in enumerate(domains)
    ]
    port_counts = [domain["local_count"] + len(ports[index]) for index, domain in enumerate(domains)]
    external_links = []
    for node in external_signals:
        switch = node.get_property("fabric_external_switch")
        if switch.get_path() not in domain_ids:
            raise ValueError(f"{node.get_path()}: expected a switch reference")
        index = domain_ids[switch.get_path()]
        external_links.append(ExternalLink(node.inst_name.upper(), index, port_counts[index]))
        port_counts[index] += 1
    if len({link.name for link in external_links}) != len(external_links):
        raise ValueError("external link names must produce unique identifiers")

    for index, domain in enumerate(domains):
        count = port_counts[index]
        if not 2 <= count <= domain["port_limit"]:
            raise ValueError(
                f"{domain['path']}: expected 2..{domain['port_limit']} switch ports, got {count}"
            )
        domain["port_count"] = count
        domain["side"] = (1 << count) - 1
        for neighbor, port in ports[index].items():
            if index < neighbor:
                domain["side"] &= ~(1 << port)
    return links, ports, external_links


def spanning_ports(links, ports, label):
    if not ports or len(links) != len(ports) - 1:
        raise ValueError(f"{label}: a tree with N switches must have N-1 links")
    tree = [{} for _ in ports]
    for a, b in links:
        tree[a][b] = ports[a][b]
        tree[b][a] = ports[b][a]
    reachable = {0}
    pending = [0]
    while pending:
        for neighbor in tree[pending.pop()].keys() - reachable:
            reachable.add(neighbor)
            pending.append(neighbor)
    if len(reachable) != len(ports):
        raise ValueError(f"{label}: tree links must connect all switches")
    return tree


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
            index - domain["base"] if ep.domain == source else next_port[ep.domain]
            for index, ep in enumerate(endpoints)
        ])
    return result


def multicast_ports(domains, endpoints, tree, root, members):
    root_domain = endpoints[root].domain
    parent = {root_domain: None}
    pending = [root_domain]
    while pending:
        current = pending.pop()
        for neighbor in tree[current].keys() - parent.keys():
            parent[neighbor] = current
            pending.append(neighbor)

    masks = [0] * len(domains)
    for member in members:
        domain = endpoints[member].domain
        masks[domain] |= 1 << (member - domains[domain]["base"])
        while domain != root_domain:
            upstream = parent[domain]
            masks[upstream] |= 1 << tree[upstream][domain]
            domain = upstream
    return masks


def read_multicast(fabric, endpoint_ids):
    root = fabric.get_property("fabric_multicast_root")
    members = fabric.get_property("fabric_multicast_members")
    if root is None and members is None and fabric.get_property("fabric_multicast_mac") is None:
        return None
    if not root or root.get_path() not in endpoint_ids or not members:
        raise ValueError("multicast requires a root and member endpoint references")
    member_paths = {member.get_path() for member in members}
    if (len(member_paths) != len(members) or not member_paths <= endpoint_ids.keys()
            or root.get_path() in member_paths):
        raise ValueError("multicast members must be distinct endpoints other than the root")
    root_id = endpoint_ids[root.get_path()]
    member_ids = {endpoint_ids[path] for path in member_paths}
    mac = integer_property(fabric, "fabric_multicast_mac", 1, (1 << 48) - 2)
    if not mac & (1 << 40):
        raise ValueError("multicast requires a group MAC address")

    return root_id, member_ids, mac


def read_policies(fabric, signals, links, ports):
    if not signals:
        return [("DEFAULT", spanning_ports(list(links.values()), ports, fabric.get_path()))]

    policies = []
    policy_links = set()
    for node in signals:
        edges = node.get_property("fabric_policy_links")
        paths = frozenset(edge.get_path() for edge in edges)
        if len(paths) != len(edges) or not paths <= links.keys() or paths in policy_links:
            raise ValueError(f"{node.get_path()}: expected a distinct set of physical links")
        policy_links.add(paths)
        tree = spanning_ports([links[path] for path in paths], ports, node.get_path())
        policies.append((node.inst_name.upper(), tree))
    return policies


def joined(values):
    return ", ".join(map(str, values))


def write_artifact(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="ascii", dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(contents)
            file.close()
            temporary.chmod(0o644)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def write_rtl(source, output, scalars, domains, endpoints, periods, links, ports, external_links):
    arrays = {
        "CLOCK_PERIOD_NS": ("CLOCK_COUNT", periods),
        "LINK_DOMAIN_A": ("LINK_SLOTS", [a for a, _ in links] or [0]),
        "LINK_DOMAIN_B": ("LINK_SLOTS", [b for _, b in links] or [0]),
        "LINK_PORT_A": ("LINK_SLOTS", [ports[a][b] for a, b in links] or [0]),
        "LINK_PORT_B": ("LINK_SLOTS", [ports[b][a] for a, b in links] or [0]),
        "LINK_CLOCK": ("LINK_SLOTS", [domains[a]["clock"] for a, _ in links] or [0]),
        "EXTERNAL_LINK_DOMAIN": ("EXTERNAL_LINK_COUNT", [link.domain for link in external_links]),
        "EXTERNAL_LINK_PORT": ("EXTERNAL_LINK_COUNT", [link.port for link in external_links]),
    }
    for name, key in (
        ("DOMAIN_CLOCK", "clock"), ("ENDPOINT_BASE", "base"), ("LOCAL_ENDPOINTS", "local_count"),
        ("PORT_COUNT", "port_count"), ("PORT_SIDE", "side"), ("TABLE_DEPTH", "depth"),
        ("FABRIC_DATA_W", "width"), ("PORT_FIFO_DEPTH", "fifo"), ("SWITCH_TYPE", "type"),
    ):
        arrays[name] = ("DOMAIN_COUNT", [domain[key] for domain in domains])

    sv = [f"// Generated from {source.name}.", f"package {source.stem}_pkg;"]
    for name, value in scalars.items():
        sv.append(f"    localparam int unsigned {name} = {value};")
    sv.append("    localparam int unsigned LINK_SLOTS = LINK_COUNT > 0 ? LINK_COUNT : 1;")
    for index, link in enumerate(external_links):
        sv.append(f"    localparam int unsigned EXTERNAL_LINK_ID_{link.name} = {index};")
    for name, (size, values) in arrays.items():
        sv.append(f"    localparam int unsigned {name}[{size}] = '{{{joined(values)}}};")
    sv.extend([
        f"    localparam int unsigned ENDPOINT_NAME_BYTES = {max(len(ep.instance) for ep in endpoints)};",
        "    localparam logic [8*ENDPOINT_NAME_BYTES-1:0] ENDPOINT_INSTANCE[ENDPOINT_COUNT] = '{",
        ",\n".join(f'        "{ep.instance}"' for ep in endpoints),
        "    };", "endpackage", "",
    ])
    write_artifact(output / f"{source.stem}_pkg.sv", "\n".join(sv))


def write_software(source, output, scalars, domains, endpoints, policies, multicast, external_links):
    guard = f"{source.stem.upper()}_H"
    header = [
        f"/* Generated from {source.name}. */", f"#ifndef {guard}",
        f"#define {guard}", "", "#include <stdint.h>", "",
        *(f"#define FABRIC_{name} {value}U" for name, value in scalars.items()),
        *(f"#define FABRIC_{ep.symbol} {index}U" for index, ep in enumerate(endpoints)),
        *(f"#define FABRIC_EXTERNAL_LINK_ID_{link.name} {index}U"
          for index, link in enumerate(external_links)),
        f"#define FABRIC_POLICY_COUNT {len(policies)}U",
        *(f"#define FABRIC_POLICY_{name} {index}U" for index, (name, _) in enumerate(policies)),
        "", "static const uint8_t fabric_mac[FABRIC_ENDPOINT_COUNT][6] = {",
        *("    {" + ", ".join(f"0x{x:02x}" for x in ep.mac.to_bytes(6, "big")) + "},"
          for ep in endpoints),
        "};",
    ]
    for name, key, width in (
        ("controller", "base", 16), ("port_count", "port_count", 8), ("depth", "depth", 8),
    ):
        header.append(
            f"static const uint{width}_t fabric_{name}[FABRIC_DOMAIN_COUNT] = "
            f"{{{joined(domain[key] for domain in domains)}}};"
        )
    header.extend([
        "static const uint16_t fabric_domain[FABRIC_ENDPOINT_COUNT] = "
        f"{{{joined(ep.domain for ep in endpoints)}}};",
        "static const uint8_t fabric_route_port"
        "[FABRIC_POLICY_COUNT][FABRIC_DOMAIN_COUNT][FABRIC_ENDPOINT_COUNT] = {",
    ])
    for _, tree in policies:
        header.extend([
            "    {",
            *(f"        {{{joined(row)}}}," for row in route_ports(domains, endpoints, tree)),
            "    },",
        ])
    header.extend([
        "};",
        "static const uint16_t fabric_external_link_domain[FABRIC_EXTERNAL_LINK_COUNT] = "
        f"{{{joined(link.domain for link in external_links)}}};",
        "static const uint8_t fabric_external_link_port[FABRIC_EXTERNAL_LINK_COUNT] = "
        f"{{{joined(link.port for link in external_links)}}};",
    ])
    if multicast is not None:
        root, members, mac = multicast
        header.extend([
            f"#define FABRIC_MULTICAST_ROOT {root}U",
            "static const uint8_t fabric_multicast_member[FABRIC_ENDPOINT_COUNT] = "
            f"{{{joined(int(i in members) for i in range(len(endpoints)))}}};",
            "static const uint8_t fabric_multicast_mac[6] = "
            "{" + ", ".join(f"0x{octet:02x}" for octet in mac.to_bytes(6, "big")) + "};",
            "static const uint32_t fabric_multicast_ports[FABRIC_POLICY_COUNT][FABRIC_DOMAIN_COUNT] = {",
            *(f"    {{{joined(multicast_ports(domains, endpoints, tree, root, members))}}},"
              for _, tree in policies),
            "};",
        ])

    profile = source.stem.removeprefix("openenoc_fabric_")
    write_artifact(output / f"{profile}.h", "\n".join([*header, "", "#endif", ""]))
    write_artifact(
        output / "endpoint_ids",
        "".join(f"{index} {ep.instance} {ep.endpoint_type}\n"
                for index, ep in enumerate(endpoints)),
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
            str(args.rdl), incl_search_paths=[
                str(hal / "endpoints"), str(hal / "interfaces"), str(hal / "fabrics"),
            ]
        )
        fabric = compiler.elaborate(top_def_name=args.rdl.stem).top
        domains, endpoints, endpoint_ids, periods = read_domains(fabric)
        link_signals = []
        policy_signals = []
        external_signals = []
        for node in fabric.children():
            if not isinstance(node, SignalNode):
                continue
            roles = [signals for prop, signals in (
                ("fabric_link_switches", link_signals),
                ("fabric_policy_links", policy_signals),
                ("fabric_external_switch", external_signals),
            ) if node.get_property(prop) is not None]
            if len(roles) != 1:
                raise ValueError(f"{node.get_path()}: expected one link or forwarding policy role")
            roles[0].append(node)
        links, ports, external_links = read_links(link_signals, external_signals, domains)
        policies = read_policies(fabric, policy_signals, links, ports)
        multicast = read_multicast(fabric, endpoint_ids)
        if policy_signals or multicast is not None:
            required_entries = len(endpoints) + (multicast is not None)
            if any(domain["depth"] < required_entries for domain in domains):
                raise ValueError(f"switch table must hold all {required_entries} forwarding entries")
        scalars = {
            "DOMAIN_COUNT": len(domains),
            "CLOCK_COUNT": len(periods),
            "ENDPOINT_COUNT": len(endpoints),
            "LINK_COUNT": len(links),
            "EXTERNAL_LINK_COUNT": len(external_links),
        }
        write_rtl(args.rdl, args.output_dir / "rtl", scalars, domains, endpoints, periods,
                  list(links.values()), ports, external_links)
        write_software(args.rdl, args.output_dir / "sw", scalars, domains, endpoints, policies,
                       multicast, external_links)
    except (OSError, RDLCompileError, ValueError) as error:
        parser.exit(1, f"{args.rdl}: {error}\n")


if __name__ == "__main__":
    main()
