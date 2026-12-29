/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#include <assert.h>

#include "memory_map.h"
#include "openenoc_endpoint.h"
#include "openenoc_switch.h"
#include "tree.h"

#ifndef FABRIC_UNMANAGED
#define FABRIC_UNMANAGED 0
#endif

#define TEST_INITIATOR FABRIC_B1
#define TEST_RESPONDER FABRIC_D1
#define TEST_SWITCH UINT32_C(1)
#define TEST_RMEM UINT32_C(2)
#define TEST_DMA_PUSH UINT32_C(4)
#define TEST_DMA_PULL UINT32_C(8)
#define PEER_INDEX 0U
#define POLL_LIMIT 20000U
#define REGION_WORDS 300U
#define FRAGMENT_BYTES 512U
#define SYNC_BYTES 64U
#define RMEM_READY UINT32_C(0x1234abcd)
#define RMEM_UPDATED UINT32_C(0xcafe4321)

static volatile csr_t *const csr = (volatile csr_t *)(uintptr_t)CSR_BASE_ADDR;
static volatile csr__endpoint_interface_t *const endpoint =
    &((volatile csr_t *)(uintptr_t)CSR_BASE_ADDR)->endpoint_interface;

/* Both test processors use the same linker layout in their own DMEM. */
static volatile struct {
    uint32_t control;
    uint32_t data[REGION_WORDS];
} transfer;

static void wait_for_pause(bool paused) {
    openenoc_switch_status_t result __attribute__((unused));

    for (unsigned poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_switch_forwarding_status_t status;
        result = openenoc_switch_get_status(&csr->switch_interface, &status);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        if (status.pause_requested == paused && status.pause_done == paused) {
            return;
        }
    }
    assert(false);
}

static void configure_switch(unsigned domain) {
    openenoc_switch_status_t result __attribute__((unused));
    volatile csr__switch_interface_t *sw = &csr->switch_interface;
    openenoc_switch_info_t info;

    result = openenoc_switch_get_info(sw, &info);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(info.interface_count == fabric_port_count[domain]);
    assert(info.table_depth == fabric_depth[domain]);
    result = openenoc_switch_request_pause(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(true);
    result = openenoc_switch_set_operation_mode(sw, OPENENOC_SWITCH_MANAGED);
    assert(result == OPENENOC_SWITCH_STATUS_OK);

    if (FABRIC_UNMANAGED) {
        uint32_t flood = UINT32_MAX >> (32U - info.interface_count);
        result = openenoc_switch_set_default_forwarding(sw, flood);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        result = openenoc_switch_set_operation_mode(sw, OPENENOC_SWITCH_UNMANAGED);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
    } else {
        result = openenoc_switch_set_default_forwarding(sw, 0);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        for (uint16_t id = 0; id < FABRIC_ENDPOINT_COUNT; ++id) {
            openenoc_switch_table_entry_t entry = {
                .interface_bitmap =
                    UINT32_C(1) << fabric_route_port[FABRIC_POLICY_DEFAULT][domain][id],
                .enabled = true,
            };
            openenoc_switch_table_entry_t actual;
            for (unsigned octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
                entry.mac_address.octet[octet] = fabric_mac[id][octet];
            }
            result = openenoc_switch_table_set_entry(sw, id, &entry);
            assert(result == OPENENOC_SWITCH_STATUS_OK);
            result = openenoc_switch_table_get_entry(sw, id, &actual);
            assert(result == OPENENOC_SWITCH_STATUS_OK);
            assert(actual.enabled && actual.interface_bitmap == entry.interface_bitmap);
            for (unsigned octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
                assert(actual.mac_address.octet[octet] == entry.mac_address.octet[octet]);
            }
        }
    }
    result = openenoc_switch_resume(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(false);
    _openenoc_assert_status.completed_checks |= TEST_SWITCH;
}

static void configure_peer(unsigned remote, openenoc_endpoint_peer_mode_t mode,
                           volatile uint32_t *region, uint32_t bytes, bool irq) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint32_t address = (uint32_t)(uintptr_t)region;
    openenoc_endpoint_peer_config_t peer = {
        .local_address = address,
        .remote_address = address,
        .size_bytes = bytes,
        .mode = mode,
        .irq_enable = irq,
    };
    for (unsigned octet = 0; octet < sizeof(peer.mac_address.octet); ++octet) {
        peer.mac_address.octet[octet] = fabric_mac[remote][octet];
    }
    result = openenoc_endpoint_peer_set_config(endpoint, PEER_INDEX, &peer);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
}

static openenoc_endpoint_peer_status_t peer_status(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_peer_status_t status;

    result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    return status;
}

static void clear_peer_error(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    result = openenoc_endpoint_peer_request_clear_error(endpoint, PEER_INDEX);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    for (unsigned poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_endpoint_peer_status_t status = peer_status();
        if (!status.clear_error_pending) {
            assert(!status.error);
            return;
        }
    }
    assert(false);
}

static void test_remote_memory(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_rmem_region_t region;

    result = openenoc_endpoint_rmem_get_region(endpoint, &region);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(region.word_count > 0U);

    // A successful read confirms the remote CPU and every switch on the path are ready.
    bool ready __attribute__((unused)) = false;
    for (unsigned retry = 0; retry < 64; ++retry) {
        uint32_t observed = region.words[0];
        openenoc_endpoint_peer_status_t status = peer_status();
        if (observed == RMEM_READY && !status.error) {
            ready = true;
            break;
        }
        if (status.error) {
            clear_peer_error();
        }
    }
    assert(ready);
    region.words[0] = RMEM_UPDATED;
    uint32_t observed __attribute__((unused)) = region.words[0];
    assert(observed == RMEM_UPDATED);
    openenoc_endpoint_peer_status_t status __attribute__((unused)) = peer_status();
    assert(!status.error);
    _openenoc_assert_status.completed_checks |= TEST_RMEM;
}

static void send_sync(unsigned source, unsigned destination) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint8_t frame[SYNC_BYTES] = {0};
    for (unsigned octet = 0; octet < sizeof(fabric_mac[0]); ++octet) {
        frame[octet] = fabric_mac[destination][octet];
        frame[6 + octet] = fabric_mac[source][octet];
    }
    frame[12] = 0x08;
    frame[14] = (uint8_t)(source + 1U);
    result = openenoc_endpoint_axis_send_stream(endpoint, frame, sizeof(frame));
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
}

static void receive_sync(unsigned source __attribute__((unused)),
                         unsigned destination __attribute__((unused))) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint8_t frame[SYNC_BYTES];
    uint32_t size;

    result = openenoc_endpoint_axis_receive_stream(endpoint, frame, sizeof(frame), &size);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(size == sizeof(frame));
    assert(frame[12] == 0x08 && frame[13] == 0 && frame[14] == source + 1U);
    for (unsigned octet = 0; octet < sizeof(fabric_mac[0]); ++octet) {
        assert(frame[octet] == fabric_mac[destination][octet]);
        assert(frame[6 + octet] == fabric_mac[source][octet]);
    }
}

static void wait_for_dma_event(void) {
    for (unsigned poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_endpoint_irq_claim_t claim;
        openenoc_endpoint_status_t status = openenoc_endpoint_irq_get_claim(endpoint, &claim);
        if (status == OPENENOC_ENDPOINT_STATUS_NOT_READY) {
            continue;
        }
        assert(status == OPENENOC_ENDPOINT_STATUS_OK);
        assert(claim.source == OPENENOC_ENDPOINT_IRQ_SOURCE_PEER_DMA_COMPLETE);
        assert(claim.peer_index == PEER_INDEX);
        status = openenoc_endpoint_irq_complete(endpoint);
        assert(status == OPENENOC_ENDPOINT_STATUS_OK);
        return;
    }
    assert(false);
}

static void start_dma(void) {
    openenoc_endpoint_status_t result __attribute__((unused));

    result = openenoc_endpoint_peer_dma_request(endpoint, PEER_INDEX);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    wait_for_dma_event();
    openenoc_endpoint_peer_status_t status __attribute__((unused)) = peer_status();
    assert(!status.request_pending && status.idle && status.done && !status.error);
}

static uint32_t pattern(unsigned index) {
    return UINT32_C(0xa13e7f02) ^ (index * UINT32_C(0x01010101));
}

static void test_transfers(unsigned local, unsigned remote) {
    openenoc_endpoint_status_t result __attribute__((unused));
    result = openenoc_endpoint_irq_set_event_enable(
        endpoint, OPENENOC_ENDPOINT_IRQ_SOURCE_PEER_DMA_COMPLETE, true);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    transfer.control = RMEM_READY;
    configure_peer(remote, OPENENOC_ENDPOINT_PEER_TRANSPARENT_RMEM,
                   &transfer.control, sizeof(transfer.control), false);

    if (local == TEST_INITIATOR) {
        test_remote_memory();
        for (unsigned word = 0; word < REGION_WORDS; ++word) {
            transfer.data[word] = pattern(word);
        }
        configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_REMOTE,
                       transfer.data, sizeof(transfer.data), true);
        send_sync(local, remote);
        receive_sync(remote, local);
        start_dma();
        _openenoc_assert_status.completed_checks |= TEST_DMA_PUSH;

        configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_LOCAL,
                       transfer.data, sizeof(transfer.data), true);
        send_sync(local, remote);
        receive_sync(remote, local);
        start_dma();
        for (unsigned word = 0; word < REGION_WORDS; ++word) {
            assert(transfer.data[word] == ~pattern(word));
        }
        _openenoc_assert_status.completed_checks |= TEST_DMA_PULL;
        return;
    }

    receive_sync(remote, local);
    assert(transfer.control == RMEM_UPDATED);
    _openenoc_assert_status.completed_checks |= TEST_RMEM;
    configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_LOCAL,
                   transfer.data, sizeof(transfer.data), true);
    send_sync(local, remote);
    wait_for_dma_event();
    for (unsigned word = 0; word < REGION_WORDS; ++word) {
        assert(transfer.data[word] == pattern(word));
        transfer.data[word] = ~pattern(word);
    }
    _openenoc_assert_status.completed_checks |= TEST_DMA_PUSH;

    receive_sync(remote, local);
    configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_REMOTE,
                   transfer.data, sizeof(transfer.data), true);
    send_sync(local, remote);
}

int main(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    const unsigned local = FABRIC_LOCAL_ENDPOINT;
    unsigned domain = fabric_domain[local];
    openenoc_endpoint_config_t config = {
        .receive_mode = OPENENOC_ENDPOINT_RECEIVE_FILTERED,
        .rmem_timeout_cycles = 16000U,
        .dma_timeout_cycles = 32000U,
        .dma_max_fragment_size_bytes = FRAGMENT_BYTES,
    };
    for (unsigned octet = 0; octet < sizeof(config.mac_address.octet); ++octet) {
        config.mac_address.octet[octet] = fabric_mac[local][octet];
    }
    result = openenoc_endpoint_set_config(endpoint, &config);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    if (local == fabric_controller[domain]) {
        configure_switch(domain);
    } else {
        openenoc_switch_status_t switch_result __attribute__((unused)) =
            openenoc_switch_init(&csr->switch_interface);
        assert(switch_result == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    }

    if (local == TEST_INITIATOR || local == TEST_RESPONDER) {
        test_transfers(local, local == TEST_INITIATOR ? TEST_RESPONDER : TEST_INITIATOR);
    }
    _openenoc_assert_status.status = OPENENOC_ASSERT_STATUS_PASSED;
    return 0;
}
