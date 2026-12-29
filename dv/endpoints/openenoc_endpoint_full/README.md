<!-- SPDX-FileCopyrightText: 2026 Enio Kaljic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# openENOC Full Endpoint Test Suite

## Running Tests

The DV Makefile builds `endpoint_test` for `openenoc_endpoint_full` with `DEBUG=1`
before simulation. Pytest builds `endpoint_test` for loopback and `switch_test`
for switch control, once per application per session. A firmware build failure
stops the corresponding tests before simulation.

The loopback tests load `endpoint_test.mem` and the switch-control tests load
`switch_test.mem` from `build/sw/endpoints/openenoc_endpoint_full/`.

Activate the project virtual environment and run the suite from this directory.

```bash
./run_tests.sh pytest
```

To build the firmware separately:

```bash
make -C ../../../sw APP=endpoint_test EP=openenoc_endpoint_full DEBUG=1
```

Run the default configuration and generate an FST waveform:

```bash
./run_tests.sh waves
```

Remove generated simulation artifacts:

```bash
./run_tests.sh clean
```

Generated simulation artifacts use
`build/dv/endpoints/openenoc_endpoint_full/sim_build/` for Make and
`sim_build/pytest/<case>/` under the same component directory for pytest.
Results and FST waveforms stay with each simulation build. Python bytecode and
temporary files also stay under the component's build directory; see the
[shared output layout](../../README.md#generated-artifacts).
