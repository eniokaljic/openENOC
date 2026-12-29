// SPDX-FileCopyrightText: 2026 Enio Kaljic
// SPDX-License-Identifier: CERN-OHL-S-2.0

`resetall
`timescale 1ns / 1ps
`default_nettype none

module openenoc_fabric_multiswitch #(
    parameter int unsigned DOMAIN_COUNT = 2,
    parameter int unsigned CLOCK_COUNT = 1,
    parameter int unsigned LINK_COUNT = 1,
    parameter int unsigned ENDPOINT_COUNT = 2,
    parameter int unsigned ENDPOINT_NAME_BYTES = 5,
    parameter logic [8*ENDPOINT_NAME_BYTES-1:0] ENDPOINT_INSTANCE[ENDPOINT_COUNT] =
        '{"a.ep0", "b.ep0"},
    parameter int unsigned DOMAIN_CLOCK[DOMAIN_COUNT] = '{default: 0},
    parameter int unsigned ENDPOINT_BASE[DOMAIN_COUNT] = '{0, 1},
    parameter int unsigned LOCAL_ENDPOINTS[DOMAIN_COUNT] = '{default: 1},
    parameter int unsigned PORT_COUNT[DOMAIN_COUNT] = '{default: 2},
    parameter int unsigned PORT_SIDE[DOMAIN_COUNT] = '{1, 3},
    parameter int unsigned TABLE_DEPTH[DOMAIN_COUNT] = '{default: 8},
    parameter int unsigned FABRIC_DATA_W[DOMAIN_COUNT] = '{default: 32},
    parameter int unsigned PORT_FIFO_DEPTH[DOMAIN_COUNT] = '{default: 64},
    parameter int unsigned SWITCH_TYPE[DOMAIN_COUNT] = '{default: 0},
    parameter int unsigned LINK_DOMAIN_A[LINK_COUNT] = '{default: 0},
    parameter int unsigned LINK_DOMAIN_B[LINK_COUNT] = '{default: 1},
    parameter int unsigned LINK_PORT_A[LINK_COUNT] = '{default: 1},
    parameter int unsigned LINK_PORT_B[LINK_COUNT] = '{default: 1},
    parameter int unsigned LINK_CLOCK[LINK_COUNT] = '{default: 0},
    parameter string IMEM_DIRECTORY = "",
    parameter string DMEM_DIRECTORY = "",
    parameter string IMEM_FILE_NAME = "imem.mem"
) (
    input wire logic [CLOCK_COUNT-1:0] clk,
    input wire logic [CLOCK_COUNT-1:0] rst
);

    for (genvar domain = 0; domain < DOMAIN_COUNT; ++domain) begin : g_domain
        localparam int PORTS = PORT_COUNT[domain];
        localparam int CLOCK = DOMAIN_CLOCK[domain];
        wire logic [PORTS-1:0] port_clk, port_rst;

        openenoc_eth_if #(
            .DATA_W(32),
            .ID_W($clog2(PORTS)),
            .DEST_EN(1'b1),
            .USER_W(PORTS)
        ) eth_if[PORTS-1:0] (
            .clk(port_clk),
            .rst(port_rst)
        );

        openenoc_switch_if #(
            .NUM_OF_INTERFACES(PORTS),
            .TABLE_DEPTH(TABLE_DEPTH[domain])
        ) switch_if (
            .clk(clk[CLOCK]),
            .rst(rst[CLOCK])
        );

        for (genvar port = 0; port < LOCAL_ENDPOINTS[domain]; ++port) begin : g_endpoint
            localparam int ENDPOINT = ENDPOINT_BASE[domain] + port;
            localparam string INSTANCE = string'(ENDPOINT_INSTANCE[ENDPOINT]);
            localparam string IMEM_FILE = IMEM_DIRECTORY == "" ? "" :
                $sformatf("%s/%s/%s", IMEM_DIRECTORY, INSTANCE, IMEM_FILE_NAME);
            localparam string DMEM_FILE = DMEM_DIRECTORY == "" ? "" :
                $sformatf("%s/ep%0d.mem", DMEM_DIRECTORY, ENDPOINT);

            assign port_clk[port] = clk[CLOCK];
            assign port_rst[port] = rst[CLOCK];

            if (port == 0) begin : g_controller
                openenoc_endpoint_full #(
                    .IMEM_INIT_FILE(IMEM_FILE),
                    .DMEM_INIT_FILE(DMEM_FILE),
                    .HAS_SWITCH(1'b1)
                ) u_endpoint (
                    .clk(clk[CLOCK]),
                    .rst(rst[CLOCK]),
                    .switch_if(switch_if),
                    .eth_if(eth_if[port])
                );
            end else begin : g_data
                openenoc_switch_if unused_switch_if (
                    .clk(clk[CLOCK]),
                    .rst(rst[CLOCK])
                );

                assign unused_switch_if.core_to_csr = '{default: '0};

                openenoc_endpoint_full #(
                    .IMEM_INIT_FILE(IMEM_FILE),
                    .DMEM_INIT_FILE(DMEM_FILE),
                    .HAS_SWITCH(1'b0)
                ) u_endpoint (
                    .clk(clk[CLOCK]),
                    .rst(rst[CLOCK]),
                    .switch_if(unused_switch_if),
                    .eth_if(eth_if[port])
                );
            end
        end

        openenoc_eth_switch #(
            .SWITCH_TYPE(SWITCH_TYPE[domain]),
            .NUM_OF_INTERFACES(PORTS),
            .TABLE_DEPTH(TABLE_DEPTH[domain]),
            .FABRIC_DATA_W(FABRIC_DATA_W[domain]),
            .PORT_SIDE(PORTS'(PORT_SIDE[domain])),
            .PORT_FIFO_DEPTH(PORT_FIFO_DEPTH[domain])
        ) u_switch (
            .clk(clk[CLOCK]),
            .rst(rst[CLOCK]),
            .switch_if(switch_if),
            .eth_if(eth_if)
        );
    end

    for (genvar link = 0; link < LINK_COUNT; ++link) begin : g_link
        localparam int SIDE_A = LINK_DOMAIN_A[link];
        localparam int SIDE_B = LINK_DOMAIN_B[link];
        localparam int PORT_A = LINK_PORT_A[link];
        localparam int PORT_B = LINK_PORT_B[link];
        localparam int CLOCK = LINK_CLOCK[link];

        assign g_domain[SIDE_A].port_clk[PORT_A] = clk[CLOCK];
        assign g_domain[SIDE_A].port_rst[PORT_A] = rst[CLOCK];
        assign g_domain[SIDE_B].port_clk[PORT_B] = clk[CLOCK];
        assign g_domain[SIDE_B].port_rst[PORT_B] = rst[CLOCK];

        `define CONNECT_DIRECTION(direction, src, src_port, dst, dst_port) \
            assign g_domain[dst].eth_if[dst_port].direction.tdata = \
                g_domain[src].eth_if[src_port].direction.tdata; \
            assign g_domain[dst].eth_if[dst_port].direction.tkeep = \
                g_domain[src].eth_if[src_port].direction.tkeep; \
            assign g_domain[dst].eth_if[dst_port].direction.tlast = \
                g_domain[src].eth_if[src_port].direction.tlast; \
            assign g_domain[dst].eth_if[dst_port].direction.tvalid = \
                g_domain[src].eth_if[src_port].direction.tvalid; \
            assign g_domain[src].eth_if[src_port].direction.tready = \
                g_domain[dst].eth_if[dst_port].direction.tready; \
            assign g_domain[dst].eth_if[dst_port].direction.tstrb = '0; \
            assign g_domain[dst].eth_if[dst_port].direction.tid = '0; \
            assign g_domain[dst].eth_if[dst_port].direction.tdest = '0; \
            assign g_domain[dst].eth_if[dst_port].direction.tuser = '0;

        `CONNECT_DIRECTION(a2b_axis_if, SIDE_A, PORT_A, SIDE_B, PORT_B)
        `CONNECT_DIRECTION(b2a_axis_if, SIDE_B, PORT_B, SIDE_A, PORT_A)
        `undef CONNECT_DIRECTION
    end
endmodule

`resetall
