/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#include <assert.h>

#include "memory_map.h"
#include "openenoc_endpoint.h"
#include "openenoc_switch.h"
#include "single_switch.h"

#define POLL_LIMIT 4096U
#define PEER_INDEX 0U
#define REGION_WORDS 3U
#define SYNC_FRAME_BYTES 64U
#define TEST_SWITCH UINT32_C(1)
#define TEST_RMEM UINT32_C(2)
#define TEST_DMA_PUSH UINT32_C(4)
#define TEST_DMA_PULL UINT32_C(8)
#define RMEM_INITIAL UINT32_C(0x1234abcd)
#define RMEM_UPDATED UINT32_C(0xcafe4321)

static volatile csr_t *const csr = (volatile csr_t *)(uintptr_t)CSR_BASE_ADDR;
static volatile csr__endpoint_interface_t *const endpoint =
    &((volatile csr_t *)(uintptr_t)CSR_BASE_ADDR)->endpoint_interface;

/* The two processors boot the same image and have independent memories. */
static volatile uint32_t control_word;
static volatile uint32_t transfer_words[REGION_WORDS];
static const uint32_t payload[REGION_WORDS] = {0xa13e7f02U, 0x348d52c1U, 0x6c9b0d45U};

static void wait_for_switch_pause(bool paused) {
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

static void configure_switch(void) {
    openenoc_switch_status_t result __attribute__((unused));
    volatile csr__switch_interface_t *sw = &csr->switch_interface;
    openenoc_switch_info_t info;

    result = openenoc_switch_get_info(sw, &info);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(info.interface_count == fabric_port_count[0] && info.table_depth == fabric_depth[0]);
    result = openenoc_switch_request_pause(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_switch_pause(true);
    result = openenoc_switch_set_operation_mode(sw, OPENENOC_SWITCH_MANAGED);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_set_default_forwarding(sw, 0);
    assert(result == OPENENOC_SWITCH_STATUS_OK);

    for (uint16_t port = 0; port < fabric_port_count[0]; ++port) {
        openenoc_switch_table_entry_t entry = {
            .interface_bitmap = UINT32_C(1) << port,
            .enabled = true,
        };
        openenoc_switch_table_entry_t actual;
        for (unsigned octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
            entry.mac_address.octet[octet] = fabric_mac[port][octet];
        }
        result = openenoc_switch_table_set_entry(sw, port, &entry);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        result = openenoc_switch_table_get_entry(sw, port, &actual);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        assert(actual.enabled && actual.interface_bitmap == entry.interface_bitmap);
        for (unsigned octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
            assert(actual.mac_address.octet[octet] == entry.mac_address.octet[octet]);
        }
    }
    result = openenoc_switch_resume(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_switch_pause(false);
    _openenoc_assert_status.completed_checks |= TEST_SWITCH;
}

static void configure_peer(unsigned remote_port, openenoc_endpoint_peer_mode_t mode,
                           volatile uint32_t *region, uint32_t size_bytes, bool irq_enable) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint32_t address = (uint32_t)(uintptr_t)region;
    openenoc_endpoint_peer_config_t peer = {
        .local_address = address,
        .remote_address = address,
        .size_bytes = size_bytes,
        .mode = mode,
        .irq_enable = irq_enable,
    };
    for (unsigned octet = 0; octet < sizeof(peer.mac_address.octet); ++octet) {
        peer.mac_address.octet[octet] = fabric_mac[remote_port][octet];
    }
    result = openenoc_endpoint_peer_set_config(endpoint, PEER_INDEX, &peer);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
}

static void clear_peer_error(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    result = openenoc_endpoint_peer_request_clear_error(endpoint, PEER_INDEX);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    for (unsigned poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_endpoint_peer_status_t status;
        result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
        assert(result == OPENENOC_ENDPOINT_STATUS_OK);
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
    openenoc_endpoint_peer_status_t status;

    result = openenoc_endpoint_rmem_get_region(endpoint, &region);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(region.word_count > 0U);

    // The remote processor can still be initializing its endpoint.
    uint32_t observed = 0;
    for (unsigned poll = 0; poll < 64; ++poll) {
        observed = region.words[0];
        result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
        assert(result == OPENENOC_ENDPOINT_STATUS_OK);
        if (observed == RMEM_INITIAL && !status.error) {
            break;
        }
        if (status.error) {
            clear_peer_error();
        }
    }
    assert(observed == RMEM_INITIAL && !status.error);
    region.words[0] = RMEM_UPDATED;
    observed = region.words[0];
    assert(observed == RMEM_UPDATED);
    result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(!status.error);
    _openenoc_assert_status.completed_checks |= TEST_RMEM;
}

static void send_sync(unsigned source, unsigned destination) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint8_t frame[SYNC_FRAME_BYTES] = {0};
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
    uint8_t frame[SYNC_FRAME_BYTES];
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

static void start_and_check_dma(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_peer_status_t status;

    result = openenoc_endpoint_peer_dma_request(endpoint, PEER_INDEX);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    wait_for_dma_event();
    result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(!status.request_pending && status.idle && status.done && !status.error);
}

int main(void) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_switch_status_t switch_status = openenoc_switch_init(&csr->switch_interface);
    assert(switch_status == OPENENOC_SWITCH_STATUS_OK ||
        switch_status == OPENENOC_SWITCH_STATUS_UNSUPPORTED);
    bool controller = switch_status == OPENENOC_SWITCH_STATUS_OK;
    unsigned local = controller ? fabric_controller[0] : 1U - fabric_controller[0];
    unsigned remote = 1U - local;
    openenoc_endpoint_config_t config = {
        .receive_mode = OPENENOC_ENDPOINT_RECEIVE_FILTERED,
        .rmem_timeout_cycles = 4096U,
        .dma_timeout_cycles = 4096U,
        .dma_max_fragment_size_bytes = sizeof(uint32_t),
    };
    for (unsigned octet = 0; octet < sizeof(config.mac_address.octet); ++octet) {
        config.mac_address.octet[octet] = fabric_mac[local][octet];
    }
    result = openenoc_endpoint_set_config(endpoint, &config);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    result = openenoc_endpoint_irq_set_event_enable(
        endpoint, OPENENOC_ENDPOINT_IRQ_SOURCE_PEER_DMA_COMPLETE, true);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);

    control_word = RMEM_INITIAL;
    configure_peer(remote, OPENENOC_ENDPOINT_PEER_TRANSPARENT_RMEM,
                   &control_word, sizeof(control_word), false);

    // Exchange sync frames after RMEM completes and before starting the DMA phase.
    if (controller) {
        configure_switch();
        test_remote_memory();
        for (unsigned word = 0; word < REGION_WORDS; ++word) {
            transfer_words[word] = payload[word];
        }
        configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_REMOTE,
                       transfer_words, sizeof(transfer_words), true);
        send_sync(local, remote);
        receive_sync(remote, local);
        start_and_check_dma();
        _openenoc_assert_status.completed_checks |= TEST_DMA_PUSH;
    } else {
        receive_sync(remote, local);
        assert(control_word == RMEM_UPDATED);
        _openenoc_assert_status.completed_checks |= TEST_RMEM;
        configure_peer(remote, OPENENOC_ENDPOINT_PEER_MIRROR_TO_LOCAL,
                       transfer_words, sizeof(transfer_words), true);
        send_sync(local, remote);
        wait_for_dma_event();
        for (unsigned word = 0; word < REGION_WORDS; ++word) {
            assert(transfer_words[word] == payload[word]);
            transfer_words[word] = 0U;
        }
        _openenoc_assert_status.completed_checks |= TEST_DMA_PUSH;
        start_and_check_dma();
        for (unsigned word = 0; word < REGION_WORDS; ++word) {
            assert(transfer_words[word] == payload[word]);
        }
        _openenoc_assert_status.completed_checks |= TEST_DMA_PULL;
    }
    _openenoc_assert_status.status = OPENENOC_ASSERT_STATUS_PASSED;
    return 0;
}
