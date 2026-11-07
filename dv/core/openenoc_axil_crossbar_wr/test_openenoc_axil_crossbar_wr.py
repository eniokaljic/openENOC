# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

import cocotb
import pytest
from cocotb.clock import Clock
from cocotbext.axi import AxiLiteWriteBus, AxiResp
from cocotbext.axi.axil_master import AxiLiteMasterWrite
from cocotbext.axi.axil_ram import AxiLiteRamWrite

from axil_crossbar_unit import TARGET_SIZE, pause_channels, reset, run_channel_suite


@cocotb.test(timeout_time=20, timeout_unit="us")
async def concurrent_partial_writes_and_ordered_decode_errors(dut):
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())
    masters = [
        AxiLiteMasterWrite(AxiLiteWriteBus.from_entity(bus), dut.clk, dut.rst)
        for bus in dut.s_axil_if
    ]
    targets = [
        AxiLiteRamWrite(AxiLiteWriteBus.from_entity(bus), dut.clk, dut.rst, size=TARGET_SIZE)
        for bus in dut.m_axil_if
    ]
    await reset(dut)
    for index, master in enumerate(masters):
        pause_channels((master.aw_channel, master.w_channel, master.b_channel), index)
    for index, target in enumerate(targets):
        pause_channels((target.aw_channel, target.w_channel, target.b_channel), index + 3)

    # Include unmapped writes between mapped ones to check AW/W pairing and
    # ordered error responses. Guard bytes expose stray writes and bad strobes.
    pending = []
    expected_memory = [bytearray([0xA5]) * 256 for _ in targets]
    for target, memory in zip(targets, expected_memory):
        target.write(0, memory)
    for source, master in enumerate(masters):
        for n in range(12):
            target = n % len(targets)
            offset = source * 64 + n * 4 + 1
            data = bytes([source * 32 + n])
            if n in (2, 7):
                event = master.init_write(len(targets) * TARGET_SIZE + offset, data)
                pending.append((event, AxiResp.DECERR))
            else:
                event = master.init_write(target * TARGET_SIZE + offset, data)
                pending.append((event, AxiResp.OKAY))
                expected_memory[target][offset:offset + len(data)] = data

    for event, expected_resp in pending:
        await event.wait()
        response = event.data
        assert response.resp == expected_resp
    for target, memory in zip(targets, expected_memory):
        assert target.read(0, len(memory)) == memory


# ----------------------------------------------------------------------
# Pytest runner: single-port and multi-port write paths
# ----------------------------------------------------------------------


@pytest.mark.parametrize(("ports", "data_w"), [(1, 16), (3, 32)])
def test_openenoc_axil_crossbar_wr(sim_build_dir, sim_trace_args, ports, data_w):
    run_channel_suite(__file__, sim_build_dir, sim_trace_args, ports, data_w)
