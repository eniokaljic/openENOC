<!-- SPDX-FileCopyrightText: 2026 Enio Kaljic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# openENOC Design Verification

This directory contains the simulation and verification environments for
openENOC RTL, generated HAL blocks, and reusable traffic infrastructure. Test
suites are grouped by the type of design they exercise.

Each test directory contains its own build entry points, testbench sources, and
detailed README. Shared simulator configuration is kept separately so that the
individual test suites use a consistent tool setup.

## Directory Structure

```text
dv/
├── common/
├── core/
│   └── .../
├── endpoints/
│   └── .../
├── fabrics/
│   └── .../
├── hal/
│   └── .../
├── traffic/
├── README.md
└── requirements.txt
```

The `core/` directory contains unit-level RTL verification environments.
Helpers shared only by the AXI-Lite crossbar unit tests live in
[`core/axil_crossbar_common/`](core/axil_crossbar_common/). The `endpoints/`
directory verifies complete endpoint RTL integrations, including
the CPU, memories, generated CSR block, and project interfaces. The `fabrics/`
directory verifies single-switch, tree, and ring top-levels. The `hal/`
directory verifies generated endpoint CSR RTL and its Python register model.
The `traffic/` directory validates the reusable PCAP replay and capture
infrastructure, while `common/` contains simulator configuration shared across
test suites.

## Environment Setup

The documented verification environment targets Ubuntu 24.04 and uses the OSS
CAD Suite as its source of open-source RTL tooling, including Verilator. The
verification environments require Python 3, GNU Make, Bash, and Verilator.
GTKWave is optional and is only needed when opening generated waveforms. The
Ubuntu system dependencies can be installed with:

```bash
sudo apt install bash make python3 python3-pip python3-venv gtkwave liblz4-dev
```

Verilator can be installed separately or as part of the
[OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build). When using the
suite, download and extract the appropriate archive from its
[release page](https://github.com/YosysHQ/oss-cad-suite-build/releases), then
load its environment before activating the Python virtual environment:

```bash
source <extracted-location>/oss-cad-suite/environment
```

See the OSS CAD Suite README for the complete platform-specific installation
instructions.

### Python Virtual Environment

Create the virtual environment from the repository root and install the Python
packages listed in `dv/requirements.txt`:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r dv/requirements.txt
```

The requirements install cocotb, its pytest integration, the AXI bus models
used by the HAL test, and pytest itself. Keep the virtual environment activated
when invoking cocotb, Verilator, or the test Makefiles. The general cocotb
prerequisites and installation options are documented in the
[cocotb installation guide](https://docs.cocotb.org/en/stable/install.html).

The installed tools can be checked with:

```bash
python -m pip check
verilator --version
cocotb-config --version
```

## Test-Specific Tools

All project cocotb Makefiles and pytest runners use Verilator with `-Wall` and
the shared lint exceptions in `common/config.vlt`. They set the HDL timescale
to `1ns/1ps` explicitly instead of suppressing timescale warnings.

The tests under `core/` and `endpoints/openenoc_endpoint_full/` use Verilator
through cocotb-test and pytest. Their `run_tests.sh waves` commands enable FST
waveform generation. The traffic test under `traffic/` uses the cocotb Makefile
flow. The HAL test under `hal/openenoc_endpoint_full/` uses cocotb,
cocotbext-axi, GNU Make, and Verilator directly; its optional `make wave` target
invokes GTKWave.

Before running the HAL or full-endpoint tests, generate the endpoint RTL and
Python register model from the repository root:

```bash
python -m pip install -r hal/requirements.txt
make -C hal
```

Full endpoint DV builds its applications with `DEBUG=1` before simulation and
loads each application's `.mem` image from the standard software output directory.

Fabric DV uses `sw/Makefile` to build each endpoint's firmware and reads the
generated RTL package from `build/hal/fabrics/<fabric>/rtl/`. The suite's
`config` target generates that profile through `hal/Makefile`.

```bash
make -C dv/fabrics/openenoc_fabric_ring pytest
```

Run each suite from its own directory using the commands documented in its
README. For example:

```bash
cd dv/endpoints/openenoc_endpoint_full
./run_tests.sh pytest
```

The generated-CSR-only test is available separately:

```bash
cd dv/hal/openenoc_endpoint_full
make
```

## Generated Artifacts

Simulation outputs stay under `build/dv/`, using the same group and
component names as the source directories:

```text
build/dv/<group>/<component>/
├── sim_build/                   # Make simulation build and outputs
│   └── pytest/<case>/           # Separate build and outputs for each pytest case
├── __pycache__/                 # Python bytecode cache
└── tmp/                        # Compiler and Python temporary files
```

The traffic suite uses `build/dv/traffic/`. Simulator executables, generated
C++ sources, result XML, `dump.fst`, and captured PCAP files stay in the
corresponding `sim_build` directory. Pytest's session cache is shared at
`build/dv/.pytest_cache/`; its shared configuration cache and temporary files
use `build/dv/common/pytest/`. Python's cache prefix mirrors source paths
inside the selected `__pycache__` directory.

`common/sim_paths.mk`, `common/sim_paths.sh`, and `conftest.py` configure these
paths for Make, shell wrappers, and direct pytest invocation. `make clean`
and `run_tests.sh clean` remove the component's generated artifacts.

Waveform commands open the FST from `sim_build/dump.fst`. For example,
from the repository root:

```bash
gtkwave build/dv/endpoints/openenoc_endpoint_full/sim_build/dump.fst
```

For pytest waveforms, run with `WAVES=1` and open the FST from the selected
`sim_build/pytest/<case>/` directory.
