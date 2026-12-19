# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: CERN-OHL-S-2.0

# Creates a Vivado project of the AX7201 fpgacapZero smoke design for
# interactive use.  In the Vivado Tcl console:
#
#   source <repository>/hw/examples/ax7201_fcapz_smoke/create_project.tcl
#
# The project is written to build/hw/examples/ax7201_fcapz_smoke/vivado/.

source [file join [file dirname [info script]] sources.tcl]

# Vivado leaves scratch files in the working directory.
cd $out_dir

create_project -force ax7201_fcapz_smoke $out_dir/vivado -part $part

add_files -norecurse [concat [list $fcapz_header] $fcapz_sources $design_sources]
set_property file_type {Verilog Header} [get_files $fcapz_header]
set_property is_global_include true [get_files $fcapz_header]
add_files -fileset constrs_1 -norecurse $constraints

set_property top $top [current_fileset]
update_compile_order -fileset sources_1
