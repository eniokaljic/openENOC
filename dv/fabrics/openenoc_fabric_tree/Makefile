# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: AGPL-3.0-or-later

PYTHON ?= python
DEBUG ?= 1
MODE ?= managed

ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../..)
include $(ROOT)/dv/common/sim_paths.mk
.DEFAULT_GOAL := pytest

FABRIC := openenoc_fabric_tree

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

config:
	$(MAKE) -C $(ROOT)/hal fabric FABRIC=$(FABRIC) PYTHON=$(PYTHON)

firmware: | $(TMPDIR)
	$(MAKE) -C $(ROOT)/sw APP=tree_test FABRIC=$(FABRIC) DEBUG=$(DEBUG) PYTHON=$(PYTHON) \
		CPPFLAGS="-DFABRIC_UNMANAGED=$(UNMANAGED)"
