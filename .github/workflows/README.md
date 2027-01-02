<!-- SPDX-FileCopyrightText: 2026 Kerim Bavcic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# GitHub Actions Workflows

| Workflow | Trigger | Description |
| --- | --- | --- |
| [`docs.yml`](docs.yml) | Push to `main` or `dev/documentation`, manual | Builds the Sphinx documentation in `docs/` and deploys it to GitHub Pages. |
| [`ci-cd.yml`](ci-cd.yml) | Every push | Runs the simulation regression of all test suites under `dv/` (core, endpoints, HAL, traffic, and ISS) on the self-hosted runner. Each suite runs as a separate job. When every suite passes, runs the hardware smoke test on the board attached to the runner. |

## DV Simulation Regression

`ci-cd.yml` discovers the test suites automatically, so a new suite
directory under `dv/` is picked up without changing the workflow. The
`Prepare` job runs the HAL exporter unit tests once before the DV matrix.
The `DV result` job passes only when the exporter tests and every DV suite
pass. Use it as the required status check for merging into `main`.

The regression uses the VM's OSS CAD Suite installation. Each suite job
installs the pinned Python dependencies into a job-local virtual
environment. Spike is pinned through the `libs/riscv-isa-sim` submodule
and `dv/iss/compatibility.json`, and its build is cached separately from
the previous GitHub-hosted workflow's build.

Test reports of each suite are uploaded as workflow artifacts and kept for
14 days.

## Hardware Smoke Test

The `hw/ax7201_fcapz_smoke` job of `ci-cd.yml` runs after the `DV result`
job and is skipped when a simulation suite fails. It builds
[`hw/examples/ax7201_fcapz_smoke`](../../hw/examples/ax7201_fcapz_smoke)
with Vivado, programs the ALINX AX7201 board attached to the runner over
JTAG, and runs `test_hw_smoke.py` against the board.

The job uses the VM's Vivado installation and fpgacapZero virtual
environment. It reuses a `hw_server` that already listens on port 3121.
Otherwise it starts one that is bound to localhost, has no GDB ports, and
exits after a minute without clients.

There is one board, so the `hw-ax7201` concurrency group keeps hardware jobs
of different runs from overlapping. The Vivado reports, the tested
bitstream, and the pytest report are uploaded as the
`hw-ax7201_fcapz_smoke` artifact and kept for 14 days.

## Self-Hosted Runner

The self-hosted runner is a VM on the lab server, used for the DV simulation
regression, synthesis, bitstream generation, and hardware smoke tests.
Jobs select it with `runs-on: [self-hosted, Linux, X64]`. Provision the VM
once; the workflow does not install system packages or use `sudo`. On
Ubuntu 24.04, install:

```bash
sudo apt-get install git curl ca-certificates build-essential python3-dev python3-venv \
  binutils-riscv64-unknown-elf gcc-riscv64-unknown-elf xxd \
  device-tree-compiler libboost-regex-dev libboost-system-dev liblz4-dev
```

The HAL testbench enables Verilator's FST waveform tracing, which requires
the LZ4 development headers and library from `liblz4-dev`.

Install OSS CAD Suite at `/home/openenoc/tools/oss-cad-suite` for the
runner user. Use release `2026-09-09` to match the previous regression
environment.

The hardware smoke test additionally needs:

- Vivado 2025.2 at `/home/openenoc/tools/Xilinx/2025.2/Vivado`.
- A Python virtual environment at `/home/openenoc/tools/fcapz-venv` with the
  packages pinned in `hw/examples/ax7201_fcapz_smoke/requirements.txt`.
  Update it when the pinned versions change:

  ```bash
  python3 -m venv /home/openenoc/tools/fcapz-venv
  /home/openenoc/tools/fcapz-venv/bin/python -m pip install \
    -r hw/examples/ax7201_fcapz_smoke/requirements.txt
  ```

- The AX7201 board powered, with its JTAG cable passed through to the VM
  and accessible to the runner user.

Every runner selected by `runs-on: [self-hosted, Linux, X64]` must meet
these requirements, because the hardware job can be assigned to any of them.

Pushes execute repository code on the lab VM. Keep this runner isolated
from sensitive systems and credentials, and restrict repository push
access to trusted contributors.
