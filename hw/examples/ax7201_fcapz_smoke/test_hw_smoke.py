# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Hardware smoke test for the AX7201 fpgacapZero example.

Opens one JTAG session to the board and checks the embedded logic analyzer
(ELA, USER1) and the embedded I/O core (EIO, USER3) of
ax7201_fcapz_smoke_top.

Environment variables
---------------------
FCAPZ_SMOKE_BITFILE   Bitstream to program before the tests.  Leave unset
                      when the board is already programmed.
FCAPZ_SMOKE_BACKEND   hw_server (default) or openocd.
FCAPZ_SMOKE_HOST      Server host (default 127.0.0.1).
FCAPZ_SMOKE_PORT      Server port (default 3121 for hw_server, 6666 for
                      openocd).
FCAPZ_SMOKE_TARGET    hw_server target or OpenOCD TAP name (default
                      xc7a200t, or xc7a200t.tap for openocd).
FCAPZ_SMOKE_BURST     openocd only: 1 reads captures through the burst path,
                      as hw_server always does (default 0).
"""

import os
import time
from pathlib import Path

import pytest
from fcapz import (
    Analyzer,
    CaptureConfig,
    EioController,
    OpenOcdTransport,
    TriggerConfig,
    XilinxHwServerTransport,
)

BACKEND = os.environ.get("FCAPZ_SMOKE_BACKEND", "hw_server")
HOST = os.environ.get("FCAPZ_SMOKE_HOST", "127.0.0.1")
BITFILE = os.environ.get("FCAPZ_SMOKE_BITFILE", "")

# Must match ax7201_fcapz_smoke_top.sv.
ELA_CORE_ID = 0x4C41  # "LA"
EIO_CORE_ID = 0x494F  # "IO"
SAMPLE_W = 12
DEPTH = 1024
SAMPLE_CLOCK_HZ = 100_000_000
EIO_CHAIN = 3
EIO_IN_W = 8
EIO_OUT_W = 6

# ELA sample: {key[1:0], led[1:0], counter[7:0]}
COUNTER_MASK = 0xFF
LED_LSB = 8

# EIO inputs: {~loopback[3:0], heartbeat, 1'b0, key[1:0]}
HEARTBEAT_BIT = 3
CONSTANT_ZERO_BIT = 2
LOOPBACK_IN_LSB = 4
# EIO outputs: {loopback[3:0], led[1:0]}
LOOPBACK_OUT_LSB = 2

PRETRIGGER = 8
POSTTRIGGER = 24
TRIGGER_VALUE = 0x40


def make_transport():
    if BACKEND == "hw_server":
        return XilinxHwServerTransport(
            host=HOST,
            port=int(os.environ.get("FCAPZ_SMOKE_PORT", "3121")),
            fpga_name=os.environ.get("FCAPZ_SMOKE_TARGET", "xc7a200t"),
            # Forward slashes also work on Windows and are safe inside Tcl.
            bitfile=Path(BITFILE).resolve().as_posix() if BITFILE else None,
            ready_probe_timeout=5.0,
        )
    if BACKEND == "openocd":
        if BITFILE:
            raise pytest.UsageError("the openocd backend cannot program the board")
        return OpenOcdTransport(
            host=HOST,
            port=int(os.environ.get("FCAPZ_SMOKE_PORT", "6666")),
            tap=os.environ.get("FCAPZ_SMOKE_TARGET", "xc7a200t.tap"),
            burst=os.environ.get("FCAPZ_SMOKE_BURST", "0") == "1",
        )
    raise pytest.UsageError(f"unsupported FCAPZ_SMOKE_BACKEND: {BACKEND}")


@pytest.fixture(scope="module")
def transport():
    link = make_transport()
    link.connect()  # programs the board first when a bitfile is given
    yield link
    link.close()


@pytest.fixture(scope="module")
def ela(transport):
    analyzer = Analyzer(transport)
    analyzer.attach()
    return analyzer


@pytest.fixture(scope="module")
def eio(transport):
    controller = EioController(transport, chain=EIO_CHAIN)
    controller.attach()
    yield controller
    controller.write_outputs(0)  # leave the LEDs off


def capture_counter(ela):
    """Capture a window that has counter == TRIGGER_VALUE at index PRETRIGGER."""
    ela.configure(
        CaptureConfig(
            pretrigger=PRETRIGGER,
            posttrigger=POSTTRIGGER,
            trigger=TriggerConfig(mode="value_match", value=TRIGGER_VALUE, mask=COUNTER_MASK),
            sample_width=SAMPLE_W,
            depth=DEPTH,
            sample_clock_hz=SAMPLE_CLOCK_HZ,
        )
    )
    ela.arm()
    result = ela.capture(timeout=10.0)
    assert not result.overflow
    assert len(result.samples) == PRETRIGGER + 1 + POSTTRIGGER
    return result.samples


def test_ela_identity(ela):
    info = ela.probe()
    assert info["core_id"] == ELA_CORE_ID
    assert info["sample_width"] == SAMPLE_W
    assert info["depth"] == DEPTH


def test_eio_identity(eio):
    assert eio.core_id == EIO_CORE_ID
    assert eio.in_w == EIO_IN_W
    assert eio.out_w == EIO_OUT_W


def test_capture_triggers_on_counter_value(ela):
    counters = [sample & COUNTER_MASK for sample in capture_counter(ela)]
    assert counters[PRETRIGGER] == TRIGGER_VALUE
    # A free-running counter on the sample clock: no sample lost or repeated.
    for previous, current in zip(counters, counters[1:]):
        assert current == (previous + 1) & COUNTER_MASK


def test_eio_outputs_loop_back_through_fabric(eio):
    # Patterns with both polarities on every bit, so a stuck bit cannot pass.
    for pattern in (0x5, 0xA, 0xF, 0x0):
        eio.write_outputs(pattern << LOOPBACK_OUT_LSB)
        assert eio.read_outputs() == pattern << LOOPBACK_OUT_LSB
        inputs = eio.read_inputs()
        assert ((inputs >> LOOPBACK_IN_LSB) & 0xF) == (~pattern & 0xF)
        assert ((inputs >> CONSTANT_ZERO_BIT) & 1) == 0


def test_ela_observes_led_outputs(ela, eio):
    for led in (0b01, 0b10):
        eio.write_outputs(led)
        for sample in capture_counter(ela):
            assert ((sample >> LED_LSB) & 0b11) == led


def test_heartbeat_toggles(eio):
    # The heartbeat changes every 0.67 s on the board.
    seen = set()
    deadline = time.monotonic() + 5.0
    while len(seen) < 2 and time.monotonic() < deadline:
        seen.add(eio.get_bit(HEARTBEAT_BIT))
    assert seen == {0, 1}
