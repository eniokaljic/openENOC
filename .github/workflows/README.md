<!-- SPDX-FileCopyrightText: 2026 Kerim Bavcic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# GitHub Actions Workflows

| Workflow | Trigger | Description |
| --- | --- | --- |
| [`docs.yml`](docs.yml) | Push to `main` or `dev/documentation`, manual | Builds the Sphinx documentation in `docs/` and deploys it to GitHub Pages. |
| [`dv-sim.yml`](dv-sim.yml) | Every push | Runs the simulation regression of all test suites under `dv/` (core, endpoints, HAL, traffic, and ISS) on the self-hosted runner. Each suite runs as a separate job. |
| [`self-hosted-smoke.yml`](self-hosted-smoke.yml) | Manual, push that changes the workflow | Runs one `dv/core` suite on the self-hosted runner to check that the runner and its preinstalled tools work. |

## DV Simulation Regression

`dv-sim.yml` discovers the test suites automatically, so a new suite
directory under `dv/` is picked up without changing the workflow. The
`DV result` job passes only when every suite passes; use it as the required
status check for merging into `main`.

The regression uses the VM's OSS CAD Suite installation. Each suite job
installs the pinned Python dependencies into a job-local virtual
environment. Spike is pinned through the `libs/riscv-isa-sim` submodule
and `dv/iss/compatibility.json`, and its build is cached separately from
the previous GitHub-hosted workflow's build.

Test reports of each suite are uploaded as workflow artifacts and kept for
14 days.

## Self-Hosted Runner

The self-hosted runner is a VM on the lab server, used for synthesis,
bitstream generation, and hardware smoke tests. Jobs select it with
`runs-on: [self-hosted, Linux, X64]`. Provision the VM once; the workflow
does not install system packages or use `sudo`. On Ubuntu 24.04, install:

```bash
sudo apt-get install git curl ca-certificates build-essential python3-dev python3-venv \
  binutils-riscv64-unknown-elf gcc-riscv64-unknown-elf xxd \
  device-tree-compiler libboost-regex-dev libboost-system-dev
```

Install OSS CAD Suite at `/home/openenoc/tools/oss-cad-suite` for the
runner user. Use release `2026-09-09` to match the previous regression
environment. The smoke workflow only checks a core suite; it does not
verify the additional firmware and Spike dependencies.

Pushes execute repository code on the lab VM. Keep this runner isolated
from sensitive systems and credentials, and restrict repository push
access to trusted contributors.

`self-hosted-smoke.yml` checks the runner setup. Start it from the Actions
tab (*Run workflow*) once it is on the default branch, or push a change to
the workflow file.
