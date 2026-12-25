# KP3+: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LINE IN | in | 2 × RCA | stereo pair, mono each (balanced/unbalanced not stated) | |
| IO2 | LINE OUT | out | 2 × RCA | stereo pair, mono each (balanced/unbalanced not stated) | |
| IO3 | MIC | in | 1/4" | mono unbalanced | 6.3 mm, with MIC TRIM |
| IO4 | PHONES | out | 1/4" TRS | stereo (balanced/unbalanced not stated) | 6.3 mm |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | USB | in, out | USB-B | USB MIDI and SD card access | does not power the unit (the documents list other power sources only); No USB audio |
| IO8 | SD card slot | in, out | SD | SD card | |
| IO9 | Power | in | DC barrel (9 V) | DC power | centre positive; Supplied AC adapter |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Control CPU | Renesas H8S/2215 (`HD64F2215`), big-endian, running in advanced (24-bit) mode | code (behaviour); part reported |
| H2 | On-chip flash | 256 KB — the whole of this image | code |
| H3 | On-chip RAM | 16 KB (`0xFFB000`–`0xFFEFC0`, cleared at reset) | code |
| H4 | DSP | TI TMS320VC5501, the audio engine, reached over a host-port window in the H8S address space | reported (part); code (the interface) |
| H5 | Display | an 8×8 grid of pad LEDs, driven from a RAM framebuffer by a scan routine writing external latches | code |
| H6 | Storage | an SD/SDHC card over a FAT filesystem | code |
| H7 | Ports | 5-pin DIN MIDI IN/OUT and a USB-B port carrying the same MIDI, plus SD-card mass storage in USB mode | documented |

The division of labour: the H8S is the **control** processor (panel, MIDI, SD, USB); the audio runs on the DSP,
whose program the H8S loads over the host port (see [boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md)).

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | `HD64F2215` (H8S/2215) | control CPU; this firmware is its on-chip flash | `0x000000`+ | code |
| C2 | TMS320VC5501 | audio DSP | host port at external `0x200000` | reported / inferred |

## Memory map

The H8S in advanced mode divides its 24-bit space into eight 2 MB bus areas. Addresses are read from the code
(the reset/startup routine and the access helpers); the external devices' identities are inferred from how the
code drives them.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x000000`–`0x03FFFF` | on-chip flash, 256 KB (vector table at 0, reset entry `0x210`; a shared default handler at `0x1a8`) | code |
| M2 | a 16-byte window at `0x200000` | **DSP host port** — 16-bit register pairs: control, data (with autoincrement at `0x200002`), address (`0x200004`/`0x200006`), and a read-back/status pair at `0x20000A`/`0x20000E` | code (writes/reads); DSP identity inferred |
| M3 | `0x400000` and `0x600000` | the front-panel LED/button matrix — a data latch and a select strobe, cycled by the scan routine | inferred |
| M4 | `0xC00000`+ | a USB device controller (64-byte FIFOs and control/status registers around `0xC00080`) | inferred |
| M5 | `0xFFB000`–`0xFFEFC0` | on-chip RAM, 16 KB, zeroed at reset | code |
| M6 | `0xFFFDxx`–`0xFFFFxx` | on-chip I/O registers (reached by the `:16`/`:8` absolute modes); the bus controller's wait-control register is at `0xFFFED2` | code |

The SD card is reached through none of the parallel bus areas (there is no absolute access to the unused areas),
so it is most likely on a serial interface — not yet pinned.

## Sources

No schematic or service manual for the KP3+ was found; the memory map is from the firmware. The H8S/2215 and TMS320VC5501 part names are **reported** (the KP3+ is reported to share the mainboard of the closely related KP3, whose parts these are); the firmware's behaviour is consistent with them.
