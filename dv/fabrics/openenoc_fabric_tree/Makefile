# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

PYTHON ?= python
DEBUG ?= 1
MODE ?= managed

ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../..)
include $(ROOT)/dv/common/sim_paths.mk
.DEFAULT_GOAL := pytest

HAL := $(ROOT)/hal
GENERATED := $(SIM_OUTPUT)/generated
RDL := $(HAL)/fabrics/openenoc_fabric_tree.rdl
EXPORTER := $(HAL)/scripts/export_fabric_tree.py
OUTPUTS := $(addprefix $(GENERATED)/,openenoc_fabric_tree_pkg.sv tree.h endpoint_ids)
FIRMWARE_BUILD := $(ROOT)/build/sw/fabrics/tree/$(MODE)
HAL_SPECS := $(HAL)/endpoints/openenoc_endpoint_full.rdl $(wildcard $(HAL)/interfaces/*.rdl)

ifeq ($(MODE),managed)
UNMANAGED := 0
else ifeq ($(MODE),unmanaged)
UNMANAGED := 1
else
$(error MODE must be managed or unmanaged)
endif

.PHONY: pytest waves config firmware
pytest:
	$(PYTHON) -m pytest -v test_openenoc_fabric_tree.py

waves:
	WAVES=1 $(PYTHON) -m pytest -v test_openenoc_fabric_tree.py

config: $(OUTPUTS)

firmware: config | $(TMPDIR)
	$(MAKE) -C $(HAL)
	set -e; for endpoint in $$(cat "$(GENERATED)/endpoint_ids"); do \
		$(MAKE) -C $(ROOT)/sw APP=tree_test EP=openenoc_endpoint_full DEBUG=$(DEBUG) \
			BUILD_ROOT="$(FIRMWARE_BUILD)/ep$$endpoint" \
			CPPFLAGS="-I$(GENERATED) -DFABRIC_LOCAL_ENDPOINT=$$endpoint -DFABRIC_UNMANAGED=$(UNMANAGED)"; \
		cp "$(FIRMWARE_BUILD)/ep$$endpoint/openenoc_endpoint_full/imem.mem" \
			"$(FIRMWARE_BUILD)/ep$$endpoint.mem"; \
	done

$(OUTPUTS) &: $(RDL) $(EXPORTER) $(HAL_SPECS)
	$(PYTHON) -B $(EXPORTER) $(RDL) $(GENERATED)
