# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

from itertools import cycle
from pathlib import Path

import cocotb_test.simulator
from cocotb.triggers import FallingEdge, RisingEdge


TARGET_SIZE = 1 << 12


async def reset(dut):
    await FallingEdge(dut.clk)
    dut.rst.value = 1
    for _ in range(3):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.rst.value = 0


def pause_channels(channels, phase):
    # Rotate the same deterministic pattern so address, data and response
    # channels do not stall in lockstep.
    pattern = (1, 1, 0, 1, 0, 0, 0)
    for index, channel in enumerate(channels):
        offset = (index + phase) % len(pattern)
        channel.set_pause_generator(cycle(pattern[offset:] + pattern[:offset]))


def run_channel_suite(test_file, sim_build_dir, sim_trace_args, ports, data_w):
    test_file = Path(test_file).resolve()
    tests_dir = test_file.parent
    repo_dir = tests_dir.parents[2]
    core_dir = repo_dir / "hw/rtl/core"
    common_dir = repo_dir / "dv/common"
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(tests_dir), str(Path(__file__).resolve().parent)],
        verilog_sources=[
            str(repo_dir / "libs/taxi/src/axi/rtl/taxi_axil_if.sv"),
            *(str(core_dir / f"{name}.sv") for name in (
                "openenoc_axil_crossbar_addr",
                "openenoc_axil_crossbar_skid_buffer",
                "openenoc_rr_arbiter",
                tests_dir.name,
            )),
            str(test_file.with_suffix(".sv")),
        ],
        toplevel=test_file.stem,
        module=test_file.stem,
        parameters={"PORTS": ports, "DATA_W": data_w},
        timescale="1ns/1ps",
        extra_args=["-Wall", str(common_dir / "config.vlt")],
        plus_args=sim_trace_args,
        sim_build=sim_build_dir,
    )
