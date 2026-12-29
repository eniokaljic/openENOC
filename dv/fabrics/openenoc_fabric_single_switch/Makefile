# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

PYTHON ?= python
DEBUG ?= 1

ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../..)
include $(ROOT)/dv/common/sim_paths.mk
.DEFAULT_GOAL := pytest

FABRIC := openenoc_fabric_single_switch

.PHONY: pytest waves config firmware
pytest:
	$(PYTHON) -m pytest -v test_openenoc_fabric_single_switch.py

waves:
	WAVES=1 $(PYTHON) -m pytest -v test_openenoc_fabric_single_switch.py

config:
	$(MAKE) -C $(ROOT)/hal fabric FABRIC=$(FABRIC) PYTHON=$(PYTHON)

firmware: | $(TMPDIR)
	$(MAKE) -C $(ROOT)/sw APP=single_switch_test FABRIC=$(FABRIC) DEBUG=$(DEBUG) PYTHON=$(PYTHON)
