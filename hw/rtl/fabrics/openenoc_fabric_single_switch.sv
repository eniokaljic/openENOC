// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: CERN-OHL-S-2.0

`resetall
`timescale 1ns / 1ps
`default_nettype none

module openenoc_fabric_single_switch #(
    parameter int SWITCH_TYPE = openenoc_fabric_single_switch_pkg::SWITCH_TYPE[0],
    parameter EP0_IMEM_INIT_FILE = "",
    parameter EP1_IMEM_INIT_FILE = "",
    parameter EP0_DMEM_INIT_FILE = "",
    parameter EP1_DMEM_INIT_FILE = ""
) (
    input wire logic clk,
    input wire logic rst
);
    localparam int PORT_COUNT = openenoc_fabric_single_switch_pkg::PORT_COUNT[0];
    localparam int TABLE_DEPTH = openenoc_fabric_single_switch_pkg::TABLE_DEPTH[0];
    localparam int FABRIC_DATA_W = openenoc_fabric_single_switch_pkg::FABRIC_DATA_W[0];
    localparam int PORT_FIFO_DEPTH = openenoc_fabric_single_switch_pkg::PORT_FIFO_DEPTH[0];

    if (PORT_COUNT != 2) begin : g_invalid_port_count
        initial $fatal(1, "The single-switch top-level requires two endpoint ports.");
    end

    openenoc_eth_if #(
        .DATA_W(32),
        .ID_W($clog2(PORT_COUNT)),
        // The crossbar requires TDEST; endpoint transmit drives it to zero.
        .DEST_EN(1'b1),
        .USER_W(PORT_COUNT)
    ) eth_if[PORT_COUNT-1:0] (
        .clk(clk),
        .rst(rst)
    );

    openenoc_switch_if #(
        .NUM_OF_INTERFACES(PORT_COUNT),
        .TABLE_DEPTH(TABLE_DEPTH)
    ) switch_if (
        .clk(clk),
        .rst(rst)
    );

    openenoc_switch_if unused_switch_if (
        .clk(clk),
        .rst(rst)
    );

    assign unused_switch_if.core_to_csr = '{default: '0};

    openenoc_endpoint_full #(
        .IMEM_INIT_FILE(EP0_IMEM_INIT_FILE),
        .DMEM_INIT_FILE(EP0_DMEM_INIT_FILE),
        .HAS_SWITCH(1'b1)
    ) u_endpoint0 (
        .clk(clk),
        .rst(rst),
        .switch_if(switch_if),
        .eth_if(eth_if[0])
    );

    openenoc_endpoint_full #(
        .IMEM_INIT_FILE(EP1_IMEM_INIT_FILE),
        .DMEM_INIT_FILE(EP1_DMEM_INIT_FILE),
        .HAS_SWITCH(1'b0)
    ) u_endpoint1 (
        .clk(clk),
        .rst(rst),
        .switch_if(unused_switch_if),
        .eth_if(eth_if[1])
    );

    openenoc_eth_switch #(
        .SWITCH_TYPE(SWITCH_TYPE),
        .NUM_OF_INTERFACES(PORT_COUNT),
        .TABLE_DEPTH(TABLE_DEPTH),
        .FABRIC_DATA_W(FABRIC_DATA_W),
        .PORT_SIDE(PORT_COUNT'(openenoc_fabric_single_switch_pkg::PORT_SIDE[0])),
        .PORT_FIFO_DEPTH(PORT_FIFO_DEPTH)
    ) u_switch (
        .clk(clk),
        .rst(rst),
        .switch_if(switch_if),
        .eth_if(eth_if)
    );
endmodule

`resetall
