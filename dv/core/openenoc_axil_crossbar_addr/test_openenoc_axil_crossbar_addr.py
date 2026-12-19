# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

from pathlib import Path

import cocotb
import cocotb_test.simulator
import pytest
from cocotb.triggers import Timer


@cocotb.test()
async def address_regions_and_attributes(dut):
    # Explicit expected intervals, including gaps introduced by automatic alignment.
    regions = (
        [(0x120, 0x13f, 0), (0x400, 0x40f, 0), (0x480, 0x4ff, 1), (0x800, 0x81f, 2)]
        if int(dut.EXPLICIT_BASE.value)
        else [(0, 0x1f, 0), (0x20, 0x2f, 0), (0x80, 0xff, 1), (0x100, 0x11f, 2)]
    )
    addresses = {0, 0xffff, *(addr for lo, hi, _ in regions for addr in range(lo - 1, hi + 2))}
    for addr in sorted(addresses - {-1}):
        target = next((index for lo, hi, index in regions if lo <= addr <= hi), None)
        for prot in range(8):
            dut.addr.value = addr
            dut.prot.value = prot
            await Timer(1, unit="ns")
            for source in range(2):
                matched = target is not None and not (
                    (target == 1 and source == 1) or (target == 2 and prot & 2)
                )
                actual_match = (int(dut.matched.value) >> source) & 1
                actual_select = (int(dut.selected.value) >> (2 * source)) & 3
                assert (actual_match, actual_select) == (matched, target if matched else 0), (
                    f"address={addr:#06x} prot={prot:#x} source={source}"
                )


# ----------------------------------------------------------------------
# Pytest runner: automatic and explicit base address maps
# ----------------------------------------------------------------------


@pytest.mark.parametrize("explicit_base", [0, 1], ids=["automatic", "explicit"])
def test_openenoc_axil_crossbar_addr(sim_build_dir, sim_trace_args, explicit_base):
    tests_dir = Path(__file__).resolve().parent
    repo_dir = tests_dir.parents[2]
    module = Path(__file__).stem
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(tests_dir)],
        verilog_sources=[
            str(tests_dir / f"{module}.sv"),
            str(repo_dir / "hw/rtl/core/openenoc_axil_crossbar_addr.sv"),
        ],
        toplevel=module,
        module=module,
        parameters={"EXPLICIT_BASE": explicit_base},
        timescale="1ns/1ps",
        extra_args=["-Wall", str(repo_dir / "dv/common/config.vlt")],
        plus_args=sim_trace_args,
        sim_build=sim_build_dir,
    )
