/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#include <assert.h>

#include "memory_map.h"
#include "openenoc_switch.h"

#define TEST_POLL_LIMIT 4096U
#define TEST_NO_SWITCH UINT32_C(1)
#define TEST_CONFIGURATION UINT32_C(2)
#define TEST_TABLE UINT32_C(4)

static volatile csr__switch_interface_t *const switch_csr =
    &((volatile csr_t *)CSR_BASE_ADDR)->switch_interface;

static void wait_for_pause(bool paused) {
    openenoc_switch_status_t result __attribute__((unused));

    for (uint32_t attempt = 0; attempt < TEST_POLL_LIMIT; ++attempt) {
        openenoc_switch_forwarding_status_t status;
        result = openenoc_switch_get_status(switch_csr, &status);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        if (status.pause_requested == paused && status.pause_done == paused) {
            return;
        }
    }
    assert(false);
}

static void test_unattached_switch(void) {
    openenoc_switch_status_t result __attribute__((unused));
    openenoc_switch_info_t info;
    openenoc_switch_table_entry_t entry;
    uint32_t bitmap;

    uint32_t readback __attribute__((unused)) = switch_csr->info.w;
    assert(readback == 0U);
    result = openenoc_switch_get_info(switch_csr, &info);
    assert(result == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    result = openenoc_switch_request_pause(switch_csr);
    assert(result == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    result = openenoc_switch_get_default_forwarding(switch_csr, &bitmap);
    assert(result == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    result = openenoc_switch_table_get_entry(switch_csr, 0, &entry);
    assert(result == OPENENOC_SWITCH_STATUS_UNSUPPORTED);

    switch_csr->forwarding_table.entry[0].iface.w = UINT32_MAX;
    readback = switch_csr->forwarding_table.entry[0].iface.w;
    assert(readback == 0U);
    switch_csr->forwarding_table.entry[CSR__TABLE_DEPTH - 1U].conf.w = 1U;
    readback = switch_csr->forwarding_table.entry[CSR__TABLE_DEPTH - 1U].conf.w;
    assert(readback == 0U);
    _openenoc_assert_status.completed_checks |= TEST_NO_SWITCH;
}

static void check_entry(uint16_t index,
                        const openenoc_switch_table_entry_t *expected __attribute__((unused))) {
    openenoc_switch_status_t result __attribute__((unused));
    openenoc_switch_table_entry_t entry;

    result = openenoc_switch_table_get_entry(switch_csr, index, &entry);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(entry.enabled == expected->enabled);
    assert(entry.interface_bitmap == expected->interface_bitmap);
    for (uint32_t octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
        assert(entry.mac_address.octet[octet] == expected->mac_address.octet[octet]);
    }
}

static void test_attached_switch(const openenoc_switch_info_t *info) {
    openenoc_switch_status_t result __attribute__((unused));
    uint32_t default_bitmap = UINT32_C(1) << (info->interface_count - 1U);
    uint32_t port_bitmap = 1U | default_bitmap;
    uint16_t last = (uint16_t)(info->table_depth - 1U);
    uint16_t invalid = (uint16_t)info->table_depth;
    openenoc_switch_table_entry_t first_entry = {
        .mac_address = {{0x02, 0x0e, 0x0c, 0x00, 0x00, 0x01}},
        .interface_bitmap = port_bitmap,
        .enabled = true,
    };
    openenoc_switch_table_entry_t last_entry = first_entry;
    openenoc_switch_operation_mode_t mode;
    uint32_t bitmap;

    result = openenoc_switch_request_pause(switch_csr);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(true);
    result = openenoc_switch_set_operation_mode(switch_csr, OPENENOC_SWITCH_MANAGED);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_get_operation_mode(switch_csr, &mode);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(mode == OPENENOC_SWITCH_MANAGED);
    if (info->interface_count < 32U) {
        uint32_t invalid_bitmap = UINT32_C(1) << info->interface_count;
        result = openenoc_switch_set_default_forwarding(switch_csr, invalid_bitmap);
        assert(result == OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
        last_entry.interface_bitmap = invalid_bitmap;
        result = openenoc_switch_table_set_entry(switch_csr, last, &last_entry);
        assert(result == OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    }
    result = openenoc_switch_set_default_forwarding(switch_csr, default_bitmap);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_get_default_forwarding(switch_csr, &bitmap);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(bitmap == default_bitmap);
    _openenoc_assert_status.completed_checks |= TEST_CONFIGURATION;

    result = openenoc_switch_table_set_entry(switch_csr, last, &first_entry);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_table_clear(switch_csr);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    last_entry.interface_bitmap = port_bitmap;
    last_entry.enabled = false;
    check_entry(last, &last_entry);
    result = openenoc_switch_table_set_entry(switch_csr, 0, &first_entry);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    if (last != 0U) {
        last_entry.mac_address.octet[5] = 2U;
        result = openenoc_switch_table_set_entry(switch_csr, last, &last_entry);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        result = openenoc_switch_table_set_entry_enabled(switch_csr, last, true);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        last_entry.enabled = true;
        check_entry(last, &last_entry);
    }
    result = openenoc_switch_table_get_entry(switch_csr, invalid, &last_entry);
    assert(result == OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    result = openenoc_switch_table_set_entry(switch_csr, invalid, &first_entry);
    assert(result == OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    result = openenoc_switch_table_set_entry_enabled(switch_csr, invalid, false);
    assert(result == OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    if (info->table_depth < CSR__TABLE_DEPTH) {
        switch_csr->forwarding_table.entry[invalid].iface.w = UINT32_MAX;
        switch_csr->forwarding_table.entry[invalid].conf.w = 0U;
        uint32_t iface __attribute__((unused)) = switch_csr->forwarding_table.entry[invalid].iface.w;
        uint32_t conf __attribute__((unused)) = switch_csr->forwarding_table.entry[invalid].conf.w;
        assert(iface == 0U);
        assert(conf == 0U);
    }
    check_entry(0, &first_entry);
    _openenoc_assert_status.completed_checks |= TEST_TABLE;
    result = openenoc_switch_resume(switch_csr);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(false);
}

int main(void) {
    openenoc_switch_status_t status = openenoc_switch_init(switch_csr);

    if (status == OPENENOC_SWITCH_STATUS_UNSUPPORTED) {
        test_unattached_switch();
    } else {
        openenoc_switch_status_t result __attribute__((unused));
        openenoc_switch_info_t info;

        assert(status == OPENENOC_SWITCH_STATUS_OK);
        result = openenoc_switch_get_info(switch_csr, &info);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        assert(info.interface_count == switch_csr->info.f.num_of_interfaces);
        assert(info.table_depth == switch_csr->info.f.table_depth);
        test_attached_switch(&info);
    }
    _openenoc_assert_status.status = OPENENOC_ASSERT_STATUS_PASSED;
    return 0;
}
