# iConnectivity mio4 and iConnectMIDI4+: documented MIDI implementation

What the maker documents, restated in our own words. What one mio4 and one iConnectMIDI4+ did is under
"Where the unit differs from the documents".

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | iConnectivity, *Common System Exclusive Commands*, Rev. 27 (Nov 2026; Rev. 21 of 2017 also read) | the message format and every command |
| R2 | iConnectivity, *mio4 Owner's Manual* v1.1 (2016) | ports, routing, filters, the power button |
| R3 | iConnectivity, *iConnectMIDI4+ manual* (Aug 2016) | ports, default routing, the power button |
| R4 | iConnectivity's open-source config app, [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) (GPLv3) | how the app uses the commands |

Details and links in [sources.md](https://wiki.jamtronix.com/iconnectivity/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Header | `F0 00 01 73 7E`: iConnectivity's manufacturer ID, then the message class `7E` | documented (R1) |
| C2 | Body | device ID (7 bytes: 2-byte product ID, 5-byte serial number), transaction ID (2), command (2), data length (2), data, checksum (1); then `F7` | documented (R1) |
| C3 | Numbers | big-endian, 7 bits per byte (a 14-bit field is two bytes, high 7 bits first) | documented (R1) |
| C4 | Wildcards | product ID 0 and/or serial 0 address all devices, all of one product, or all with one serial | documented (R1) |
| C5 | Command word | bits 0–9 the command ID; bit 13 set = Query/Write, clear = Answer/Read; bits 10–12 reserved. So a query or a write is sent with `0x2000` added to the command ID (`40 01` for GetDevice) | documented (R1) |
| C6 | Transaction ID | echoed in the reply; the host may use it or leave it 0 | documented (R1) |
| C7 | Checksum | the 2s complement of the sum of the body bytes, kept to 7 bits | documented (R1) |
| C8 | Product IDs | mio4 = 10, iConnectMIDI4+ = 6; products newer than these use the TNG protocol instead | documented (R1) |
| C9 | First message | GetDevice first: its answer gives the protocol version, the current operating mode and the largest data length the device accepts | documented (R1) |

## Messages

The command families, in outline; the reference gives every byte (R1).

### Device commands

| ID | Command | What it does | Tag |
|---|---|---|---|
| D1 | `0x01` GetDevice / `0x02` RetDevice | discovery; the answer carries the protocol version, **operating mode (1 application, 2 boot loader, 3 test mode)** and the maximum data length | documented |
| D2 | `0x03` / `0x04` command list | the command IDs this device supports | documented |
| D3 | `0x05`–`0x08` info list and info | names and other text fields (device name, firmware version, ...), some writable | documented |
| D4 | `0x09` / `0x0A` reset list | the reset IDs supported: 1 = restart into application, 2 = restart into boot loader | documented |
| D5 | `0x0B` / `0x0C` save/restore list | 1 = save the current settings to flash, 2 = restore the saved settings (resets the device), 3 = **restore factory defaults** (erases the saved settings and resets) | documented |
| D6 | `0x0D` / `0x0E` Ethernet port info | the network settings | documented |
| D7 | `0x0F` ACK | the answer to a write, with an error code | documented |
| D8 | `0x10` Reset | restart, with a reset ID (D4); ACK first, then about a second later the restart | documented |
| D9 | `0x11` SaveRestore | carry out a D5 operation | documented |
| D10 | `0x12`–`0x15` gizmos | other devices connected to this one | documented |
| D11 | `0x16` / `0x17` device mode | SysEx handling mode (network or chain) and a per-port SysEx forwarding map, where supported | documented |
| D12 | `0x18` / `0x19` user data | a small user data store, where supported | documented |

### MIDI commands

| ID | Command | What it does | Tag |
|---|---|---|---|
| M1 | `0x20` / `0x21` MIDI info | port counts and global flags (running status on the DIN outputs; routing between the ports of one multi-port USB device) | documented |
| M2 | `0x22` / `0x23` port info | per port: name, input and output enable | documented |
| M3 | `0x24` / `0x25` port filter | per port, input or output: system-message bits, per-channel message-type bits, up to 8 controller filters. **One bit covers all of `F8`–`FD`**, so clock cannot be filtered apart from Start/Stop/Continue | documented |
| M4 | `0x26` / `0x27` port remap | per port, in or out: channel and controller remapping | documented |
| M5 | `0x28` / `0x29` port route | per input port, a bitmap of the output ports it feeds | documented |
| M6 | `0x2A` / `0x2B` port detail | per port type: USB, host-port reservations, network session details | documented |
| M7 | `0x2C` / `0x2D` network connection detail | who is connected to each network MIDI session | documented |
| M8 | `0x2E` / `0x2F` USB host device detail | what is plugged into the host jack | documented |
| M9 | `0x70` / `0x71` MIDI monitor | activity per port | documented |
| M10 | `0x7E` / `0x7F` network connection parameters | where supported | documented |

The reference also defines audio, mixer, automation, snapshot and hardware-interface commands for other products;
which ones these two answer is reported by the command list (D2).

### MIDI passed through

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Routing | any input port to any set of output ports; merges and fan-out; processing per port as above | documented (R2, R3) |
| P2 | Factory routing, mio4 | everything to everything | documented (R2) |
| P3 | Factory routing, iConnectMIDI4+ | each DIN in to the other three DIN outs and the same-numbered USB device jack; ports 1–4 of each USB device jack to DIN 1–4; the host ports to all four DIN outs | documented (R3) |
| P4 | Default filter | Active Sensing filtered | documented (R2, R3) |
| P5 | Clock | passed like any other message; neither manual describes generating or regenerating clock | documented (R2, R3) |

## Where the unit differs from the documents

| ID | Unit | Behaviour | Tag |
|---|---|---|---|
| W1 | both | the protocol works over a network MIDI session, so no USB lead is needed to configure either | measured 5 and 11 Dec 2026 |
| W2 | both | a write sent without the `0x2000` flag (C5) is ignored with no reply or error | measured 13 and 17 Dec 2026 |
| W3 | mio4 | supported commands include `0x05`, `0x07`, `0x09`, `0x0B`, `0x0D`, `0x10`–`0x12`, `0x14`, `0x16`, `0x18`, `0x20`–`0x2E`, `0x70` and `0x7E`; reset IDs 1 and 2; save/restore IDs 1–3 | measured 17 Dec 2026 |
| W4 | mio4 | Reset (ID 1) is acknowledged, then every network session is gone for about 5 s and the saved routes come back. As a device on another unit's USB host jack it came back on the same host ports after a restart, and MIDI flowed again about 18 s after it | measured 17 Dec 2026; measured 23 Dec 2026 (host ports) |
| W5 | iConnectMIDI4+ | Reset is not acknowledged, but the unit does restart (about 9 s off the network) | measured 23 Dec 2026 |
| W6 | mio4 | a newly opened network session passes no MIDI until about four clock synchronisations have completed (31 s at one every 10 s), so a client should open with a quick burst of them | measured 11 Dec 2026 |
| W7 | iConnectMIDI4+ | a network session stayed occupied by a computer that had stopped using it, for as long as that computer's MIDI driver held on | measured 10 Dec 2026 |
| W8 | mio4 | a DIN input that received a SysEx without its `F7` passed nothing more, including later messages starting with `F0`. A power cycle or Reset (W4) cleared it; the unit still answered SysEx on a network session with its routes intact. A whole SysEx of 2.2 KB passed 40 times of 40 on a DIN input, also with clock and notes interleaved: complete messages don't stall it | measured 17 Dec 2026; measured 20 Dec 2026 (no stall) |
| W9 | mio4 | a message sent **into** a network session is cut above about 1,460 bytes: 1,440 passed, 1,500 did not, and after some of 2,000 bytes the session accepted nothing more until a Reset sent on another session. 63,541 bytes passed in the other direction. Keep a message under 1,400 bytes; the likely cause is that only the first IP fragment is taken (inferred). Measured on one session, towards a USB-hosted device; not tried with segmented SysEx or on the iConnectMIDI4+ | measured 26 Dec 2026 |
| W10 | mio4 | as a device on another unit's USB host jack (here an iConnectMIDI4+), its device jack 1 shows as USB ID `2321:0007` with 16 MIDI ins and 16 outs; its USB ports 5 to 8 are its DIN 1 to 4, one to one, adding 0.2 to 0.4 ms there and back | measured 23 Dec 2026 |
| W11 | mio and iConnectMIDI units with Ethernet (models not named) | network MIDI departs from RFC 6295 and Apple's specification: the RTP header's M bit is sent and expected as 0; the host must bind two consecutive UDP ports; after the host's first three clock synchronisations the unit starts two of its own and passes MIDI only once they are done | reported ([Drumfix/mio-rtpdriver](https://github.com/Drumfix/mio-rtpdriver)) |

### Port numbers

The port ID used by the route, filter and name commands, read from the units:

| ID | Ports | mio4 (48) | iConnectMIDI4+ (64) | Tag |
|---|---|---|---|---|
| N1 | DIN 1–4 | 1–4 | 1–4 | measured 11 and 13 Dec 2026 |
| N2 | USB device jacks, 16 each | 5–20 (jack 1), 21–36 (jack 2) | 5–52 (jack 3 starts at 37) | measured 11 and 13 Dec 2026; inferred (the jacks between) |
| N3 | USB host, 8 | 37–44 | 53–60 | measured 11 and 13 Dec 2026 |
| N4 | network sessions 1–4 | 45–48 | 61–64 | measured 11 and 13 Dec 2026 |
