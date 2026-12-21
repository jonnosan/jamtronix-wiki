# MOTU 828mk3

A FireWire audio interface with MIDI IN and OUT, made in two versions: FireWire only, and "Hybrid" (FireWire or USB
2.0). This page collects what others have published; nothing here is our own read of its firmware.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828mk3 (FireWire) and 828mk3 Hybrid |
| I3 | Firmware studied | none read. The last release reported is v1.01 (29 Nov 2012) |
| I4 | Units examined | none for this write-up |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MIDI IN/OUT carried inside the FireWire audio stream; MOTU publishes no MIDI or control protocol | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | none of our own; the open-source Linux drivers are the reference for the FireWire protocol | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | chips from a published teardown; the device's control-register addresses from the Linux driver | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | MOTU's updater over FireWire; the file format and any signing are unknown | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | nothing known | [file-formats.md](file-formats.md) |
| S6 | Menu map | not mapped: no manual was read for this write-up | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Mainline Linux drives both versions over FireWire ([`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu), protocol version 3): audio, MIDI and clock. Nothing drives the Hybrid's USB mode on Linux | reported (kernel source) |
| F2 | The mixer and DSP are controlled from user space by [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services), which holds the most complete description of its register and command-DSP protocol | reported |
| F3 | Chips: a Xilinx Spartan-3E FPGA, a TI C6722 floating-point DSP, an Atmel ARM7 microcontroller and a 2 MB serial flash that holds most of the firmware ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) | reported |
| F4 | A USB header on the board enumerates as a USB 1.1 device; its purpose (factory or service) is not known ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) | reported |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# MOTU 828mk3: documented MIDI implementation

MOTU documents the jacks, not a protocol. No unit was examined, so nothing here is marked as differing from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | MOTU, *828mk3 User Guide* ([a third-party copy](https://www.manualslib.com/manual/454634/Motu-828mk3.html)); not read in full for this write-up | that the unit has MIDI IN and OUT |
| R2 | The Linux driver [`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) (not a maker's document) | how MIDI travels over FireWire |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI ports | one MIDI IN and one MIDI OUT on DIN | documented (R1) |
| C2 | Transport | MIDI bytes ride inside the isochronous audio stream, in the third quadlet of a data block, in both directions; there is no separate MIDI channel on the bus | reported (R2: the 828mk3 spec flags in [`motu-protocol-v3.c`](https://github.com/torvalds/linux/blob/master/sound/firewire/motu/motu-protocol-v3.c)) |
| C3 | Rate | the driver paces output at about 3,093 bytes per second, a little under MIDI's nominal 3,125 | reported (R2, `amdtp-motu.c`) |
| C4 | Consequence | MIDI only works while the audio stream runs | inferred (from C2) |

## Messages

The unit passes MIDI between its jacks and the computer; it is not documented as responding to any MIDI message
itself (no SysEx, program change or controller map was found).

## Where the unit differs from the documents

Nothing examined on a unit for this write-up.


# MOTU 828mk3: undocumented MIDI

## Summary

Nothing of our own. **No firmware has been read** and nothing was sent to a unit. The open questions below are
the targets: a test or service mode, any MIDI the unit answers itself, and remote control of the front panel.

## Messages

None found.

## How it was found

Not applicable. The FireWire control protocol (not MIDI) is described by the open-source drivers listed in
[sources.md](sources.md): register reads and writes for clock and optical modes, and a command-DSP message
stream for the mixer.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware answer any SysEx on MIDI IN (an identity request, a device inquiry)? |
| Q2 | Is there a test or service mode (power-on key combination, the board's USB header)? |
| Q3 | Can the front-panel display be read, or its keys pressed, over FireWire? |


# MOTU 828mk3: hardware

From a published teardown and the Linux driver. No schematic or service manual was found.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Versions | FireWire only (model ID `0x000015`) and Hybrid, FireWire or USB 2.0 (model ID `0x000035`); vendor OUI `0x0001F2` | reported (kernel source) |
| H2 | MIDI | one IN, one OUT (DIN) | documented (user guide) |
| H3 | Clock sources the driver knows | internal, word clock (BNC), S/PDIF (coax), AES/EBU (XLR), the two optical ports, and one more source the driver names SPH | reported (kernel source) |
| H4 | Audio channels in the stream | to the computer 18, 18, 14 data chunks at the three rate bands; from the computer 14, 14, 10 (the Hybrid pads the last to 14) | reported (kernel source) |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Xilinx Spartan-3E XC3S500E | FPGA | reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) |
| C2 | TI TMS320C6722 | floating-point DSP (mixer, effects) | reported (teardown) |
| C3 | Atmel AT91SAM7S256 | ARM7 microcontroller, 256 KB flash | reported (teardown) |
| C4 | Atmel AT45DB161 | 2 MB serial flash; most of the firmware is held here | reported (teardown) |
| C5 | TI TSB41AB2 | FireWire PHY | reported (teardown) |
| C6 | a USB header on the board | enumerates as a USB 1.1 device; purpose unknown | reported (teardown) |

## Memory map

The internal memory map is not known. The device's FireWire register space, as far as the Linux driver uses it:

| ID | Offset | Contents | Tag |
|---|---|---|---|
| A1 | `0x0B14` | clock status: bits 8–15 the rate index, bits 0–7 the source | reported (kernel source) |
| A2 | `0x0C94` | optical ports: input and output enable for ports A and B, and ADAT or not | reported (kernel source) |

[snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) documents many more
registers and the command-DSP messages; they are not repeated here.

## Sources

[sources.md](sources.md).


# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | mostly in the 2 MB serial flash beside the microcontroller; the FPGA's configuration and the DSP's code are presumably loaded from there at power-up | reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)); inferred |
| B2 | Latest release | v1.01, 29 Nov 2012 | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)) |
| B3 | Image read | none | — |

## Boot sequence

Not known.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Method | MOTU's firmware updater application, run on a computer connected by FireWire | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | File format, signing | not known | — |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's format, and whether it is signed or checked |
| Q2 | A recovery or boot-loader mode, and how it is entered |
| Q3 | Whether the board's USB header gives access to the microcontroller (a boot or debug port) |


# MOTU 828mk3: file and filesystem formats

What user data the device stores and how. The firmware's location is in [boot-and-firmware.md](boot-and-firmware.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal non-volatile memory | the unit's settings, kept over a power cycle | the front panel and the maker's computer software | inferred |

## Formats

Not known.


# MOTU 828mk3: menu map

**Not mapped.** The unit has a front-panel display and controls, but no manual was read for this write-up, so its
menus are not listed here. Only the two states that need no manual are given. Nothing was tried on a unit. The
format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER | on and off | none | inferred |
| P2 | the front-panel display and its controls | not mapped | not known | documented (exists, user guide) |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> running
    running --> off
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `running` | the front-panel display | (home) | not mapped | inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | inferred |
| M2 | `running` | POWER | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | update the firmware | `running` | run MOTU's updater on a computer connected by FireWire | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | during a firmware update | an update interrupted part way may leave the unit unable to start; not described by MOTU | inferred |

## Remote navigation

**Not known.** Over FireWire the computer sets the clock, the optical modes and the mixer (see
[hardware.md](hardware.md)), but nothing published reads the display or presses a key. Over MIDI nothing is known.

## Open questions

| ID | Question |
|---|---|
| Q1 | The front-panel menu tree (from the user guide) |
| Q2 | Power-on key combinations: a factory reset, a version display, a test mode |


# MOTU 828mk3: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | *828mk3 User Guide* | — | [manualslib (a third-party copy)](https://www.manualslib.com/manual/454634/Motu-828mk3.html) | that the unit has MIDI IN and OUT; not read in full |
| D2 | MOTU firmware tech note and updater readme | — | [tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html) | how firmware is updated |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | the Linux kernel source (read, not built) | the model IDs, the MIDI transport and the register offsets |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Linux `snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) (Takashi Sakamoto) | the FireWire driver: audio, MIDI, clock; both 828mk3 versions in [`motu-protocol-v3.c`](https://github.com/torvalds/linux/blob/master/sound/firewire/motu/motu-protocol-v3.c) |
| A2 | [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) ([announcement](https://lists.linuxaudio.org/archives/linux-audio-dev/2021-October/038237.html)) | user-space mixer and DSP control: registers and the command-DSP protocol, with an 828mk3 model for each version |
| A3 | [alsa-project/libhinawa](https://github.com/alsa-project/libhinawa) | the FireWire transaction library A2 is built on |
| A4 | [takaswie/hinawa-utils](https://github.com/takaswie/hinawa-utils) | older Python control tools from the same author |
| A5 | [FFADO](https://en.wikipedia.org/wiki/FFADO) | an older user-space FireWire audio stack that supports MOTU units; one [report of its MIDI crashing](https://discourse.ardour.org/t/motu-828mkii-midi-issues/104556) on the earlier 828mkII |
| A6 | [Khron's Cave: MOTU 828 mk3 teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html) | the chips and the board's USB header |
| A7 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) | lists no custom firmware or tool for the 828mk3 |

We found no MOTU protocol document, firmware disassembly, update-file description, service manual or test-mode
report.
