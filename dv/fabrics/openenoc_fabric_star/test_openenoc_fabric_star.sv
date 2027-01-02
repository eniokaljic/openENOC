// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_fabric_star #(
    parameter string FIRMWARE_DIR = "",
    parameter int SWITCH_TYPE = openenoc_fabric_star_pkg::SWITCH_TYPE[0]
) ();
    localparam int EXTERNAL_LINK_COUNT = openenoc_fabric_star_pkg::EXTERNAL_LINK_COUNT;

    logic clk, rst;
    wire logic [1:0][31:0] tx_data, rx_data, firmware_status, firmware_checks, failure_line;
    wire logic [1:0][3:0] tx_keep, rx_keep;
    wire logic [1:0][47:0] endpoint_mac;
    wire logic [1:0] tx_fire, rx_fire, tx_last, rx_last, cpu_trap, irq_claim_pending;

    if (openenoc_fabric_star_pkg::ENDPOINT_COUNT != 2) begin : g_endpoint_count_error
        $fatal(0, "The star firmware test requires two endpoints.");
    end

    openenoc_eth_if external_eth_if[EXTERNAL_LINK_COUNT-1:0] (
        .clk(clk),
        .rst(rst)
    );

    for (genvar link = 0; link < EXTERNAL_LINK_COUNT; ++link) begin : g_external_peripheral
        assign external_eth_if[link].a2b_axis_if.tdata = '0;
        assign external_eth_if[link].a2b_axis_if.tkeep = '0;
        assign external_eth_if[link].a2b_axis_if.tlast = 1'b0;
        assign external_eth_if[link].a2b_axis_if.tvalid = 1'b0;
        assign external_eth_if[link].b2a_axis_if.tready = 1'b1;
    end

    openenoc_fabric_star #(
        .SWITCH_TYPE(SWITCH_TYPE),
        .IMEM_DIRECTORY(FIRMWARE_DIR),
        .IMEM_FILE_NAME("star_test.mem")
    ) u_fabric (
        .clk(clk),
        .rst(rst),
        .external_eth_if(external_eth_if)
    );

    `define SWITCH_DOMAIN u_fabric.u_multiswitch.g_domain[0]
    `define EP0 `SWITCH_DOMAIN.g_endpoint[0].g_controller.u_endpoint
    `define EP1 `SWITCH_DOMAIN.g_endpoint[1].g_data.u_endpoint

    for (genvar p = 0; p < 2; ++p) begin : g_monitor
        assign tx_fire[p] = `SWITCH_DOMAIN.eth_if[p].a2b_axis_if.tvalid
            && `SWITCH_DOMAIN.eth_if[p].a2b_axis_if.tready;
        assign tx_data[p] = `SWITCH_DOMAIN.eth_if[p].a2b_axis_if.tdata;
        assign tx_keep[p] = `SWITCH_DOMAIN.eth_if[p].a2b_axis_if.tkeep;
        assign tx_last[p] = `SWITCH_DOMAIN.eth_if[p].a2b_axis_if.tlast;
        assign rx_fire[p] = `SWITCH_DOMAIN.eth_if[p].b2a_axis_if.tvalid
            && `SWITCH_DOMAIN.eth_if[p].b2a_axis_if.tready;
        assign rx_data[p] = `SWITCH_DOMAIN.eth_if[p].b2a_axis_if.tdata;
        assign rx_keep[p] = `SWITCH_DOMAIN.eth_if[p].b2a_axis_if.tkeep;
        assign rx_last[p] = `SWITCH_DOMAIN.eth_if[p].b2a_axis_if.tlast;
    end

    assign firmware_status = {`EP1.u_dmem.mem[0], `EP0.u_dmem.mem[0]};
    assign firmware_checks = {`EP1.u_dmem.mem[1], `EP0.u_dmem.mem[1]};
    assign failure_line = {`EP1.u_dmem.mem[2], `EP0.u_dmem.mem[2]};
    assign cpu_trap = {`EP1.cpu_trap, `EP0.cpu_trap};
    assign irq_claim_pending = {
        `EP1.endpoint_if.core_to_csr.irq.claim.valid.next,
        `EP0.endpoint_if.core_to_csr.irq.claim.valid.next
    };
    assign endpoint_mac[0] = {
        `EP0.endpoint_if.csr_to_core.conf.mac_address.hi_word.value,
        `EP0.endpoint_if.csr_to_core.conf.mac_address.lo_word.value
    };
    assign endpoint_mac[1] = {
        `EP1.endpoint_if.csr_to_core.conf.mac_address.hi_word.value,
        `EP1.endpoint_if.csr_to_core.conf.mac_address.lo_word.value
    };

    `undef EP0
    `undef EP1
    `undef SWITCH_DOMAIN
endmodule

`resetall
