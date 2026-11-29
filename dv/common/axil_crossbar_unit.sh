# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

# Use system Python for Verilator's build helpers under OSS CAD Suite.
export PATH=/usr/bin:$PATH

case "${1:-}" in
    pytest)
        pytest "test_${dv_suite_dir##*/}.py" -v
        ;;
    waves)
        WAVES=1 make
        ;;
    clean)
        make clean
        ;;
    *)
        echo "Usage: ./run_tests.sh [pytest|waves|clean]" >&2
        exit 1
        ;;
esac
