# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Regression checks for fabric profiles and their generated configuration."""

import subprocess
import sys
import unittest
from pathlib import Path

from systemrdl import RDLCompiler
from systemrdl.node import SignalNode

from export_openenoc_fabric import read_domains, read_links
from hal_test_paths import prepare_test_output_dir


SCRIPTS_DIR = Path(__file__).resolve().parent
HAL_DIR = SCRIPTS_DIR.parent
FABRICS_DIR = HAL_DIR / "fabrics"
INCLUDE_DIRS = [str(HAL_DIR / name) for name in ("endpoints", "interfaces", "fabrics")]


class FabricExportTest(unittest.TestCase):
    def elaborate_profile(self, profile, *, endpoint_count=None, extra_links=()):
        rdl_file = FABRICS_DIR / f"openenoc_fabric_{profile}.rdl"
        if extra_links:
            source = rdl_file.read_text(encoding="ascii").rstrip()
            lines = [source.removesuffix("};")]
            for link_name, switch_name in extra_links:
                lines.append(f"    signal {{}} {link_name};")
                lines.append(f"    {link_name}->fabric_external_switch = {switch_name};")
            lines.extend(["};", ""])
            output_dir = prepare_test_output_dir("export_openenoc_fabric")
            rdl_file = output_dir / rdl_file.name
            rdl_file.write_text("\n".join(lines), encoding="ascii")

        parameters = {}
        if endpoint_count is not None:
            parameters["ENDPOINT_COUNT"] = endpoint_count

        compiler = RDLCompiler()
        compiler.compile_file(str(rdl_file), incl_search_paths=INCLUDE_DIRS)
        return compiler.elaborate(top_def_name=rdl_file.stem, parameters=parameters).top

    def read_profile_links(self, fabric, domains):
        signals = [node for node in fabric.children() if isinstance(node, SignalNode)]
        internal_links = [node for node in signals if node.get_property("fabric_link_switches")]
        external_links = [node for node in signals if node.get_property("fabric_external_switch")]
        return read_links(internal_links, external_links, domains)

    def test_star_endpoint_array(self):
        for endpoint_count in (2, 31):
            with self.subTest(endpoint_count=endpoint_count):
                fabric = self.elaborate_profile("star", endpoint_count=endpoint_count)
                domains, endpoints, _, _ = read_domains(fabric)
                _, _, external_links = self.read_profile_links(fabric, domains)

                self.assertEqual(domains[0]["port_count"], endpoint_count + 1)
                self.assertEqual(external_links[0].port, endpoint_count)

                instances = [f"sw0.ep{index}" for index in range(endpoint_count)]
                self.assertEqual([endpoint.instance for endpoint in endpoints], instances)
                mac_addresses = [0x020E0C000001 + index for index in range(endpoint_count)]
                self.assertEqual([endpoint.mac for endpoint in endpoints], mac_addresses)

    def test_star_requires_two_local_endpoints(self):
        fabric = self.elaborate_profile("star", endpoint_count=1)
        with self.assertRaises(ValueError) as error:
            read_domains(fabric)
        self.assertIn("expected at least 2 local endpoints", str(error.exception))

    def test_star_counts_the_external_link_toward_the_port_limit(self):
        fabric = self.elaborate_profile("star", endpoint_count=32)
        domains, _, _, _ = read_domains(fabric)
        with self.assertRaises(ValueError) as error:
            self.read_profile_links(fabric, domains)
        self.assertIn("expected 2..32 switch ports, got 33", str(error.exception))

    def test_external_ports_follow_internal_links(self):
        fabric = self.elaborate_profile(
            "tree", extra_links=[("wan_z", "a"), ("wan_a", "d"), ("aux", "a")]
        )
        domains, _, _, _ = read_domains(fabric)
        _, internal_ports, external_links = self.read_profile_links(fabric, domains)

        self.assertEqual(internal_ports, [{1: 3, 2: 4}, {0: 2}, {0: 1, 3: 2}, {2: 2}])
        external_port_map = [(link.name, link.domain, link.port) for link in external_links]
        self.assertEqual(external_port_map, [
            ("ETH0", 0, 5),
            ("WAN_Z", 0, 6),
            ("WAN_A", 3, 3),
            ("AUX", 0, 7),
        ])
        self.assertEqual([domain["port_count"] for domain in domains], [8, 3, 3, 4])

    def test_external_link_required(self):
        fabric = self.elaborate_profile("star")
        domains, _, _, _ = read_domains(fabric)
        with self.assertRaises(ValueError) as error:
            read_links([], [], domains)
        self.assertIn("at least one external Ethernet link", str(error.exception))

    def test_exports_rtl_and_firmware_configuration(self):
        name = "openenoc_fabric_star"
        package_file = f"rtl/{name}_pkg.sv"
        output_dir = prepare_test_output_dir(
            "export_openenoc_fabric", package_file, "sw/star.h", "sw/endpoint_ids"
        )
        subprocess.run(
            [sys.executable, "-B", SCRIPTS_DIR / "export_openenoc_fabric.py",
             FABRICS_DIR / f"{name}.rdl", output_dir],
            check=True,
        )

        rtl = (output_dir / package_file).read_text(encoding="ascii")
        self.assertIn("package openenoc_fabric_star_pkg;", rtl)
        self.assertIn("EXTERNAL_LINK_PORT[EXTERNAL_LINK_COUNT] = '{2};", rtl)

        firmware_dir = output_dir / "sw"
        header = (firmware_dir / "star.h").read_text(encoding="ascii")
        self.assertIn("#define FABRIC_EXTERNAL_LINK_COUNT 1U", header)
        endpoint_ids = (firmware_dir / "endpoint_ids").read_text(encoding="ascii").splitlines()
        self.assertEqual(endpoint_ids, [
            "0 sw0.ep0 openenoc_endpoint_full",
            "1 sw0.ep1 openenoc_endpoint_full",
        ])
