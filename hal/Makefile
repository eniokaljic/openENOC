# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

VERBOSE ?= 0
AWK ?= awk
PYTHON ?= python

ifeq ($(VERBOSE),1)
Q :=
else
Q := @
endif

LOG := @printf '  %-37s %s\n'

HAL_DIR     := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
ENDPOINTS_DIR := $(HAL_DIR)/endpoints
INTERFACES_DIR := $(HAL_DIR)/interfaces
FABRICS_DIR := $(HAL_DIR)/fabrics
BUILDDIR    := $(abspath $(HAL_DIR)/../build/hal)
DOCSDIR     := $(abspath $(HAL_DIR)/../docs/src/generated)
INTERFACES_BUILD_DIR := $(BUILDDIR)/interfaces
ENDPOINTS_BUILD_DIR := $(BUILDDIR)/endpoints
FABRICS_BUILD_DIR := $(BUILDDIR)/fabrics
TESTS_BUILD_DIR := $(BUILDDIR)/tests

ENDPOINT_SPECS  := $(sort $(wildcard $(ENDPOINTS_DIR)/*.rdl))
ENDPOINTS       := $(basename $(notdir $(ENDPOINT_SPECS)))
INTERFACE_SPECS := $(sort $(wildcard $(INTERFACES_DIR)/openenoc_*_interface.rdl))
FABRIC_SPECS   := $(sort $(wildcard $(FABRICS_DIR)/openenoc_fabric_*.rdl))
FABRICS        := $(basename $(notdir $(FABRIC_SPECS)))
FABRIC ?=
CSR_NAME       := csr

ifneq ($(filter fabric,$(MAKECMDGOALS)),)
ifneq ($(words $(FABRIC)),1)
$(error Select one fabric with FABRIC=<fabric_name>)
endif
ifeq ($(filter $(FABRICS),$(FABRIC)),)
$(error Unknown FABRIC '$(FABRIC)')
endif
endif

INTERFACE_EXPORTER := $(HAL_DIR)/scripts/export_openenoc_if.py
INTERFACE_TEMPLATE := $(HAL_DIR)/templates/openenoc_if.sv.j2
HWIF_HELPER := $(HAL_DIR)/scripts/export_openenoc_hwif.py
BRIDGE_EXPORTER := $(HAL_DIR)/scripts/export_openenoc_csr_bridge.py
BRIDGE_TEMPLATE := $(HAL_DIR)/templates/openenoc_csr_bridge.sv.j2
PARAMETER_INJECTOR := $(HAL_DIR)/scripts/inject_rdl_parameters.py
FABRIC_EXPORTER := $(HAL_DIR)/scripts/export_openenoc_fabric.py

ENDPOINT_HEADERS     := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/sw/$(CSR_NAME).h)
ENDPOINT_MEMORY_MAPS := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/sw/memory_map.h)
ENDPOINT_RTL         := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/rtl/$(endpoint)_$(CSR_NAME).sv)
ENDPOINT_CSR_PKGS    := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/rtl/$(endpoint)_$(CSR_NAME)_pkg.sv)
ENDPOINT_CSR_BRIDGES := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/rtl/$(endpoint)_$(CSR_NAME)_bridge.sv)
ENDPOINT_CONFIG_PKGS := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/rtl/$(endpoint)_pkg.sv)
ENDPOINT_PYTHON      := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/python/$(CSR_NAME)/__init__.py)
ENDPOINT_HTML        := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/html/index.html)
ENDPOINT_MARKDOWN    := $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint)/markdown/$(endpoint).md)
INTERFACE_MARKDOWN   := $(patsubst $(INTERFACES_DIR)/%.rdl,$(DOCSDIR)/%.md,$(INTERFACE_SPECS))
PROJECT_INTERFACES   := $(patsubst $(INTERFACES_DIR)/openenoc_%_interface.rdl,$(INTERFACES_BUILD_DIR)/openenoc_%_if.sv,$(INTERFACE_SPECS))

.PHONY: all fabric fabrics unittest unittest-tools clean help awk-tool-check

all: $(PROJECT_INTERFACES) $(ENDPOINT_HEADERS) $(ENDPOINT_MEMORY_MAPS) $(ENDPOINT_RTL) $(ENDPOINT_CSR_PKGS) $(ENDPOINT_CSR_BRIDGES) $(ENDPOINT_CONFIG_PKGS) $(ENDPOINT_PYTHON) $(ENDPOINT_MARKDOWN) $(INTERFACE_MARKDOWN)

$(INTERFACES_BUILD_DIR)/openenoc_%_if.sv: $(INTERFACES_DIR)/openenoc_%_interface.rdl $(INTERFACE_EXPORTER) $(INTERFACE_TEMPLATE) $(HWIF_HELPER)
	$(LOG) 'Generating project RTL interface:' '$@'
	$(Q)mkdir -p $(dir $@)
	$(Q)$(PYTHON) -B $(INTERFACE_EXPORTER) -I $(INTERFACES_DIR) $< \
		--top openenoc_$*_interface_top \
		--component openenoc_$*_interface \
		--interface-name openenoc_$*_if \
		-o $@

define ENDPOINT_RULES
$(ENDPOINTS_BUILD_DIR)/$(1)/sw/$(CSR_NAME).h: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS) $(PARAMETER_INJECTOR) $(HWIF_HELPER)
	$(LOG) 'Generating C CSR header:' '$$@'
	$(Q)mkdir -p $$(dir $$@)
	$(Q)$$(RM) -r $$@.tmp.dir
	$(Q)mkdir -p $$@.tmp.dir
	$(Q)peakrdl c-header -I $(INTERFACES_DIR) $$< -b ltoh -o $$@.tmp.dir/$(CSR_NAME).h --type-style hier --top $(CSR_NAME)
	$(Q)$(PYTHON) -B $(PARAMETER_INJECTOR) -I $(INTERFACES_DIR) $$< \
		--top $(CSR_NAME) \
		--header $$@.tmp.dir/$(CSR_NAME).h \
		-o $$@
	$(Q)$$(RM) -r $$@.tmp.dir

$(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_$(CSR_NAME).sv $(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_$(CSR_NAME)_pkg.sv &: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS) $(HAL_DIR)/Makefile
	$(LOG) 'Generating CSR RTL files in:' '$(ENDPOINTS_BUILD_DIR)/$(1)/rtl'
	$(Q)mkdir -p $(ENDPOINTS_BUILD_DIR)/$(1)/rtl
	$(Q)peakrdl regblock -I $(INTERFACES_DIR) $$< -o $(ENDPOINTS_BUILD_DIR)/$(1)/rtl \
		--cpuif axi4-lite-flat --top $(CSR_NAME) --rename $(1)_$(CSR_NAME) \
		--err-if-bad-addr --err-if-bad-rw

$(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_$(CSR_NAME)_bridge.sv: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS) $(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_$(CSR_NAME)_pkg.sv $(PROJECT_INTERFACES) $(BRIDGE_EXPORTER) $(BRIDGE_TEMPLATE) $(HWIF_HELPER)
	$(LOG) 'Generating endpoint CSR bridge:' '$$@'
	$(Q)mkdir -p $$(dir $$@)
	$(Q)$(PYTHON) -B $(BRIDGE_EXPORTER) -I $(INTERFACES_DIR) $$< \
		--top $(CSR_NAME) \
		--module-name $(1)_$(CSR_NAME) \
		-o $$@

$(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_pkg.sv: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS)
	$(LOG) 'Generating endpoint RTL package:' '$$@'
	$(Q)mkdir -p $$(dir $$@)
	$(Q)$$(RM) $$@.tmp
	$(Q)$$(RM) -r $$@.tmp.dir
	$(Q)peakrdl regblock -I $(INTERFACES_DIR) $$< -o $$@.tmp.dir --cpuif axi4-lite-flat --top $(1) --module-name $(1) --package-name $(1)_pkg --type-style hier
	$(Q)mv $$@.tmp.dir/$(1)_pkg.sv $$@.tmp
	$(Q)$$(RM) -r $$@.tmp.dir
	$(Q)mv $$@.tmp $$@

$(ENDPOINTS_BUILD_DIR)/$(1)/sw/memory_map.h: $(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_pkg.sv $(ENDPOINTS_BUILD_DIR)/$(1)/rtl/$(1)_$(CSR_NAME)_pkg.sv | awk-tool-check
	$(LOG) 'Generating SW memory map:' '$$@'
	$(Q)mkdir -p $$(dir $$@)
	$(Q)$$(RM) $$@.tmp
	$(Q)$(AWK) 'BEGIN { \
		wanted["IMEM_DEPTH"] = 1; \
		wanted["IMEM_BASE_ADDR"] = 1; \
		wanted["DMEM_DEPTH"] = 1; \
		wanted["DMEM_BASE_ADDR"] = 1; \
		wanted["CSR_BASE_ADDR"] = 1; \
		print "/* Generated from the endpoint SystemRDL address map. */"; \
		print "#ifndef MEMORY_MAP_H"; \
		print "#define MEMORY_MAP_H"; \
		print ""; \
	} \
	$$$$1 == "localparam" && ($$$$2 in wanted) { \
		value = $$$$4; \
		sub(/;$$$$/, "", value); \
		sub(/^\047h/, "0x", value); \
		printf "#define %-19s %s\n", $$$$2, value; \
		found[$$$$2] = 1; \
		count++; \
	} \
	$$$$1 == "localparam" && $$$$2 ~ /_CSR_MIN_ADDR_WIDTH$$$$/ { \
		csr_width = $$$$4; \
		sub(/;$$$$/, "", csr_width); \
	} \
	END { \
		if (count != 5 || csr_width == "") { \
			print "Expected endpoint memory-map parameters were not found" > "/dev/stderr"; \
			exit 1; \
		} \
		print "#define IMEM_SIZE_BYTES     (IMEM_DEPTH * 4)"; \
		print "#define DMEM_SIZE_BYTES     (DMEM_DEPTH * 4)"; \
		printf "#define CSR_SIZE_BYTES      %.0f\n", 2 ^ csr_width; \
		print ""; \
		print "#endif /* MEMORY_MAP_H */"; \
	}' $$^ > $$@.tmp
	$(Q)mv $$@.tmp $$@

$(ENDPOINTS_BUILD_DIR)/$(1)/python/$(CSR_NAME)/__init__.py: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS)
	$(LOG) 'Generating Python CSR model in:' '$(ENDPOINTS_BUILD_DIR)/$(1)/python/csr'
	$(Q)mkdir -p $(ENDPOINTS_BUILD_DIR)/$(1)/python
	$(Q)peakrdl python -I $(INTERFACES_DIR) $$< -t $(CSR_NAME) -o $(ENDPOINTS_BUILD_DIR)/$(1)/python

$(ENDPOINTS_BUILD_DIR)/$(1)/html/index.html: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS)
	$(LOG) 'Generating HTML CSR docs in:' '$(ENDPOINTS_BUILD_DIR)/$(1)/html'
	$(Q)mkdir -p $(ENDPOINTS_BUILD_DIR)/$(1)
	$(Q)peakrdl html -I $(INTERFACES_DIR) $$< -o $(ENDPOINTS_BUILD_DIR)/$(1)/html --top $(CSR_NAME)

$(ENDPOINTS_BUILD_DIR)/$(1)/markdown/$(1).md: $(ENDPOINTS_DIR)/$(1).rdl $(INTERFACE_SPECS)
	$(LOG) 'Generating endpoint Markdown docs:' '$$@'
	$(Q)mkdir -p $$(dir $$@)
	$(Q)peakrdl markdown -I $(INTERFACES_DIR) $$< -o $$@ --top $(1)

.PHONY: unittest-$(1)
unittest-$(1): $(ENDPOINTS_BUILD_DIR)/$(1)/python/$(CSR_NAME)/__init__.py
	$(LOG) 'Running generated CSR unit tests in:' '$(ENDPOINTS_BUILD_DIR)/$(1)/python/$(CSR_NAME)/tests'
	$(Q)python -W ignore::DeprecationWarning -m unittest discover -s $(ENDPOINTS_BUILD_DIR)/$(1)/python/$(CSR_NAME)/tests -t $(ENDPOINTS_BUILD_DIR)/$(1)/python -v
endef

$(foreach endpoint,$(ENDPOINTS),$(eval $(call ENDPOINT_RULES,$(endpoint))))

define FABRIC_RULES
FABRIC_OUTPUTS_$(1) := $(FABRICS_BUILD_DIR)/$(1)/rtl/$(1)_pkg.sv \
    $(FABRICS_BUILD_DIR)/$(1)/sw/$(patsubst openenoc_fabric_%,%,$(1)).h \
    $(FABRICS_BUILD_DIR)/$(1)/sw/endpoint_ids

$$(FABRIC_OUTPUTS_$(1)) &: $(FABRICS_DIR)/$(1).rdl $(FABRICS_DIR)/fabric_properties.rdl \
    $(ENDPOINT_SPECS) $(INTERFACE_SPECS) $(FABRIC_EXPORTER)
	$(LOG) 'Generating fabric profile:' '$(FABRICS_BUILD_DIR)/$(1)'
	$(Q)$(PYTHON) -B $(FABRIC_EXPORTER) $$< $(FABRICS_BUILD_DIR)/$(1)
endef

$(foreach fabric,$(FABRICS),$(eval $(call FABRIC_RULES,$(fabric))))

fabric: $(FABRIC_OUTPUTS_$(FABRIC))

fabrics: $(foreach fabric,$(FABRICS),$(FABRIC_OUTPUTS_$(fabric)))

awk-tool-check:
	$(Q)command -v $(AWK) >/dev/null 2>&1 || { \
		echo "Missing tool: $(AWK)" >&2; \
		exit 1; \
	}
	$(LOG) 'Using AWK processing tool:' "$$(command -v $(AWK))"

$(DOCSDIR)/%.md: $(INTERFACES_DIR)/%.rdl
	$(LOG) 'Generating interface Markdown docs:' '$@'
	$(Q)mkdir -p $(DOCSDIR)
	$(Q)peakrdl markdown $< -o $@ --top $*_top

unittest-tools:
	$(LOG) 'Running HAL generator unit tests in:' '$(HAL_DIR)/scripts'
	$(Q)HAL_TEST_BUILD_DIR="$(abspath $(TESTS_BUILD_DIR))" \
		$(PYTHON) -B -m unittest discover -s $(HAL_DIR)/scripts -p 'test_*.py' -v

unittest: unittest-tools $(addprefix unittest-,$(ENDPOINTS))

help:
	$(Q)echo "Usage: make [target] [variables...]"
	$(Q)echo
	$(Q)echo "Targets:"
	$(Q)echo "  all       Generate HAL RTL, C API, Python models, interfaces, bridges and documentation"
	$(Q)echo "  fabric    Generate one integration profile selected by FABRIC=<fabric_name>"
	$(Q)echo "  fabrics   Generate every integration profile"
	$(Q)echo "  unittest-tools  Run HAL exporter unit tests"
	$(Q)echo "  unittest  Run HAL generator and generated CSR model unit tests"
	$(Q)echo "  clean     Remove generated HAL and interface documentation outputs"
	$(Q)echo "  help      Show this message"
	$(Q)echo
	$(Q)echo "Variables:"
	$(Q)echo "  AWK       AWK-compatible executable (default: awk)"
	$(Q)echo "  PYTHON    Python executable used by HAL exporters (default: python)"
	$(Q)echo "  VERBOSE   Command output mode: 0 hides commands, 1 prints them (default: 0)"

clean:
	$(LOG) 'Removing project RTL interfaces from:' '$(INTERFACES_BUILD_DIR)'
	$(Q)$(RM) $(PROJECT_INTERFACES)
	$(LOG) 'Removing endpoint HAL output from:' '$(ENDPOINTS_BUILD_DIR)'
	$(Q)rm -rf $(foreach endpoint,$(ENDPOINTS),$(ENDPOINTS_BUILD_DIR)/$(endpoint))
	$(LOG) 'Removing fabric HAL output from:' '$(FABRICS_BUILD_DIR)'
	$(Q)rm -rf $(addprefix $(FABRICS_BUILD_DIR)/,$(FABRICS))
	$(LOG) 'Removing HAL test output from:' '$(TESTS_BUILD_DIR)'
	$(Q)$(RM) -r "$(TESTS_BUILD_DIR)"
	$(LOG) 'Removing generated docs from:' '$(DOCSDIR)'
	$(Q)rm -f $(INTERFACE_MARKDOWN)
