# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

PYTHON ?= python
DEBUG ?= 1

ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../..)
include $(ROOT)/dv/common/sim_paths.mk
.DEFAULT_GOAL := pytest

HAL := $(ROOT)/hal
GENERATED := $(SIM_OUTPUT)/generated
RDL := $(HAL)/fabrics/openenoc_fabric_single_switch.rdl
EXPORTER := $(HAL)/scripts/export_single_switch.py
OUTPUTS := $(GENERATED)/openenoc_fabric_single_switch_pkg.sv $(GENERATED)/single_switch.h
FIRMWARE_BUILD := $(ROOT)/build/sw/fabrics/single_switch
HAL_SPECS := $(HAL)/endpoints/openenoc_endpoint_full.rdl $(wildcard $(HAL)/interfaces/*.rdl)

.PHONY: pytest waves config firmware
pytest:
	$(PYTHON) -m pytest -v test_openenoc_fabric_single_switch.py

waves:
	WAVES=1 $(PYTHON) -m pytest -v test_openenoc_fabric_single_switch.py

config: $(OUTPUTS)

firmware: config
	$(MAKE) -C $(HAL)
	$(MAKE) -C $(ROOT)/sw APP=single_switch_test EP=openenoc_endpoint_full \
		DEBUG=$(DEBUG) BUILD_ROOT=$(FIRMWARE_BUILD) CPPFLAGS="-I$(GENERATED)"

$(OUTPUTS) &: $(RDL) $(EXPORTER) $(HAL_SPECS)
	$(PYTHON) -B $(EXPORTER) $(RDL) $(GENERATED)
