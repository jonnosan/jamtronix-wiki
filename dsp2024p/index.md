# Behringer DSP2024P "Virtualizer Pro"

A 1U dual-engine multi-effects processor (1998), the predecessor of the Virtualizer 3D FX2000 and a close sibling
of the single-engine [DSP1000P](../dsp1000p/). This folder is a **firmware read of the DSP2024P's own program
EPROM** (version 1.01), done off line. Where a fact is read from that image it is tagged `code`; the chip
identities come from the board photos in the dump (`reported`); the **documented** MIDI and the **panel
navigation** are taken from the FX2000 sibling's user manual and tagged `documented` or `inferred`, because the
DSP2024P's own manual was not in hand. Nothing here was tried on a unit.

## The device

| ID | Item | Value | Tag |
|---|---|---|---|
| I1 | Maker / model | Behringer DSP2024P Virtualizer Pro | documented |
| I2 | Type | 1U dual-engine multi-effects (reverb, delay, modulation, pitch, dynamics, filters, lo-fi, combinations) | reported |
| I3 | Presets | 100 factory + 100 user, ~71 algorithms (the same count as the FX2000) | reported |
| I4 | Processor | an 8051-family MCU (8032-class) + a TI TMS57002 audio DSP | code (the MCU); reported (the DSP, from the dump's photo) |
| I5 | Program memory | a 128 KB EPROM (Holtek HT27C010), socketed, two 64 KB 8051 banks | code; reported |
| I6 | Findings as of | 18 December 2026 | |

## Status

| ID | Area | State |
|---|---|---|
| S1 | Firmware image | **read** — version 1.01, 128 KB, descrambled and disassembled (8051); 258 functions recovered in bank 0 |
| S2 | Documented MIDI | from the FX2000 sibling manual (the DSP2024P's own was not in hand); the family's SysEx frame confirmed in the DSP2024P image |
| S3 | Undocumented MIDI | the same undocumented SysEx set as the [DSP1000P](../dsp1000p/midi-undocumented.md), confirmed present in this image: `40` identify, `44`/`45` read, `4F` whole-unit dump |
| S4 | Panel / display | the 4-character alphanumeric display and its SETUP page labels are read from the ROM; the key-by-key navigation is from the sibling manual, not traced in this image |
| S5 | Hardware | MCU from the code, the DSP/RAM/EPROM from the dump's board photos |
| S6 | Tried on a unit | no — all off line |

## Main findings

1. **Same platform and the same data-line scramble as the DSP1000P.** The EPROM's data lines D3 and D4 are
   crossed on the board; swap them back and the image is plain 8051 code. The two units share their SysEx design
   almost exactly ([hardware.md](hardware.md)) — `code`.
2. **An undocumented SysEx command set the maker's chart does not list**, identical in shape to the DSP1000P's:
   frame `F0 00 20 32 dd 10 cc F7` (model `10`), with `40` identify, `44`/`45` read, and `4F` = dump the whole
   unit ([midi-undocumented.md](midi-undocumented.md)) — `code`.
3. **A readable 4-character alphanumeric display** driven from XDATA `0x3f0`, with the SETUP menu labels
   (`CHAN`, `OMNI`, `PRGM`, `CONT`, `STOR`, `DUMP`, `DREN`, `STER`/`MONO`, `EXTN`/`INTN`, `SER1`/`SER2`/`PARA`)
   present as plain text in the ROM — so the menu structure is code-read even though its navigation is not
   ([menu-map.md](menu-map.md)) — `code`.
4. **A DSP-ready gate at boot**: the MCU boots the TMS57002 and will not enter the main loop unless a ready flag
   is set, otherwise it stops ([boot-and-firmware.md](boot-and-firmware.md)) — `code`.
5. **No firmware-update path over MIDI.** The SysEx carries preset/settings data only; the program is in a
   socketed EPROM — `code`.
6. **The DSP2024P stands in for the FX2000, which could not be obtained.** No FX2000 image is published anywhere,
   and the FX2000 is not MIDI-loadable; the two are siblings but not proven identical — `inferred`.

## Files

- [midi-documented.md](midi-documented.md) — the documented MIDI, from the FX2000 sibling manual
- [midi-undocumented.md](midi-undocumented.md) — the undocumented SysEx set
- [hardware.md](hardware.md) — processor, DSP, memory, the data-line scramble
- [boot-and-firmware.md](boot-and-firmware.md) — the image, the boot sequence, custom firmware
- [file-formats.md](file-formats.md) — what it stores and the dump format
- [menu-map.md](menu-map.md) — the panel states and moves
- [sources.md](sources.md) — documents, the firmware build read, and tools

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer DSP2024P: documented MIDI

The DSP2024P's own user manual was not in hand for this read, so the documented picture here is taken from the
**FX2000 sibling manual** and is tagged `documented` with that caveat; where the DSP2024P's own firmware confirms a
detail it is tagged `code`. The FX2000 is the DSP2024P's "3D" successor and shares its MIDI design, but the two are
not proven identical.

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Maker ID | `00 20 32` (Behringer / Music Tribe) | code (in the SysEx frame) |
| C2 | Channel | one MIDI channel, or OFF (MIDI disabled) | documented |
| C3 | Program change | selects a preset, when the PRGM mode allows it | documented |
| C4 | Controllers | continuous controllers edit parameters, when the CONT mode allows it | documented |
| C5 | SysEx | a whole-unit bulk dump out, and a dump-receive-enable to load it back | documented; code (the frame) |

## Messages

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| M1 | Program Change | recall a preset (1–100), subject to the SETUP → MIDI → PRGM mode (BOTH / RECV / SEND / OFF) | documented |
| M2 | Control Change | edit parameters; SETUP → MIDI → CONT sets the direction (BOTH / RECV / SEND) | documented |
| M3 | Store-enable (a CC) | SETUP → MIDI → STOR gates whether an incoming message may overwrite a preset | documented |
| M4 | System Exclusive out | SETUP → MIDI → DUMP → **GO** transmits the whole unit (all presets and settings); the display shows `DONE` when finished | documented; code |
| M5 | System Exclusive in | SETUP → MIDI → DUMP → **DREN** (dump-receive-enable) loads a dump back; audio is muted during the transfer | documented; code |

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| D1 | The MIDI implementation chart lists System Exclusive as sent/received for the bulk dump only. In fact the firmware answers a **family of undocumented SysEx commands** (identify, read, dump-on-request) that the chart does not mention — see [midi-undocumented.md](midi-undocumented.md) | code |
| D2 | The documented bulk dump is the **same `4F` whole-unit dump** reachable undocumented over SysEx on request, so a controller need not drive the panel to back the unit up | code |
| D3 | The MIDI channel can be set to OFF, which disables all MIDI including the SysEx commands | documented |

The parameter/controller numbers are not reproduced here: they were not read from the DSP2024P image, and the
FX2000 chart is a sibling's, not this unit's.


# Behringer DSP2024P: undocumented MIDI

The DSP2024P answers the **same undocumented SysEx command set as the single-engine
[DSP1000P](../dsp1000p/midi-undocumented.md)**, confirmed present in this unit's own firmware (version 1.01). The
maker's MIDI implementation chart describes only a bulk dump; these commands are not in it. Everything here is
read from the code, untested on a unit.

## Summary

The DSP2024P carries the Behringer synth-range SysEx surface under model byte `10`: an identify command, two read
commands and a whole-unit dump-on-request, none of which the maker's chart lists. They mirror the
[DSP1000P](../dsp1000p/midi-undocumented.md)'s set (model `07`), confirmed present in this unit's own firmware.

## The frame

```
F0  00 20 32  dd  10  cc  F7
   └ maker ┘  │   │   └ command
              │   └ model byte 10 (DSP2024P)
              └ device byte: 7F = all, or the unit's number
```

The frame is the Behringer synth-range shape; the **model byte is `10`** (the DSP1000P uses `07`), and the device
byte `7F` addresses any unit [code].

## Messages

| ID | Cmd | Name | Does | Reply | Tag |
|---|---|---|---|---|---|
| X1 | `40` | identify | asks what the unit is | `.. 10 00 00 00` (the model byte then a version/zero field) | code |
| X2 | `44` | read meters/state | returns a live reading, as the DSP1000P's `44` returns the two output meters | a data reply | code |
| X3 | `45` | read settings | returns the global/MIDI settings flags | a data reply | code |
| X4 | `4F` | whole-unit dump | sends the entire store (all presets and settings) on request, without touching the panel | the packed dump | code |

The field-by-field meaning of `44` and `45` was decoded in detail on the DSP1000P
([../dsp1000p/midi-undocumented.md](../dsp1000p/midi-undocumented.md)); the DSP2024P's replies have the same shape
but their individual bytes were not separately mapped here.

## How it was found

The DSP2024P's program EPROM was dumped, the D3/D4 data-line scramble undone ([hardware.md](hardware.md)), and the
image disassembled as 8051 (Ghidra). The SysEx parser builds and matches the frame above and dispatches on the
command byte; the `40`/`44`/`45`/`4F` handlers are the same design as the DSP1000P's, which were read first and in
more depth.

## Open questions

- Whether a dump **receive over SysEx** (as opposed to the panel's DREN) is implemented — on the DSP1000P the
  incoming-dump path appears absent, and the same looks likely here, but it was not confirmed in this image.
- The exact bytes of the `44`/`45` replies for this model.
- Whether the dual-engine unit exposes anything the single-engine DSP1000P does not (a second engine's state).


# Behringer DSP2024P: hardware

From the firmware (the version 1.01 program EPROM) and the board photos in the dump. There is no schematic; chip
roles come from how the firmware drives them and from the photos. The DSP2024P shares its design with the
single-engine [DSP1000P](../dsp1000p/hardware.md); differences are noted.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor | an 8051-family MCU, **8032-class**, a Philips part | code (the 8051 code and SFR use); reported (the Philips PLCC, from the dump's CPU photo) |
| H2 | Audio DSP | a **Texas Instruments TMS57002** (`TMS57002DPHA`) | reported (the dump's DSP photo) |
| H3 | Program memory | a **128 KB EPROM, Holtek HT27C010**, socketed; two 64 KB 8051 banks | code (the image is two banks); reported (the part) |
| H4 | Delay / work RAM | a **Hitachi HM514400** 4 Mbit DRAM | reported (the dump's photo) |
| H5 | CPU RAM | 256 bytes on-chip (8032-class); every `MOVX` is memory-mapped I/O, not a RAM | code |
| H6 | Non-volatile store | an I²C serial EEPROM for the presets and settings (as on the DSP1000P) | inferred (the DSP1000P uses one; not separately confirmed here) |
| H7 | Display | a **4-character alphanumeric display**, driven from XDATA `0x3f0` | code |
| H8 | Panel input | a key matrix and a data wheel (as on the DSP1000P) | inferred |
| H9 | MIDI | DIN in/out/thru on the MCU's UART; MIDI is handled on the serial interrupt | code |

Unlike the DSP1000P's 2½-digit numeric readout, the DSP2024P has a **4-character alphanumeric** display: the
menu labels (`CHAN`, `OMNI`, `MONO`, `EXTN`, …) are stored as plain 4-byte strings in the ROM.

## The data-line scramble

The EPROM's **data lines D3 and D4 are crossed** between the chip and the CPU, exactly as on the
[DSP1000P](../dsp1000p/hardware.md): every byte read straight off the chip has bits 3 and 4 exchanged, and
swapping them back gives plain 8051 code. Before the swap was known the image disassembled to only ~19 functions;
after it, bank 0 gives 258. The address lines are not crossed. This is a board-level wiring choice shared across
the Virtualizer family [code].

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Philips 8051-family MCU (8032-class) | the host: panel, MIDI, DSP and store control | code; reported (the maker) |
| C2 | Holtek HT27C010 (128 KB EPROM) | the program, two 8051 banks | code; reported |
| C3 | TI TMS57002 | the audio DSP | reported |
| C4 | Hitachi HM514400 (4 Mbit DRAM) | delay / work memory for the DSP | reported |

## Memory map

| ID | Space | Address | Contents | Tag |
|---|---|---|---|---|
| M1 | code | `0x0000`–`0xFFFF`, banked | 8051 code; the reset vector at `0x0000` jumps to the initialiser at `0x179d`; two 64 KB banks, bank-switched | code |
| M2 | internal RAM | `0x00`–`0xFF` | the only CPU RAM: stack near `0xCE`, bit-addressable mode/status flags (e.g. the DSP-ready bit `0x19`), working buffers | code |
| M3 | external (MOVX) | XDATA `0x20` | the DSP host-port command register (written `0x7f` at init) | code |
| M4 | external (MOVX) | XDATA `0x3f0`–`0x3f5` | the 4-character display controller | code |
| M5 | I²C | a serial EEPROM | presets and settings | inferred |

The MCU sets port P2 = `0x80` at init (A15 high), selecting the external peripherals — the same arrangement as
the DSP1000P [code].

## Interrupts

| ID | Vector | Handler | Tag |
|---|---|---|---|
| I1 | reset (`0x0000`) | jumps to the initialiser at `0x179d`: stack, ports, DSP boot, then the main loop at `0x0400` | code |
| I2 | serial / UART (`0x0023`) | MIDI receive and transmit | code |
| I3 | timers / PCA | display multiplex and panel scan (as on the DSP1000P) | code; inferred |

## Sources

No schematic or service manual. The MCU facts are from the firmware; the chip identities are from the board
photos in the community dump (details in [sources.md](sources.md)).


# Behringer DSP2024P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 28-pin EPROM (Holtek HT27C010, 128 KB) on the board | reported (the dump's photo) |
| F2 | Distribution | **none** — no in-field update: no flash, no loader, no update file. Behringer never shipped DSP2024P firmware. A new program means burning a chip | code; inferred |
| F3 | Size / banks | 128 KB = **two 64 KB 8051 code banks**, bank-switched; the two banks differ | code |
| F4 | On-chip format | plain 8051 code **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](hardware.md)); no checksum, header or compression | code |
| F5 | Version | 1.01 (from the dump's labelling; not a readable string in the image, which is not a debug build) | reported |

## Boot sequence

From reset at `0x0000` the MCU jumps to the initialiser at `0x179d`, which [code]:

1. sets the stack pointer (`0xCE`), drives the ports (P1 = `0xFF` inputs, P2 = `0x80` to select the peripherals),
   and clears internal RAM;
2. writes `0x7f` to the DSP host-port command register (XDATA `0x20`) and boots the TMS57002;
3. runs several init routines (display, panel, store);
4. **tests the DSP-ready flag (bit `0x19`)**: if set, it finishes init and jumps to the main loop at `0x0400`; if
   **not** set, it runs an error routine and then **stops in a tight loop** (`SJMP $`) — the unit hangs rather
   than run with a DSP that did not come up.

The main loop at `0x0400` initialises the display, loads the current preset into the DSP, and enters the panel/MIDI
service loop at `0x0d95` [code].

### Power-on key combinations

**Not yet traced in this image.** The sibling FX2000 has a documented factory restore, and the DSP1000P has a
power-on factory reset and an undocumented version display ([../dsp1000p/boot-and-firmware.md](../dsp1000p/boot-and-firmware.md)),
so the DSP2024P very likely has at least a factory restore — but the specific keys were not confirmed here, so
none is asserted (see Open questions).

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the program cannot rewrite itself (no flash, no writable program memory) | code; inferred |
| U2 | Over MIDI | the SysEx carries preset/settings data only — there is no boot or flash command (unlike Behringer's later GD32 synths) | code |
| U3 | Custom firmware | feasible by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 swapped) before burning. The same dual-image trick as the DSP1000P applies — a larger EPROM carrying stock in one half and a modified image in the other, the select line driven by a switch. **Native downloaded code is not possible** without added hardware (the CPU fetches code only from the EPROM; the 256-byte RAM is not executable) | code; inferred |

## Open questions

- The power-on key combinations (factory restore, and whether there is a version display).
- Whether the second 64 KB bank is a second algorithm set, DSP microcode, or both.
- Whether the store is an I²C EEPROM as on the DSP1000P (very likely, not separately confirmed here).


# DSP2024P: file and filesystem formats

What the DSP2024P stores for the user, from the version 1.01 firmware. It has no removable media; the program is in
the EPROM ([boot-and-firmware.md](boot-and-firmware.md)), and the user data is in a small non-volatile store.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | a serial EEPROM | the 100 user presets and the global/MIDI settings | inferred (the DSP1000P uses an I²C EEPROM for this; very likely the same here, not separately confirmed) |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **whole-unit dump** (`4F` reply / SETUP → DUMP → GO) | the entire store, sent as a 7-into-8 packed bitstream, the same K3-style packing as the DSP1000P ([../dsp1000p/file-formats.md](../dsp1000p/file-formats.md)); the display shows `GO` while sending and `DONE` at the end | code; inferred (the exact packing matches the sibling) |
| C2 | a **preset** | one of 100 slots: the algorithm, its variation, the edit parameters, the EQ and the engine/mix configuration (`SER1`/`SER2`/`PARA` routing of the two engines). The per-slot byte layout was not decoded | inferred |
| C3 | the **settings** | the MIDI channel, Omni, PRGM and CONT modes, store-enable, input mode (`STER`/`MONO`) and output mix (`EXTN`/`INTN`) — the fields the SETUP menu exposes ([menu-map.md](menu-map.md)) | code (the labels); inferred (the byte layout) |

The dual-engine configuration (`SER1` = engines in series, `SER2` = series the other way, `PARA` = parallel) is
part of a preset and is the main thing that distinguishes the DSP2024P's storage from the single-engine
DSP1000P's.


# Behringer DSP2024P: menu map

The front panel of the DSP2024P, for firmware version 1.01. The **display and the SETUP page labels are read from
the ROM** (`code`): the unit has a 4-character alphanumeric display driven from XDATA `0x3f0`, and the menu labels
`CHAN`, `OMNI`, `PRGM`, `CONT`, `STOR`, `DUMP`, `DREN`, `STER`/`MONO`, `EXTN`/`INTN`, `SER1`/`SER2`/`PARA` are
stored as plain 4-byte strings. The **moves between the states were not traced key-by-key in this image**; they
follow the Virtualizer family's SETUP convention as documented for the sibling FX2000, and are tagged `documented`
or `inferred` accordingly. Nothing was tried on a unit. The format is explained in
[the template](../TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Tag |
|---|---|---|---|
| P1 | WHEEL | in `preset`, scrolls the preset 1–100; in a SETUP page, sets that page's value | documented |
| P2 | SETUP | enters and leaves the SETUP menu | documented |
| P3 | EDIT 1 | in SETUP, selects and steps the **MIDI** pages; in `preset`, edits a parameter | documented |
| P4 | EDIT 2 | in SETUP, selects the **INPUT** page (`STER`/`MONO`) | documented |
| P5 | EDIT 3 | in SETUP, selects the **OUTPUT** page (`EXTN`/`INTN`) | documented |
| P6 | EDIT 4 | in SETUP, selects the **CONFIG** page (`SER1`/`SER2`/`PARA`) | documented |
| P7 | STORE | saves the current settings to a preset (press, pick a slot, press again) | documented |
| P8 | POWER | on/off | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> preset
    preset --> store
    store --> preset
    preset --> setup
    setup --> preset
    setup --> midi
    setup --> input
    setup --> output
    setup --> config
    midi --> dump_send
    midi --> dump_receive
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number / name | (home) | the preset (wheel); parameters (EDIT 1–4) | documented |
| S2 | `store` | the destination slot | `STORE` | the slot to store to (wheel) | documented |
| S3 | `setup` | the first SETUP page | `SETUP` | — (the EDIT controls choose a group) | documented |
| S4 | `midi.channel` | `CHAN` and 1–16 or `OFF` | `SETUP, EDIT1` | the MIDI channel (wheel) | code (label); documented (nav) |
| S5 | `midi.omni` | `OMNI` and `ON`/`OFF` | `SETUP, EDIT1 x2` | Omni (wheel) | code (label); documented (nav) |
| S6 | `midi.prgm` | `PRGM` and `BOTH`/`RECV`/`SEND`/`OFF` | `SETUP, EDIT1 x3` | program-change mode (wheel) | code (label); documented (nav) |
| S7 | `midi.cont` | `CONT` and `BOTH`/`RECV`/`SEND` | `SETUP, EDIT1 x4` | controller mode (wheel) | code (label); documented (nav) |
| S8 | `midi.store-enable` | `STOR` and `ON`/`OFF` | `SETUP, EDIT1 x5` | whether MIDI may overwrite a preset (wheel) | code (label); documented (nav) |
| S9 | `midi.dump` | `DUMP` | `SETUP, EDIT1 x6` | the dump sub-mode (wheel picks `GO` send or `DREN` receive) | code (label); documented (nav) |
| S10 | `input` | `STER` or `MONO` | `SETUP, EDIT2` | input mode (wheel) | code (label); documented (nav) |
| S11 | `output` | `EXTN` or `INTN` | `SETUP, EDIT3` | output mix: external (100% wet) or internal (wheel) | code (label); documented (nav) |
| S12 | `config` | `SER1`, `SER2` or `PARA` | `SETUP, EDIT4` | the two engines in series or parallel (wheel) | code (label); documented (nav) |
| S13 | `dump-send` | `GO`, then `DONE` | `SETUP, EDIT1 x6, GO` | — (transmits the whole unit) | documented; code (labels) |
| S14 | `dump-receive` | `DREN` | `SETUP, EDIT1 x6, DREN` | — (waits for an incoming dump; audio muted) | documented; code (label) |

## Moves

| ID | From | Do | To | When | Tag |
|---|---|---|---|---|---|
| MV1 | `preset` | STORE | `store` | | documented |
| MV2 | `store` | STORE | `preset` | a slot is shown | documented |
| MV3 | `preset` | SETUP | `setup` | | documented |
| MV4 | `setup` | SETUP | `preset` | leaves the menu | documented |
| MV5 | `setup` | EDIT1 | `midi.channel` | the first MIDI page | code (label); documented (nav) |
| MV6 | `midi.*` | EDIT1 | next | steps to the next MIDI page | documented; inferred |
| MV7 | `setup` | EDIT2 | `input` | | code (label); documented (nav) |
| MV8 | `setup` | EDIT3 | `output` | | code (label); documented (nav) |
| MV9 | `setup` | EDIT4 | `config` | | code (label); documented (nav) |
| MV10 | `midi.dump` | GO | `dump-send` | wheel set to `GO` | documented; code (label) |
| MV11 | `midi.dump` | DREN | `dump-receive` | wheel set to `DREN` | documented; code (label) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | back up the whole unit over MIDI | `midi.dump` | set the wheel to `GO` (or send `4F` by SysEx) | documented; code |
| T2 | run the two engines in parallel | `config` | set `PARA` | code (label); documented |
| T3 | feed it from a mono source | `input` | set `MONO` | code (label); documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `dump-receive` | loading a dump overwrites all presets and settings; audio is muted during the transfer | documented |

## Remote navigation

**No.** As on the DSP1000P, stock firmware exposes no SysEx (or CC) that presses a key, turns the wheel or reads
the display, so a script cannot drive or read the panel. The only remote actions are program change, controllers
and the undocumented SysEx read/dump commands ([midi-undocumented.md](midi-undocumented.md)); none of them moves
between the states above. The display buffer (XDATA `0x3f0`) and the key matrix exist in the hardware, so a remote
panel is a custom-firmware possibility only.

## Open questions

- The key-by-key navigation was not traced in this image; it is taken from the FX2000 sibling's SETUP convention.
  The control that enters SETUP, and whether EDIT 1 both selects and steps the MIDI pages, want confirming on a
  unit or in a deeper read.
- Power-on key combinations (factory restore; any version display).
- The `CONFIG` page's full set of routings (`SER1`/`SER2`/`PARA` are read from the ROM; there may be more).


# Behringer DSP2024P: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer 3D FX2000 User Manual | Music Group era | Behringer's PDF, hosted by a retailer at [junocdn](https://imagescdn.juno.co.uk/manual/493489-01U.pdf) | the **sibling's** SETUP/MIDI structure, used where the DSP2024P's own manual was not in hand (tagged `documented` with that caveat) |

The DSP2024P's own user manual was not obtained for this read.

## Firmware builds read

The program EPROM is not published by any maker; it was dumped from the chip by a third party. Images are never in
this repo.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | DSP2024P program EPROM, **version 1.01**, as read (Holtek HT27C010) | 131,072 | `17360e7f504b166e0514e442238d5c339f11bb3688197bb75fd6d43b0b49aaf5` | a community EPROM-dump archive, [DBWBP's synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) |
| B2 | the same image, D3/D4 un-crossed (the one read here) | 131,072 | `d298d3153820e1953ae6b2b42bab5076bada7cd9814622adabce4071f4e43191` | B1 with data bits 3 and 4 swapped back; splits into two 64 KB 8051 banks (`fc766f03…` and `619241915e…`) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python filter | swapping data bits 3 and 4 back (the board's scramble) |
| T2 | Ghidra 12.2 with its built-in 8051 processor | disassembling and decompiling the 128 KB image |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | no public reverse-engineering of the DSP2024P firmware or its SysEx was located; the [DBWBP synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) archive is the only public source of the image, and confirmed the shared data-line scramble with the [DSP1000P](../dsp1000p/) read here |
