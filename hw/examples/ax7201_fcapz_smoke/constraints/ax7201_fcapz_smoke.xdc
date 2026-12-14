# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: CERN-OHL-S-2.0

# Pin and timing constraints of ax7201_fcapz_smoke_top for the ALINX AX7201
# (AC7200 core board, XC7A200T-2FBG484I).  Pins follow the AX7201 user manual.

# Configuration bank voltage
set_property CFGBVS VCCO [current_design]
set_property CONFIG_VOLTAGE 3.3 [current_design]

# A compressed bitstream loads faster over JTAG.
set_property BITSTREAM.GENERAL.COMPRESS TRUE [current_design]

# 200 MHz differential oscillator on the core board (bank 34, 1.5 V).
# The negative pin T4 follows from the positive one.
set_property PACKAGE_PIN R4 [get_ports sys_clk_p]
set_property IOSTANDARD DIFF_SSTL15 [get_ports sys_clk_p]
create_clock -period 5.000 -name sys_clk [get_ports sys_clk_p]

# Carrier-board keys KEY1 and KEY2, active low
set_property -dict {PACKAGE_PIN D16 IOSTANDARD LVCMOS33} [get_ports {key_n[0]}]
set_property -dict {PACKAGE_PIN E16 IOSTANDARD LVCMOS33} [get_ports {key_n[1]}]

# Carrier-board LEDs LED1 and LED2, active low
set_property -dict {PACKAGE_PIN E17 IOSTANDARD LVCMOS33} [get_ports {led_n[0]}]
set_property -dict {PACKAGE_PIN F16 IOSTANDARD LVCMOS33} [get_ports {led_n[1]}]

# Core-board user LED, active low (bank 34, 1.5 V)
set_property -dict {PACKAGE_PIN W5 IOSTANDARD LVCMOS15} [get_ports core_led_n]

# Keys and LEDs are asynchronous to every clock.
set_false_path -from [get_ports {key_n[*]}]
set_false_path -to [get_ports {led_n[*] core_led_n}]

# Every BSCANE2 shares the one physical JTAG TCK.  30 MHz is at or above the
# fastest TCK of the usual download cables.  TCK is asynchronous to the
# fabric clock; the fcapz cores synchronize every crossing.
create_clock -name tck_bscan -period 33.333 \
    [get_pins -of_objects [get_cells -hierarchical -filter {REF_NAME == BSCANE2}] \
              -filter {REF_PIN_NAME == TCK}]
set_clock_groups -asynchronous \
    -group [get_clocks -include_generated_clocks sys_clk] \
    -group [get_clocks tck_bscan]
