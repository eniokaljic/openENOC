// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_fabric_ring #(
    parameter string FIRMWARE_DIR = ""
) ();
    import openenoc_fabric_ring_pkg::*;

    logic reset_request = 1'b1;
    wire logic [CLOCK_COUNT-1:0] clk, rst;
    wire logic [ENDPOINT_COUNT-1:0][31:0] firmware_status, firmware_stage, failure_line;
    wire logic [ENDPOINT_COUNT-1:0] cpu_trap, irq_claim_pending;
    wire logic [ENDPOINT_COUNT-1:0][31:0] rx_frames, tx_frames;
    wire logic [LINK_COUNT-1:0][31:0] a2b_frames, b2a_frames;
    wire logic [DOMAIN_COUNT-1:0] managed_modes;

    for (genvar c = 0; c < CLOCK_COUNT; ++c) begin : g_clock
        localparam realtime HALF_PERIOD = CLOCK_PERIOD_NS[c] * 0.5ns;
        logic domain_clk;
        logic domain_rst;

        initial begin
            domain_clk = 1'b0;
            forever #(HALF_PERIOD) domain_clk = ~domain_clk;
        end

        initial begin
            domain_rst = 1'b1;
            forever @(negedge domain_clk) domain_rst = reset_request;
        end

        assign clk[c] = domain_clk;
        assign rst[c] = domain_rst;
    end

    openenoc_eth_if external_eth_if[EXTERNAL_LINK_COUNT-1:0] (
        .clk(clk[0]),
        .rst(rst[0])
    );

    for (genvar link = 0; link < EXTERNAL_LINK_COUNT; ++link) begin : g_external_peripheral
        assign external_eth_if[link].a2b_axis_if.tdata = '0;
        assign external_eth_if[link].a2b_axis_if.tkeep = '0;
        assign external_eth_if[link].a2b_axis_if.tlast = 1'b0;
        assign external_eth_if[link].a2b_axis_if.tvalid = 1'b0;
        assign external_eth_if[link].b2a_axis_if.tready = 1'b1;
    end

    openenoc_fabric_ring #(
        .IMEM_DIRECTORY(FIRMWARE_DIR),
        .IMEM_FILE_NAME("ring_test.mem")
    ) u_fabric (
        .clk(clk),
        .rst(rst),
        .external_eth_if(external_eth_if)
    );

    `define FABRIC u_fabric.u_multiswitch

    for (genvar d = 0; d < DOMAIN_COUNT; ++d) begin : g_domain
        localparam int CLOCK = DOMAIN_CLOCK[d];
        assign managed_modes[d] =
            `FABRIC.g_domain[d].switch_if.csr_to_core.forwarding_control.operation_mode.value;

        for (genvar p = 0; p < LOCAL_ENDPOINTS[d]; ++p) begin : g_endpoint
            localparam int ID = ENDPOINT_BASE[d] + p;
            logic [31:0] received, transmitted;
            wire logic rx_end = `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tvalid
                && `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tready
                && `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tlast;
            wire logic tx_end = `FABRIC.g_domain[d].eth_if[p].a2b_axis_if.tvalid
                && `FABRIC.g_domain[d].eth_if[p].a2b_axis_if.tready
                && `FABRIC.g_domain[d].eth_if[p].a2b_axis_if.tlast;

            `define ENDPOINT(role) `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint
            `define OBSERVE_EP(role) \
                assign firmware_status[ID] = `ENDPOINT(role).u_dmem.mem[0]; \
                assign firmware_stage[ID] = `ENDPOINT(role).u_dmem.mem[1]; \
                assign failure_line[ID] = `ENDPOINT(role).u_dmem.mem[2]; \
                assign cpu_trap[ID] = `ENDPOINT(role).cpu_trap; \
                assign irq_claim_pending[ID] = \
                    `ENDPOINT(role).endpoint_if.core_to_csr.irq.claim.valid.next;

            if (p == 0) begin : g_controller
                `OBSERVE_EP(g_controller)
            end else begin : g_data
                `OBSERVE_EP(g_data)
            end

            `undef OBSERVE_EP
            `undef ENDPOINT

            always_ff @(posedge clk[CLOCK]) begin
                if (rst[CLOCK]) begin
                    received <= '0;
                    transmitted <= '0;
                end else begin
                    if (rx_end) received <= received + 1'b1;
                    if (tx_end) transmitted <= transmitted + 1'b1;
                end
            end

            assign rx_frames[ID] = received;
            assign tx_frames[ID] = transmitted;
        end
    end

    for (genvar link = 0; link < LINK_COUNT; ++link) begin : g_link
        localparam int A = LINK_DOMAIN_A[link];
        localparam int PORT = LINK_PORT_A[link];
        localparam int CLOCK = LINK_CLOCK[link];
        logic [31:0] frames_ab, frames_ba;
        wire logic ab_end = `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tvalid
            && `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tready
            && `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tlast;
        wire logic ba_end = `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tvalid
            && `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tready
            && `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tlast;

        always_ff @(posedge clk[CLOCK]) begin
            if (rst[CLOCK]) begin
                frames_ab <= '0;
                frames_ba <= '0;
            end else begin
                if (ab_end) frames_ab <= frames_ab + 1'b1;
                if (ba_end) frames_ba <= frames_ba + 1'b1;
            end
        end

        assign a2b_frames[link] = frames_ab;
        assign b2a_frames[link] = frames_ba;
    end

    `undef FABRIC
endmodule

`resetall
