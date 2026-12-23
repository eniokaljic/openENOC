/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#include <assert.h>

#include "memory_map.h"
#include "openenoc_switch.h"

#define CHECK(expression) \
    ((expression) ? (void)0 : openenoc_assert_fail(__FILE__, (uint32_t)__LINE__))

#define TEST_POLL_LIMIT 4096U
#define TEST_NO_SWITCH UINT32_C(1)
#define TEST_CONFIGURATION UINT32_C(2)
#define TEST_TABLE UINT32_C(4)

static volatile csr__switch_interface_t *const switch_csr =
    &((volatile csr_t *)CSR_BASE_ADDR)->switch_interface;

static void wait_for_pause(bool paused) {
    for (uint32_t attempt = 0; attempt < TEST_POLL_LIMIT; ++attempt) {
        openenoc_switch_forwarding_status_t status;
        CHECK(openenoc_switch_get_status(switch_csr, &status) == OPENENOC_SWITCH_STATUS_OK);
        if (status.pause_requested == paused && status.pause_done == paused) {
            return;
        }
    }
    CHECK(false);
}

static void test_unattached_switch(void) {
    openenoc_switch_info_t info;
    openenoc_switch_table_entry_t entry;
    uint32_t bitmap;

    CHECK(switch_csr->info.w == 0U);
    CHECK(openenoc_switch_get_info(switch_csr, &info) == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    CHECK(openenoc_switch_request_pause(switch_csr) == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    CHECK(openenoc_switch_get_default_forwarding(switch_csr, &bitmap) ==
        OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    CHECK(openenoc_switch_table_get_entry(switch_csr, 0, &entry) ==
        OPENENOC_SWITCH_STATUS_UNSUPPORTED);

    switch_csr->forwarding_table.entry[0].iface.w = UINT32_MAX;
    CHECK(switch_csr->forwarding_table.entry[0].iface.w == 0U);
    switch_csr->forwarding_table.entry[CSR__TABLE_DEPTH - 1U].conf.w = 1U;
    CHECK(switch_csr->forwarding_table.entry[CSR__TABLE_DEPTH - 1U].conf.w == 0U);
    _openenoc_assert_status.completed_checks |= TEST_NO_SWITCH;
}

static void check_entry(uint16_t index, const openenoc_switch_table_entry_t *expected) {
    openenoc_switch_table_entry_t entry;
    CHECK(openenoc_switch_table_get_entry(switch_csr, index, &entry) == OPENENOC_SWITCH_STATUS_OK);
    CHECK(entry.enabled == expected->enabled);
    CHECK(entry.interface_bitmap == expected->interface_bitmap);
    for (uint32_t octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
        CHECK(entry.mac_address.octet[octet] == expected->mac_address.octet[octet]);
    }
}

static void test_attached_switch(const openenoc_switch_info_t *info) {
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

    CHECK(openenoc_switch_request_pause(switch_csr) == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(true);
    CHECK(openenoc_switch_set_operation_mode(switch_csr, OPENENOC_SWITCH_MANAGED) ==
        OPENENOC_SWITCH_STATUS_OK);
    CHECK(openenoc_switch_get_operation_mode(switch_csr, &mode) == OPENENOC_SWITCH_STATUS_OK);
    CHECK(mode == OPENENOC_SWITCH_MANAGED);
    if (info->interface_count < 32U) {
        uint32_t invalid_bitmap = UINT32_C(1) << info->interface_count;
        CHECK(openenoc_switch_set_default_forwarding(switch_csr, invalid_bitmap) ==
            OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
        last_entry.interface_bitmap = invalid_bitmap;
        CHECK(openenoc_switch_table_set_entry(switch_csr, last, &last_entry) ==
            OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    }
    CHECK(openenoc_switch_set_default_forwarding(switch_csr, default_bitmap) ==
        OPENENOC_SWITCH_STATUS_OK);
    CHECK(openenoc_switch_get_default_forwarding(switch_csr, &bitmap) ==
        OPENENOC_SWITCH_STATUS_OK && bitmap == default_bitmap);
    _openenoc_assert_status.completed_checks |= TEST_CONFIGURATION;

    CHECK(openenoc_switch_table_set_entry(switch_csr, last, &first_entry) ==
        OPENENOC_SWITCH_STATUS_OK);
    CHECK(openenoc_switch_table_clear(switch_csr) == OPENENOC_SWITCH_STATUS_OK);
    last_entry.interface_bitmap = port_bitmap;
    last_entry.enabled = false;
    check_entry(last, &last_entry);
    CHECK(openenoc_switch_table_set_entry(switch_csr, 0, &first_entry) ==
        OPENENOC_SWITCH_STATUS_OK);
    if (last != 0U) {
        last_entry.mac_address.octet[5] = 2U;
        CHECK(openenoc_switch_table_set_entry(switch_csr, last, &last_entry) ==
            OPENENOC_SWITCH_STATUS_OK);
        CHECK(openenoc_switch_table_set_entry_enabled(switch_csr, last, true) ==
            OPENENOC_SWITCH_STATUS_OK);
        last_entry.enabled = true;
        check_entry(last, &last_entry);
    }
    CHECK(openenoc_switch_table_get_entry(switch_csr, invalid, &last_entry) ==
        OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    CHECK(openenoc_switch_table_set_entry(switch_csr, invalid, &first_entry) ==
        OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    CHECK(openenoc_switch_table_set_entry_enabled(switch_csr, invalid, false) ==
        OPENENOC_SWITCH_STATUS_OUT_OF_RANGE);
    if (info->table_depth < CSR__TABLE_DEPTH) {
        switch_csr->forwarding_table.entry[invalid].iface.w = UINT32_MAX;
        switch_csr->forwarding_table.entry[invalid].conf.w = 0U;
        CHECK(switch_csr->forwarding_table.entry[invalid].iface.w == 0U);
        CHECK(switch_csr->forwarding_table.entry[invalid].conf.w == 0U);
    }
    check_entry(0, &first_entry);
    _openenoc_assert_status.completed_checks |= TEST_TABLE;
    CHECK(openenoc_switch_resume(switch_csr) == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(false);
}

int main(void) {
    openenoc_switch_status_t status = openenoc_switch_init(switch_csr);

    if (status == OPENENOC_SWITCH_STATUS_UNSUPPORTED) {
        test_unattached_switch();
    } else {
        openenoc_switch_info_t info;
        CHECK(status == OPENENOC_SWITCH_STATUS_OK);
        CHECK(openenoc_switch_get_info(switch_csr, &info) == OPENENOC_SWITCH_STATUS_OK);
        CHECK(info.interface_count == switch_csr->info.f.num_of_interfaces);
        CHECK(info.table_depth == switch_csr->info.f.table_depth);
        test_attached_switch(&info);
    }
    _openenoc_assert_status.status = OPENENOC_ASSERT_STATUS_PASSED;
    return 0;
}
