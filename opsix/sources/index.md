# Korg opsix: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | opsix / opsix SE / opsix module Owner's Manual | E6, 10/2023 | [korg.com, opsix downloads](https://www.korg.com/us/support/download/product/0/874/) | MIDI chart, CCs, sync |
| D2 | opsix Property Exchange MIDI Implementation | v1.0, 9 Sep 2025 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5488/) | MIDI-CI messages, identity |
| D3 | opsix Property Exchange Resource List | v1.0, 9 Sep 2025 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5489/) | PE resources |
| D4 | Korg System Updater Owner's Manual | E4 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5389/) | the USB network, ports 50000/50001, the USB Network setting |
| D5 | Korg USB Boot Utility Owner's Manual | E4 | [korg.com](https://www.korg.com/us/support/download/manual/0/874/5390/) | USB Boot Mode, the BCM2710 boot driver |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | opsix OS 3.1.2 update (`opsix_system_update_3_1_2.zip`) | 25,992,169 | `f7f08c9e7ee0595905cc9d9f2585c41dc8c6667ace4ef9bd398393ab5b92da52` | Korg: [storage.korg.com](https://storage.korg.com/korgms/KorgSystemUpdater/opsix_system_update_3_1_2.zip), as listed in the System Updater's product list |
| B2 | its `Operator6` (the synth program) | 19,236,240 | `f4805f03f9ee773270bfc8ec2046edc40d2d68441b5c1fc190c6d7399b89274d` | inside B1 |
| B3 | its `Operator6_KeyScannerFirmware.bin` | 18,776 | `057c402710b10118b4f1f798b5d9a8271628ef8e6ca4da100e305ca74717c559` | inside B1 |
| B4 | its `Operator6_Panel0Firmware.bin` | 62,280 | `347d6afc111e0789fbe3400fe0480eeb0a0071b7520e9013fc9dc1696712e649` | inside B1 |
| B5 | its `Operator6_Panel1Firmware.bin` | 19,568 | `35188324fffb63b07d7732fb48571af1e5fee21976cce323ad2a65812f832412` | inside B1 |
| B6 | Korg System Updater 1.1.0, macOS | 12,710,068 | `43cc66b1cd4f9a7fd43e2b4bd7a90f23d1a22747cf61339386f639f11c31f67f` | [korg.com](https://www.korg.com/us/support/download/software/0/874/5131/) |
| B7 | opsix Sound Librarian 1.3.0, macOS | 40,157,833 | `08df951a249864b995248e104f2bc2103b73afa70a786b268b13567ac295fc18` | [korg.com](https://www.korg.com/us/support/download/software/0/874/4704/) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 | `Operator6` (AArch64, built in) and the three MCU images (ARM Cortex-M, raw binary at `0x08000000`) |
| T2 | Python [protobuf](https://github.com/protocolbuffers/protobuf) | rebuilding and checking the embedded `.proto` descriptors; decoding the sound files |
| T3 | macOS `pkgutil --expand-full` | unpacking the updater and librarian packages without installing them |

## Prior art

| ID | Project | Relevance |
|---|---|---|
| R1 | [korginc/wavestate_OSS](https://github.com/korginc/wavestate_OSS/tree/opsix), branch `opsix` | Korg's open-source list for the opsix: the Yocto package set (avahi, dropbear, openssh, rpcz, zeromq 4.1.4, protobuf …) and patches; no kernel or device tree |
| R2 | [thesamet/rpcz](https://github.com/thesamet/rpcz) | the RPC library the API is built on (request header, status codes) |
| R3 | [zeromq/libzmq](https://github.com/zeromq/libzmq) | the transport (4.1.4 in the program) |
| R4 | [peterswimm/korg-cm3-research](https://github.com/peterswimm/korg-cm3-research) | notes and tools for custom firmware on the CM3-based wavestate and opsix, from the update files: the update zip (md5 only, no signature), the overlay, the USB gadget, rpcz over ZeroMQ with Bonjour `_korg-synth._tcp`, a Python client, and the USB Boot Mode recovery path. No Korg files in the repo |
| R5 | [dukesrg/op6read](https://github.com/dukesrg/op6read) | an opsix patch reader; its author calls the format reverse-engineered and not complete |

[peterswimm/korg-cm3-research](https://github.com/peterswimm/korg-cm3-research) (October 2026) is the one other public study of the opsix's update files and network API found; it names the update format, the transport, the Bonjour type and some of the services, but not the power-on keys. Neither [altstrument](https://altstrument.org/) nor [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#korg) lists the opsix (searched 28 Dec 2026).
