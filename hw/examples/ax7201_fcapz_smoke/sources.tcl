# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: CERN-OHL-S-2.0

# Source list shared by build.tcl and create_project.tcl.

set example_dir [file normalize [file dirname [info script]]]
set repo_dir    [file normalize $example_dir/../../..]

set part xc7a200tfbg484-2
set top  ax7201_fcapz_smoke_top

# fpgacapZero checkout: the libs/fpgacapZero submodule unless FCAPZ_ROOT is set.
if {[info exists ::env(FCAPZ_ROOT)]} {
    set fcapz_rtl [file normalize $::env(FCAPZ_ROOT)/rtl]
} else {
    set fcapz_rtl $repo_dir/libs/fpgacapZero/rtl
}
if {![file exists $fcapz_rtl/fcapz_version.vh]} {
    error "fpgacapZero RTL not found in $fcapz_rtl: run\
           'git submodule update --init libs/fpgacapZero' or set FCAPZ_ROOT"
}

set fcapz_header $fcapz_rtl/fcapz_version.vh
set fcapz_sources [list \
    $fcapz_rtl/reset_sync.v \
    $fcapz_rtl/dpram.v \
    $fcapz_rtl/trig_compare.v \
    $fcapz_rtl/fcapz_ela.v \
    $fcapz_rtl/fcapz_eio.v \
    $fcapz_rtl/fcapz_regbus_mux.v \
    $fcapz_rtl/jtag_reg_iface.v \
    $fcapz_rtl/jtag_pipe_iface.v \
    $fcapz_rtl/jtag_burst_read.v \
    $fcapz_rtl/jtag_tap/jtag_tap_xilinx7.v \
    $fcapz_rtl/fcapz_ela_xilinx7.v \
    $fcapz_rtl/fcapz_eio_xilinx7.v \
]
set design_sources [list $example_dir/rtl/$top.sv]
set constraints    [list $example_dir/constraints/ax7201_fcapz_smoke.xdc]

# Generated files stay outside the source tree.
set out_dir $repo_dir/build/hw/examples/ax7201_fcapz_smoke
if {[info exists ::env(AX7201_FCAPZ_SMOKE_OUT)]} {
    set out_dir [file normalize $::env(AX7201_FCAPZ_SMOKE_OUT)]
}
file mkdir $out_dir
