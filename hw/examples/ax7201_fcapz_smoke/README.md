<!-- SPDX-FileCopyrightText: 2026 Kerim Bavcic -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# AX7201 fpgacapZero Smoke Test

A small self-stimulating design for the ALINX AX7201 (XC7A200T-2FBG484I) that
checks the board, the JTAG path, and the
[fpgacapZero](https://github.com/lcapossio/fpgacapZero) debug cores from a host.

## Building

From the repository root, with Vivado on `PATH`:

```bash
git submodule update --init libs/fpgacapZero
vivado -mode batch -nolog -nojournal -source hw/examples/ax7201_fcapz_smoke/build.tcl
```

The bitstream and reports are written to
`build/hw/examples/ax7201_fcapz_smoke/`.

## Running Tests

With the board connected and `hw_server` running:

```bash
python -m pip install -r hw/examples/ax7201_fcapz_smoke/requirements.txt
FCAPZ_SMOKE_BITFILE=build/hw/examples/ax7201_fcapz_smoke/ax7201_fcapz_smoke.bit \
    python -m pytest hw/examples/ax7201_fcapz_smoke/test_hw_smoke.py -v
```
