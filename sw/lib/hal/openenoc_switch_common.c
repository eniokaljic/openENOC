/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#define OPENENOC_SWITCH_IMPLEMENTATION
#include "openenoc_switch.h"

openenoc_switch_status_t openenoc_switch_init(
    volatile csr__switch_interface_t *switch_interface) {
    openenoc_switch_info_t info;
    return openenoc_switch_get_info(switch_interface, &info);
}

openenoc_switch_status_t openenoc_switch_get_info(
    const volatile csr__switch_interface_t *switch_interface, openenoc_switch_info_t *info) {
    if (!openenoc_switch_pointer_valid(switch_interface) || info == NULL) {
        return OPENENOC_SWITCH_STATUS_INVALID_ARGUMENT;
    }
    csr__switch_interface__info_t hardware_info = {.w = switch_interface->info.w};
    uint32_t interface_count = hardware_info.f.num_of_interfaces;
    uint32_t table_depth = hardware_info.f.table_depth;

    if (interface_count == 0U && table_depth == 0U) {
        return OPENENOC_SWITCH_STATUS_UNSUPPORTED;
    }
    if (interface_count < 2U || interface_count > 32U ||
        interface_count > CSR__NUM_OF_INTERFACES ||
        table_depth == 0U || table_depth > CSR__TABLE_DEPTH) {
        return OPENENOC_SWITCH_STATUS_HARDWARE_MISMATCH;
    }
    info->interface_count = interface_count;
    info->table_depth = table_depth;
    return OPENENOC_SWITCH_STATUS_OK;
}
