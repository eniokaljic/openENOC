# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

import os
import subprocess
from pathlib import Path

import cocotb
import cocotb_test.simulator
from cocotb.triggers import Timer
import pytest

SUITE = Path(__file__).resolve().parent
REPO = SUITE.parents[2]
RTL = REPO / "hw/rtl"
GENERATED = REPO / "build/hal/fabrics" / SUITE.name
FIRMWARE = REPO / "build/sw/fabrics" / SUITE.name
PASSED = 0x600D600D
FAILED = 0xBAD0BAD0


def words(signal, count):
    value = int(signal.value)
    return [(value >> (32 * slot)) & 0xFFFFFFFF for slot in range(count)]


@cocotb.test()
async def test_tree_firmware(dut):
    dut.reset_request.value = 1
    await Timer(300, unit="ns")
    dut.reset_request.value = 0

    # Endpoint order is A0/A1/A2, B0/B1, C0, D0/D1.
    for _ in range(12000):
        await Timer(500, unit="ns")
        statuses = words(dut.firmware_status, 8)
        checks = words(dut.firmware_checks, 8)
        lines = words(dut.failure_line, 8)
        assert FAILED not in statuses, f"firmware failure lines={lines}, checks={checks}"
        assert int(dut.cpu_trap.value) == 0, f"CPU traps {int(dut.cpu_trap.value):#x}"
        if statuses == [PASSED] * 8:
            break
    else:
        raise AssertionError(f"firmware timed out: statuses={statuses}, checks={checks}")

    await Timer(3000, unit="ns")
    assert words(dut.firmware_checks, 8) == [1, 0, 0, 1, 14, 1, 1, 6]
    assert int(dut.irq_claim_pending.value) == 0
    # Only the two data endpoints see bulk traffic, also after unmanaged learning.
    assert words(dut.endpoint_dma_headers, 8) == [0, 0, 0, 0, 6, 0, 0, 6]
    forward = words(dut.a2b_frames, 3)
    reverse = words(dut.b2a_frames, 3)
    stalls = words(dut.link_stalls, 3)
    assert all(count >= 9 for count in forward + reverse), (forward, reverse)
    assert any(stalls), "no link experienced backpressure"
    cocotb.log.info("A-B, A-C, C-D forward=%s reverse=%s stalled cycles=%s", forward, reverse, stalls)


@pytest.fixture(scope="session", params=["managed", "unmanaged"])
def firmware(request):
    mode = request.param
    subprocess.run(["make", "-C", str(SUITE), "firmware", f"MODE={mode}"], check=True)
    return FIRMWARE


def fabric_verilog_sources():
    hal = REPO / "build/hal"
    endpoint_hal = hal / "endpoints/openenoc_endpoint_full/rtl"
    taxi = REPO / "libs/taxi/src"
    core = RTL / "core"
    crossbar_files = (core / "openenoc_axil_crossbar.f").read_text(encoding="ascii").split()

    return [
        endpoint_hal / "openenoc_endpoint_full_pkg.sv",
        endpoint_hal / "openenoc_endpoint_full_csr_pkg.sv",
        hal / "interfaces/openenoc_endpoint_if.sv",
        hal / "interfaces/openenoc_switch_if.sv",
        GENERATED / "rtl/openenoc_fabric_tree_pkg.sv",
        REPO / "libs/picorv32/picorv32.v",
        *(taxi / "axis/rtl" / name for name in (
            "taxi_axis_if.sv",
            "taxi_axis_adapter.sv",
            "taxi_axis_register.sv",
            "taxi_axis_fifo.sv",
            "taxi_axis_fifo_adapter.sv",
            "taxi_axis_arb_mux.sv",
            "taxi_axis_demux.sv",
            "taxi_axis_pipeline_register.sv",
            "taxi_axis_async_fifo.sv",
            "taxi_axis_async_fifo_adapter.sv",
        )),
        *(taxi / "axi/rtl" / name for name in (
            "taxi_axil_if.sv",
            "taxi_axi_if.sv",
            "taxi_axi_register_rd.sv",
            "taxi_axi_register_wr.sv",
            "taxi_axi_axil_adapter.sv",
            "taxi_axi_axil_adapter_wr.sv",
            "taxi_axi_axil_adapter_rd.sv",
        )),
        *(taxi / "dma/rtl" / name for name in (
            "taxi_dma_desc_if.sv",
            "taxi_axi_dma.sv",
            "taxi_axi_dma_rd.sv",
            "taxi_axi_dma_wr.sv",
        )),
        taxi / "prim/rtl/taxi_arbiter.sv",
        taxi / "prim/rtl/taxi_penc.sv",
        taxi / "sync/rtl/taxi_sync_reset.sv",
        taxi / "sync/rtl/taxi_sync_signal.sv",
        *(core / name for name in crossbar_files),
        *(core / name for name in (
            "openenoc_picorv32_axil_adapter.sv",
            "openenoc_picorv32.sv",
            "openenoc_eth_if.sv",
            "openenoc_cpuif_if.sv",
            "openenoc_cpuif_axil_adapter.sv",
            "openenoc_peer_lookup_if.sv",
            "openenoc_dma_transfer_if.sv",
            "openenoc_irq_event_if.sv",
            "openenoc_endpoint_dma_engine.sv",
            "openenoc_endpoint_peer_lookup.sv",
            "openenoc_endpoint_irq_controller.sv",
            "openenoc_endpoint_direct_axis.sv",
            "openenoc_endpoint_oetp_engine.sv",
            "openenoc_endpoint_interface.sv",
            "openenoc_axil_ram.sv",
            "openenoc_lookup_if.sv",
            "openenoc_learning_if.sv",
            "openenoc_axis_demux.sv",
            "openenoc_axis_switch.sv",
            "openenoc_axis_forwarding_engine.sv",
            "openenoc_forwarding_table.sv",
            "openenoc_forwarding_table_arb_mux.sv",
            "openenoc_eth_switch_shared_bus.sv",
            "openenoc_eth_switch_crossbar.sv",
            "openenoc_eth_switch.sv",
        )),
        endpoint_hal / "openenoc_endpoint_full_csr.sv",
        endpoint_hal / "openenoc_endpoint_full_csr_bridge.sv",
        RTL / "endpoints/openenoc_endpoint_full.sv",
        RTL / "fabrics/openenoc_fabric_multiswitch.sv",
        RTL / "fabrics/openenoc_fabric_tree.sv",
        Path(__file__).with_suffix(".sv"),
    ]


def test_openenoc_fabric_tree(sim_build_dir, sim_trace_args, firmware):
    module = Path(__file__).stem
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(SUITE)],
        verilog_sources=[str(source) for source in fabric_verilog_sources()],
        toplevel=module,
        module=module,
        parameters={"FIRMWARE_DIR": f'"{firmware}"'},
        timescale="1ns/1ps",
        extra_args=["-Wall", "--timing", "--trace-depth", "2", str(REPO / "dv/common/config.vlt")],
        make_args=[f"-j{min(os.cpu_count() or 1, 8)}"],
        sim_build=sim_build_dir,
        plus_args=sim_trace_args,
    )
