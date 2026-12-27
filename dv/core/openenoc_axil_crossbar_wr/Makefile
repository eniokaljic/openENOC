# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

DUT = openenoc_axil_crossbar_wr
PORTS ?= 3
DATA_W ?= 32
PARAMS = -GPORTS=$(PORTS) -GDATA_W=$(DATA_W)

CORE_DEPS = openenoc_axil_crossbar_addr.sv openenoc_axil_crossbar_skid_buffer.sv openenoc_rr_arbiter.sv
VERILOG_SOURCES = $(TAXI_AXI_DIR)/taxi_axil_if.sv

include ../axil_crossbar_common/axil_crossbar_unit.mk
