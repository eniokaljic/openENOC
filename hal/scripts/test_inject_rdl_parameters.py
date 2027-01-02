#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Regression checks for C-header SystemRDL parameter injection."""

import subprocess
import sys
import unittest
from pathlib import Path

from export_openenoc_hwif import ExportError
from hal_test_paths import prepare_test_output_dir
from inject_rdl_parameters import c_value


SCRIPTS_DIR = Path(__file__).resolve().parent
SAMPLE_RDL = SCRIPTS_DIR / "sample_csr.rdl"


class CValueTest(unittest.TestCase):
    def test_boolean_values(self) -> None:
        self.assertEqual(c_value(False), "0")
        self.assertEqual(c_value(True), "1")

    def test_unsigned_integer_width(self) -> None:
        self.assertEqual(c_value(0), "UINT32_C(0)")
        self.assertEqual(c_value((1 << 32) - 1), "UINT32_C(4294967295)")
        self.assertEqual(c_value(1 << 32), "UINT64_C(4294967296)")
        self.assertEqual(
            c_value((1 << 64) - 1),
            "UINT64_C(18446744073709551615)",
        )

    def test_signed_integer_width(self) -> None:
        self.assertEqual(c_value(-1), "INT32_C(-1)")
        self.assertEqual(c_value(-(1 << 31)), "INT32_C(-2147483648)")
        self.assertEqual(c_value(-(1 << 31) - 1), "INT64_C(-2147483649)")
        self.assertEqual(
            c_value(-(1 << 63)),
            "INT64_C(-9223372036854775808)",
        )

    def test_out_of_range_integer(self) -> None:
        with self.assertRaises(ExportError):
            c_value(1 << 64)
        with self.assertRaises(ExportError):
            c_value(-(1 << 63) - 1)

    def test_string_value(self) -> None:
        self.assertEqual(c_value('a\\b"c'), '"a\\\\b\\"c"')


class ParameterInjectionTest(unittest.TestCase):
    def test_parameter_injector_extends_a_generated_csr_header(self):
        output_dir = prepare_test_output_dir("inject_rdl_parameters", "peakrdl.h", "csr.h")
        original_header = output_dir / "peakrdl.h"
        subprocess.run(
            [sys.executable, "-B", "-m", "peakrdl", "c-header", SAMPLE_RDL, "--top", "csr",
             "--type-style", "hier", "-b", "ltoh", "-o", original_header],
            check=True,
        )
        output = output_dir / "csr.h"
        subprocess.run(
            [sys.executable, "-B", SCRIPTS_DIR / "inject_rdl_parameters.py", SAMPLE_RDL,
             "--top", "csr", "--header", original_header, "-o", output],
            check=True,
        )
        header = output.read_text(encoding="utf-8")

        self.assertIn("#define CSR__ENTRY_COUNT UINT32_C(3)", header)
        self.assertIn("#define CSR__VALUE_WIDTH UINT32_C(8)", header)
        self.assertIn("csr__sample_interface__entryx_t entry[3];", header)


if __name__ == "__main__":
    unittest.main()
