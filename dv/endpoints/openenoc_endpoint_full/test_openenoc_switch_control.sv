// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: AGPL-3.0-or-later

`resetall
`timescale 1ns / 1ps
`default_nettype none

module test_openenoc_switch_control #(
    parameter IMEM_INIT_FILE = "",
    parameter int SWITCH_PORTS = 5,
    parameter int SWITCH_DEPTH = 8
) ();
    localparam bit HAS_SWITCH = SWITCH_PORTS != 0;
    localparam int PORTS = HAS_SWITCH ? SWITCH_PORTS : 1;

    logic clk, rst;
    logic [31:0] tx_data;
    logic tx_last, tx_valid;
    wire logic tx_ready;
    wire logic [PORTS-1:0] received_last;

    openenoc_switch_if #(
        .NUM_OF_INTERFACES(PORTS),
        .TABLE_DEPTH(SWITCH_DEPTH)
    ) switch_if (
        .clk(clk),
        .rst(rst)
    );

    openenoc_eth_if #(
        .ID_W(PORTS > 1 ? $clog2(PORTS) : 1),
        .USER_W(PORTS)
    ) eth_if[PORTS-1:0] (
        .clk(clk),
        .rst(rst)
    );

    openenoc_endpoint_full #(
        .IMEM_INIT_FILE(IMEM_INIT_FILE),
        .HAS_SWITCH(HAS_SWITCH)
    ) u_endpoint (
        .clk(clk),
        .rst(rst),
        .switch_if(switch_if),
        .eth_if(eth_if[0])
    );

    if (HAS_SWITCH) begin : g_switch
        openenoc_eth_switch_shared_bus #(
            .NUM_OF_INTERFACES(PORTS),
            .TABLE_DEPTH(SWITCH_DEPTH)
        ) u_switch (
            .clk(clk),
            .rst(rst),
            .switch_if(switch_if),
            .eth_if(eth_if)
        );

        assign tx_ready = eth_if[1].a2b_axis_if.tready;
    end else begin : g_no_switch
        assign switch_if.core_to_csr = '{default: '0};
        assign eth_if[0].a2b_axis_if.tready = 1'b1;
        assign eth_if[0].b2a_axis_if.tdata = '0;
        assign eth_if[0].b2a_axis_if.tkeep = '0;
        assign eth_if[0].b2a_axis_if.tstrb = '0;
        assign eth_if[0].b2a_axis_if.tid = '0;
        assign eth_if[0].b2a_axis_if.tdest = '0;
        assign eth_if[0].b2a_axis_if.tuser = '0;
        assign eth_if[0].b2a_axis_if.tlast = 1'b0;
        assign eth_if[0].b2a_axis_if.tvalid = 1'b0;
        assign tx_ready = 1'b0;
    end

    for (genvar p = 1; p < PORTS; p++) begin : g_test_port
        assign eth_if[p].a2b_axis_if.tdata = p == 1 ? tx_data : '0;
        assign eth_if[p].a2b_axis_if.tkeep = '1;
        assign eth_if[p].a2b_axis_if.tstrb = '1;
        assign eth_if[p].a2b_axis_if.tid = '0;
        assign eth_if[p].a2b_axis_if.tdest = '0;
        assign eth_if[p].a2b_axis_if.tuser = '0;
        assign eth_if[p].a2b_axis_if.tlast = p == 1 && tx_last;
        assign eth_if[p].a2b_axis_if.tvalid = p == 1 && tx_valid;
        assign eth_if[p].b2a_axis_if.tready = 1'b1;
    end

    for (genvar p = 0; p < PORTS; p++) begin : g_observe_port
        assign received_last[p] = eth_if[p].b2a_axis_if.tvalid
            && eth_if[p].b2a_axis_if.tready && eth_if[p].b2a_axis_if.tlast;
    end

    wire logic [31:0] dmem_status = u_endpoint.u_dmem.mem[0];
    wire logic [31:0] dmem_checks = u_endpoint.u_dmem.mem[1];
    wire logic [31:0] dmem_failure_line = u_endpoint.u_dmem.mem[2];
    wire logic cpu_trap = u_endpoint.cpu_trap;
    wire logic [5:0] switch_ports =
        u_endpoint.csr_hwif_in.switch_interface.info.num_of_interfaces.next;
    wire logic [15:0] switch_depth =
        u_endpoint.csr_hwif_in.switch_interface.info.table_depth.next;
endmodule

`resetall
