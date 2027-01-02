<!-- SPDX-FileCopyrightText: 2026 Enio Kaljic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# openENOC HAL Generation

This directory contains the SystemRDL-based HAL generation flow for openENOC
endpoints and fabrics. Endpoint specifications generate software headers,
SystemVerilog RTL, register models, and documentation. Fabric specifications
generate the configuration used by RTL top-levels and firmware.

Endpoint specifications are the source of truth for endpoint memory maps and
configuration parameters. Reusable SystemRDL components shared by multiple
endpoints are maintained separately from the endpoint definitions.

## Directory Structure

```text
hal/
├── endpoints/
│   └── openenoc_endpoint_full.rdl
├── fabrics/
│   ├── fabric_properties.rdl
│   └── openenoc_fabric_*.rdl
├── interfaces/
│   ├── openenoc_endpoint_interface.rdl
│   └── openenoc_switch_interface.rdl
├── templates/
│   ├── openenoc_csr_bridge.sv.j2
│   └── openenoc_if.sv.j2
├── scripts/
│   ├── export_openenoc_csr_bridge.py
│   ├── export_openenoc_fabric.py
│   ├── export_openenoc_hwif.py
│   ├── export_openenoc_if.py
│   └── inject_rdl_parameters.py
├── Makefile
├── README.md
└── requirements.txt
```

Endpoint specifications are discovered from `endpoints/*.rdl`. Shared component
definitions under `interfaces/` are included by endpoint specifications as
needed.

## SystemRDL Organization

The build automatically discovers every endpoint specification in `endpoints/`.
Each specification defines an endpoint top-level address map named after the
endpoint and a nested address map named `csr`. The current specification
therefore provides:

* `openenoc_endpoint_full`
* `csr`

Shared interface definitions are provided by:

* `openenoc_endpoint_interface`
* `openenoc_switch_interface`

## Environment Setup

The HAL generation flow requires Python 3, GNU Make, and an AWK-compatible text
processor. On Ubuntu, the system dependencies can be installed with:

```bash
sudo apt install make mawk python3 python3-pip python3-venv
```

### Python Virtual Environment

Create the virtual environment from the repository root and install the Python
packages listed in `hal/requirements.txt`:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r hal/requirements.txt
```

The requirements install [PeakRDL](https://peakrdl.readthedocs.io/en/latest/)
and the exporters used for Markdown documentation and Python model generation.
The same virtual environment can be reused by other repository flows. Keep it
activated when invoking the HAL Makefile.

The installed tools can be checked with:

```bash
python -m pip check
peakrdl --version
awk 'BEGIN { print "awk OK" }'
```

## Running the Build

Run the Makefile from `hal/`:

```bash
make
```

Equivalently, run `make -C hal` from the repository root.

The default output shows one concise status line per build step. Use
`make VERBOSE=1` to also print the commands being executed.

HAL build and test outputs use the following layout.

```text
build/hal/
├── interfaces/
│   ├── openenoc_endpoint_if.sv
│   └── openenoc_switch_if.sv
├── endpoints/
│   └── openenoc_endpoint_full/
│       ├── markdown/openenoc_endpoint_full.md
│       ├── python/csr/
│       ├── rtl/
│       └── sw/
│           ├── csr.h
│           └── memory_map.h
├── fabrics/
│   └── openenoc_fabric_ring/
│       ├── rtl/openenoc_fabric_ring_pkg.sv
│       └── sw/
│           ├── ring.h
│           └── endpoint_ids
└── tests/
    ├── export_openenoc_csr_bridge/
    ├── export_openenoc_fabric/
    ├── export_openenoc_if/
    └── inject_rdl_parameters/
```

The default build generates the endpoint and interface outputs. Explicit
targets select a fabric profile or generate all profiles.

```bash
make fabric FABRIC=openenoc_fabric_ring
make fabrics
```

The common exporter elaborates each fabric RDL, assigns ports and endpoint
indices, and derives forwarding maps. Explicit managed policies select a
spanning tree for forwarding on a cyclic topology. Each row of
`sw/endpoint_ids` contains the index, instance name relative to the fabric
root, and endpoint type used by the firmware build.

The star RDL uses `ENDPOINT_COUNT` to select 2–31 endpoint instances with one
external link. It defaults to two for the star firmware test.
Endpoint arrays use consecutive MAC addresses starting at their `fabric_mac` value.

Each fabric requires at least one external Ethernet link. Declare a top-level
RDL signal for each link and set `fabric_external_switch` to the switch it
connects to. External links are indexed in declaration order and occupy switch
ports after any local endpoints and inter-switch links. The total is limited
to 32 ports per switch.
The generated package and firmware header provide the link IDs, switch indices,
and switch port numbers.

The fabric top-level exposes an `external_eth_if` array sized by
`EXTERNAL_LINK_COUNT` in the generated SystemVerilog package. Each element
carries 32-bit Ethernet data with `TKEEP` and `TLAST`, plus the link clock and
reset from the platform. The peripheral transmits on `a2b_axis_if` and
receives on `b2a_axis_if`.

The project-level interfaces under `build/hal/interfaces/` are generated directly from
the shared SystemRDL definitions. The exporter walks the RDL model rather than
maintaining a fixed signal list: hardware-readable and hardware-writable fields,
field widths, instance arrays, component parameters, and external register-file
handshake signals are reflected automatically. The signals retain the PeakRDL
hierarchy in the directional `core_to_csr` and `csr_to_core` bundles.

The endpoint-specific
`build/hal/endpoints/openenoc_endpoint_full/rtl/openenoc_endpoint_full_csr_bridge.sv`
adapts PeakRDL's concrete `hwif_in`/`hwif_out` types to the parameterized project
interfaces. It is regenerated from the endpoint RDL specification whenever the
shared interface hierarchy or array sizes change.

Instantiate the interfaces with the constants from the endpoint CSR package,
for example:

```systemverilog
openenoc_endpoint_if #(
    .NUM_OF_PEERS(openenoc_endpoint_full_csr_pkg::NUM_OF_PEERS),
    .RMEM_TOTAL_DEPTH(openenoc_endpoint_full_csr_pkg::RMEM_TOTAL_DEPTH)
) endpoint_if (.*);

openenoc_switch_if #(
    .NUM_OF_INTERFACES(openenoc_endpoint_full_csr_pkg::NUM_OF_INTERFACES),
    .TABLE_DEPTH(openenoc_endpoint_full_csr_pkg::TABLE_DEPTH)
) switch_if (.*);
```

In `openenoc_endpoint_full`, both interfaces connected to the generated bridge
are internal. The endpoint adapts the CSR-sized switch interface to the
attached switch through its public `openenoc_switch_if.csr` port. The switch
reports its physical port count and table depth in `switch.info`. The
generated switch parameters size the CSR window, which defaults to 32 port
bits and 128 table entries.

Parameters declared on the endpoint's `csr` addrmap are emitted by PeakRDL in
`<endpoint>_csr_pkg.sv`. The same values are added to `sw/csr.h` with a `CSR__`
prefix, for example `CSR__NUM_OF_INTERFACES` and `CSR__TABLE_DEPTH`.

The endpoint directory keeps each set of SW headers separate, allowing software
to select an endpoint through its include path while always using:

```c
#include "csr.h"
#include "memory_map.h"
```

Generated declarations use the common CSR namespace, including `csr_t` and its
`csr__*` subtypes. Memory-map macros are endpoint-independent and provide the
IMEM and DMEM depths, base addresses and byte sizes, together with the CSR base
address.

Only the generated RTL keeps the endpoint prefix. This prevents module and
package name collisions when blocks from multiple endpoints are instantiated in
the same RTL project. The `<endpoint>_pkg` package also exports the elaborated
top-level address-map parameters for use by endpoint RTL.

## Running Unit Tests

Run `make unittest-tools` to check the HAL exporters with the installed
SystemRDL, PeakRDL, and Jinja2 dependencies. The tests keep generated files
in `build/hal/tests/<script_name>/` for inspection. The HWIF checks run in
memory. When `BUILDDIR` is set, the tests write to its `tests/` subdirectory.

Run `make unittest` to also generate and test the PeakRDL Python CSR model.

## Cleaning Generated Files

Remove generated artifacts, including test outputs, with `make clean`.
