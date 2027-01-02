// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_fabric_tree #(
    parameter string FIRMWARE_DIR = ""
) ();
    import openenoc_fabric_tree_pkg::*;

    `define FABRIC u_fabric.u_multiswitch

    logic reset_request = 1'b1;
    wire logic [CLOCK_COUNT-1:0] clk, rst;
    wire logic [ENDPOINT_COUNT-1:0][31:0] firmware_status, firmware_checks, failure_line;
    wire logic [ENDPOINT_COUNT-1:0] cpu_trap, irq_claim_pending;
    wire logic [ENDPOINT_COUNT-1:0][31:0] endpoint_dma_headers;
    wire logic [LINK_COUNT-1:0][31:0] a2b_frames, b2a_frames, link_stalls;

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

    openenoc_fabric_tree #(
        .IMEM_DIRECTORY(FIRMWARE_DIR),
        .IMEM_FILE_NAME("tree_test.mem")
    ) u_fabric (
        .clk(clk),
        .rst(rst),
        .external_eth_if(external_eth_if)
    );

    for (genvar d = 0; d < DOMAIN_COUNT; ++d) begin : g_domain
        localparam int CLOCK = DOMAIN_CLOCK[d];
        for (genvar p = 0; p < LOCAL_ENDPOINTS[d]; ++p) begin : g_endpoint
            localparam int ID = ENDPOINT_BASE[d] + p;
            logic [2:0] header_words;
            logic [31:0] dma_headers;
            wire logic rx_fire = `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tvalid
                && `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tready;
            wire logic rx_last = `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tlast;
            wire logic [31:0] rx_data = `FABRIC.g_domain[d].eth_if[p].b2a_axis_if.tdata;

            `define OBSERVE_EP(role) \
                assign firmware_status[ID] = \
                    `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint.u_dmem.mem[0]; \
                assign firmware_checks[ID] = \
                    `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint.u_dmem.mem[1]; \
                assign failure_line[ID] = \
                    `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint.u_dmem.mem[2]; \
                assign cpu_trap[ID] = `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint.cpu_trap; \
                assign irq_claim_pending[ID] = `FABRIC.g_domain[d].g_endpoint[p].role.u_endpoint \
                    .endpoint_if.core_to_csr.irq.claim.valid.next;

            if (p == 0) begin : g_controller
                `OBSERVE_EP(g_controller)
            end else begin : g_data
                `OBSERVE_EP(g_data)
            end
            `undef OBSERVE_EP

            always_ff @(posedge clk[CLOCK]) begin
                if (rst[CLOCK]) begin
                    header_words <= '0;
                    dma_headers <= '0;
                end else if (rx_fire) begin
                    if (header_words == 3 && rx_data[15:0] == 16'hb588
                        && rx_data[31:24] inside {8'h30, 8'h31, 8'h40, 8'h41}) begin
                        dma_headers <= dma_headers + 1'b1;
                    end
                    if (rx_last) begin
                        header_words <= '0;
                    end else if (header_words < 4) begin
                        header_words <= header_words + 1'b1;
                    end
                end
            end

            assign endpoint_dma_headers[ID] = dma_headers;
        end
    end

    for (genvar link = 0; link < LINK_COUNT; ++link) begin : g_link
        localparam int A = LINK_DOMAIN_A[link];
        localparam int PORT = LINK_PORT_A[link];
        localparam int CLOCK = LINK_CLOCK[link];
        logic [31:0] frames_ab, frames_ba, stalls;
        wire logic ab_valid = `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tvalid;
        wire logic ab_ready = `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tready;
        wire logic ab_last = `FABRIC.g_domain[A].eth_if[PORT].a2b_axis_if.tlast;
        wire logic ba_valid = `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tvalid;
        wire logic ba_ready = `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tready;
        wire logic ba_last = `FABRIC.g_domain[A].eth_if[PORT].b2a_axis_if.tlast;

        always_ff @(posedge clk[CLOCK]) begin
            if (rst[CLOCK]) begin
                frames_ab <= '0;
                frames_ba <= '0;
                stalls <= '0;
            end else begin
                if (ab_valid && ab_ready && ab_last) frames_ab <= frames_ab + 1'b1;
                if (ba_valid && ba_ready && ba_last) frames_ba <= frames_ba + 1'b1;
                if ((ab_valid && !ab_ready) || (ba_valid && !ba_ready)) stalls <= stalls + 1'b1;
            end
        end

        assign a2b_frames[link] = frames_ab;
        assign b2a_frames[link] = frames_ba;
        assign link_stalls[link] = stalls;
    end
    `undef FABRIC
endmodule

`resetall
