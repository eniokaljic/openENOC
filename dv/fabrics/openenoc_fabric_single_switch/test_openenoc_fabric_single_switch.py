# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

import subprocess
from collections import Counter
from pathlib import Path

import cocotb
import cocotb_test.simulator
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge
import pytest

SUITE = Path(__file__).resolve().parent
REPO = SUITE.parents[2]
RTL = REPO / "hw/rtl"
GENERATED = REPO / "build/hal/fabrics" / SUITE.name
FIRMWARE = REPO / "build/sw/fabrics" / SUITE.name
PASSED = 0x600D600D
FAILED = 0xBAD0BAD0

RMEM_READ_REQ, RMEM_READ_RSP = 0x10, 0x11
RMEM_WRITE_REQ, RMEM_WRITE_RSP = 0x20, 0x21
DMA_READ_REQ, DMA_READ_RSP = 0x30, 0x31
DMA_WRITE_REQ, DMA_WRITE_RSP = 0x40, 0x41


def port_field(signal, port, width):
    return (int(signal.value) >> (port * width)) & ((1 << width) - 1)


async def collect_frames(dut, direction, frames):
    fire, data, keep, last = [getattr(dut, f"{direction}_{field}") for field in (
        "fire", "data", "keep", "last"
    )]
    current = [bytearray(), bytearray()]
    while True:
        await RisingEdge(dut.clk)
        for port in range(2):
            if port_field(fire, port, 1):
                word = port_field(data, port, 32).to_bytes(4, "little")
                lanes = port_field(keep, port, 4)
                current[port].extend(octet for lane, octet in enumerate(word) if lanes & (1 << lane))
                if port_field(last, port, 1):
                    frames[port].append(bytes(current[port]))
                    current[port].clear()


@cocotb.test()
async def test_fabric_firmware(dut):
    dut.clk.value = 0
    dut.rst.value = 1
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())
    for _ in range(8):
        await FallingEdge(dut.clk)
    dut.rst.value = 0

    tx, rx = [[], []], [[], []]
    monitors = [
        cocotb.start_soon(collect_frames(dut, "tx", tx)),
        cocotb.start_soon(collect_frames(dut, "rx", rx)),
    ]

    for _ in range(150000):
        await FallingEdge(dut.clk)
        status = [port_field(dut.firmware_status, port, 32) for port in range(2)]
        for port in range(2):
            checks = port_field(dut.firmware_checks, port, 32)
            line = port_field(dut.failure_line, port, 32)
            assert status[port] != FAILED, f"EP{port} failed at line {line}, checks={checks:#x}"
            assert not port_field(dut.cpu_trap, port, 1), f"EP{port} entered trap state"
        if status == [PASSED, PASSED]:
            break
    else:
        raise AssertionError(
            f"Firmware timed out, status={status}, checks={int(dut.firmware_checks.value):#x}"
        )

    for _ in range(64):
        await FallingEdge(dut.clk)
    for monitor in monitors:
        monitor.cancel()

    assert port_field(dut.firmware_checks, 0, 32) == 0x7
    assert port_field(dut.firmware_checks, 1, 32) == 0xE
    assert int(dut.irq_claim_pending.value) == 0
    macs = [port_field(dut.endpoint_mac, port, 48).to_bytes(6, "big") for port in range(2)]
    assert macs[0] != macs[1]
    for port in range(2):
        assert tx[port] == rx[1 - port]
        assert all(frame[:12] == macs[1 - port] + macs[port] for frame in tx[port])
        assert sum(frame[12:14] == b"\x08\x00" for frame in tx[port]) == 1

    ep0, ep1 = [
        Counter(frame[15] for frame in frames if frame[12:14] == b"\x88\xb5")
        for frames in tx
    ]
    rmem_reads = ep0.pop(RMEM_READ_REQ)
    rmem_responses = ep1.pop(RMEM_READ_RSP)
    assert rmem_reads >= rmem_responses >= 2
    assert ep0 == {RMEM_WRITE_REQ: 1, DMA_WRITE_REQ: 3, DMA_READ_RSP: 3}
    assert ep1 == {RMEM_WRITE_RSP: 1, DMA_WRITE_RSP: 3, DMA_READ_REQ: 3}


@pytest.fixture(scope="session")
def firmware():
    subprocess.run(["make", "-C", str(SUITE), "firmware"], check=True)
    instances = (GENERATED / "sw/endpoint_ids").read_text(encoding="ascii").splitlines()
    return [FIRMWARE / row.split()[1] / "single_switch_test.mem" for row in instances]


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
        GENERATED / "rtl/openenoc_fabric_single_switch_pkg.sv",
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
        RTL / "fabrics/openenoc_fabric_single_switch.sv",
        Path(__file__).with_suffix(".sv"),
    ]


@pytest.mark.parametrize("switch_type", [0, 1], ids=["shared-bus", "crossbar"])
def test_openenoc_fabric_single_switch(sim_build_dir, sim_trace_args, firmware, switch_type):
    module = Path(__file__).stem
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(SUITE)],
        verilog_sources=[str(source) for source in fabric_verilog_sources()],
        toplevel=module,
        module=module,
        parameters={
            "SWITCH_TYPE": switch_type,
            "EP0_IMEM_INIT_FILE": f'"{firmware[0]}"',
            "EP1_IMEM_INIT_FILE": f'"{firmware[1]}"',
        },
        timescale="1ns/1ps",
        extra_args=["-Wall", str(REPO / "dv/common/config.vlt")],
        sim_build=sim_build_dir,
        plus_args=sim_trace_args,
    )
