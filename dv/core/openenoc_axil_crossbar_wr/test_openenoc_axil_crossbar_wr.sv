// SPDX-FileCopyrightText: 2026 Kerim Bavcic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_axil_crossbar_wr #(
    parameter int PORTS = 3,
    parameter int DATA_W = 32
) ();
    logic clk;
    logic rst;

    taxi_axil_if #(.DATA_W(DATA_W), .ADDR_W(32)) s_axil_if[PORTS]();
    taxi_axil_if #(.DATA_W(DATA_W), .ADDR_W(32)) m_axil_if[PORTS]();

    // Small outstanding limits make the traffic exercise queue reuse.
    openenoc_axil_crossbar_wr #(
        .S_COUNT(PORTS),
        .M_COUNT(PORTS),
        .S_ACCEPT({PORTS{32'd3}}),
        .M_ISSUE({PORTS{32'd2}}),
        .M_ADDR_W({PORTS{32'd12}})
    ) u_openenoc_axil_crossbar_wr (
        .clk(clk),
        .rst(rst),
        .s_axil_wr(s_axil_if),
        .m_axil_wr(m_axil_if)
    );
endmodule

`resetall
