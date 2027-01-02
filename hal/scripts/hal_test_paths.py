# SPDX-FileCopyrightText: 2026 Enio Kaljic
# SPDX-License-Identifier: CERN-OHL-S-2.0

"""Output directories for HAL exporter tests."""

import os
from pathlib import Path


DEFAULT_TEST_BUILD_DIR = Path(__file__).resolve().parents[2] / "build" / "hal" / "tests"


def prepare_test_output_dir(script_name: str, *output_files: str) -> Path:
    build_dir = Path(os.environ.get("HAL_TEST_BUILD_DIR", DEFAULT_TEST_BUILD_DIR))
    output_dir = build_dir / script_name
    output_dir.mkdir(parents=True, exist_ok=True)

    # Each check must read output produced by the current run.
    for filename in output_files:
        (output_dir / filename).unlink(missing_ok=True)

    return output_dir
