# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

TOPLEVEL_LANG = verilog

override SIM := verilator
WAVES ?= 0

COCOTB_HDL_TIMEUNIT = 1ns
COCOTB_HDL_TIMEPRECISION = 1ps

include ../../common/sim_paths.mk

REPO_DIR = ../../..
HW_DIR = $(REPO_DIR)/hw
LIBS_DIR = $(REPO_DIR)/libs
CORE_DIR = $(HW_DIR)/rtl/core
ENDPOINT_DIR = $(HW_DIR)/rtl/endpoints
TAXI_AXI_DIR = $(LIBS_DIR)/taxi/src/axi/rtl
TAXI_AXIS_DIR = $(LIBS_DIR)/taxi/src/axis/rtl
TAXI_SYNC_DIR = $(LIBS_DIR)/taxi/src/sync/rtl
PICORV32_DIR = $(LIBS_DIR)/picorv32
HAL_RTL_DIR = $(REPO_DIR)/build/hal/endpoints/openenoc_endpoint_full/rtl
HAL_IF_DIR = $(REPO_DIR)/build/hal/interfaces
SW_BUILD_DIR = $(REPO_DIR)/build/sw/endpoints/openenoc_endpoint_full

DUT = openenoc_endpoint_full
COCOTB_TEST_MODULES = test_$(DUT)
COCOTB_TOPLEVEL = test_$(DUT)
MODULE = $(COCOTB_TEST_MODULES)
TOPLEVEL = $(COCOTB_TOPLEVEL)

VERILOG_SOURCES += $(HAL_RTL_DIR)/openenoc_endpoint_full_pkg.sv
VERILOG_SOURCES += $(HAL_RTL_DIR)/openenoc_endpoint_full_csr_pkg.sv
VERILOG_SOURCES += $(HAL_IF_DIR)/openenoc_endpoint_if.sv
VERILOG_SOURCES += $(HAL_IF_DIR)/openenoc_switch_if.sv
VERILOG_SOURCES += $(TAXI_AXIS_DIR)/taxi_axis_if.sv
VERILOG_SOURCES += $(TAXI_AXIS_DIR)/taxi_axis_adapter.sv
VERILOG_SOURCES += $(TAXI_AXIS_DIR)/taxi_axis_register.sv
VERILOG_SOURCES += $(TAXI_AXI_DIR)/taxi_axil_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_crossbar_skid_buffer.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_rr_arbiter.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_crossbar_addr.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_crossbar_wr.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_crossbar_rd.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_crossbar.sv
VERILOG_SOURCES += $(PICORV32_DIR)/picorv32.v
VERILOG_SOURCES += $(CORE_DIR)/openenoc_picorv32_axil_adapter.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_picorv32.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_eth_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_cpuif_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_cpuif_axil_adapter.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_peer_lookup_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_dma_transfer_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_irq_event_if.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_dma_engine.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_peer_lookup.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_irq_controller.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_direct_axis.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_oetp_engine.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axis/rtl/taxi_axis_fifo.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axis/rtl/taxi_axis_fifo_adapter.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axis/rtl/taxi_axis_arb_mux.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axis/rtl/taxi_axis_demux.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_if.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_register_rd.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_register_wr.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_axil_adapter.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_axil_adapter_wr.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/axi/rtl/taxi_axi_axil_adapter_rd.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/dma/rtl/taxi_dma_desc_if.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/dma/rtl/taxi_axi_dma.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/dma/rtl/taxi_axi_dma_rd.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/dma/rtl/taxi_axi_dma_wr.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/prim/rtl/taxi_arbiter.sv
VERILOG_SOURCES += $(LIBS_DIR)/taxi/src/prim/rtl/taxi_penc.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_endpoint_interface.sv
VERILOG_SOURCES += $(CORE_DIR)/openenoc_axil_ram.sv
VERILOG_SOURCES += $(HAL_RTL_DIR)/openenoc_endpoint_full_csr.sv
VERILOG_SOURCES += $(HAL_RTL_DIR)/openenoc_endpoint_full_csr_bridge.sv
VERILOG_SOURCES += $(ENDPOINT_DIR)/$(DUT).sv
VERILOG_SOURCES += $(COCOTB_TOPLEVEL).sv

export PARAM_IMEM_INIT_FILE := $(abspath $(SW_BUILD_DIR)/endpoint_test.mem)

CUSTOM_SIM_DEPS += firmware

COMPILE_ARGS += '-GIMEM_INIT_FILE="$(PARAM_IMEM_INIT_FILE)"'
EXTRA_ARGS += -Wall ../../common/config.vlt
ifeq ($(WAVES), 1)
	EXTRA_ARGS += --trace
	EXTRA_ARGS += --trace-fst
	EXTRA_ARGS += --trace-structs
endif

include $(shell cocotb-config --makefiles)/Makefile.sim

.PHONY: firmware
firmware: | $(TMPDIR)
	$(MAKE) -C $(REPO_DIR)/sw APP=endpoint_test EP=openenoc_endpoint_full DEBUG=1

# Extended clean
clean::
	@$(RM) -rf "$(SIM_OUTPUT)/sim_build" "$(SIM_OUTPUT)/__pycache__" "$(TMPDIR)"
