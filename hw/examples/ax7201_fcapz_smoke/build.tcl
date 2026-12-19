# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: CERN-OHL-S-2.0

# Batch build of the AX7201 fpgacapZero smoke design (non-project mode):
#
#   vivado -mode batch -nolog -nojournal -source hw/examples/ax7201_fcapz_smoke/build.tcl
#
# Writes ax7201_fcapz_smoke.bit and the reports to
# build/hw/examples/ax7201_fcapz_smoke/.

source [file join [file dirname [info script]] sources.tcl]

# Vivado leaves scratch files in the working directory.
cd $out_dir

read_verilog [concat [list $fcapz_header] $fcapz_sources]
read_verilog -sv $design_sources
set_property file_type {Verilog Header} [get_files $fcapz_header]
set_property is_global_include true [get_files $fcapz_header]
read_xdc $constraints

synth_design -top $top -part $part -include_dirs $fcapz_rtl
opt_design
place_design
route_design

report_utilization -file $out_dir/utilization.rpt
report_timing_summary -file $out_dir/timing_summary.rpt
report_drc -file $out_dir/drc.rpt

# No bitstream from a design that misses timing, the JTAG clock included.
set summary [report_timing_summary -no_detailed_paths -return_string]
if {![string match "*All user specified timing constraints are met.*" $summary]} {
    error "routed design misses timing; see $out_dir/timing_summary.rpt"
}

write_bitstream -force $out_dir/ax7201_fcapz_smoke.bit
puts "Bitstream: $out_dir/ax7201_fcapz_smoke.bit"
