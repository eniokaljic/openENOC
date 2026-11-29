// SPDX-FileCopyrightText: 2026 Kerim Bavcic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

/*
 * AXI4-Lite crossbar skid buffer testbench
 */
module test_openenoc_axil_crossbar_skid_buffer #(
    parameter int DATA_W = 37
) ();
    logic clk;
    logic rst;
    logic [DATA_W-1:0] s_data;
    logic s_valid;
    wire s_ready;
    wire [DATA_W-1:0] m_data;
    wire m_valid;
    logic m_ready;

    openenoc_axil_crossbar_skid_buffer #(
        .DATA_W(DATA_W)
    )
    u_openenoc_axil_crossbar_skid_buffer (
        .clk(clk),
        .rst(rst),
        .s_data(s_data),
        .s_valid(s_valid),
        .s_ready(s_ready),
        .m_data(m_data),
        .m_valid(m_valid),
        .m_ready(m_ready)
    );
endmodule

`resetall
