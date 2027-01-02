// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: CERN-OHL-S-2.0

`resetall
`timescale 1ns / 1ps
`default_nettype none

module openenoc_fabric_tree #(
    // IMEM files are <instance>/<IMEM_FILE_NAME>. DMEM files use ep<index>.mem.
    parameter string IMEM_DIRECTORY = "",
    parameter string DMEM_DIRECTORY = "",
    parameter string IMEM_FILE_NAME = "imem.mem"
) (
    input wire logic [openenoc_fabric_tree_pkg::CLOCK_COUNT-1:0] clk,
    input wire logic [openenoc_fabric_tree_pkg::CLOCK_COUNT-1:0] rst,
    openenoc_eth_if external_eth_if[openenoc_fabric_tree_pkg::EXTERNAL_LINK_COUNT-1:0]
);
    import openenoc_fabric_tree_pkg::*;

    openenoc_fabric #(
        .DOMAIN_COUNT(DOMAIN_COUNT),
        .CLOCK_COUNT(CLOCK_COUNT),
        .LINK_COUNT(LINK_COUNT),
        .EXTERNAL_LINK_COUNT(EXTERNAL_LINK_COUNT),
        .ENDPOINT_COUNT(ENDPOINT_COUNT),
        .ENDPOINT_NAME_BYTES(ENDPOINT_NAME_BYTES),
        .ENDPOINT_INSTANCE(ENDPOINT_INSTANCE),
        .DOMAIN_CLOCK(DOMAIN_CLOCK),
        .ENDPOINT_BASE(ENDPOINT_BASE),
        .LOCAL_ENDPOINTS(LOCAL_ENDPOINTS),
        .PORT_COUNT(PORT_COUNT),
        .PORT_SIDE(PORT_SIDE),
        .TABLE_DEPTH(TABLE_DEPTH),
        .FABRIC_DATA_W(FABRIC_DATA_W),
        .PORT_FIFO_DEPTH(PORT_FIFO_DEPTH),
        .SWITCH_TYPE(SWITCH_TYPE),
        .LINK_DOMAIN_A(LINK_DOMAIN_A),
        .LINK_DOMAIN_B(LINK_DOMAIN_B),
        .LINK_PORT_A(LINK_PORT_A),
        .LINK_PORT_B(LINK_PORT_B),
        .LINK_CLOCK(LINK_CLOCK),
        .EXTERNAL_LINK_DOMAIN(EXTERNAL_LINK_DOMAIN),
        .EXTERNAL_LINK_PORT(EXTERNAL_LINK_PORT),
        .IMEM_DIRECTORY(IMEM_DIRECTORY),
        .DMEM_DIRECTORY(DMEM_DIRECTORY),
        .IMEM_FILE_NAME(IMEM_FILE_NAME)
    ) u_multiswitch (
        .clk(clk),
        .rst(rst),
        .external_eth_if(external_eth_if)
    );
endmodule

`resetall
