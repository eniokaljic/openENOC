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
NODE_COUNTS = (3, 2, 1, 2)
ENDPOINT_COUNT = sum(NODE_COUNTS)
LINK_NAMES = ("A-B", "A-C", "B-D", "C-D")
A0, B1, C0, D1 = 0, 4, 5, 7
MULTICAST_MEMBERS = (B1, C0, D1)
UNICAST_FRAGMENTS = 3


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
        GENERATED / "rtl/openenoc_fabric_ring_pkg.sv",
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
        RTL / "fabrics/openenoc_fabric_ring.sv",
        Path(__file__).with_suffix(".sv"),
    ]


def words(signal, count):
    value = int(signal.value)
    return tuple((value >> (32 * slot)) & 0xFFFFFFFF for slot in range(count))


def frame_counts(dut):
    return (
        words(dut.a2b_frames, len(LINK_NAMES)),
        words(dut.b2a_frames, len(LINK_NAMES)),
        words(dut.rx_frames, ENDPOINT_COUNT),
        words(dut.tx_frames, ENDPOINT_COUNT),
    )


def counts(indices, width, frames=UNICAST_FRAGMENTS):
    return tuple(frames if i in indices else 0 for i in range(width))


async def wait_for_stage(dut, stage):
    for _ in range(2000):
        await Timer(1, unit="us")
        statuses = words(dut.firmware_status, ENDPOINT_COUNT)
        stages = words(dut.firmware_stage, ENDPOINT_COUNT)
        lines = words(dut.failure_line, ENDPOINT_COUNT)
        assert FAILED not in statuses, f"stage={stage}, failure lines={lines}, progress={stages}"
        assert int(dut.cpu_trap.value) == 0, f"CPU traps {int(dut.cpu_trap.value):#x}"
        if stages == (stage,) * ENDPOINT_COUNT:
            return
    raise AssertionError(f"stage {stage} timed out, progress={stages}, frames={frame_counts(dut)}")


async def run_stage(dut, mailboxes, stage):
    start = frame_counts(dut)
    for mailbox in mailboxes:
        mailbox.value = stage
    await wait_for_stage(dut, stage)
    await Timer(10, unit="us")
    assert int(dut.irq_claim_pending.value) == 0
    assert int(dut.managed_modes.value) == (1 << len(NODE_COUNTS)) - 1
    return tuple(
        tuple(last - first for first, last in zip(before, after, strict=True))
        for before, after in zip(start, frame_counts(dut), strict=True)
    )


@cocotb.test()
async def test_ring_firmware(dut):
    word = int(os.environ["RING_COMMAND_WORD"])
    switches = dut.u_fabric.u_multiswitch.g_domain
    mailboxes = []
    for domain, local_count in enumerate(NODE_COUNTS):
        for port in range(local_count):
            ep = switches[domain].g_endpoint[port]
            role = ep.g_controller if port == 0 else ep.g_data
            mailboxes.append(role.u_endpoint.u_dmem.mem[word])

    dut.reset_request.value = 1
    await Timer(300, unit="ns")
    dut.reset_request.value = 0
    await wait_for_stage(dut, 1)

    no_links = counts((), len(LINK_NAMES))
    no_endpoints = counts((), ENDPOINT_COUNT)
    for stage, policy, unicast_path, multicast_tree in (
        (2, "via B", (0, 2), (0, 1, 2)),
        (6, "via C", (1, 3), (0, 1, 3)),
    ):
        programmed = await run_stage(dut, mailboxes, stage)
        assert programmed == (no_links, no_links, no_endpoints, no_endpoints), programmed

        unicast = await run_stage(dut, mailboxes, stage + 1)
        path = counts(unicast_path, len(LINK_NAMES))
        unicast_endpoints = counts((A0, D1), ENDPOINT_COUNT)
        assert unicast == (path, path, unicast_endpoints, unicast_endpoints), unicast

        multicast = await run_stage(dut, mailboxes, stage + 2)
        assert multicast == (
            counts(multicast_tree, len(LINK_NAMES), 1),
            no_links,
            counts(MULTICAST_MEMBERS, ENDPOINT_COUNT, 1),
            counts((A0,), ENDPOINT_COUNT, 1),
        ), multicast

        rejected = await run_stage(dut, mailboxes, stage + 3)
        assert rejected == (no_links, no_links, no_endpoints, counts((A0,), ENDPOINT_COUNT, 2))
        cocotb.log.info("%s: unicast=%s multicast=%s unknown/broadcast dropped",
                        policy, unicast[:2], multicast[:2])

    assert words(dut.firmware_status, ENDPOINT_COUNT) == (PASSED,) * ENDPOINT_COUNT


@pytest.fixture(scope="session")
def command_word():
    subprocess.run(["make", "-C", str(SUITE), "firmware"], check=True)
    command_indices = set()
    dma_addresses = set()
    nm = os.environ.get("CROSS_COMPILE", "riscv64-unknown-elf-") + "nm"
    instances = (GENERATED / "sw/endpoint_ids").read_text(encoding="ascii").splitlines()
    assert len(instances) == ENDPOINT_COUNT
    for row in instances:
        index, instance, _ = row.split()
        endpoint = int(index)
        elf = FIRMWARE / instance / "ring_test.elf"
        output = subprocess.check_output([nm, str(elf)], text=True)
        symbols = {
            fields[2]: int(fields[0], 16)
            for line in output.splitlines()
            if len(fields := line.split()) == 3
        }
        offset = symbols["ring_command"] - symbols["__data_start"]
        assert offset >= 0 and offset % 4 == 0
        command_indices.add(offset // 4)
        if endpoint in (A0, *MULTICAST_MEMBERS):
            dma_addresses.add(symbols["dma_buffer"])
    assert len(command_indices) == len(dma_addresses) == 1
    return str(command_indices.pop())


def test_openenoc_fabric_ring(sim_build_dir, sim_trace_args, command_word):
    module = Path(__file__).stem
    cocotb_test.simulator.run(
        simulator="verilator",
        python_search=[str(SUITE)],
        verilog_sources=[str(source) for source in fabric_verilog_sources()],
        toplevel=module,
        module=module,
        parameters={"FIRMWARE_DIR": f'"{FIRMWARE}"'},
        timescale="1ns/1ps",
        extra_args=["-Wall", "--timing", "--trace-depth", "1", str(REPO / "dv/common/config.vlt")],
        make_args=[f"-j{min(os.cpu_count() or 1, 8)}"],
        sim_build=sim_build_dir,
        plus_args=sim_trace_args,
        extra_env={"RING_COMMAND_WORD": command_word},
    )
