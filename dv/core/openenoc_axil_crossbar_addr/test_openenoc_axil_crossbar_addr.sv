// SPDX-FileCopyrightText: 2026 Kerim Bavcic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

/*
 * Exercise two source ports against the same decode map.
 * Region widths are listed from highest to lowest packed index.
 */
module test_openenoc_axil_crossbar_addr #(
    parameter int EXPLICIT_BASE = 0
) ();
    logic [15:0] addr;
    logic [2:0] prot;
    wire [1:0] matched;
    wire [3:0] selected;

    for (genvar n = 0; n < 2; n++) begin : g_source
        openenoc_axil_crossbar_addr #(
            .S(n),
            .S_COUNT(2),
            .M_COUNT(3),
            .ADDR_W(16),
            .M_REGIONS(2),
            .M_BASE_ADDR(EXPLICIT_BASE != 0 ? 96'h0000_0800_0000_0480_0400_0120 : 96'b0),
            .M_ADDR_W({32'd0, 32'd5, 32'd0, 32'd7, 32'd4, 32'd5}),
            .M_CONNECT(6'b11_01_11),
            .M_SECURE(3'b100)
        )
        u_openenoc_axil_crossbar_addr (
            .addr(addr),
            .prot(prot),
            .match(matched[n]),
            .select(selected[n*2+:2])
        );
    end
endmodule

`resetall
