# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Regression checks for the generated SystemVerilog interface."""

import subprocess
import sys
import unittest
from pathlib import Path

from hal_test_paths import prepare_test_output_dir


SCRIPTS_DIR = Path(__file__).resolve().parent
SAMPLE_RDL = SCRIPTS_DIR / "sample_csr.rdl"


class InterfaceExportTest(unittest.TestCase):
    def test_interface_exports_parameterized_fields_and_external_window(self):
        output_dir = prepare_test_output_dir("export_openenoc_if", "openenoc_sample_if.sv")
        output = output_dir / "openenoc_sample_if.sv"
        subprocess.run(
            [sys.executable, "-B", SCRIPTS_DIR / "export_openenoc_if.py", SAMPLE_RDL,
             "--top", "csr", "--component", "openenoc_sample_interface",
             "--interface-name", "openenoc_sample_if", "-o", output],
            check=True,
        )
        interface = output.read_text(encoding="utf-8")

        self.assertIn("interface openenoc_sample_if", interface)
        self.assertIn("parameter int ENTRY_COUNT = 2", interface)
        self.assertIn("logic [(VALUE_WIDTH - 1):0] value;", interface)
        self.assertIn("entry[ENTRY_COUNT];", interface)
        self.assertIn("localparam int WINDOW_SIZE_BYTES = 4", interface)
        self.assertIn("modport core (", interface)
        self.assertIn("modport csr (", interface)
