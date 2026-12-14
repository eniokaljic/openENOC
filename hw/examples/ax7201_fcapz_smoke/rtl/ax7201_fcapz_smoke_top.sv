// SPDX-FileCopyrightText: 2026 Kerim Bavcic
// SPDX-License-Identifier: CERN-OHL-S-2.0

`resetall
`timescale 1ns / 1ps
`default_nettype none

/*
 * fpgacapZero (fcapz) hardware smoke-test design for the ALINX AX7201
 * (AC7200 core board, XC7A200T-2FBG484I).
 *
 * The design needs no host to show that it runs: the core-board LED blinks.
 * Everything else is observed and driven over JTAG:
 *
 *   USER1  ELA  samples {key[1:0], led[1:0], counter[7:0]} on the 100 MHz clock
 *   USER3  EIO  out[1:0] drive the carrier LEDs, out[5:2] are looped back
 *               in[1:0] keys, in[2] constant 0, in[3] heartbeat,
 *               in[7:4] = ~out[5:2]
 */
module ax7201_fcapz_smoke_top #(
    // The heartbeat toggles every 2^(HEARTBEAT_W-1) cycles of the 100 MHz clock.
    parameter int HEARTBEAT_W = 27
) (
    // 200 MHz differential oscillator on the core board
    input  wire logic       sys_clk_p,
    input  wire logic       sys_clk_n,

    // Carrier-board keys KEY1/KEY2 and LEDs LED1/LED2, all active low
    input  wire logic [1:0] key_n,
    output wire logic [1:0] led_n,

    // Core-board user LED, active low
    output wire logic       core_led_n
);

    localparam int SAMPLE_W  = 12;
    localparam int DEPTH     = 1024;
    localparam int EIO_IN_W  = 8;
    localparam int EIO_OUT_W = 6;

    /*
     * Clock and reset: 200 MHz board clock -> 100 MHz fabric clock
     */
    wire logic clk_200;
    wire logic pll_feedback;
    wire logic clk_100_unbuffered;
    wire logic pll_locked;
    wire logic clk;

    IBUFDS u_sys_clk_ibufds (
        .I (sys_clk_p),
        .IB(sys_clk_n),
        .O (clk_200)
    );

    PLLE2_BASE #(
        .CLKIN1_PERIOD (5.000),
        .DIVCLK_DIVIDE (1),
        .CLKFBOUT_MULT (5),  // VCO at 1000 MHz
        .CLKOUT0_DIVIDE(10)  // 100 MHz
    ) u_pll (
        .CLKIN1  (clk_200),
        .CLKFBIN (pll_feedback),
        .CLKFBOUT(pll_feedback),
        .CLKOUT0 (clk_100_unbuffered),
        .CLKOUT1 (),
        .CLKOUT2 (),
        .CLKOUT3 (),
        .CLKOUT4 (),
        .CLKOUT5 (),
        .LOCKED  (pll_locked),
        .PWRDWN  (1'b0),
        .RST     (1'b0)
    );

    BUFG u_clk_bufg (
        .I(clk_100_unbuffered),
        .O(clk)
    );

    // Asserted while the PLL is unlocked, released synchronously to clk.
    logic [2:0] rst_pipe;
    logic       rst;

    always_ff @(posedge clk or negedge pll_locked) begin
        if (!pll_locked) begin
            {rst, rst_pipe} <= 4'b1111;
        end else begin
            {rst, rst_pipe} <= {rst_pipe, 1'b0};
        end
    end

    /*
     * Self-stimulus: a free-running counter and a slow heartbeat
     */
    logic [7:0]             counter;
    logic [HEARTBEAT_W-1:0] heartbeat_counter;
    wire logic              heartbeat = heartbeat_counter[HEARTBEAT_W-1];

    always_ff @(posedge clk or posedge rst) begin
        if (rst) begin
            counter           <= '0;
            heartbeat_counter <= '0;
        end else begin
            counter           <= counter + 8'd1;
            heartbeat_counter <= heartbeat_counter + 1'b1;
        end
    end

    /*
     * Keys and EIO outputs are asynchronous to clk (the EIO drives its
     * outputs from the JTAG clock), so both are resynchronized before use.
     */
    wire logic [EIO_OUT_W-1:0] eio_out;
    wire logic [EIO_IN_W-1:0]  eio_in;

    (* ASYNC_REG = "TRUE" *) logic [EIO_OUT_W-1:0] eio_out_meta;
    (* ASYNC_REG = "TRUE" *) logic [EIO_OUT_W-1:0] eio_out_sync;
    (* ASYNC_REG = "TRUE" *) logic [1:0]           key_n_meta;
    (* ASYNC_REG = "TRUE" *) logic [1:0]           key_n_sync;

    always_ff @(posedge clk) begin
        eio_out_meta <= eio_out;
        eio_out_sync <= eio_out_meta;
        key_n_meta   <= key_n;
        key_n_sync   <= key_n_meta;
    end

    wire logic [1:0] led_on      = eio_out_sync[1:0];
    wire logic [3:0] loopback    = eio_out_sync[5:2];
    wire logic [1:0] key_pressed = ~key_n_sync;

    assign led_n      = ~led_on;
    assign core_led_n = ~heartbeat;

    assign eio_in = {~loopback, heartbeat, 1'b0, key_pressed};

    /*
     * Embedded logic analyzer on USER1 (control and burst readout)
     */
    fcapz_ela_xilinx7 #(
        .SAMPLE_W  (SAMPLE_W),
        .DEPTH     (DEPTH),
        .INPUT_PIPE(1),
        .CTRL_CHAIN(1)
    ) u_ela (
        .sample_clk   (clk),
        .sample_rst   (rst),
        .probe_in     ({key_pressed, led_on, counter}),
        .trigger_in   (1'b0),
        .trigger_out  (),
        .armed_out    (),
        .eio_probe_in (1'b0),
        .eio_probe_out()
    );

    /*
     * Embedded I/O on USER3
     */
    fcapz_eio_xilinx7 #(
        .IN_W (EIO_IN_W),
        .OUT_W(EIO_OUT_W),
        .CHAIN(3)
    ) u_eio (
        .probe_in (eio_in),
        .probe_out(eio_out)
    );

endmodule

`resetall
