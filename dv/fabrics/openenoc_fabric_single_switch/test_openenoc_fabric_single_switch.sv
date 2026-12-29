// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_fabric_single_switch #(
    parameter EP0_IMEM_INIT_FILE = "",
    parameter EP1_IMEM_INIT_FILE = "",
    parameter int SWITCH_TYPE = openenoc_fabric_single_switch_pkg::SWITCH_TYPE[0]
) ();
    logic clk, rst;
    wire logic [1:0][31:0] tx_data, rx_data, firmware_status, firmware_checks, failure_line;
    wire logic [1:0][3:0] tx_keep, rx_keep;
    wire logic [1:0][47:0] endpoint_mac;
    wire logic [1:0] tx_fire, rx_fire, tx_last, rx_last, cpu_trap, irq_claim_pending;

    openenoc_fabric_single_switch #(
        .SWITCH_TYPE(SWITCH_TYPE),
        .EP0_IMEM_INIT_FILE(EP0_IMEM_INIT_FILE),
        .EP1_IMEM_INIT_FILE(EP1_IMEM_INIT_FILE)
    ) u_fabric (
        .clk(clk),
        .rst(rst)
    );

    for (genvar p = 0; p < 2; ++p) begin : g_monitor
        assign tx_fire[p] = u_fabric.eth_if[p].a2b_axis_if.tvalid
            && u_fabric.eth_if[p].a2b_axis_if.tready;
        assign tx_data[p] = u_fabric.eth_if[p].a2b_axis_if.tdata;
        assign tx_keep[p] = u_fabric.eth_if[p].a2b_axis_if.tkeep;
        assign tx_last[p] = u_fabric.eth_if[p].a2b_axis_if.tlast;
        assign rx_fire[p] = u_fabric.eth_if[p].b2a_axis_if.tvalid
            && u_fabric.eth_if[p].b2a_axis_if.tready;
        assign rx_data[p] = u_fabric.eth_if[p].b2a_axis_if.tdata;
        assign rx_keep[p] = u_fabric.eth_if[p].b2a_axis_if.tkeep;
        assign rx_last[p] = u_fabric.eth_if[p].b2a_axis_if.tlast;
    end

    assign firmware_status = {u_fabric.u_endpoint1.u_dmem.mem[0],
                              u_fabric.u_endpoint0.u_dmem.mem[0]};
    assign firmware_checks = {u_fabric.u_endpoint1.u_dmem.mem[1],
                              u_fabric.u_endpoint0.u_dmem.mem[1]};
    assign failure_line = {u_fabric.u_endpoint1.u_dmem.mem[2],
                           u_fabric.u_endpoint0.u_dmem.mem[2]};
    assign cpu_trap = {u_fabric.u_endpoint1.cpu_trap, u_fabric.u_endpoint0.cpu_trap};
    assign irq_claim_pending = {
        u_fabric.u_endpoint1.endpoint_if.core_to_csr.irq.claim.valid.next,
        u_fabric.u_endpoint0.endpoint_if.core_to_csr.irq.claim.valid.next
    };
    assign endpoint_mac[0] = {
        u_fabric.u_endpoint0.endpoint_if.csr_to_core.conf.mac_address.hi_word.value,
        u_fabric.u_endpoint0.endpoint_if.csr_to_core.conf.mac_address.lo_word.value
    };
    assign endpoint_mac[1] = {
        u_fabric.u_endpoint1.endpoint_if.csr_to_core.conf.mac_address.hi_word.value,
        u_fabric.u_endpoint1.endpoint_if.csr_to_core.conf.mac_address.lo_word.value
    };
endmodule

`resetall
