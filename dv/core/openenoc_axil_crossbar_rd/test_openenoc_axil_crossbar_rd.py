# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

import cocotb
import pytest
from cocotb.clock import Clock
from cocotbext.axi import AxiLiteReadBus, AxiResp
from cocotbext.axi.axil_master import AxiLiteMasterRead
from cocotbext.axi.axil_ram import AxiLiteRamRead

from axil_crossbar_unit import TARGET_SIZE, pause_channels, reset, run_channel_suite


@cocotb.test(timeout_time=20, timeout_unit="us")
async def concurrent_reads_and_ordered_decode_errors(dut):
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())
    masters = [
        AxiLiteMasterRead(AxiLiteReadBus.from_entity(bus), dut.clk, dut.rst)
        for bus in dut.s_axil_if
    ]
    targets = [
        AxiLiteRamRead(AxiLiteReadBus.from_entity(bus), dut.clk, dut.rst, size=TARGET_SIZE)
        for bus in dut.m_axil_if
    ]
    await reset(dut)
    for index, master in enumerate(masters):
        pause_channels((master.ar_channel, master.r_channel), index)
    for index, target in enumerate(targets):
        pause_channels((target.ar_channel, target.r_channel), index + 2)

    # Queue mixed-target reads from every source before waiting for any response.
    # Distinct data per request exposes reordering or delivery to the wrong source.
    pending = []
    for source, master in enumerate(masters):
        for n in range(12):
            target = n % len(targets)
            offset = 32 * source + 2 * n
            data = bytes([source * 32 + n, 0x80 + target])
            if n in (2, 7):
                event = master.init_read(len(targets) * TARGET_SIZE + offset, 2)
                pending.append((event, AxiResp.DECERR, b"\x00\x00"))
            else:
                targets[target].write(offset, data)
                event = master.init_read(target * TARGET_SIZE + offset, len(data))
                pending.append((event, AxiResp.OKAY, data))

    for event, expected_resp, expected_data in pending:
        await event.wait()
        response = event.data
        assert response.resp == expected_resp
        assert response.data == expected_data


# ----------------------------------------------------------------------
# Pytest runner: single-port and multi-port read paths
# ----------------------------------------------------------------------


@pytest.mark.parametrize(("ports", "data_w"), [(1, 16), (3, 32)])
def test_openenoc_axil_crossbar_rd(sim_build_dir, sim_trace_args, ports, data_w):
    run_channel_suite(__file__, sim_build_dir, sim_trace_args, ports, data_w)
