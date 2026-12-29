/* SPDX-FileCopyrightText: 2026 Enio Kaljic
 * SPDX-License-Identifier: AGPL-3.0-or-later
 */

#include <assert.h>

#include "memory_map.h"
#include "openenoc_endpoint.h"
#include "openenoc_switch.h"
#include "ring.h"

#define PEER_INDEX 0U
#define POLL_LIMIT 30000U
#define REGION_WORDS 40U
#define FRAGMENT_BYTES 64U
#define FRAME_BYTES 64U
#define FIRST_STAGE 2U
#define UNICAST_TARGET FABRIC_D1
#define SOURCE FABRIC_MULTICAST_ROOT

static volatile csr__endpoint_interface_t *const endpoint =
    &((volatile csr_t *)(uintptr_t)CSR_BASE_ADDR)->endpoint_interface;
static volatile csr__switch_interface_t *const sw =
    &((volatile csr_t *)(uintptr_t)CSR_BASE_ADDR)->switch_interface;

/* DV writes the command between phases after all processors report completion. */
static volatile uint32_t ring_command __attribute__((section(".data.ring_command"))) = 0U;
static volatile uint32_t dma_buffer[REGION_WORDS];

static void wait_for_stage(uint32_t stage) {
    while (ring_command != stage) {
    }
}

static void wait_for_pause(bool paused) {
    openenoc_switch_status_t result __attribute__((unused));

    for (unsigned int poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_switch_forwarding_status_t status;
        result = openenoc_switch_get_status(sw, &status);
        assert(result == OPENENOC_SWITCH_STATUS_OK);
        if (status.pause_requested == paused && status.pause_done == paused) {
            return;
        }
    }
    assert(false);
}

static void set_entry(uint16_t index, const uint8_t mac[6], uint32_t bitmap) {
    openenoc_switch_status_t result __attribute__((unused));
    openenoc_switch_table_entry_t entry = {
        .interface_bitmap = bitmap,
        .enabled = true,
    };
    openenoc_switch_table_entry_t readback;

    for (unsigned int octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
        entry.mac_address.octet[octet] = mac[octet];
    }
    result = openenoc_switch_table_set_entry(sw, index, &entry);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_table_get_entry(sw, index, &readback);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(readback.enabled && readback.interface_bitmap == bitmap);
    for (unsigned int octet = 0; octet < sizeof(entry.mac_address.octet); ++octet) {
        assert(readback.mac_address.octet[octet] == mac[octet]);
    }
}

static void configure_switch(unsigned int domain, unsigned int policy) {
    openenoc_switch_status_t result __attribute__((unused));
    openenoc_switch_info_t info;
    openenoc_switch_operation_mode_t mode;
    uint32_t default_forwarding;

    result = openenoc_switch_get_info(sw, &info);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(info.interface_count == fabric_port_count[domain]);
    assert(info.table_depth == fabric_depth[domain]);
    result = openenoc_switch_request_pause(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(true);
    result = openenoc_switch_set_operation_mode(sw, OPENENOC_SWITCH_MANAGED);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    result = openenoc_switch_set_default_forwarding(sw, 0U);
    assert(result == OPENENOC_SWITCH_STATUS_OK);

    for (uint16_t id = 0; id < FABRIC_ENDPOINT_COUNT; ++id) {
        uint32_t port = UINT32_C(1) << fabric_route_port[policy][domain][id];
        set_entry(id, fabric_mac[id], port);
    }
    set_entry(FABRIC_ENDPOINT_COUNT, fabric_multicast_mac, fabric_multicast_ports[policy][domain]);

    result = openenoc_switch_get_operation_mode(sw, &mode);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(mode == OPENENOC_SWITCH_MANAGED);
    result = openenoc_switch_get_default_forwarding(sw, &default_forwarding);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    assert(default_forwarding == 0U);
    result = openenoc_switch_resume(sw);
    assert(result == OPENENOC_SWITCH_STATUS_OK);
    wait_for_pause(false);
}

static void configure_peer(const uint8_t mac[6], openenoc_endpoint_peer_mode_t mode) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint32_t address = (uint32_t)(uintptr_t)dma_buffer;
    openenoc_endpoint_peer_config_t peer = {
        .local_address = address,
        .remote_address = address,
        .size_bytes = sizeof(dma_buffer),
        .mode = mode,
        .irq_enable = true,
    };

    for (unsigned int octet = 0; octet < sizeof(peer.mac_address.octet); ++octet) {
        peer.mac_address.octet[octet] = mac[octet];
    }
    result = openenoc_endpoint_peer_set_config(endpoint, PEER_INDEX, &peer);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
}

static void wait_for_dma_event(void) {
    for (unsigned int poll = 0; poll < POLL_LIMIT; ++poll) {
        openenoc_endpoint_irq_claim_t claim;
        openenoc_endpoint_status_t result = openenoc_endpoint_irq_get_claim(endpoint, &claim);
        if (result == OPENENOC_ENDPOINT_STATUS_NOT_READY) {
            continue;
        }
        assert(result == OPENENOC_ENDPOINT_STATUS_OK);
        assert(claim.source == OPENENOC_ENDPOINT_IRQ_SOURCE_PEER_DMA_COMPLETE);
        assert(claim.peer_index == PEER_INDEX);
        result = openenoc_endpoint_irq_complete(endpoint);
        assert(result == OPENENOC_ENDPOINT_STATUS_OK);
        return;
    }
    assert(false);
}

static uint32_t pattern(uint32_t stage, unsigned int word) {
    return (UINT32_C(0xa13e7f02) + stage) ^ (word * UINT32_C(0x01010101));
}

static void transmit_dma(const uint8_t destination[6], uint32_t stage, uint32_t fragment_bytes) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_peer_status_t status;
    uint32_t effective_bytes;

    for (unsigned int word = 0; word < REGION_WORDS; ++word) {
        dma_buffer[word] = pattern(stage, word);
    }
    configure_peer(destination, OPENENOC_ENDPOINT_PEER_MIRROR_TO_REMOTE);
    result = openenoc_endpoint_set_dma_max_fragment_size(endpoint, fragment_bytes, &effective_bytes);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(effective_bytes == fragment_bytes);
    result = openenoc_endpoint_peer_dma_request(endpoint, PEER_INDEX);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    wait_for_dma_event();
    result = openenoc_endpoint_peer_get_status(endpoint, PEER_INDEX, &status);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    assert(status.idle && status.done && !status.request_pending && !status.error);
}

static void verify_received_dma(uint32_t stage __attribute__((unused))) {
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_irq_claim_t claim;

    wait_for_dma_event();
    for (unsigned int word = 0; word < REGION_WORDS; ++word) {
        assert(dma_buffer[word] == pattern(stage, word));
    }
    result = openenoc_endpoint_irq_get_claim(endpoint, &claim);
    assert(result == OPENENOC_ENDPOINT_STATUS_NOT_READY);
}

static void send_raw(const uint8_t destination[6]) {
    openenoc_endpoint_status_t result __attribute__((unused));
    uint8_t frame[FRAME_BYTES] = {0};

    for (unsigned int octet = 0; octet < sizeof(fabric_mac[0]); ++octet) {
        frame[octet] = destination[octet];
        frame[6U + octet] = fabric_mac[SOURCE][octet];
    }
    frame[12] = 0x08U;
    result = openenoc_endpoint_axis_send_stream(endpoint, frame, sizeof(frame));
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
}

int main(void) {
    const unsigned int local = FABRIC_LOCAL_ENDPOINT;
    const unsigned int domain = fabric_domain[local];
    const bool member = fabric_multicast_member[local] != 0U;
    const bool controller = local == fabric_controller[domain];
    const uint8_t unknown[6] = {0x02, 0x0e, 0x0c, 0xff, 0xff, 0xfe};
    const uint8_t broadcast[6] = {0xff, 0xff, 0xff, 0xff, 0xff, 0xff};
    openenoc_endpoint_status_t result __attribute__((unused));
    openenoc_endpoint_config_t config = {
        .receive_mode = OPENENOC_ENDPOINT_RECEIVE_FILTERED,
        .rmem_timeout_cycles = 16000U,
        .dma_timeout_cycles = 32000U,
        .dma_max_fragment_size_bytes = FRAGMENT_BYTES,
    };

    for (unsigned int octet = 0; octet < sizeof(config.mac_address.octet); ++octet) {
        config.mac_address.octet[octet] = fabric_mac[local][octet];
        if (member) {
            config.multicast_address.octet[octet] = fabric_multicast_mac[octet];
        }
    }
    result = openenoc_endpoint_set_config(endpoint, &config);
    assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    if (local == SOURCE || local == UNICAST_TARGET || member) {
        result = openenoc_endpoint_irq_set_event_enable(
            endpoint, OPENENOC_ENDPOINT_IRQ_SOURCE_PEER_DMA_COMPLETE, true);
        assert(result == OPENENOC_ENDPOINT_STATUS_OK);
    }
    if (local == UNICAST_TARGET || member) {
        configure_peer(fabric_mac[SOURCE], OPENENOC_ENDPOINT_PEER_MIRROR_TO_LOCAL);
    }

    _openenoc_assert_status.completed_checks = FIRST_STAGE - 1U;
    uint32_t stage = FIRST_STAGE;
    for (unsigned int policy = 0; policy < FABRIC_POLICY_COUNT; ++policy) {
        wait_for_stage(stage);
        if (controller) {
            configure_switch(domain, policy);
        }
        _openenoc_assert_status.completed_checks = stage++;

        wait_for_stage(stage);
        if (local == SOURCE) {
            transmit_dma(fabric_mac[UNICAST_TARGET], stage, FRAGMENT_BYTES);
        } else if (local == UNICAST_TARGET) {
            verify_received_dma(stage);
        }
        _openenoc_assert_status.completed_checks = stage++;

        wait_for_stage(stage);
        if (local == SOURCE) {
            // A multicast write has no reply to pace successive fragments.
            transmit_dma(fabric_multicast_mac, stage, sizeof(dma_buffer));
        } else if (member) {
            verify_received_dma(stage);
        }
        _openenoc_assert_status.completed_checks = stage++;

        wait_for_stage(stage);
        if (local == SOURCE) {
            send_raw(unknown);
            send_raw(broadcast);
        }
        _openenoc_assert_status.completed_checks = stage++;
    }
    _openenoc_assert_status.status = OPENENOC_ASSERT_STATUS_PASSED;
    return 0;
}
