# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Regression checks for the elaborated hardware-interface model."""

import unittest
from pathlib import Path

from export_openenoc_hwif import InterfaceBuilder, compile_rdl, find_component


SAMPLE_RDL = Path(__file__).resolve().with_name("sample_csr.rdl")


class HWIFExportTest(unittest.TestCase):
    def test_hwif_keeps_signal_directions_and_elaborated_array_size(self):
        root = compile_rdl(SAMPLE_RDL, [], "csr")
        component = find_component(root, "openenoc_sample_interface")
        builder = InterfaceBuilder(component)
        builder.build()

        signals = {}
        for signal in builder.signals:
            path = [element.name for element in signal.path]
            signals[".".join([signal.direction, *path, signal.name])] = signal

        self.assertIn("core_to_csr.control.state.next", signals)
        self.assertIn("csr_to_core.control.setting.value", signals)
        entry_dimensions = signals["csr_to_core.entry.payload.value"].path[0].dimensions
        self.assertEqual(len(entry_dimensions), 1)
        self.assertEqual(entry_dimensions[0].expression, "ENTRY_COUNT")
        self.assertEqual(entry_dimensions[0].value, 3)
