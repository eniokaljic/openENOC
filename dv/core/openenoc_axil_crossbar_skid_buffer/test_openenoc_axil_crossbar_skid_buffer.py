# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

import random
from collections import deque
from pathlib import Path

import cocotb
import cocotb_test.simulator
import pytest
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge, Timer


class TB:
    def __init__(self, dut):
        self.dut = dut
        self.pending = deque()
        self.mask = (1 << len(dut.s_data)) - 1
        dut.rst.value = 1
        dut.s_valid.value = 0
        dut.s_data.value = 0
        dut.m_ready.value = 0
        cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

    async def reset(self):
        d = self.dut
        await FallingEdge(d.clk)
        d.rst.value = 1
        d.s_valid.value = 0
        d.m_ready.value = 0
        await RisingEdge(d.clk)
        await Timer(1, unit="ns")
        self.pending.clear()
        assert not int(d.s_ready.value)
        assert not int(d.m_valid.value)
        await FallingEdge(d.clk)
        d.rst.value = 0

    async def cycle(self, data=None, ready=False):
        d = self.dut
        await FallingEdge(d.clk)
        d.s_valid.value = data is not None
        d.s_data.value = 0 if data is None else data
        d.m_ready.value = ready
        await Timer(1, unit="ns")

        # Compare even on stalled cycles: the oldest accepted beat must stay visible.
        assert bool(d.m_valid.value) == bool(self.pending)
        if self.pending:
            assert int(d.m_data.value) == self.pending[0]
            if ready:
                self.pending.popleft()
        accepted = data is not None and bool(d.s_ready.value)
        if accepted:
            self.pending.append(data)
        assert len(self.pending) <= 2
        await RisingEdge(d.clk)
        return accepted


@cocotb.test()
async def fill_recover_and_reset(dut):
    tb = TB(dut)
    await tb.reset()
    assert await tb.cycle(tb.mask)
    assert await tb.cycle(0)
    assert not await tb.cycle(tb.mask)
    assert not await tb.cycle(tb.mask, ready=True)
    assert await tb.cycle(tb.mask, ready=True)
    await tb.cycle(ready=True)
    await tb.cycle(ready=True)
    assert not tb.pending

    assert await tb.cycle(tb.mask)
    assert await tb.cycle(0)
    await tb.reset()
    await tb.cycle(ready=True)
    assert not tb.pending


@cocotb.test()
async def continuous_and_paused_traffic(dut):
    tb = TB(dut)
    await tb.reset()
    for index in range(12):
        assert await tb.cycle(index & tb.mask, ready=True), "bubble in continuous traffic"
    await tb.cycle(ready=True)

    rng = random.Random(0x5A1D)
    data = None
    for _ in range(200):
        # Keep a pending source beat stable until the buffer accepts it.
        if data is None and rng.random() < 0.8:
            data = rng.getrandbits(len(dut.s_data))
        if await tb.cycle(data, ready=rng.random() < 0.5):
            data = None
    for _ in range(4):
        if await tb.cycle(data, ready=True):
            data = None
    assert data is None and not tb.pending


# ----------------------------------------------------------------------
# Pytest runner: single-bit and packed-payload widths
# ----------------------------------------------------------------------


@pytest.mark.parametrize("data_w", [1, 37])
def test_openenoc_axil_crossbar_skid_buffer(sim_build_dir, sim_trace_args, data_w):
    tests_dir = Path(__file__).resolve().parent
    repo_dir = tests_dir.parents[2]
    module = Path(__file__).stem
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(tests_dir)],
        verilog_sources=[
            str(tests_dir / f"{module}.sv"),
            str(repo_dir / "hw/rtl/core/openenoc_axil_crossbar_skid_buffer.sv"),
        ],
        toplevel=module,
        module=module,
        parameters={"DATA_W": data_w},
        timescale="1ns/1ps",
        extra_args=["-Wall", str(repo_dir / "dv/common/config.vlt")],
        plus_args=sim_trace_args,
        sim_build=sim_build_dir,
    )
