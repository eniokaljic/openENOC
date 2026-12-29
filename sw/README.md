<!-- SPDX-FileCopyrightText: 2026 Enio Kaljic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# openENOC Bare-Metal Software

This directory contains the bare-metal software build flow for RISC-V CPUs used
with openENOC endpoints. Each build combines one application, one endpoint CSR
interface, and one CPU platform into a standalone firmware image.

Application-specific verification code is kept together with the corresponding
application. Unit tests and scenario-level hardware/software verification belong
under `dv/` together with the RTL verification environment.

## Directory Structure

```text
sw/
├── apps/
│   └── <application>/
│       └── main.c
├── lib/
│   └── <library>/
│       ├── <header>.h
│       └── <source>.c
├── platform/
│   └── <platform>/
│       ├── boot.s
│       ├── irq.c
│       ├── irq.s
│       ├── irq.h
│       └── sections.lds.in
└── Makefile
```

The application and platform directories may also contain additional `.c`, `.s`,
or preprocessed `.S` source files. Each library keeps its source and header files
together under `lib/<library>/`; every library directory is exposed as an include
path and its source files are discovered automatically.

## Environment Setup

The software build requires GNU Make, an AWK-compatible text processor, `xxd`,
and a bare-metal RISC-V GNU toolchain. The default toolchain prefix is
`riscv64-unknown-elf-`. The build can also invoke the HAL generation flow, so
its Python dependencies must be installed in the active virtual environment.

On Ubuntu, the system dependencies can be installed with:

```bash
sudo apt install binutils-riscv64-unknown-elf gcc-riscv64-unknown-elf \
    make mawk python3 python3-pip python3-venv xxd
```

The Ubuntu packages provide the
[RISC-V GCC cross compiler](https://packages.ubuntu.com/noble/gcc-riscv64-unknown-elf)
and the corresponding `objcopy`, `objdump`, and `size` utilities. A different
installed toolchain can be selected by overriding `CROSS_COMPILE`.

### Python Virtual Environment

Create the virtual environment from the repository root and install the HAL
generation dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r hal/requirements.txt
```

The same virtual environment can be reused by the HAL and DV flows. Keep it
activated while building software so that missing or outdated generated headers
can be regenerated automatically.

The installed tools can be checked with:

```bash
python -m pip check
peakrdl --version
riscv64-unknown-elf-gcc --version
riscv64-unknown-elf-objcopy --version
xxd -v
awk 'BEGIN { print "awk OK" }'
```

Run the remaining commands below from the `sw/` directory.

## Selecting an Application, Target and Platform

List the available applications, endpoint types, and fabric profiles.

```bash
make list-apps
make list-eps
make list-fabrics
```

Applications are discovered from `apps/*/main.c`. Endpoints are discovered from
the SystemRDL specifications under `../hal/endpoints/*.rdl`.

CPU platforms are provided under `platform/<platform>/` and selected with
`PLATFORM`, which defaults to `picorv32`. Each platform supplies its startup,
linker script template, CPU interrupt utilities and local headers. Platform
details are documented alongside the sources; see the
[PicoRV32 platform](platform/picorv32/README.md).

Each build selects an application and exactly one target through `EP` or
`FABRIC`.

```bash
make APP=endpoint_test EP=openenoc_endpoint_full PLATFORM=picorv32
make APP=ring_test FABRIC=openenoc_fabric_ring DEBUG=1
```

For a fabric, the Makefile generates the profile through the HAL build, reads
`endpoint_ids`, and builds the application for each endpoint instance. The
application receives `FABRIC_LOCAL_ENDPOINT` and the profile's generated C
header through the compiler options.

Application behavior is documented in the corresponding application directory;
see [endpoint_test](apps/endpoint_test/README.md). Verification setup and execution are
documented under `dv/`, including the
[full endpoint suite](../dv/endpoints/openenoc_endpoint_full/README.md).

The selected endpoint provides generated SW headers at:

```text
build/hal/endpoints/<endpoint>/sw/csr.h
build/hal/endpoints/<endpoint>/sw/memory_map.h
```

If either header is missing or older than its SystemRDL inputs, the software build
invokes the HAL build flow to regenerate it. The build exposes only the selected
endpoint directory, so applications use the endpoint-independent include:

```c
#include "csr.h"
#include "memory_map.h"
```

The generated root type is always `csr_t`, while its nested declarations use the
common `csr__*` namespace.

The runtime HAL exposes one application API for configuration, peer mappings,
DMA, RMEM, AXIS and IRQ. Calls take the mapped generated
`csr__endpoint_interface_t` pointer, and the common public header includes the
selected `csr.h`.

## Build Configuration

The default configuration is equivalent to:

```bash
make APP=endpoint_test EP=openenoc_endpoint_full \
    PLATFORM=picorv32 MARCH=rv32i MABI=ilp32 DEBUG=0
```

The main configuration variables are:

| Variable | Default | Purpose |
|---|---|---|
| `APP` | none | Application directory name under `apps/` |
| `EP` | none | Endpoint type derived from `hal/endpoints/<endpoint>.rdl` |
| `FABRIC` | none | Fabric profile derived from `hal/fabrics/<fabric>.rdl` |
| `BUILD_ROOT` | `build/sw` | Output root. Set a separate root to build different configurations in parallel. |
| `PLATFORM` | `picorv32` | CPU startup code, linker script, and platform headers |
| `DEBUG` | `0` | `1` enables assertions and debug symbols; `0` defines `NDEBUG` |
| `MARCH` | `rv32i` | RISC-V ISA passed to the compiler and linker |
| `MABI` | `ilp32` | RISC-V ABI passed to the compiler and linker |
| `CROSS_COMPILE` | `riscv64-unknown-elf-` | GNU toolchain command prefix |
| `VERBOSE` | `0` | Set to `1` to print commands in addition to concise build-step messages |

`DEBUG` accepts only `0` or `1`. Debug mode adds `-g` and undefines `NDEBUG`;
release mode defines `NDEBUG`, which disables runtime assertions. Both modes
retain the existing `-Os` optimization. The selected mode controls `NDEBUG` after
user-supplied `CPPFLAGS` and `CFLAGS` are applied. Required HAL calls execute
outside assertions, so disabling checks preserves the firmware's operations.
Full endpoint DV builds `endpoint_test` with `DEBUG=1` before simulation.

All sources are compiled and linked in one compiler invocation. No persistent
object or dependency directories are generated. The complete firmware is rebuilt
for each build request so that configuration changes cannot reuse an artifact made
for a different platform, ISA or debug mode.

## Generated Artifacts

The output directory depends on the selected target.

- `EP` uses `build/sw/endpoints/<endpoint_name>/`.
- `FABRIC` uses `build/sw/fabrics/<fabric_name>/<endpoint_instance_name>/`
  for each instance. For example, `a.ep0` identifies `ep0` on switch A.

Both layouts contain the full set of firmware artifacts.

```text
<output-directory>/
├── <application>.elf
├── <application>.bin
├── <application>.hex
├── <application>.lst
├── <application>.map
├── <application>.lds
└── <application>.mem
```

| Artifact | Description |
|---|---|
| `.elf` | Linked firmware image with symbols and section information |
| `.bin` | Raw loadable firmware image |
| `.hex` | Verilog-format image generated by GNU `objcopy` |
| `.lst` | Disassembly and source listing |
| `.map` | Linker memory map |
| `.lds` | Linker script preprocessed from the platform template and generated memory map |
| `.mem` | IMEM image with 32-bit hexadecimal words for Verilog `$readmemh` |

The `<application>.mem` file contains one 32-bit word per line. Firmware bytes are converted
from their little-endian binary representation before each word is written as eight
hexadecimal digits. The build rejects images that are not word-aligned or exceed
the `IMEM_DEPTH` value generated from the endpoint SystemRDL specification.
Applications built in the same output directory have distinct artifact names.
Rebuilding an application in that directory replaces its artifacts.

## Cleaning Generated Files

Remove all software build outputs with:

```bash
make clean
```
