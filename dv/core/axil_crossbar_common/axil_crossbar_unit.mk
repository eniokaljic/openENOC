# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

TOPLEVEL_LANG = verilog
override SIM := verilator
WAVES ?= 0

COCOTB_HDL_TIMEUNIT = 1ns
COCOTB_HDL_TIMEPRECISION = 1ps

include ../../common/sim_paths.mk

CORE_DIR = $(DV_ROOT)/../hw/rtl/core
TAXI_AXI_DIR = $(DV_ROOT)/../libs/taxi/src/axi/rtl

COCOTB_TEST_MODULES = test_$(DUT)
COCOTB_TOPLEVEL = test_$(DUT)
MODULE = $(COCOTB_TEST_MODULES)
TOPLEVEL = $(COCOTB_TOPLEVEL)

VERILOG_SOURCES += $(addprefix $(CORE_DIR)/,$(CORE_DEPS))
VERILOG_SOURCES += $(CORE_DIR)/$(DUT).sv $(COCOTB_TOPLEVEL).sv
export PYTHONPATH := $(DV_ROOT)/core/axil_crossbar_common:$(DV_ROOT)/common:$(PYTHONPATH)

COMPILE_ARGS += $(PARAMS)
EXTRA_ARGS += -Wall ../../common/config.vlt
ifeq ($(WAVES), 1)
	EXTRA_ARGS += --trace --trace-fst --trace-structs
endif

include $(shell cocotb-config --makefiles)/Makefile.sim

clean::
	@$(RM) -rf "$(SIM_BUILD)" "$(SIM_OUTPUT)/__pycache__" "$(TMPDIR)"
