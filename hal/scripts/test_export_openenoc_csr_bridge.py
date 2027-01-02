# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Regression checks for the bridge between PeakRDL and project HWIFs."""

import subprocess
import sys
import unittest
from pathlib import Path

from hal_test_paths import prepare_test_output_dir


SCRIPTS_DIR = Path(__file__).resolve().parent
SAMPLE_RDL = SCRIPTS_DIR / "sample_csr.rdl"


class CSRBridgeExportTest(unittest.TestCase):
    def test_csr_bridge_connects_both_hwif_directions(self):
        output_dir = prepare_test_output_dir(
            "export_openenoc_csr_bridge", "sample_csr.sv", "sample_csr_pkg.sv", "sample_csr_bridge.sv"
        )
        subprocess.run(
            [sys.executable, "-B", "-m", "peakrdl", "regblock", SAMPLE_RDL,
             "--top", "csr", "--rename", "sample_csr", "--cpuif", "axi4-lite-flat",
             "-o", output_dir],
            check=True,
        )
        output = output_dir / "sample_csr_bridge.sv"
        subprocess.run(
            [sys.executable, "-B", SCRIPTS_DIR / "export_openenoc_csr_bridge.py", SAMPLE_RDL,
             "--top", "csr", "--module-name", "sample_csr", "-o", output],
            check=True,
        )
        package = (output_dir / "sample_csr_pkg.sv").read_text(encoding="utf-8")
        bridge = output.read_text(encoding="utf-8")

        for type_name in ("sample_csr__in_t", "sample_csr__out_t"):
            with self.subTest(type_name=type_name):
                self.assertIn(f"}} {type_name};", package)
                self.assertIn(f"sample_csr_pkg::{type_name}", bridge)
        self.assertIn("openenoc_sample_if.csr sample_if", bridge)
        self.assertIn("entry[3];", package)
        self.assertIn(" < 3;", bridge)
        self.assertIn(
            "csr_hwif_in.sample_interface.control.state.next = "
            "sample_if.core_to_csr.control.state.next;",
            bridge,
        )
        self.assertIn(
            "sample_if.csr_to_core.control.setting.value = "
            "csr_hwif_out.sample_interface.control.setting.value;",
            bridge,
        )
