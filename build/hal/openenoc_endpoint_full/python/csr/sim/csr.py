


"""
Python Wrapper for the csr register model

This code was generated from the PeakRDL-python package version 3.1.2

"""





from typing import Union

from ..sim_lib.register import Register, MemoryRegister
from ..sim_lib.memory import Memory
from ..sim_lib.simulator import MemoryEntry
from ..sim_lib.field import FieldDefinition, FieldType

from ..sim_lib.simulator import Simulator

class csr_simulator_cls(Simulator):

    def _build_registers(self) -> dict[int, Union[list[Union[MemoryRegister, Register]], Union[MemoryRegister, Register]]]:
        return {
            0 : 
    Register(width=32, full_inst_name='csr.test_reg', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='test_field', field_type=FieldType.READWRITE),
                                                ]),
            4 : 
    Register(width=32, full_inst_name='csr.regB', readable=True, writable=True,
                                         fields=[FieldDefinition(high=7, low=0, msb=7, lsb=0, inst_name='f0', field_type=FieldType.READWRITE),FieldDefinition(high=15, low=8, msb=15, lsb=8, inst_name='f1', field_type=FieldType.READWRITE),FieldDefinition(high=23, low=16, msb=23, lsb=16, inst_name='f2', field_type=FieldType.READWRITE),FieldDefinition(high=31, low=24, msb=31, lsb=24, inst_name='f3', field_type=FieldType.READWRITE),
                                                ]),
            2048 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.info', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='rmem_total_depth', field_type=FieldType.READONLY),FieldDefinition(high=42, low=32, msb=42, lsb=32, inst_name='num_of_peers', field_type=FieldType.READONLY),FieldDefinition(high=43, low=43, msb=43, lsb=43, inst_name='peer_dma_supported', field_type=FieldType.READONLY),FieldDefinition(high=44, low=44, msb=44, lsb=44, inst_name='non_oetp_dma_supported', field_type=FieldType.READONLY),FieldDefinition(high=45, low=45, msb=45, lsb=45, inst_name='direct_axis_supported', field_type=FieldType.READONLY),FieldDefinition(high=46, low=46, msb=46, lsb=46, inst_name='rmem_supported', field_type=FieldType.READONLY),FieldDefinition(high=47, low=47, msb=47, lsb=47, inst_name='irq_supported', field_type=FieldType.READONLY),FieldDefinition(high=63, low=48, msb=63, lsb=48, inst_name='max_dma_frame_size_bytes', field_type=FieldType.READONLY),
                                                ]),
            2080 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.conf.mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2088 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.conf.multicast_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2096 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.conf.non_oetp_control', readable=True, writable=True,
                                         fields=[FieldDefinition(high=1, low=0, msb=1, lsb=0, inst_name='receive_mode', field_type=FieldType.READWRITE),
                                                ]),
            2100 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.conf.rmem_timeout', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='cycles', field_type=FieldType.READWRITE),
                                                ]),
            2104 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.conf.dma_timeout', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='cycles', field_type=FieldType.READWRITE),
                                                ]),
            2108 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.conf.dma_max_fragment_size', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2112 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.source.data', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='tdata', field_type=FieldType.READWRITE),
                                                ]),
            2116 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.source.control', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='tvalid', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='tlast', field_type=FieldType.READWRITE),FieldDefinition(high=19, low=16, msb=19, lsb=16, inst_name='tkeep', field_type=FieldType.READWRITE),
                                                ]),
            2120 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.source.status', readable=True, writable=False,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='tready', field_type=FieldType.READONLY),
                                                ]),
            2128 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.sink.data', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='tdata', field_type=FieldType.READONLY),
                                                ]),
            2132 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.sink.control', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='tready', field_type=FieldType.READWRITE),
                                                ]),
            2136 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.axis_if.sink.status', readable=True, writable=False,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='tvalid', field_type=FieldType.READONLY),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='tlast', field_type=FieldType.READONLY),FieldDefinition(high=19, low=16, msb=19, lsb=16, inst_name='tkeep', field_type=FieldType.READONLY),
                                                ]),
            2144 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.tx.buffer_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2148 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.tx.frame_length', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2152 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.tx.command_status', readable=True, writable=True,
                                         fields=[FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_errors', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            2156 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.tx.transferred_length', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READONLY),
                                                ]),
            2160 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.rx.buffer_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2164 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.rx.buffer_capacity', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2168 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.rx.command_status', readable=True, writable=True,
                                         fields=[FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_errors', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=17, low=17, msb=17, lsb=17, inst_name='armed', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            2172 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.non_oetp_dma.rx.received_length', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READONLY),
                                                ]),
            2176 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.irq.control', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='global_enable', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='clear_errors', field_type=FieldType.READWRITE),
                                                ]),
            2180 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.irq.event_enable', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='peer_dma_complete', field_type=FieldType.READWRITE),FieldDefinition(high=1, low=1, msb=1, lsb=1, inst_name='non_oetp_dma_tx_complete', field_type=FieldType.READWRITE),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='non_oetp_dma_rx_complete', field_type=FieldType.READWRITE),FieldDefinition(high=3, low=3, msb=3, lsb=3, inst_name='non_oetp_direct_tx_complete', field_type=FieldType.READWRITE),FieldDefinition(high=4, low=4, msb=4, lsb=4, inst_name='non_oetp_direct_rx_available', field_type=FieldType.READWRITE),FieldDefinition(high=5, low=5, msb=5, lsb=5, inst_name='rmem_error', field_type=FieldType.READWRITE),
                                                ]),
            2184 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.irq.status', readable=True, writable=False,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='claim_pending', field_type=FieldType.READONLY),FieldDefinition(high=1, low=1, msb=1, lsb=1, inst_name='credit_full', field_type=FieldType.READONLY),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='overflow', field_type=FieldType.READONLY),FieldDefinition(high=3, low=3, msb=3, lsb=3, inst_name='invalid_complete', field_type=FieldType.READONLY),FieldDefinition(high=4, low=4, msb=4, lsb=4, inst_name='irq_asserted', field_type=FieldType.READONLY),FieldDefinition(high=15, low=8, msb=15, lsb=8, inst_name='fifo_level', field_type=FieldType.READONLY),FieldDefinition(high=23, low=16, msb=23, lsb=16, inst_name='reserved_count', field_type=FieldType.READONLY),
                                                ]),
            2188 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.irq.claim', readable=True, writable=False,
                                         fields=[FieldDefinition(high=10, low=0, msb=10, lsb=0, inst_name='peer_idx', field_type=FieldType.READONLY),FieldDefinition(high=14, low=11, msb=14, lsb=11, inst_name='source', field_type=FieldType.READONLY),FieldDefinition(high=30, low=15, msb=30, lsb=15, inst_name='seq', field_type=FieldType.READONLY),FieldDefinition(high=31, low=31, msb=31, lsb=31, inst_name='valid', field_type=FieldType.READONLY),
                                                ]),
            2192 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.irq.complete', readable=True, writable=True,
                                         fields=[FieldDefinition(high=10, low=0, msb=10, lsb=0, inst_name='peer_idx', field_type=FieldType.READWRITE),FieldDefinition(high=14, low=11, msb=14, lsb=11, inst_name='source', field_type=FieldType.READWRITE),FieldDefinition(high=30, low=15, msb=30, lsb=15, inst_name='seq', field_type=FieldType.READWRITE),FieldDefinition(high=31, low=31, msb=31, lsb=31, inst_name='valid', field_type=FieldType.READWRITE),
                                                ]),
            2304 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.peers.entry[0].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2312 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[0].rmem_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='offset', field_type=FieldType.READWRITE),
                                                ]),
            2316 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[0].local_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2320 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[0].remote_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2324 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[0].size', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2328 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[0].dma', readable=True, writable=True,
                                         fields=[FieldDefinition(high=1, low=0, msb=1, lsb=0, inst_name='mode', field_type=FieldType.READWRITE),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='irq_enable', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_error', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            2332 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.peers.entry[1].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2340 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[1].rmem_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='offset', field_type=FieldType.READWRITE),
                                                ]),
            2344 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[1].local_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2348 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[1].remote_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2352 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[1].size', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2356 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[1].dma', readable=True, writable=True,
                                         fields=[FieldDefinition(high=1, low=0, msb=1, lsb=0, inst_name='mode', field_type=FieldType.READWRITE),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='irq_enable', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_error', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            2360 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.peers.entry[2].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2368 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[2].rmem_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='offset', field_type=FieldType.READWRITE),
                                                ]),
            2372 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[2].local_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2376 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[2].remote_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2380 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[2].size', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2384 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[2].dma', readable=True, writable=True,
                                         fields=[FieldDefinition(high=1, low=0, msb=1, lsb=0, inst_name='mode', field_type=FieldType.READWRITE),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='irq_enable', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_error', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            2388 : 
    Register(width=64, full_inst_name='csr.endpoint_interface.peers.entry[3].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            2396 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[3].rmem_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='offset', field_type=FieldType.READWRITE),
                                                ]),
            2400 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[3].local_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2404 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[3].remote_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='base', field_type=FieldType.READWRITE),
                                                ]),
            2408 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[3].size', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bytes', field_type=FieldType.READWRITE),
                                                ]),
            2412 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.peers.entry[3].dma', readable=True, writable=True,
                                         fields=[FieldDefinition(high=1, low=0, msb=1, lsb=0, inst_name='mode', field_type=FieldType.READWRITE),FieldDefinition(high=2, low=2, msb=2, lsb=2, inst_name='irq_enable', field_type=FieldType.READWRITE),FieldDefinition(high=8, low=8, msb=8, lsb=8, inst_name='request', field_type=FieldType.READWRITE),FieldDefinition(high=9, low=9, msb=9, lsb=9, inst_name='clear_error', field_type=FieldType.READWRITE),FieldDefinition(high=16, low=16, msb=16, lsb=16, inst_name='idle', field_type=FieldType.READONLY),FieldDefinition(high=24, low=24, msb=24, lsb=24, inst_name='done', field_type=FieldType.READONLY),FieldDefinition(high=25, low=25, msb=25, lsb=25, inst_name='error', field_type=FieldType.READONLY),FieldDefinition(high=31, low=28, msb=31, lsb=28, inst_name='error_code', field_type=FieldType.READONLY),
                                                ]),
            3072 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[0]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3076 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[1]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3080 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[2]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3084 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[3]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3088 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[4]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3092 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[5]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3096 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[6]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3100 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[7]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3104 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[8]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3108 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[9]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3112 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[10]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3116 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[11]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3120 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[12]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3124 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[13]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3128 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[14]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3132 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[15]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3136 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[16]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3140 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[17]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3144 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[18]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3148 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[19]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3152 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[20]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3156 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[21]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3160 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[22]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3164 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[23]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3168 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[24]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3172 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[25]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3176 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[26]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3180 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[27]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3184 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[28]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3188 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[29]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3192 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[30]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3196 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[31]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3200 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[32]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3204 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[33]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3208 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[34]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3212 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[35]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3216 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[36]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3220 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[37]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3224 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[38]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3228 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[39]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3232 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[40]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3236 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[41]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3240 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[42]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3244 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[43]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3248 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[44]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3252 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[45]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3256 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[46]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3260 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[47]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3264 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[48]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3268 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[49]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3272 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[50]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3276 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[51]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3280 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[52]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3284 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[53]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3288 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[54]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3292 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[55]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3296 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[56]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3300 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[57]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3304 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[58]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3308 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[59]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3312 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[60]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3316 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[61]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3320 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[62]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3324 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[63]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3328 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[64]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3332 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[65]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3336 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[66]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3340 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[67]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3344 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[68]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3348 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[69]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3352 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[70]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3356 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[71]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3360 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[72]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3364 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[73]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3368 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[74]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3372 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[75]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3376 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[76]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3380 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[77]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3384 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[78]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3388 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[79]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3392 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[80]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3396 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[81]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3400 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[82]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3404 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[83]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3408 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[84]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3412 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[85]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3416 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[86]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3420 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[87]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3424 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[88]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3428 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[89]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3432 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[90]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3436 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[91]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3440 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[92]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3444 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[93]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3448 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[94]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3452 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[95]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3456 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[96]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3460 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[97]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3464 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[98]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3468 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[99]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3472 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[100]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3476 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[101]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3480 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[102]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3484 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[103]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3488 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[104]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3492 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[105]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3496 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[106]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3500 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[107]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3504 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[108]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3508 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[109]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3512 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[110]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3516 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[111]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3520 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[112]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3524 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[113]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3528 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[114]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3532 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[115]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3536 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[116]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3540 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[117]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3544 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[118]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3548 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[119]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3552 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[120]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3556 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[121]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3560 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[122]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3564 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[123]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3568 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[124]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3572 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[125]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3576 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[126]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3580 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[127]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3584 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[128]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3588 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[129]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3592 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[130]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3596 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[131]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3600 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[132]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3604 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[133]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3608 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[134]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3612 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[135]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3616 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[136]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3620 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[137]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3624 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[138]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3628 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[139]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3632 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[140]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3636 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[141]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3640 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[142]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3644 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[143]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3648 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[144]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3652 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[145]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3656 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[146]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3660 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[147]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3664 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[148]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3668 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[149]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3672 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[150]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3676 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[151]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3680 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[152]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3684 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[153]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3688 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[154]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3692 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[155]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3696 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[156]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3700 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[157]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3704 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[158]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3708 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[159]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3712 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[160]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3716 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[161]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3720 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[162]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3724 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[163]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3728 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[164]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3732 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[165]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3736 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[166]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3740 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[167]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3744 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[168]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3748 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[169]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3752 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[170]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3756 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[171]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3760 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[172]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3764 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[173]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3768 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[174]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3772 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[175]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3776 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[176]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3780 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[177]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3784 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[178]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3788 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[179]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3792 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[180]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3796 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[181]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3800 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[182]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3804 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[183]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3808 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[184]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3812 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[185]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3816 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[186]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3820 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[187]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3824 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[188]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3828 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[189]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3832 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[190]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3836 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[191]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3840 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[192]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3844 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[193]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3848 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[194]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3852 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[195]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3856 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[196]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3860 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[197]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3864 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[198]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3868 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[199]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3872 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[200]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3876 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[201]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3880 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[202]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3884 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[203]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3888 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[204]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3892 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[205]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3896 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[206]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3900 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[207]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3904 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[208]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3908 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[209]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3912 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[210]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3916 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[211]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3920 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[212]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3924 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[213]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3928 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[214]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3932 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[215]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3936 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[216]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3940 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[217]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3944 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[218]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3948 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[219]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3952 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[220]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3956 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[221]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3960 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[222]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3964 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[223]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3968 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[224]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3972 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[225]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3976 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[226]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3980 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[227]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3984 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[228]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3988 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[229]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3992 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[230]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            3996 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[231]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4000 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[232]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4004 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[233]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4008 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[234]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4012 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[235]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4016 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[236]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4020 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[237]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4024 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[238]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4028 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[239]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4032 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[240]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4036 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[241]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4040 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[242]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4044 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[243]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4048 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[244]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4052 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[245]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4056 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[246]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4060 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[247]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4064 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[248]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4068 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[249]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4072 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[250]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4076 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[251]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4080 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[252]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4084 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[253]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4088 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[254]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4092 : 
    Register(width=32, full_inst_name='csr.endpoint_interface.rmem.word[255]', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='data', field_type=FieldType.READWRITE),
                                                ]),
            4096 : 
    Register(width=32, full_inst_name='csr.switch_interface.info', readable=True, writable=False,
                                         fields=[FieldDefinition(high=15, low=0, msb=15, lsb=0, inst_name='table_depth', field_type=FieldType.READONLY),FieldDefinition(high=21, low=16, msb=21, lsb=16, inst_name='num_of_interfaces', field_type=FieldType.READONLY),
                                                ]),
            4100 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_control', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='operation_mode', field_type=FieldType.READWRITE),FieldDefinition(high=7, low=7, msb=7, lsb=7, inst_name='pause_request', field_type=FieldType.READWRITE),FieldDefinition(high=15, low=15, msb=15, lsb=15, inst_name='pause_done', field_type=FieldType.READONLY),
                                                ]),
            4104 : 
    Register(width=32, full_inst_name='csr.switch_interface.default_forwarding', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6144 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[0].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6152 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[0].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6156 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[0].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6160 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[1].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6168 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[1].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6172 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[1].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6176 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[2].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6184 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[2].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6188 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[2].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6192 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[3].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6200 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[3].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6204 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[3].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6208 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[4].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6216 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[4].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6220 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[4].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6224 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[5].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6232 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[5].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6236 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[5].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6240 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[6].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6248 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[6].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6252 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[6].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6256 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[7].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6264 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[7].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6268 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[7].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6272 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[8].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6280 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[8].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6284 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[8].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6288 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[9].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6296 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[9].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6300 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[9].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6304 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[10].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6312 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[10].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6316 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[10].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6320 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[11].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6328 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[11].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6332 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[11].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6336 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[12].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6344 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[12].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6348 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[12].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6352 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[13].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6360 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[13].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6364 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[13].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6368 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[14].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6376 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[14].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6380 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[14].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6384 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[15].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6392 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[15].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6396 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[15].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6400 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[16].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6408 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[16].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6412 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[16].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6416 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[17].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6424 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[17].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6428 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[17].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6432 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[18].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6440 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[18].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6444 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[18].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6448 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[19].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6456 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[19].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6460 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[19].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6464 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[20].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6472 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[20].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6476 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[20].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6480 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[21].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6488 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[21].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6492 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[21].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6496 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[22].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6504 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[22].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6508 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[22].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6512 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[23].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6520 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[23].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6524 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[23].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6528 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[24].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6536 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[24].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6540 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[24].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6544 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[25].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6552 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[25].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6556 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[25].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6560 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[26].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6568 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[26].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6572 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[26].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6576 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[27].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6584 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[27].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6588 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[27].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6592 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[28].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6600 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[28].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6604 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[28].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6608 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[29].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6616 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[29].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6620 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[29].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6624 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[30].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6632 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[30].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6636 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[30].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6640 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[31].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6648 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[31].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6652 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[31].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6656 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[32].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6664 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[32].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6668 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[32].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6672 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[33].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6680 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[33].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6684 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[33].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6688 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[34].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6696 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[34].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6700 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[34].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6704 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[35].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6712 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[35].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6716 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[35].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6720 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[36].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6728 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[36].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6732 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[36].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6736 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[37].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6744 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[37].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6748 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[37].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6752 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[38].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6760 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[38].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6764 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[38].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6768 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[39].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6776 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[39].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6780 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[39].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6784 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[40].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6792 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[40].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6796 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[40].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6800 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[41].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6808 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[41].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6812 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[41].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6816 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[42].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6824 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[42].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6828 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[42].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6832 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[43].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6840 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[43].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6844 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[43].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6848 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[44].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6856 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[44].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6860 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[44].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6864 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[45].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6872 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[45].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6876 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[45].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6880 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[46].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6888 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[46].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6892 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[46].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6896 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[47].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6904 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[47].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6908 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[47].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6912 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[48].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6920 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[48].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6924 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[48].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6928 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[49].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6936 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[49].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6940 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[49].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6944 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[50].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6952 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[50].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6956 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[50].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6960 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[51].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6968 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[51].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6972 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[51].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6976 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[52].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            6984 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[52].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            6988 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[52].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            6992 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[53].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7000 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[53].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7004 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[53].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7008 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[54].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7016 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[54].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7020 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[54].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7024 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[55].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7032 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[55].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7036 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[55].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7040 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[56].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7048 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[56].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7052 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[56].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7056 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[57].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7064 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[57].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7068 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[57].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7072 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[58].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7080 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[58].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7084 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[58].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7088 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[59].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7096 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[59].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7100 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[59].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7104 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[60].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7112 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[60].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7116 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[60].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7120 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[61].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7128 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[61].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7132 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[61].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7136 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[62].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7144 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[62].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7148 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[62].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7152 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[63].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7160 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[63].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7164 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[63].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7168 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[64].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7176 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[64].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7180 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[64].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7184 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[65].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7192 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[65].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7196 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[65].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7200 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[66].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7208 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[66].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7212 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[66].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7216 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[67].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7224 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[67].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7228 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[67].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7232 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[68].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7240 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[68].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7244 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[68].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7248 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[69].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7256 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[69].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7260 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[69].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7264 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[70].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7272 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[70].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7276 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[70].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7280 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[71].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7288 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[71].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7292 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[71].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7296 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[72].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7304 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[72].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7308 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[72].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7312 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[73].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7320 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[73].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7324 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[73].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7328 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[74].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7336 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[74].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7340 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[74].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7344 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[75].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7352 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[75].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7356 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[75].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7360 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[76].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7368 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[76].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7372 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[76].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7376 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[77].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7384 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[77].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7388 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[77].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7392 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[78].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7400 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[78].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7404 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[78].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7408 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[79].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7416 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[79].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7420 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[79].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7424 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[80].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7432 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[80].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7436 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[80].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7440 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[81].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7448 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[81].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7452 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[81].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7456 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[82].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7464 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[82].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7468 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[82].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7472 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[83].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7480 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[83].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7484 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[83].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7488 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[84].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7496 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[84].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7500 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[84].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7504 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[85].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7512 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[85].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7516 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[85].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7520 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[86].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7528 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[86].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7532 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[86].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7536 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[87].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7544 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[87].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7548 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[87].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7552 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[88].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7560 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[88].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7564 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[88].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7568 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[89].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7576 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[89].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7580 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[89].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7584 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[90].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7592 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[90].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7596 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[90].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7600 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[91].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7608 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[91].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7612 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[91].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7616 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[92].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7624 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[92].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7628 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[92].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7632 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[93].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7640 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[93].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7644 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[93].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7648 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[94].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7656 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[94].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7660 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[94].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7664 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[95].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7672 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[95].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7676 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[95].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7680 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[96].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7688 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[96].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7692 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[96].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7696 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[97].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7704 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[97].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7708 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[97].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7712 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[98].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7720 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[98].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7724 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[98].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7728 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[99].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7736 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[99].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7740 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[99].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7744 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[100].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7752 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[100].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7756 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[100].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7760 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[101].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7768 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[101].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7772 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[101].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7776 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[102].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7784 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[102].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7788 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[102].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7792 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[103].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7800 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[103].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7804 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[103].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7808 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[104].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7816 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[104].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7820 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[104].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7824 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[105].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7832 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[105].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7836 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[105].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7840 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[106].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7848 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[106].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7852 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[106].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7856 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[107].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7864 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[107].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7868 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[107].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7872 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[108].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7880 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[108].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7884 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[108].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7888 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[109].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7896 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[109].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7900 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[109].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7904 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[110].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7912 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[110].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7916 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[110].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7920 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[111].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7928 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[111].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7932 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[111].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7936 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[112].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7944 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[112].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7948 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[112].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7952 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[113].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7960 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[113].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7964 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[113].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7968 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[114].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7976 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[114].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7980 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[114].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            7984 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[115].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            7992 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[115].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            7996 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[115].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8000 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[116].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8008 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[116].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8012 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[116].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8016 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[117].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8024 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[117].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8028 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[117].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8032 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[118].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8040 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[118].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8044 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[118].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8048 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[119].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8056 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[119].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8060 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[119].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8064 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[120].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8072 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[120].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8076 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[120].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8080 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[121].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8088 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[121].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8092 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[121].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8096 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[122].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8104 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[122].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8108 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[122].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8112 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[123].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8120 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[123].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8124 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[123].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8128 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[124].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8136 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[124].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8140 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[124].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8144 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[125].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8152 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[125].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8156 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[125].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8160 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[126].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8168 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[126].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8172 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[126].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
            8176 : 
    Register(width=64, full_inst_name='csr.switch_interface.forwarding_table.entry[127].mac_address', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='lo_word', field_type=FieldType.READWRITE),FieldDefinition(high=47, low=32, msb=47, lsb=32, inst_name='hi_word', field_type=FieldType.READWRITE),
                                                ]),
            8184 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[127].iface', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='bitmap', field_type=FieldType.READWRITE),
                                                ]),
            8188 : 
    Register(width=32, full_inst_name='csr.switch_interface.forwarding_table.entry[127].conf', readable=True, writable=True,
                                         fields=[FieldDefinition(high=0, low=0, msb=0, lsb=0, inst_name='enabled', field_type=FieldType.READWRITE),
                                                ]),
        }

    def _build_memories(self) -> list[MemoryEntry]:
        return [
        ]

if __name__ == '__main__':
    pass
