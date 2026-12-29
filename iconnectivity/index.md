# iConnectivity mio4 and iConnectMIDI4+

Two MIDI routers from one maker, one protocol and one update method. This folder describes what they share once and
gives the per-model differences in tables.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | iConnectivity |
| I2 | Model(s) covered | **mio4** (product ID 10) and **iConnectMIDI4+** (product ID 6). Both speak iConnectivity's "Common System Exclusive Commands" (the older protocol); the later mio X-series speak a different one ("TNG") and are not covered |
| I3 | Firmware studied | **none read.** The two v2.2.1 update files (20 Jan 2021) were examined for their framing only; the payload is not decoded. The protocol comes from the maker's document (Rev. 27) and from the maker's own open-source config app, [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) |
| I4 | Units examined | one mio4 and one iConnectMIDI4+ (the latter on 2.2.1), used over their network and DIN ports and configured by SysEx; no update or test mode tried |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | iConnectMIDI4+ 2013, mio4 2016 (reported: [Synthtopia](https://www.synthtopia.com/content/2016/06/14/iconnectivity-intros-mio-advanced-midi-interfaces/)) |
| I8 | Latest official firmware | 2.2.1 for both (20 Jan 2021) (documented: [iconnectivity.com](https://www.iconnectivity.com/firmware)) |
| I9 | Program storage | not known: no chip has been identified; see [H9](https://wiki.jamtronix.com/iconnectivity/hardware/index.md#H9); there is a boot loader and an application, which updates replace (documented: [K2](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#K2), [U1](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#U1)); the update payload is not decoded (code: [B5](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#B5)) |
| I10 | Update path | SysEx `0x3FF` messages in an SMF, sent from the maker's app via the loader (documented: maker's source, [U1](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#U1) to [U3](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#U3)); through USB device jack 2 on the mio4, jack 3 on the iConnectMIDI4+ (documented: [U5](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#U5)); the app checks an MD5 carried in the file (code; documented: [B2](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#B2)) |
| I11 | Tools to start with | not known for the CPU, which is not identified; see [Q1](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#Q1); the maker's [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig) source holds the updater and the protocol (documented: [A1](https://wiki.jamtronix.com/iconnectivity/sources/index.md#A1)); [dehnhardt/iconnconfig](https://github.com/dehnhardt/iconnconfig) and [iconnectivity-js](https://npmjs.com/package/iconnectivity-js) speak the protocol (reported: [A3](https://wiki.jamtronix.com/iconnectivity/sources/index.md#A3), [A4](https://wiki.jamtronix.com/iconnectivity/sources/index.md#A4)); the iConnectMIDI4+ is set up today with iConnectivity's Auracle X app, which iConfig no longer covers (measured 5 Dec 2026) |
| I12 | Hazards | the update command `0x3FF` rewrites the firmware (documented: maker's source, [B3](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#B3)); SaveRestore `0x11` with operation 3 erases the saved settings (documented: [D9](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md#D9), [D5](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md#D5)); a SysEx cut short can leave a mio4 input deaf until a reset (measured 17 and 26 Dec 2026: [F7](#F7)); what the 7-second hard reset clears is not stated (documented: [K3](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#K3)) |
| I13 | How a custom build gets in | As `0x3FF` messages like the maker's (inferred); the payload encoding and the loader's checks are open; see [B5](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#B5), [Q2](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#Q2); a failed update can be sent again from the boot loader, entered by button (inferred: [U6](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md#U6)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the maker publishes the whole configuration protocol (routing, filters, remaps, names, reset, save/restore), restated in outline | [midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md) |
| S2 | Undocumented MIDI | the update protocol's data command (`0x3FF`), from the maker's update files and app source; test mode named but undescribed | [midi-undocumented.md](https://wiki.jamtronix.com/iconnectivity/midi-undocumented/index.md) |
| S3 | Hardware and memory map | ports and power from the manuals; no CPU identified, no memory map | [hardware.md](https://wiki.jamtronix.com/iconnectivity/hardware/index.md) |
| S4 | Boot and firmware update | the update file format (framing) and the boot-loader entry by button and by SysEx | [boot-and-firmware.md](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | one stored setup in flash, reached only through the protocol; nothing decoded | [file-formats.md](https://wiki.jamtronix.com/iconnectivity/file-formats/index.md) |
| S6 | Menu map | the power button and LED states; everything else is the protocol (no screen); a script can do everything the app can | [menu-map.md](https://wiki.jamtronix.com/iconnectivity/menu-map/index.md) |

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
| F7 | **A SysEx cut short, or one too long for a network packet, can leave a mio4 input deaf** until the unit is reset; a complete 2.2 KB SysEx passed 40 times of 40; a Reset over SysEx on another network session cures it ([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md#where-the-unit-differs-from-the-documents)) | measured 17 and 26 Dec 2026 |

## Sources

[sources.md](https://wiki.jamtronix.com/iconnectivity/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
