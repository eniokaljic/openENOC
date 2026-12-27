#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Kerim Bavcic
# SPDX-License-Identifier: AGPL-3.0-or-later

set -euo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/../../common/sim_paths.sh"
source "$dv_root_dir/core/axil_crossbar_common/axil_crossbar_unit.sh"
