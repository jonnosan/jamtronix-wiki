# iConnectivity mio4 and iConnectMIDI4+

Two MIDI routers from one maker, one protocol and one update method. This folder describes what they share once and
gives the per-model differences in tables.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | iConnectivity |
| I2 | Model(s) covered | **mio4** (product ID 10) and **iConnectMIDI4+** (product ID 6). Both speak iConnectivity's "Common System Exclusive Commands" (the older protocol); the later mio X-series speak a different one ("TNG") and are not covered |
| I3 | Firmware studied | **none read.** The two v2.2.1 update files (20 Jan 2021) were examined for their framing only; the payload is not decoded. The protocol comes from the maker's document (Rev. 27) and from the maker's own open-source config app, [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) |
| I4 | Units examined | none for this write-up |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the maker publishes the whole configuration protocol (routing, filters, remaps, names, reset, save/restore), restated in outline | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the update protocol's data command (`0x3FF`), from the maker's update files and app source; test mode named but undescribed | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | ports and power from the manuals; no CPU identified, no memory map | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update file format (framing) and the boot-loader entry by button and by SysEx | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | one stored setup in flash, reached only through the protocol; nothing decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | the power button and LED states; everything else is the protocol (no screen); a script can do everything the app can | [menu-map.md](menu-map.md) |

## What differs between the models

| ID | Item | mio4 | iConnectMIDI4+ |
|---|---|---|---|
| V1 | Product ID (PID) in the protocol | `0x000A` (10) | `0x0006` (6) |
| V2 | USB device jacks (USB-B) | 2, 16 ports each | 3, 16 ports each; also iOS audio pass-through |
| V3 | MIDI ports in total | 48 | 64 (4 DIN + 48 device-jack + 8 host + 4 network) |
| V4 | Power | USB bus power from device jack 2, or an optional 9 V adapter | its 12 V / 3 A adapter only |
| V5 | Jack the updater asks for | USB device jack 2 | USB device jack 3 |
| V6 | v2.2.1 update file | 401,089 bytes, 4,481 SysEx messages | 472,065 bytes, 5,258 SysEx messages |

Tags: V1 documented; V2–V4 documented (the manuals); V5 documented (maker's source, the app's update dialog); V6 code
(the maker's update files).

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The whole configuration protocol is public**: header `F0 00 01 73 7E`, then a 7-byte device ID (product ID + serial), transaction ID, a command word whose bit 13 is Query/Write, a length, data and a checksum. Everything the config app does is in it | documented |
| F2 | **A test mode exists**: the device reports its operating mode as 1 = application, 2 = boot loader, **3 = test mode**. Nothing published says what test mode does or how it is entered | documented |
| F3 | **The firmware update is ordinary protocol traffic**: one command, ID `0x3FF` with the Write flag, that the command reference does not list, carried in a Standard MIDI File, sent one message per acknowledgement after a reset into the boot loader | code (the maker's update files); documented (maker's source) |
| F4 | The update file carries an MD5 of its SysEx in a sequencer-specific meta event, and a text event naming the model, version and date | code (the maker's update files); documented (maker's source) |
| F5 | The update payload uses 112 of the 128 possible 7-bit values, very unevenly, so it is not the flat spread of packed random or enciphered data; its encoding is not decoded | inferred (from the files) |
| F6 | Third-party tools speak the protocol: [dehnhardt/iconnconfig](https://github.com/dehnhardt/iconnconfig) (Linux/Windows, tested with the mio4) and [iconnectivity-js](https://npmjs.com/package/iconnectivity-js) (Web MIDI) | reported |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# iConnectivity mio4 and iConnectMIDI4+: documented MIDI implementation

What the maker documents, restated in our own words. No unit was examined, so nothing here is marked as differing
from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | iConnectivity, *Common System Exclusive Commands*, Rev. 27 (Nov 2026; Rev. 21 of 2017 also read) | the message format and every command |
| R2 | iConnectivity, *mio4 Owner's Manual* v1.1 (2016) | ports, routing, filters, the power button |
| R3 | iConnectivity, *iConnectMIDI4+ manual* (Aug 2016) | ports, default routing, the power button |
| R4 | iConnectivity's open-source config app, [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) (GPLv3) | how the app uses the commands |

Details and links in [sources.md](sources.md).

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

Nothing examined on a unit for this write-up.


# iConnectivity mio4 and iConnectMIDI4+: undocumented MIDI

**No firmware has been read**, so nothing here comes from the code running on the unit. What is here comes from the
maker's own update files and its open-source config app.

## Summary

- **The update command** `0x3FF` (Write) carries the firmware in the boot loader; the command reference does not
  list it (code, the maker's update files).
- **Test mode** (operating mode 3) is named in the reference and in the app's source, but nothing says what it does
  or how to enter it (documented). The documented reset IDs are 1 (application) and 2 (boot loader) only; the app
  passes its boot-mode values (application 1, boot loader 2, test 3) as the reset ID, so a Reset with ID 3 is the
  obvious thing to try (inferred; untried).
- Against the usual targets: **test mode**: named, not described; **screen read**: none (no screen; the MIDI monitor,
  `0x70`, reports port activity); **button press**: none known; not needed, since every setting is reachable by
  documented commands.

## Messages

### The update data command

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Header | `F0 00 01 73 7E`, product ID (`00 0A` mio4, `00 06` iConnectMIDI4+), serial `00 00 00 00 00` (the wildcard), transaction ID `00 00` | code (the maker's update files) |
| U2 | Command word | `47 7F` = `0x23FF`: the Write flag (bit 13) and command ID **`0x3FF`** | code (the maker's update files) |
| U3 | Data length | mostly 70 bytes; a few messages of 6, 8, 10 and one of 14 | code (the maker's update files) |
| U4 | Checksum | as for every documented command; it checks in every message of both files | code (the maker's update files) |
| U5 | Pacing | the app sends one message, waits for an ACK with error code 0, then sends the next | documented (maker's source) |
| U6 | Payload | not decoded (see [boot-and-firmware.md](boot-and-firmware.md)) | — |

## How it was found

By parsing the two v2.2.1 update files (every SysEx message's header, command, length and checksum) and reading the
update dialog in [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig)
(`iConfig/FirmwareRelated/FirmwareUpgradeDialog.cpp`, and `GeneSysLib/Device/BootMode.h` for the mode values).
Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | What test mode does, and whether a Reset with ID 3 (or a SetDevice-style write) enters it; whether the command list (`0x03`) in test mode differs |
| Q2 | The update payload's encoding (packing, compression, scrambling) and the processor it is for |
| Q3 | Does the boot loader answer GetDevice and the command list, and does it accept anything besides `0x3FF`? |
| Q4 | Commands a device lists in its command list that the reference does not define |


# iConnectivity mio4 and iConnectMIDI4+: hardware

From the owner's manuals only. No processor has been identified: no teardown, service document or regulatory
internal photo was found.

## Specifications

| ID | Item | mio4 | iConnectMIDI4+ | Tag |
|---|---|---|---|---|
| H1 | DIN MIDI | 4 in/out pairs (pair 1 on the front) | 4 in/out pairs (pair 1 on the front) | documented |
| H2 | USB device jacks (USB-B) | 2; only jack 2 powers the unit and takes firmware | 3; jacks 1 and 2 charge an iOS device (2.1 A, 1 A), jack 3 does not | documented |
| H3 | USB host jack (USB-A) | 1, class-compliant USB MIDI only; up to 8 devices through a powered hub; first come, first served, or reserved by make and model | 1, class-compliant USB MIDI only; up to 8 ports through a powered hub; up to 500 mA | documented |
| H4 | Ethernet | network MIDI, 4 sessions of 16 channels | network MIDI, 4 sessions of 16 channels | documented |
| H5 | Audio | none | iOS ↔ computer audio pass-through over USB (4 in / 2 out on the computer) | documented |
| H6 | Power | USB bus power (jack 2), or an optional 9 V / 2 A adapter | 12 V / 3 A adapter, centre positive | documented |
| H7 | Stored setup | one, in non-volatile memory, loaded at power-up | one, in flash | documented |
| H8 | Indicators | power LED (green, red before the boot loader), MIDI 1–4, USB host, USB device, network | the same set | documented |
| H9 | Processor, memory | not identified | not identified | — |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | not identified | | — |

## Memory map

Not known: no firmware has been decoded and no schematic is published.

## Sources

The two owner's manuals (details in [sources.md](sources.md)).


# iConnectivity mio4 and iConnectMIDI4+: boot and firmware

## Firmware images

The maker publishes each update as a Standard MIDI File of SysEx messages; v2.2.1 (20 Jan 2021) is the latest for
both ([iConnectivity firmware page](https://www.iconnectivity.com/firmware)).

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Container | an SMF, format 0, one track, 96 ticks per quarter note | code (the maker's update files) |
| B2 | Track start | a sequencer-specific meta event `FF 7F 14 00 01 73 00` + a 16-byte **MD5 of all the SysEx events** (each with its SMF length byte), then a text event naming the file: `mio4 Firmware Update 2.2.1 2021-01-20` / `iConnectMIDI4+ Firmware Update 2.2.1 2021-01-20` | code (the files); documented (maker's source: the app checks the MD5) |
| B3 | Messages | every SysEx event is one update command `0x3FF` ([midi-undocumented.md](midi-undocumented.md)); the app strips the SMF length byte and sends each in turn | code (the files); documented (maker's source) |
| B4 | Size | mio4: 4,481 messages, 302,166 payload bytes. iConnectMIDI4+: 5,258 messages, 356,004 payload bytes | code (the files) |
| B5 | Payload | 7-bit bytes; 112 of the 128 values occur, very unevenly (seven values each make up about 3.4 %), so not the flat distribution of packed random or enciphered data. **Not decoded**: whether it is packed, compressed or scrambled is open | code (the counts); inferred (the reading) |

## Boot sequence

| ID | Way in | What happens | Tag |
|---|---|---|---|
| K1 | Power button held about 2 s | sleep (green LED off); a touch wakes it | documented |
| K2 | Power button held about 4 s | the power LED turns red: **boot loader**, for firmware updates. mio4: MIDI 1 and 2 LEDs alternate; press and hold to leave. iConnectMIDI4+: MIDI 1–4 and the USB device LED flash; sleep then wake to leave | documented |
| K3 | Power button held about 7 s | all LEDs light: **hard reset** (what it resets is not stated) | documented |
| K4 | iConnectMIDI4+: button held while power is applied (or while waking from sleep) | boot loader: the unit waits for the supply to settle before starting the application, and a held button in that window enters the boot loader | documented |
| K5 | SysEx Reset `0x10`, ID 2 | restart into the boot loader | documented |
| K6 | SysEx Reset `0x10`, ID 1 | restart into the application | documented |
| K7 | Test mode | operating mode 3 exists; the way in is not documented | documented (exists); — (entry) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The app downloads the file, checks its MD5 (B2) and resets the unit into the boot loader (K5) | documented (maker's source) |
| U2 | It sends every `0x3FF` message in file order, each after the previous one's ACK | documented (maker's source) |
| U3 | It then resets the unit into the application (K6) | documented (maker's source) |
| U4 | "Recovery mode": a unit already in the boot loader is sent the file without the first reset | documented (maker's source) |
| U5 | The update goes through a particular USB device jack: jack 2 on the mio4, jack 3 on the iConnectMIDI4+ | documented (R2; maker's source) |
| U6 | Recovery from a failed update: enter the boot loader by button (K2/K4) and send the file again | inferred (from U4) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The payload encoding (B5) and the processor |
| Q2 | Whether the boot loader checks a signature or only the message checksums |
| Q3 | What test mode is and how it is entered (K7) |
| Q4 | What the 7-second hard reset clears: the stored setup, or nothing |


# iConnectivity mio4 and iConnectMIDI4+: file and filesystem formats

What user data the device stores and how. The firmware file format is in [boot-and-firmware.md](boot-and-firmware.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal non-volatile memory (flash) | one setup: routes, filters, remaps, port names and enables, network settings | the protocol only: SaveRestore `0x11` writes it (ID 1), reloads it (ID 2) or erases it to factory defaults (ID 3); it is loaded at power-up | documented |

There is no removable medium and no dump of the stored setup as a block: a setup is read and written field by field
with the Get/Set commands ([midi-documented.md](midi-documented.md)). The maker's app can keep a setup as a file on
the computer; that file's format is not studied here.

## Formats

Not decoded: the on-chip layout of the stored setup is not visible from outside, and no firmware has been read.


# iConnectivity mio4 and iConnectMIDI4+: menu map

These units have no screen and one control, the power button. The states below are what the button and the LEDs
show, from the two owner's manuals; every setting lives in the maker's configuration protocol
([midi-documented.md](midi-documented.md)), which a script can drive in full. Nothing was tried on a unit. The format is
explained in [the template](../TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER (button) | held 2 s: sleep; a touch: wake; held 4 s: boot loader; held 7 s: hard reset; iConnectMIDI4+: held while power comes on: boot loader | SysEx Reset `0x10` (ID 1 application, ID 2 boot loader); no sleep command known | documented |
| P2 | Power LED | green: running; red: about to enter the boot loader; iConnectMIDI4+: off in the boot loader | the operating mode is read with GetDevice (`0x01`) | documented |
| P3 | MIDI 1–4, USB host, USB device, network LEDs | traffic on those ports; all light together at start-up and before a hard reset; MIDI 1 and 2 (iConnectMIDI4+: 1–4 and USB device) flash in the boot loader | MIDI monitor `0x70` reports port activity | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> running
    off --> bootloader
    running --> sleep
    sleep --> running
    running --> bootloader
    bootloader --> running
    running --> hard_reset
    hard_reset --> running
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `running` | power LED green; port LEDs show traffic | (home) | everything, by the protocol | documented |
| S2 | `sleep` | power LED off | `POWER hold 2 s` | nothing | documented |
| S3 | `bootloader` | power LED red, then mio4: MIDI 1 and 2 alternate; iConnectMIDI4+: power LED off, MIDI 1–4 and USB device LEDs flash | `POWER hold 4 s` | nothing but a firmware load (update command `0x3FF`) | documented |
| S4 | `hard-reset` | all LEDs light, then a restart | `POWER hold 7 s` | — (what it clears is not stated) | documented |
| S5 | `test-mode` | not described | unknown | not described | documented (exists as operating mode 3) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | documented |
| M2 | `off` | power-on: POWER | `bootloader` | iConnectMIDI4+ only: held until the LEDs flash | none | documented |
| M3 | `running` | POWER hold 2 s | `sleep` | | none | documented |
| M4 | `sleep` | POWER | `running` | a touch | none | documented |
| M5 | `sleep` | POWER hold at wake | `bootloader` | iConnectMIDI4+ only | none | documented |
| M6 | `running` | POWER hold 4 s | `bootloader` | release when the power LED turns red | `F0 00 01 73 7E pp pp ss ss ss ss ss 00 00 40 10 00 01 02 cs F7` (Reset, ID 2) | documented |
| M7 | `bootloader` | POWER hold | `running` | mio4: press and hold to leave | `F0 00 01 73 7E pp pp ss ss ss ss ss 00 00 40 10 00 01 01 cs F7` (Reset, ID 1) | documented |
| M8 | `bootloader` | POWER hold 2 s | `sleep` | iConnectMIDI4+: sleep, then wake, to leave | none | documented |
| M9 | `running` | POWER hold 7 s | `hard-reset` | release when all LEDs light | none | documented |
| M10 | `hard-reset` | wait | `running` | it restarts by itself | none | inferred |

`pp pp` is the product ID (`00 0A` mio4, `00 06` iConnectMIDI4+), `ss` the serial (zeros for all units), `cs` the
checksum ([midi-documented.md](midi-documented.md)).

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | update the firmware | `bootloader` | send the maker's update file's messages one by one, each after its ACK ([boot-and-firmware.md](boot-and-firmware.md)) | documented (maker's source) |
| T2 | return to factory settings | `running` | SaveRestore `0x11` with ID 3 | documented |
| T3 | keep the current settings over a power cycle | `running` | SaveRestore `0x11` with ID 1 | documented |
| T4 | see which mode the unit is in | `running` | GetDevice `0x01`: the answer's mode byte is 1, 2 or 3 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `bootloader` | MIDI routing stops until the unit is back in the application | inferred |
| TC2 | `hard-reset` | what it clears is not stated; assume the stored setup may be lost | inferred |
| TC3 | `test-mode` | undescribed; may change settings or need a power cycle to leave | inferred |

## Remote navigation

**Yes, for everything but sleep.** The configuration protocol reads and writes every setting, reports the operating
mode and restarts the unit into the application or the boot loader; the maker's app does nothing a script cannot.
There is no screen to read and no button to press over MIDI.

### Traps for a script

| ID | Trap | Why | Way out | Tag |
|---|---|---|---|---|
| TR1 | `sleep` | no wake command is known; a sleeping unit may not answer MIDI | a touch of the power button | inferred |
| TR2 | `test-mode` | undescribed | unknown | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | How test mode is entered (a Reset with ID 3 is untried) and what it shows on the LEDs |
| Q2 | What the 7-second hard reset clears |
| Q3 | Whether a sleeping unit answers SysEx |


# iConnectivity mio4 and iConnectMIDI4+: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | *Common System Exclusive Commands* | Rev. 27, 20 Nov 2026 | [iConnectivity (PDF)](https://cdn.iconnectivity.com/docs/Common_System_Exclusive_Commands.pdf) | the whole protocol, product IDs, operating modes, reset and save/restore IDs |
| D2 | *Common System Exclusive Commands* | Rev. 21, 6 Apr 2017 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/iConnectivitySYSEXCmds.pdf) | the same, older; agrees with D1 for these two units |
| D3 | *Common System Exclusive Commands TNG* | Rev. 5 | [iConnectivity (PDF)](https://cdn.iconnectivity.com/docs/Common_System_Exclusive_Commands_TNG.pdf) | that these two units use the older protocol, not this one |
| D4 | *mio4 Owner's Manual* | Rev. 1.1 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/mio4ManualRev1-1.pdf) | ports, power, the power button and LEDs, factory routing, filters |
| D5 | *iConnectMIDI4+* manual | Aug 2016 | [iConnectivity (PDF)](https://www.iconnectivity.com/s/ICM4Manual2016-08.pdf) | ports, power, the power button and LEDs, factory routing |
| D6 | Firmware downloads | v2.2.1, 20 Jan 2021 | [iConnectivity firmware page](https://www.iconnectivity.com/firmware) | the update files (F1, F2) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None decoded. The maker's update files were parsed for their framing only (header, command, length, checksum,
meta events, byte counts):

| ID | File | Model | Size | SHA-256 |
|---|---|---|---|---|
| F1 | [`MIO4_DFU_221_20210120.mid`](https://cdn.iconnectivity.com/firmware/MIO4_DFU_221_20210120.mid) | mio4 v2.2.1 | 401,089 bytes | `b81aceb9c2acc1fe8ac3391275edf15dcb920708264aee6017e8ff25edbd162b` |
| F2 | [`iConnectMIDI4_DFU_221_20210120.mid`](https://cdn.iconnectivity.com/firmware/iConnectMIDI4_DFU_221_20210120.mid) | iConnectMIDI4+ v2.2.1 | 472,065 bytes | `3cd705c32b435e2ef0d5d828a639b7c0c1cd45a729525b04ffd10cdcf891bc59` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a short Python script (standard library) | splitting the update files into SysEx messages, checking each checksum and the MD5, counting byte values |
| T2 | the maker's [iConfig source](https://github.com/iConnectivity/iConfig) (read, not built) | the update procedure and the operating-mode values |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) (GPLv3, by the maker) | the old config app: the whole SysEx library (`GeneSysLib/`), the product table, the firmware updater; the operating modes in [`BootMode.h`](https://github.com/iConnectivity/iConfig/blob/master/GeneSysLib/Device/BootMode.h) |
| A2 | [mabu4ch/iConfig](https://github.com/mabu4ch/iConfig) | a fork of A1 used for an iOS config app |
| A3 | [dehnhardt/iconnconfig](https://github.com/dehnhardt/iconnconfig) ([announcement](https://lists.linuxaudio.org/archives/linux-audio-dev/2017-June/036783.html)) | a Linux/Windows config tool for these units, tested with the mio4 |
| A4 | [iconnectivity-js](https://npmjs.com/package/iconnectivity-js) | a Web MIDI library for the protocol; lists the iConnectMIDI4+ |
| A5 | [spgarbet/mioctl](https://codeberg.org/spgarbet/mioctl) | a command-line tool for the later mioXL/XM (TNG protocol), not these two |
| A6 | [iConnectivity support site](https://iconnectivitysupport.zendesk.com/hc/en-us) and an [iConnectMIDI4+ update-port note](https://iconnectivity.supportbee.com/53-iconnectivity-knowledgebase/538-product-specific/923-having-problems-updating-iconnectmidi4-s-firmware) | alternating LEDs mean the boot loader; which jack to update through |
| A7 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) | lists no custom firmware or tool for either unit |

We found no teardown, processor identification, decode of the update payload, description of test mode, or
alternative firmware.
