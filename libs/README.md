<!--
SPDX-FileCopyrightText: 2026 Enio Kaljic
SPDX-License-Identifier: CC-BY-SA-4.0
-->

# External Libraries and Tools

This directory contains external libraries and tools used by openENOC.

## taxi Submodule

The `taxi` library is included as a Git submodule under:

```text
libs/taxi
```

It is fetched from:

```text
git@github.com:alexforencich/taxi.git
```

After cloning the repository, initialize the submodule from the repository root with:

```sh
git submodule update --init libs/taxi
```

## picorv32 Submodule

The `picorv32` library is included as a Git submodule under:

```text
libs/picorv32
```

It is fetched from:

```text
git@github.com:YosysHQ/picorv32.git
```

After cloning the repository, initialize the submodule from the repository root with:

```sh
git submodule update --init libs/picorv32
```

## riscv-isa-sim Submodule

The `riscv-isa-sim` submodule provides Spike, the RISC-V instruction set
simulator used for ISS co-verification. [ISS verification](../dv/iss/README.md)

The submodule lives at `libs/riscv-isa-sim`. [Upstream repository](https://github.com/riscv-software-src/riscv-isa-sim.git)

Initialize it from the repository root with the following command.

```sh
git submodule update --init libs/riscv-isa-sim
```

## fpgacapZero Submodule

The `fpgacapZero` debug cores are included as a Git submodule under:

```text
libs/fpgacapZero
```

It is fetched from:

```text
https://github.com/lcapossio/fpgacapZero.git
```

After cloning the repository, initialize the submodule from the repository root with:

```sh
git submodule update --init libs/fpgacapZero
```

## Batch Initialization

Alternatively, when cloning the repository for the first time, use:

```sh
git clone --recurse-submodules git@github.com:eniokaljic/openENOC.git
```

To update the submodules to the commits recorded by the main repository, run:

```sh
git submodule update --init --recursive
```

The submodules should remain checked out at the revisions tracked by openENOC
unless an intentional library update is being performed.
