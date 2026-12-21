# Yamaha QY70

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha (1997) |
| I2 | Model(s) covered | the QY70, a hand-held "music sequencer": a 32-note XG tone generator, a 16-track sequencer with patterns and phrases, and a small arranger. The QY100 is its successor and shares much of the sequencer SysEx format [reported: [doffu0000/qy100-toolkit](https://github.com/doffu0000/qy100-toolkit)] |
| I3 | Firmware studied | **main-CPU mask ROM, Ver 1.10 (29 May 1997)**, 2 MB, read in Ghidra with the H8/300H module. Addresses in this folder are for that build. The firmware's own strings also name **SUB CPU Ver 1.00**, but the sub-CPU ROM was not available to read |
| I4 | Units examined | **none**. Everything here is an off-line read of a ROM image and of maker documents. **Nothing below has been tried on a unit**, and the version on any particular unit may differ from the 1.10 studied |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the XG tone-generator surface, the native sequencer SysEx and the identity reply, from the List Book | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | a factory **test-mode entry over SysEx**, a **screen dump** that answers only after a three-key start, and a clear-everything command; untested on hardware | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | two H8/3002 CPUs, the Yamaha SWP00 tone generator, the main-CPU memory map; from the code and a [reported service-manual chip list](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); no schematic held | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | a mask ROM with no in-field loader; the factory test mode and its two entry paths | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | storage mapped; in-SRAM layout not read | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: 181 screens, jobs and dialogs, from the manual and the code; which jobs ask first and which can be undone; no remote navigation, but a gated screen dump | [menu-map.md](menu-map.md) |

## Main findings

1. **The display can be read over MIDI, with a catch**: `F0 43 10 18 5A 01 F7` returns the screen only if the unit was switched on
   with OCT DOWN, OCT UP and the leftmost white key held, and that mode can overwrite stored songs. No message presses a key
   [code, untested on hardware].
2. **A factory test mode can be entered over MIDI** with a single SysEx message, `F0 43 10 18 5A 00 F7`: the
   handler sets a flag in battery-backed RAM and reboots, and the unit comes up in test mode. No maker document or
   other project describes this. It is read from the code, **untested on hardware**, and it is a service path that
   can run destructive tests, so it should be treated as dangerous until proven otherwise [code].
3. **The same test mode is reachable from the panel**: hold SONG + PATTERN + the forward (▶▶) key at power-on
   [reported: [Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450)].
4. **Two Hitachi H8/3002 CPUs**: a main CPU (10 MHz) running the whole panel, LCD, MIDI and sequencer out of a 2 MB
   mask ROM, and a sub CPU (12 MHz) with its own ROM driving the tone generator [reported: [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); code
   for the main CPU].
5. **The tone generator is a Yamaha SWP00** (the same AWM2 engine family as the MU50), with its PCM in a separate
   32 Mbit wave ROM — not in the 2 MB image studied [reported: [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)].
6. **The documented MIDI is two worlds in one box**: an XG tone generator on model ID `4C`, and the QY70's own
   sequencer on model ID `5F` (147-byte song/pattern blocks) [documented].
7. **No in-field firmware path**: the main program is a mask ROM, which cannot be reflashed, so changing the
   firmware would mean replacing the chip [code; inferred].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Yamaha QY70: documented MIDI implementation

What Yamaha documents, restated in our own words. The QY70 is two MIDI devices at once: an XG multi-timbral tone
generator, and its own 16-track sequencer, each with its own SysEx model ID. The last section notes where the
Ver 1.10 code adds to, or appears to depart from, the documents. **No unit has been tried**, and the facts below
are paraphrased from the maker's documents, not quoted.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | QY70 List Book (1997), "MIDI Data Format" and the two MIDI implementation charts dated 24 Apr 1997 | the tone-generator and sequencer SysEx, the identity reply, the channel and system-message surface |
| D2 | QY70 Owner's Manual (1997) | the ports, the TO HOST / HOST SELECT scheme |
| D3 | QY Data Filer owner's manual (1997) | the bulk save/send librarian over TO HOST or MIDI |
| D4 | Yamaha XG Format Specifications, ver. 1.26 (1996) | the XG parameter model on model ID `4C` |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN and OUT (no THRU jack), and an 8-pin mini-DIN **TO HOST** serial port to a PC or Mac | documented |
| C2 | HOST SELECT | a four-way switch, **Mac / PC-1 / PC-2 / MIDI**, chooses whether the computer link or the DIN jacks carry MIDI, and the serial rate | documented |
| C3 | Baud | the DIN MIDI runs at the standard 31250 baud | documented; code |
| C4 | Yamaha SysEx ID | manufacturer byte `43`; a device-number nibble follows | documented |
| C5 | Model IDs | `4C` = XG tone generator; `5F` = the QY70's native sequencer | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note, velocity, program change, control change | the XG tone generator responds as a 16-part multi-timbral source, 32-note polyphony | D1, D4 | documented |
| M2 | Clock, Start, Stop, Continue, Song Position Pointer | the sequencer's transport and sync surface (as laid out in the two implementation charts) | D1 | documented |

### XG tone generator (model `4C`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 43 1n 4C <addr hi mid lo> <data> F7` | XG **parameter change**: set one XG parameter by its three-byte address | D1, D4 | documented |
| X2 | `F0 43 0n 4C <count> <addr> <data> <checksum> F7` | XG **bulk dump**: a block of XG parameter memory | D1, D4 | documented |
| X3 | `F0 43 2n 4C <addr> F7` | XG **dump request** | D1, D4 | documented |
| X4 | `F0 43 3n 4C <addr> F7` | XG **parameter request** | D1, D4 | documented |

`n` is the device-number nibble. The `4C` model and its address map are the standard XG set shared with Yamaha's
other XG instruments of the period.

### Native sequencer (model `5F`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Q1 | `F0 43 <device> 5F <addr…> <data…> F7` | the QY70's own **song / pattern / phrase** data: parameter change and bulk dump in **147-byte SEQ blocks**, the format the QY Data Filer backs up and restores. Third byte: `0n` bulk dump, `1n` parameter change, `2n` dump request, `3n` parameter request | D1, D3 | documented |

The List Book gives the `5F` address table and the SEQ block layout; this is the format a librarian uses to save
and reload a unit's user memory.

### Universal messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Identity Reply `F0 7E 7F 06 02 43 00 41 02 55 00 00 00 01 F7` | the QY70's answer to a Universal Device Inquiry: Yamaha manufacturer `43`, followed by the device-family and member bytes | documented |
| U2 | `F0 43 7E 00 ss 7F F7`, **Section Control**: `ss` = `08` INTRO, `09` MAIN A, `0A` MAIN B, `0B` FILL AB, `0C` FILL BA, `0D` ENDING, `0E` BLANK (song mode only) | changes section like the white keys; it can't press any other key | documented; code |

## Where the unit differs from the documents

Nothing has been measured on a unit. From the Ver 1.10 code and from [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor):

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | XG requests | The unit is reported not to answer XG requests. The code answers them only when `XG PARM OUT` is on, and a factory reset turns it off | reported ([ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor)); code |
| W2 | Extra SysEx | Besides the documented messages the dispatch has two undocumented ones, the **test-mode entry** and the gated **screen dump**, and one undocumented sequencer command that clears all user memory: see [midi-undocumented.md](midi-undocumented.md) | code |
| W3 | TO HOST rate | The serial rate on the computer link is set from the HOST SELECT switch position; the code selects one of two baud-rate divisors accordingly | code |


# Yamaha QY70: undocumented MIDI

Everything the Ver 1.10 firmware accepts that no Yamaha document for the QY70 describes. The headline findings are a SysEx
message that restarts the unit in its factory **test mode**, and one that **sends the contents of the display**, but only after
a start with three keys held. **Nothing here has been tried on a unit**, and several of these messages destroy data.

## Summary

- **A factory test-mode entry over SysEx**: `F0 43 10 18 5A 00 F7`. The handler sets a flag in battery-backed RAM
  (at `0x600ee1`) and reboots; with the RAM magic present, the unit comes up in test mode [code]. Read from the
  code, **untested on hardware**, and in no maker document. The same mode is also entered by a **power-on key
  combination** (SONG + PATTERN + the ▶▶ forward key) [reported: [Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450)].
- **A screen dump, gated**: `F0 43 10 18 5A 01 F7` is answered with the display contents, but only if the unit was switched on with
  OCT DOWN, OCT UP and the leftmost white key (E) held. **The firmware then uses part of the song memory as its screen
  buffer, so stored songs and styles can be damaged: back up first.** The leftmost black key (F#) instead of E erases
  everything [code; the erase also reported: [QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)].
- **No message presses a key**: no path leads from a received message to the key handler [code].
- **A clear-everything command** in bulk mode, missing from the List Book [code].

## Messages

### SysEx receive dispatch

The receive handler (`FUN_03ccbc`) keys on the Yamaha manufacturer ID `43` at message byte 1 and branches by the
model/form byte:

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U1 | `F0 43 2n 4C <addr> F7` | `0x48a3a` | XG **dump request** (documented XG, model `4C`); answered only with `XG PARM OUT` on | documented; code |
| U2 | `F0 43 3n 4C <addr> F7` | `0x48b3e` | XG **parameter request**; answered only with `XG PARM OUT` on | documented; code |
| U3 | `F0 43 <device> 5F …` | `0x5ce14` | native sequencer bulk dump / receive (documented, model `5F`, 147-byte SEQ blocks) | code; documented |
| U5 | **`F0 43 10 18 5A 00 F7`** | sets flag `0x600ee1 = 1`, then **reboots** | **undocumented test-mode entry** (see below) | code; untested on hardware |
| U6 | **`F0 43 10 18 5A 01 F7`** | `0x76476` | **screen dump, gated** by the three-key start. Answer: `F0 43 30`, 1408 bytes (64 lines of 22 bytes, six pixels a byte, left pixel in bit 5; the last four columns are padding), `F7`, then two stray bytes `00 23`; on MIDI OUT or TO HOST, whichever HOST SELECT picks | code; untested on hardware |
| U7 | **`F0 43 10 5F 08 02 00 dd F7`** | `0x5debe` | in bulk mode: **clears all songs, all styles and the settings**, with no question and no undo | code; untested on hardware |

(The Universal Identity Request `F0 7E 0g 06 01 F7` is also handled, replying with the device identity — that one
is documented, and so is Section Control, `F0 43 7E 00 ss 7F F7`: see [midi-documented.md](midi-documented.md).)

### The test-mode entry (U5)

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Message | `F0 43 10 18 5A 00 F7` | code |
| T2 | Effect | the handler writes `1` to the test-entry flag at `0x600ee1` (in the 32 KB battery-backed work RAM) and reboots | code |
| T3 | Result | the unit restarts on the test mode's **MIDI** screen instead of normally | code |
| T4 | Risk | there, polyphonic aftertouch on MIDI IN channel 1 starts the tests: **`A0 30 00` runs Factory Set without a question**; `A0 31 00` leaves test mode | code |

What the test mode shows and does, and the second (panel) way in, are in
[boot-and-firmware.md](boot-and-firmware.md).

## How it was found

- The 2 MB main-CPU mask ROM (Ver 1.10) was read in Ghidra with the H8/300H module. The SysEx receive handler
  `FUN_03ccbc` branches on the manufacturer ID `43` and then on the model/form byte; the branch targets above were
  read from that dispatch [code].
- The `7E` handler (`0x03cede`) maps its data byte to event codes `0x0A`–`0x10` and puts them in the UI task's event queue, which
  the sequencer and MIDI code also feed. The key scanner doesn't use this queue: keys are handled by a direct call [code].
- The `18 5A 00` branch does not reach any tone-generator or sequencer code: it writes the test-entry flag at
  `0x600ee1` (in the battery-backed work RAM `0x600000`–`0x607FFF`, so it survives the reboot) and triggers a
  reboot [code]. The `10 18 5A 01` branch reaches
  `0x76476`, guarded by a flag that is set only when the three keys are held at power-on [code].
- The key names come from the panel test's own name table, and agree with the note numbers the scanner gives the same keys [code].
- The panel entry (SONG + PATTERN + ▶▶ at power-on) is corroborated by prior art: [Yamaha's factory-reset FAQ](https://faq.yamaha.com/usa/s/article/U0003450),
  and [a MAME change](https://github.com/mamedev/mame/pull/16906) that pinned the boot-time key check to a read of `0x480000` [reported].

## Open questions

| ID | Question |
|---|---|
| Q2 | Confirm on a unit that `F0 43 10 18 5A 00 F7` enters test mode: send it, observe the screen, and run **no** write or Factory-Set item (read-only) |
| Q3 | Does the screen dump (U6) answer on a unit, and is a dark dot a 1 or a 0? |
| Q4 | The code answers XG requests only with `XG PARM OUT` on, which is off after a factory reset. Does that explain the quirk reported by [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor), that `4C` requests are ignored? |
| Q5 | Read the MAIN and SUB ROM versions off a real unit (the test mode shows them); is it the 1.10 studied here? |
| Q6 | The sub-CPU ROM, which would map the tone-generator command path and the SWP00 driver, has not been read |


# Yamaha QY70: hardware

No schematic was held. The CPU and memory map are read from the Ver 1.10 main-CPU ROM; the chip list and the
bus/port roles are corroborated by a [reported service-manual parts list](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) and by [MAME's port map](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (both built from
the service manual). **No unit has been examined.**

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Hitachi **HD6413002FP16 = H8/3002** (H8/300H core, 24-bit advanced mode), **10.0 MHz**; drives the panel, LCD, MIDI and sequencer; runs Hitachi's **HI8-3H** real-time kernel (the image carries the string `HI8-3H V2.1 (c) Hitachi, Ltd. 1995.`) | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code (clock agrees with the serial divisor and the on-chip I/O layout; kernel string read) |
| H2 | Sub CPU | a second **HD6413002FP16 (H8/3002) at 12.0 MHz**, with its own 8 Mbit ROM and SRAM; it drives the tone generator and is spoken to by the main CPU over a handshaking port. Its firmware is a separate ROM, not studied here | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| H3 | Tone generator | Yamaha **SWP00** (`TC203C060AF-001`, 33.8688 MHz) — the same AWM2 + effects engine family as the MU50 — with an 18-bit NEC DAC | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| H4 | Polyphony / parts | 32-note polyphony; 16-part XG multi-timbral; 519 normal voices and 20 drum kits (from the voice tables in ROM and the XG set) | documented; code (voice/kit name tables in ROM) |
| H5 | Memory | 2 MB main mask ROM; 128 KB + 32 KB external SRAM; 32 Mbit wave ROM; H8/3002 on-chip RAM/I-O (see the map) | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| H6 | Power / backup | runs on six AA cells or a PA-3C adaptor; a **CR2032** backup cell holds user memory (the firmware warns when it is low) | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code (the warning string) |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | HD6413002FP16 (H8/3002), 10 MHz | main CPU (this ROM): panel, LCD, MIDI, sequencer | on-chip I/O at `0xFFF000`–`0xFFFFFF` | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code |
| C2 | HD6413002FP16 (H8/3002), 12 MHz | sub CPU: tone-generator controller | reached through the sub-CPU port at `0x400000` | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C3 | Yamaha SWP00 (`TC203C060AF-001`), 33.8688 MHz | AWM2 tone generator + effects, driven by the sub CPU | — | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C4 | main mask ROM `XT34410` (`341MV030`), 2 MB / 16 Mbit | main-CPU program + XG voice/drum-kit name tables + sequencer/arranger data | `0x000000`–`0x1FFFFF` | code |
| C5 | sub-CPU ROM `XT650A0`, 8 Mbit | sub-CPU firmware (not available to read) | sub-CPU bus | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C6 | wave ROM `XT346A00`, 32 Mbit | the SWP00's PCM samples — **not** in the 2 MB main image | SWP00 bus | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C7 | SRAM `HM628128`, 128 KB | user songs / patterns / phrases | `0x200000`–`0x21FFFF` | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C8 | SRAM `M5M5256`, 32 KB | work area and saved settings (battery-backed) | `0x600000`–`0x607FFF` | code |
| C9 | Toshiba **T6963C** graphic LCD controller | the display | `0x440000` / `0x440001` | code (access pattern); reported (part from [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) / [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |

## Memory map

The main CPU's map, found by reading the Ver 1.10 program and cross-checked against [MAME's port map](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (which was
written from the service manual).

| ID | Range or address | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x1FFFFF` | the 2 MB main mask ROM (`XT34410`). Program roughly `0x000100`–`0x0D6000`; above that the XG voice/drum-kit name tables and the sequencer/arranger data. (PCM lives in the wave ROM, not here) | code |
| A2 | `0x200000`–`0x21FFFF` | external SRAM, 128 KB: user songs / patterns / phrases. Cleared and re-initialised at boot when the RAM magic is absent | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| A3 | `0x400000` | **sub-CPU port**: the main CPU polls port B (`0xFFFFD6`) for the sub-CPU's ready (SBSY) line, then writes a command/data byte here — the path to the sub CPU, and so to the SWP00 | code (access); role reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) / [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| A4 | `0x440000` / `0x440001` | **T6963C graphic LCD**: a byte is written to `0x440000` after waiting for `0x440001` bits 0–1 = `11` (the T6963C STA0/STA1 ready flags) | code (access); part reported |
| A5 | `0x480000` | **front-panel key-matrix read latch** (8 rows). Columns are strobed active-low on port A (DDR `0xFFFFD1`, data `0xFFFFD3`); the rows read back here | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| A6 | `0x600000`–`0x607FFF` | external SRAM, 32 KB (battery-backed): work area and saved settings. Holds the init magic `0x51593758` = ASCII **"QY7X"** at `0x604404`; a valid magic means user memory survived power-off. The test-entry flag (see the undocumented MIDI notes) sits here at `0x600ee1` | code |
| A7 | `0xFFF000`–`0xFFFFFF` | H8/3002 on-chip RAM and I/O: ports, two serial channels (SCI0/SCI1), timers, A/D, DMA, interrupt controller | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |

The A/D converter is used for inputs, not audio: channel 0 reads the main-battery voltage, channel 2 reads the
**HOST SELECT** switch position, and channel 4 reads the backup-battery voltage [reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) / [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/))].

MIDI OUT and one MIDI IN path are on the main CPU's serial channel SCI0; the other MIDI IN path and the TO HOST
port are on SCI1. DIN MIDI is 31250 baud (SCI0's rate divisor is fixed at that); SCI1's divisor is one of two
values — 31250 or roughly 38400 — chosen by the HOST SELECT position [code; port routing reported].

## Sources

No schematic held. The chip list is reported from [Paul Drongowski's service-manual write-up](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); the port roles are
cross-checked against [MAME's QY70 driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp). Details in [sources.md](sources.md).


# Yamaha QY70: boot and firmware

From the Ver 1.10 main-CPU ROM and [reported service-manual facts](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/). The QY70's main program is a **mask ROM**: it
cannot be reflashed, so there is no in-field firmware path. **Nothing here has been tried on a unit**, including
the key combination.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Main program | a single **mask ROM** (`XT34410` / `341MV030`), 2 MB / 16 Mbit, a 42-pin `27C160`-class device. There is **no update loader** in the image: a mask ROM cannot be rewritten | code |
| F2 | Sub CPU | a separate ROM (`XT650A0`, 8 Mbit) carries the sub-CPU firmware; it was not available to read | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F3 | Wave ROM | a separate ROM (`XT346A00`, 32 Mbit) holds the SWP00's PCM; not part of the main image | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F4 | Distribution | there is no owner-installable firmware file: the OS ships only on the mask ROM soldered or socketed in the unit | code; inferred |
| F5 | Version studied | the image's version string and test-mode text read **MAIN ROM Ver 1.10, 29 May 1997**, and **SUB CPU Ver 1.00** | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The main CPU starts from the mask ROM at `0x000000` and brings up the HI8-3H kernel | code |
| B2 | It checks the battery-backed work RAM for the marker `0x51593758`. If the marker is wrong, if Factory Set was armed in test mode, or if OCT DOWN, OCT UP and the leftmost black key (F#) are held, user memory is erased without a question | code |
| B3 | At power-on it reads the key matrix at `0x480000` for three combinations: SONG + PATTERN + ▶▶ (test mode, checked first), OCT DOWN + OCT UP + leftmost F# (erase), OCT DOWN + OCT UP + leftmost white key, E (turns on the screen dump) | code; reported (the matrix read, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| B4 | If the test-entry condition is met — either the key combination, or the test-entry flag at `0x600ee1` set by the SysEx message — the firmware starts in **TEST** mode; otherwise it starts normally | code |

### Factory test mode

The firmware has a full factory **TEST** mode with its own screens (headed `QY70 TEST`, with AUTO / MANUAL / MIDI
sub-modes). Its menu, read from the strings at `0x0d358c`, offers these items [code]:

| ID | No. | Item |
|---|---|---|
| L1 | 01 | RAM R/W |
| L2 | 02 | RAM Battery |
| L3 | 03 | Power Battery |
| L4 | 04 | LCD Check |
| L5 | 05 | LED Check |
| L6 | 06 | Panel Switch |
| L7 | 07 | MIDI (IN/OUT) |
| L8 | 08 | HOST SELECT |
| L9 | 09 | TO HOST |
| L10 | 10 | WAVE ROM |
| L11 | 11 | PCM SIN 1kHz L |
| L12 | 12 | PCM SIN 1kHz R |
| L13 | 13 | Factory Set |
| L14 | 14 | Exit |

Test mode also displays the SUB CPU version and a key-name readout for every panel key. **Factory
Set** erases user memory: from the main menu with no question, and as test 13 it is armed as soon as it opens, so answering NO
doesn't stop the next start from erasing. RAM R/W writes to 30 test addresses and puts each value back [code].

### Two ways into test mode

| ID | Entry | Detail | Tag |
|---|---|---|---|
| E1 | Power-on key combination | hold **SONG + PATTERN + ▶▶ (forward)** while switching on. From the test screen, the **Factory Set** item is the service factory-reset. (A second combination, OCT DOWN + OCT UP + the leftmost F#, erases user memory at once; it doesn't enter test mode [code; reported: [QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)].) | reported ([Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450), [MAME](https://github.com/mamedev/mame/pull/16906)) |
| E2 | Over MIDI | send `F0 43 10 18 5A 00 F7`. The handler sets the test-entry flag at `0x600ee1` and reboots; the next boot comes up on the test mode's MIDI screen | code; **untested on hardware** |

E2 is an undocumented service path found in no maker document or other project. Because test mode can run RAM-write
tests and Factory Set, treat it as **destructive until proven otherwise**: if ever tried on a unit, confirm only
far enough to see the test screen, and run no write or Factory-Set item.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | **none**. The main program is a mask ROM with no loader; it cannot be reflashed | code |
| U2 | Custom firmware | not feasible without **physically replacing the chip** (the main ROM is a 42-pin `27C160`-class device). The sub-CPU and wave ROMs would each need their own replacement image, which are not held | code; inferred |
| U3 | User data | user songs/patterns/phrases live in battery-backed SRAM and are saved/restored over MIDI or TO HOST as the native `5F` sequencer bulk format — this is data, not firmware | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the SysEx test-mode entry (E2) on a unit — observe the screen only, run no write/Factory-Set item |
| Q2 | Read the MAIN and SUB ROM versions off a unit via the test screen; is it the 1.10 studied? |
| Q3 | Map the sub-CPU ROM (`XT650A0`) and the SWP00 command path |
| Q4 | Does the three-key start for the screen dump work on a unit ([midi-undocumented.md](midi-undocumented.md), U6)? |


# Yamaha QY70: file and filesystem formats

Where the QY70 keeps user data, read from the Ver 1.10 main-CPU ROM. It has no removable media on this model:
songs, patterns and settings live in battery-backed SRAM. The firmware (mask ROM) and update path are in
[boot-and-firmware.md](boot-and-firmware.md); the native-sequencer bulk dump is in
[midi-documented.md](midi-documented.md). Below is the storage itself.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | external SRAM (128 KB, `HM628128`, at 0x200000) | the user **songs, patterns and phrases**; cleared and re-initialised at boot if the RAM magic is absent | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| M2 | battery-backed SRAM (32 KB, `M5M5256`, at 0x600000) | the work area and the **saved settings**; holds the init magic `0x51593758` = ASCII "QY7X" at 0x604404, which marks user memory as valid | code |
| M3 | mask ROM (2 MB) and wave ROM (32 Mbit) | the firmware, the XG voice/drum-kit tables and the PCM samples (not user data) | code; reported |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | a **song / pattern / phrase** | dumped over SysEx as the native sequencer's 147-byte blocks (model `5F`); see [midi-documented.md](midi-documented.md). The in-SRAM byte layout has not been decoded from this image | documented; code |
| C2 | the **"QY7X" magic** | the four bytes at 0x604404 that mark the battery SRAM as holding valid user memory; their absence triggers the boot re-initialisation of M1 | code |

There is no filesystem: user memory is a fixed region of SRAM, read and written in place and transferred over
SysEx.


# Yamaha QY70: menu map

Every screen of the front panel that the owner's manual or the **Ver 1.10** firmware shows: song and pattern play,
voice, effect, play effects, recording, edit, the 25 song jobs, the 24 pattern jobs, utility, the dialogs and the
factory test. Screens and settings come from the manual, with the names checked against the strings in the ROM; what
each key does in each screen was read in the code. **Nothing here has been tried on a unit.**

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route qy70 STATE` prints a
route.

## Panel

Keys act when pressed. No key has a remote command: the MIDI messages that do the same job as a key are under "Remote
navigation".

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SONG | song play, then `SONG VOICE`, then `SONG EFFECT`, going round; from pattern mode: song play | none | documented; code |
| C2 | PATT | the same for pattern mode | none | documented; code |
| C3 | SHIFT | held: SHIFT+SONG and SHIFT+PATT go round backwards; SHIFT+black key types a number, SHIFT+leftmost key (E) its sign; SHIFT+−1 or +1 on a voice jumps a category; SHIFT+F1, F2, F4: see M83 to M86 | none | documented; code |
| C4 | MENU | opens a list of up to four names over the right of the screen, one per F key; again: closes it | none | documented; code |
| C5 | F1 F2 F3 F4 | right of the display, top to bottom: pick from the open menu, or work the label beside them (`cler`, `del`, `ers`, `set all`…) | none | documented; code |
| C6 | EXIT | closes a menu; otherwise one level up; also answers NO | none | documented; code |
| C7 | LEFT RIGHT UP DOWN | move the cursor (highlighted item). The unit remembers the place in song play, pattern play and the job lists | none | documented; code |
| C8 | −1/NO, +1/YES | change the item at the cursor; held: repeats, faster with the other one held too; answer a question | none | documented |
| C9 | ENTER | takes a number typed with SHIFT (it flashes until then); opens a job; runs a job; inserts an event; takes a changed event | none | documented; code |
| C10 | REC (●) | arms recording, again: disarms. Red LED | none | documented; code |
| C11 | PLAY (▶) | plays; records when armed. Green LED flashes at the tempo. SHIFT+PLAY: repeat play | FB, see N3 | documented; code |
| C12 | STOP (■) | stops; the only way out of step recording. SHIFT+STOP: jump to where you stopped from | FC, see N3 | documented; code |
| C13 | TOP, BWD, FWD | to the top (SHIFT: jump to the top), measure back, measure on (SHIFT: jump off) | none | documented |
| C14 | OCT DOWN, OCT UP | octave of the micro keyboard; both: back to 0; while a note is held: pitch bend, modulation | none | documented |
| C15 | micro keyboard, 25 keys | plays the track at the cursor. White keys from the left: INTRO, MAIN A, MAIN B, FILL AB, FILL BA, ENDING, BLANK (pick the section when the cursor is on the style or section); black keys 1 to 0; the rest pick chord roots and types when the cursor is on the chord | section keys: N1 | documented |
| C16 | POWER | slide switch, left side. User data is kept by a battery | none | documented |
| C17 | VOLUME, CONTRAST, HOST SELECT | sound level (left); display contrast (rear); MIDI or the computer port (side) | none | documented |

**What each button does in each mode** [code; the main uses are documented]. "–" = nothing happens.
Stopped, unless it says so.

| ID | Where | SONG / PATT | MENU | EXIT | REC | PLAY | STOP |
|---|---|---|---|---|---|---|---|
| B1 | song or pattern play, stopped | own key: voice; other key: the other mode | menu | – | arms | plays | no change of screen |
| B2 | song or pattern playing | own key: voice, still playing; other key: – | menu, but only `Play Fx` works (pattern: the F keys otherwise –) | – | – | – | stops |
| B3 | a demo song selected | – | – | – | – | plays | stops |
| B4 | song voice, effect send, voice edit, drum edit | SONG: from a sub-page to the mixer, from there to effect | menu | sub-page: mixer; mixer: play | **arms, and you stay on the page** | plays; records when armed | stops; disarms |
| B5 | pattern voice pages | PATT: the same | menu | the same | – | plays | stops |
| B6 | effect pages | from an edit page to the connection page, from there to play | menu | the same way | – | plays | stops |
| B7 | play fx | play | menu | play | – | plays | stops |
| B8 | record standby | own key: voice; other key: the other mode. Both disarm | – | disarms | disarms | records, or opens step recording | disarms |
| B9 | realtime recording running | – | – | – | – | – | stops, back to play |
| B10 | step recording | – | only on Pt and Cd | closes a menu, otherwise – | – | – | back to play |
| B11 | event list of an edit | play of that mode; –  while it plays | menu; – while it plays | play; – while it plays | – | plays in place | stops |
| B12 | edit of Pt or Cd | play of that mode | menu | song play | – | – | – |
| B13 | insert, XG view, view filter | play of that mode | – | the event list | – | – | – |
| B14 | phrase table | play of that mode | – | the event list | – | plays | stops |
| B15 | job list | play of that mode | menu (jumps by category) | play | – | – | – |
| B16 | a job | play of that mode | – | the job list | – | – | – |
| B17 | utility | play of that mode | menu | the mode you came from | – | – | – |
| B18 | a menu is open | closes it, and from another mode or page also goes there | closes | closes | – | – | – |

Four rules on top of that [code]:

- **A message on the display takes the next key press.** The press only clears it; press again to act. `Completed !` and
  `Now Bulk Mode` also go away by themselves.
- A question takes only −1/NO, EXIT and +1/YES.
- While a micro-keyboard key is held, only −1, +1, the OCT keys and other keyboard keys are read; with a
  menu open only SONG, PATT, MENU, F1 to F4, EXIT and SHIFT.
- With the number of a job typed (SHIFT+black keys), the next ENTER takes the number and opens that job from the list.

## Overview

```mermaid
stateDiagram-v2
    off --> song_play: power on
    off --> test: SONG+PATT+FWD at power on
    song_play --> pattern_play: PATT
    pattern_play --> song_play: SONG
    song_play --> song_voice: SONG
    song_voice --> song_effect: SONG
    song_effect --> song_play: SONG
    pattern_play --> pattern_voice: PATT
    pattern_voice --> pattern_effect: PATT
    pattern_effect --> pattern_play: PATT
    song_play --> song_rec: REC
    pattern_play --> patt_rec: REC
    song_play --> menu_song: MENU
    pattern_play --> menu_pattern: MENU
    menu_song --> song_groove: F1 Play Fx
    menu_song --> song_list: F2 Job
    menu_song --> song_edit: F3 Edit
    menu_song --> utility: F4 Utility
    menu_pattern --> pattern_groove: F1 Play Fx
    menu_pattern --> patt_list: F2 Job
    menu_pattern --> patt_edit: F3 Edit
    menu_pattern --> utility: F4 Utility
    song_list --> song_job: ENTER
    patt_list --> patt_job: ENTER
    song_job --> ask: no undo possible
    patt_job --> ask: no undo possible
```

## States

The display names the mode top left: `SONG` or `PATT`, and `(UTILITY)`; in effect pages a small S or P. Menus and
job lists are states too, because a key works differently there.

### Play, voice and effect

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `song.play` | `SONG`, song number and name, measure, tempo; tracks `Pt Cd Tm 1`…; style, section and chord below | (home) | song 01–20 (demos 21–23), measure, tempo 25–300, time signature, velocity `VELO`, transpose `TRNS` ±24, fingered chord `FNGR`, `JUMP`, track, style (000 off, 001–128, U01–U64, 129 end), section, chord | documented; code |
| S2 | `song.playing` | the same, green LED flashing at the tempo | PLAY | the same, live: mute, tempo, style, section, chord | documented; code |
| S3 | `song.demo` | the same with song 21, 22 or 23. **Most keys are dead** (H12) | +1/YES to song 21 | song number; PLAY, STOP | documented; code |
| S4 | `song.voice` | mixer: `Mute/Solo`, a column per track: `M/S`, `VOICE`, `PAN`, `VOLUME`; plus `mst` and `pat` | SONG | mute, solo, voice, pan, volume of each track; master and pattern volume | documented; code |
| S5 | `song.effect-send` | a column per track: `REVERB`, `CHORUS`, `VARI.`, `DRY` | SONG, MENU, F1 | the sends; with the variation as insertion: on or off, and no `DRY` | documented; code |
| S6 | `song.voice-edit` | a column per track: `PB`, `CUT`, `RES`, `A`, `D`, `R` | SONG, MENU, F2 | bend range, cutoff, resonance, attack, decay, release | documented; code |
| S7 | `song.drum-edit` | one drum instrument: `PICH REV VAR PAN LVL CUT RES DECAY` | SONG, MENU, F3 | per instrument of `Ds1` or `Ds2`; a key of the micro keyboard picks the instrument | documented; code |
| S8 | `song.effect` | connection picture: `REVERB`, `CHORUS`, `VARIATION`, `INSERTION`/`SYSTEM` | SONG, SONG | the three types, the sends between them, variation as insertion or system. **Not heard while Pt has data**: then the pattern’s variation is used | documented; code |
| S9 | `song.reverb-edit` | `REVERB EDIT`, `Type` | SONG, SONG, MENU, F1 | type and its main parameters | documented; code |
| S10 | `song.chorus-edit` | `CHORUS EDIT`, `Type` | SONG, SONG, MENU, F2 | type and its main parameters | documented; code |
| S11 | `song.vari-edit` | `VARIATION EDIT`, `Type` | SONG, SONG, MENU, F3 | type and its main parameters | documented; code |
| S12 | `song.groove` | `M/S`, `FX THRU`, `GROOVE TEMPLT`, `TIMING`, `VELOC` | MENU, F1, MENU, F1 | per track: bypass, template, timing 0–200, velocity 0–200; kept with the song, not written into the notes | documented; code |
| S13 | `song.drum-table` | `M/S`, `FX THRU`, `DRUM TABLE` | MENU, F1, MENU, F2 | per track: which drum is swapped for which | documented; code |
| S14 | `pattern.play` | `PATT`, style, section, `1/2M`, `VEL`, tempo, chord, `FNGR`, `cler`; four of the tracks `D1 D2 PC BA C1 C2 C3 C4` | PATT | style 001–128 or U01–U64, section, length 1–8 measures, tempo, time signature, chord; per track a preset or user phrase | documented; code |
| S15 | `pattern.playing` | the same, green LED flashing | PATT, PLAY | the same, live | documented; code |
| S16 | `pattern.voice` | mixer of the 8 tracks; `--` = the phrase’s own voice; no `mst`, `pat` | PATT, PATT | mute, solo, voice, pan, volume | documented; code |
| S17 | `pattern.effect-send` | as in song mode | PATT, PATT, MENU, F1 | the sends | documented; code |
| S18 | `pattern.voice-edit` | as in song mode | PATT, PATT, MENU, F2 | as in song mode | documented; code |
| S19 | `pattern.drum-edit` | as in song mode, for `Ds3` | PATT, PATT, MENU, F3 | as in song mode | documented; code |
| S20 | `pattern.effect` | connection picture; only `VARIATION` is lit | PATT, PATT, PATT | variation type, its sends. Reverb is always `HALL 1`, chorus `CHORUS 1` | documented; code |
| S21 | `pattern.vari-edit` | `VARIATION EDIT`, `Type` | PATT, PATT, PATT, MENU, F3 | type and its main parameters | documented; code |
| S22 | `pattern.groove` | as in song mode | PATT, MENU, F1, MENU, F1 | as in song mode; kept with a user style | documented; code |
| S23 | `pattern.drum-table` | as in song mode | PATT, MENU, F1, MENU, F2 | as in song mode | documented; code |

### Record

Which kind of recording comes up is remembered from last time [code]; the factory choice is replace.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S24 | `song-rec.standby` | red LED; `REC REPLACE`, `REC OVERDUB`, `REC STEP` or multi, and the selectors `REPL OVER STEP MULTI` | REC | track (cursor on Pt, Cd, Tm or 1–16), kind of recording (+1 or ENTER on a selector). Pt and Cd: replace or step; Tm: replace only | documented; code (ENTER) |
| S25 | `song-rec.running` | red LED, count-in from −01, then the measure | REC, PLAY | what you play; Pt: style and section, Cd: chord, Tm: tempo | documented; code |
| S26 | `song-rec.step` | `REC STEP TR=01`, `MEAS`, `STEP`, `VELO`, `GATE`; F1 `del`, F2 `Bdl`, F3 `rst`, F4 `tie` | REC, PLAY | step length, velocity, gate; notes on the keys. F1 to F4: delete, back delete, rest, tie | documented; code |
| S27 | `song-rec.step-pattern` | `REC STEP TR=Pt`; per measure `METER`, `STYLE`, `SECTION`; F1 `ers` | REC, PLAY | the three per measure; F1 erases the one at the cursor | documented; code |
| S28 | `song-rec.step-chord` | `REC STEP TR=Cd`; a grid of chords; F1 `ers` | REC, PLAY | chords on the keys, OCT UP: syncopation, OCT DOWN: bass; F1 erases | documented; code |
| S29 | `song-rec.chord-sound` | a box `Sound`, on or off | REC, PLAY, MENU, F3 | whether chords sound while entered | documented; code |
| S30 | `song-rec.voice-armed` | the voice page you were on; only the red LED shows it | SONG, REC | the voice page | code |
| S31 | `song-rec.voice-running` | the voice page, red LED, green LED flashing | SONG, REC, PLAY | the voice page: changes can be made while recording | code |
| S32 | `patt-rec.standby` | red LED; `REC OVERDUB` or `REC STEP`; `OVER`, `STEP`, `TYPE`, voice | PATT, REC | kind of recording, phrase type (`Bypass`, `Bass`, `Chord 1`, `Chord 2`, `Parallel`), phrase voice | documented; code |
| S33 | `patt-rec.running` | red LED; the pattern goes round | PATT, REC, PLAY | notes, added on each round; SHIFT+key erases that note while held | documented; code |
| S34 | `patt-rec.step` | `REC STEP` for the phrase; F1 to F4 as in song mode | PATT, REC, PLAY | as `song-rec.step` | documented; code |

### Edit

When memory is too full to work in, `Memory Full` appears in place of the page [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S35 | `song-edit.notes` | `SONG EDIT`, `TR=01`; one event per line from `=== Top ===` to `=== End ===`; F1 `del` | MENU, F3 | place, pitch, gate, velocity or data of the event. A changed line **flashes until ENTER**; moving to another line drops the change | documented; code |
| S36 | `song-edit.pattern` | the step display of Pt; `ers` | MENU, F3 | as `song-rec.step-pattern` | documented; code |
| S37 | `song-edit.chord` | the step display of Cd; `ers` | MENU, F3 | as `song-rec.step-chord` | documented; code |
| S38 | `song-edit.chord-sound` | a box `Sound`, on or off | MENU, F3, MENU, F3 | as `song-rec.chord-sound` | documented; code |
| S39 | `song-edit.insert` | `EDIT Insert`; the new event above, the neighbour below | MENU, F3, MENU, F1 | −1 and +1 choose the kind: note, `PB`, `PC`, `CC`, `CAT`, `PAT`, `RPN`, `NRPN`, `Exc`, then six `XG` kinds (Tm: tempo only); its place and data; ENTER inserts | documented; code |
| S40 | `song-edit.xg-view` | `EDIT XG View`, one tick box | MENU, F3, MENU, F2 | +1 ticks: XG events shown by name | documented; code |
| S41 | `song-edit.view-filter` | `EDIT ViewFilter`, nine tick boxes; `set all`, `clear all` | MENU, F3, MENU, F3 | which kinds of event the list shows; hidden events are still there | documented; code |
| S42 | `patt-edit.notes` | `PATT EDIT`, the phrase as a list; `del` | PATT, MENU, F3 | as `song-edit.notes`. A preset phrase can be looked at, not changed | documented; code |
| S43 | `patt-edit.insert` | `EDIT Insert` | PATT, MENU, F3, MENU, F1 | as in song mode | documented; code |
| S44 | `patt-edit.xg-view` | `EDIT XG View` | PATT, MENU, F3, MENU, F2 | as in song mode | documented; code |
| S45 | `patt-edit.view-filter` | `EDIT ViewFilter` | PATT, MENU, F3, MENU, F3 | as in song mode | documented; code |
| S46 | `patt-edit.phrase-table` | `EDIT PhraseTable` | PATT, MENU, F3, MENU, F4 | `TYPE`, `PHRASE VOICE`, `SOURCE CHORD`, `LO LIMIT`, `HI LIMIT`, `CURRENT CHORD`, `FNGR`, `HI KEY`; on a preset phrase only current chord and `FNGR` | documented; code |

### Utility and the menus

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S47 | `utility.system` | `(UTILITY)System` | MENU, F4, MENU, F1 | `CLICK MODE`, `CLICK BEAT`, `REC COUNT` (off, 1–8), `MASTER TUNE`, `SYSTEM EXCLUSIVE INTERVAL TIME` | documented; code |
| S48 | `utility.midi` | `(UTILITY)MIDI` | MENU, F4, MENU, F2 | `MIDI SYNC`, `MIDI CONTROL` (off, in, out, in/out), `ECHO BACK`, `LOCAL ON/OFF`, `MIDI FILTER`, `PATT OUT CH`, `XG PARM OUT` | documented; code |
| S49 | `utility.bulk-dump` | `(UTILITY)Bulk Dump`, `BULK DATA` | MENU, F4, MENU, F3 | song, style or all; which number. Opens on the song or style you came from | documented; code |
| S50 | `utility.fingered-zone` | `(UTILITY)FingeredZone`, a keyboard | MENU, F4, MENU, F4 | `FINGERED`, `MIDI CHANNEL`, `LOW`, `HIGH` | documented; code |
| S51 | `menu.song` | `Play Fx`, `Job`, `Edit`, `Utility` | MENU | nothing | documented; code |
| S52 | `menu.pattern` | the same four | PATT, MENU | nothing | documented; code |
| S53 | `menu.song-playing` | the same four; only F1 works | PLAY, MENU | nothing | code |
| S54 | `menu.pattern-playing` | the same four; only F1 works | PATT, PLAY, MENU | nothing | code |
| S55 | `menu.song-voice` | `Effect Send`, `Voice Edit`, and `Drum Edit` if the track has a `Ds1` or `Ds2` voice | SONG, MENU | nothing | documented; code |
| S56 | `menu.pattern-voice` | the same; `Drum Edit` for `Ds3` | PATT, PATT, MENU | nothing | documented; code |
| S57 | `menu.song-effect` | `Reverb Edit`, `Chorus Edit`, `Vari. Edit` | SONG, SONG, MENU | nothing | documented; code |
| S58 | `menu.pattern-effect` | `Vari. Edit` on F3, the rest dashes | PATT, PATT, PATT, MENU | nothing | documented; code |
| S59 | `menu.song-fx` | `Groove`, `Drum Table` | MENU, F1, MENU | nothing | documented; code |
| S60 | `menu.pattern-fx` | `Groove`, `Drum Table` | PATT, MENU, F1, MENU | nothing | documented; code |
| S61 | `menu.utility` | `System`, `MIDI`, `Bulk Dump`, `Fingered Zone` | MENU, F4, MENU | nothing | documented; code |
| S62 | `menu.song-edit` | `Insert`, `XG View`, `View Filter` | MENU, F3, MENU | nothing | documented; code |
| S63 | `menu.pattern-edit` | `Insert`, `XG View`, `View Filter`, `Phrase Table` | PATT, MENU, F3, MENU | nothing | documented; code |
| S64 | `menu.edit-pattern` | `Pattern`, `Chord`: while Pt is edited | MENU, F3, MENU | nothing | documented; code |
| S65 | `menu.edit-chord` | `Pattern`, `Chord`, `Sound`: while Cd is edited | MENU, F3, MENU | nothing | documented; code |
| S66 | `menu.step-pattern` | `Pattern`, `Chord`: in step recording of Pt | REC, PLAY, MENU | nothing | documented; code |
| S67 | `menu.step-chord` | `Pattern`, `Chord`, `Sound`: in step recording of Cd | REC, PLAY, MENU | nothing | documented; code |
| S68 | `menu.song-list` | `Event`, `Measure`, `Track`, `Song` | MENU, F2, MENU | nothing | documented; code |
| S69 | `menu.pattern-list` | `Event`, `Phrase`, `Track`, `Pattern` | PATT, MENU, F2, MENU | nothing | documented; code |

### Displays, messages and questions

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S70 | `show.drum-keys` | which drum sits on which key | SHIFT+F1 | nothing; gone when you let go | documented; code |
| S71 | `show.memory` | `USED MEMORY`, a bar from 0% to 100% | SHIFT+F2 | nothing; gone when you let go | documented; code |
| S72 | `msg.message` | a box over the screen: `Completed !`, `No Data`, `Illegal Input`, `Memory Full`, `Preset Phrase`, `Preset Pattern`, `Preset Chord`, `Now Running`, `MIDI Buffer Full`, `HOST is OffLine`, `Checksum Error`, `Backup Batt.Low`, `Power Batt.Low`, `Factory Set`… | MENU, F2, MENU, F1, ENTER, ENTER | nothing | documented; code |
| S73 | `msg.sending` | `Transmitting..` | MENU, F4, MENU, F3, ENTER, +1/YES | nothing; keys are ignored until it is done | documented; code |
| S74 | `msg.bulk-mode` | the page you were on; any key: `Now Bulk Mode` | bulk mode on by SysEx | nothing | code |
| S75 | `ask.cant-undo` | `Can’t Undo Ok?` `(Yes/No)` | MENU, F2, MENU, F4, DOWN, ENTER, ENTER | nothing | documented; code |
| S76 | `ask.are-you-sure` | `Are You Sure?` `(Yes/No)` | MENU, F4, MENU, F3, ENTER | nothing | documented; code |

### Job lists and jobs

The list is headed `JOB LIST` with the number top right. It stops at both ends [code]. The job page is headed with the
job’s name. "Writes over" is what the job destroys besides the data it was told to work on. Undo = job 00 can take it
back, as long as nothing else has been recorded, edited or run since. `TR` = track, `M` = range of measures and beats.

**Song jobs**

| ID | State | You see | Path | Set here | Writes over | Undo | Tag |
|---|---|---|---|---|---|---|---|
| S78 | `song-job.00-undo` | `Undo/Redo` | MENU, F2, MENU, F1, UP, ENTER | nothing; shows the name of the last operation | – | runs back and forth | documented; code |
| S80 | `song-job.01-quantize` | `Quantize` | MENU, F2, MENU, F1, ENTER | `TR`, `M`, `Quantize`, `Strength`, `Swing Rate`, `Gate Time` | – | yes | documented; code |
| S82 | `song-job.02-modify-velocity` | `Modify Velocity` | MENU, F2, MENU, F1, DOWN, ENTER | `TR`, `M`, `SetAll`, `Rate`, `Offset` | – | yes | documented; code |
| S84 | `song-job.03-modify-gate-time` | `Modify GateTime` | MENU, F2, MENU, F1, DOWN x2, ENTER | `TR`, `M`, `SetAll`, `Rate`, `Offset` | – | yes | documented; code |
| S86 | `song-job.04-crescendo` | `Crescendo` | MENU, F2, MENU, F1, DOWN x3, ENTER | `TR`, `M`, `Range` | – | yes | documented; code |
| S88 | `song-job.05-transpose` | `Transpose` | MENU, F2, MENU, F1, DOWN x4, ENTER | `TR`, `M`, `Note`, `Transpose` | – | yes | documented; code |
| S90 | `song-job.06-shift-clock` | `Shift Clock` | MENU, F2, MENU, F1, DOWN x5, ENTER | `TR`, `M`, `Clock` | – | yes | documented; code |
| S92 | `song-job.07-chord-sort` | `Chord Sort` | MENU, F2, MENU, F1, DOWN x6, ENTER | `TR`, `M`, `Type` | – | yes | documented; code |
| S94 | `song-job.08-chord-separate` | `Chord Separate` | MENU, F2, MENU, F1, DOWN x7, ENTER | `TR`, `M`, `Clock` | – | yes | documented; code |
| S96 | `song-job.09-copy-event` | `Copy Event` | MENU, F2, MENU, F1, DOWN x8, ENTER | source `TR` and `M`, number of times, destination `TR` and `M`, `Transpose` | the destination measures | yes | documented; code |
| S98 | `song-job.10-erase-event` | `Erase Event` | MENU, F2, MENU, F1, DOWN x9, ENTER | `TR`, `M` | the measures stay, empty | yes | documented; code |
| S100 | `song-job.11-extract-event` | `Extract Event` | MENU, F2, MENU, F1, DOWN x10, ENTER | source `TR` and `M`, kind of event, destination `TR` or off | the events leave the source; destination off: they are thrown away | yes | documented; code |
| S102 | `song-job.12-create-continuous` | `CreateContinuous Data` | MENU, F2, MENU, F1, DOWN x11, ENTER | `TR`, `M`, kind of event, `Data`, `Clock`, `Curve`, number of times | – | yes | documented; code |
| S104 | `song-job.13-thin-out` | `Thin Out` | MENU, F2, MENU, F1, DOWN x12, ENTER | `TR`, `M`, kind of event | – | yes | documented; code |
| S106 | `song-job.14-time-stretch` | `Time Stretch` | MENU, F2, MENU, F1, DOWN x13, ENTER | `TR`, `M`, `Time` | – | yes | documented; code |
| S108 | `song-job.15-create-measure` | `Create Measure` | MENU, F2, MENU, F2, ENTER | where, how many, time signature | nothing; later measures move on | yes | documented; code |
| S110 | `song-job.16-delete-measure` | `Delete Measure` | MENU, F2, MENU, F2, DOWN, ENTER | `M` | the measures **in all tracks**; later ones move up | yes | documented; code |
| S112 | `song-job.17-copy-track` | `Copy Track` | MENU, F2, MENU, F3, ENTER | two `TR`; tick `Event`, `Play Effect`, `Voice` | the destination track | yes | documented; code |
| S114 | `song-job.18-mix-track` | `Mix Track` | MENU, F2, MENU, F3, DOWN, ENTER | two source `TR`, destination `TR` | the destination track | yes | documented; code |
| S116 | `song-job.19-clear-track` | `Clear Track` | MENU, F2, MENU, F3, DOWN x2, ENTER | `TR` (1–16, Pt, Cd, Tm, `Al`); tick `Event`, `Play Effect`, `Voice` | what is ticked | yes | documented; code |
| S118 | `song-job.20-expand-backing` | `Expand Backing` | MENU, F2, MENU, F3, DOWN x3, ENTER | nothing; writes Pt and Cd out as notes | **tracks 9–16**; `Ds2` if the pattern uses `Ds3` | yes | documented; code |
| S120 | `song-job.21-normalize` | `Normalize` | MENU, F2, MENU, F3, DOWN x4, ENTER | `TR`; writes the play effects into the notes | the play-effect settings go back to their start values | yes | documented; code |
| S122 | `song-job.22-copy-song` | `Copy Song` | MENU, F2, MENU, F4, ENTER | source and destination song | the destination song | yes | documented; code |
| S124 | `song-job.23-clear-song` | `Clear Song` | MENU, F2, MENU, F4, DOWN, ENTER | song 01–20 or `Al` | the song; `Al`: **all 20** | one song: yes; `Al`: **no** | documented; code |
| S126 | `song-job.24-song-name` | `Song Name` | MENU, F2, MENU, F4, DOWN x2, ENTER | 8 characters: cursor, then ENTER types; F1 moves on, F4 deletes | the name, at once: EXIT keeps it | **no** | documented; code |

**Pattern jobs**

| ID | State | You see | Path | Set here | Writes over | Undo | Tag |
|---|---|---|---|---|---|---|---|
| S128 | `patt-job.00-undo` | `Undo/Redo` | PATT, MENU, F2, MENU, F1, UP, ENTER | nothing; shows the name of the last operation | – | runs back and forth | documented; code |
| S130 | `patt-job.01-quantize` | `Quantize` | PATT, MENU, F2, MENU, F1, ENTER | `TR`, `M`, `Quantize`, `Strength`, `Swing Rate`, `Gate Time` | – | yes | documented; code |
| S132 | `patt-job.02-modify-velocity` | `Modify Velocity` | PATT, MENU, F2, MENU, F1, DOWN, ENTER | `TR`, `M`, `SetAll`, `Rate`, `Offset` | – | yes | documented; code |
| S134 | `patt-job.03-modify-gate-time` | `Modify GateTime` | PATT, MENU, F2, MENU, F1, DOWN x2, ENTER | `TR`, `M`, `SetAll`, `Rate`, `Offset` | – | yes | documented; code |
| S136 | `patt-job.04-crescendo` | `Crescendo` | PATT, MENU, F2, MENU, F1, DOWN x3, ENTER | `TR`, `M`, `Range` | – | yes | documented; code |
| S138 | `patt-job.05-transpose` | `Transpose` | PATT, MENU, F2, MENU, F1, DOWN x4, ENTER | `TR`, `M`, `Note`, `Transpose` | – | yes | documented; code |
| S140 | `patt-job.06-shift-clock` | `Shift Clock` | PATT, MENU, F2, MENU, F1, DOWN x5, ENTER | `TR`, `M`, `Clock` | – | yes | documented; code |
| S142 | `patt-job.07-chord-sort` | `Chord Sort` | PATT, MENU, F2, MENU, F1, DOWN x6, ENTER | `TR`, `M`, `Type` | – | yes | documented; code |
| S144 | `patt-job.08-chord-separate` | `Chord Separate` | PATT, MENU, F2, MENU, F1, DOWN x7, ENTER | `TR`, `M`, `Clock` | – | yes | documented; code |
| S146 | `patt-job.09-copy-event` | `Copy Event` | PATT, MENU, F2, MENU, F1, DOWN x8, ENTER | source `TR` and `M`, number of times, destination `TR` and `M`, `Transpose` | the destination measures | yes | documented; code |
| S148 | `patt-job.10-erase-event` | `Erase Event` | PATT, MENU, F2, MENU, F1, DOWN x9, ENTER | `TR`, `M` | the measures stay, empty | yes | documented; code |
| S150 | `patt-job.11-extract-event` | `Extract Event` | PATT, MENU, F2, MENU, F1, DOWN x10, ENTER | source `TR` and `M`, kind of event, destination `TR` or off | the events leave the source; destination off: they are thrown away | yes | documented; code |
| S152 | `patt-job.12-create-continuous` | `CreateContinuous Data` | PATT, MENU, F2, MENU, F1, DOWN x11, ENTER | `TR`, `M`, kind of event, `Data`, `Clock`, `Curve`, number of times | – | yes | documented; code |
| S154 | `patt-job.13-thin-out` | `Thin Out` | PATT, MENU, F2, MENU, F1, DOWN x12, ENTER | `TR`, `M`, kind of event | – | yes | documented; code |
| S156 | `patt-job.14-time-stretch` | `Time Stretch` | PATT, MENU, F2, MENU, F1, DOWN x13, ENTER | `TR`, `M`, `Time` | lengthened: what is past the end of the pattern is cut off | yes | documented; code |
| S158 | `patt-job.15-copy-phrase` | `Copy Phrase` | PATT, MENU, F2, MENU, F2, ENTER | source phrase (preset or user), destination `TR` | the destination track; a phrase longer than the pattern is cut | yes | documented; code |
| S160 | `patt-job.16-get-phrase` | `Get Phrase` | PATT, MENU, F2, MENU, F2, DOWN, ENTER | source song, `TR`, `M`; destination `TR` | the destination track | yes | documented; code |
| S162 | `patt-job.17-put-phrase` | `Put Phrase` | PATT, MENU, F2, MENU, F2, DOWN x2, ENTER | source `TR`; destination song, `TR`, `M` | **the song’s** data at the destination | yes | documented; code |
| S164 | `patt-job.18-copy-track` | `Copy Track` | PATT, MENU, F2, MENU, F3, ENTER | style, section, `TR`, twice; the same three tick boxes | the destination track | yes | documented; code |
| S166 | `patt-job.19-mix-track` | `Mix Track` | PATT, MENU, F2, MENU, F3, DOWN, ENTER | two source `TR`, destination `TR` | the destination track | yes | documented; code |
| S168 | `patt-job.20-clear-track` | `Clear Track` | PATT, MENU, F2, MENU, F3, DOWN x2, ENTER | `Section`, `TR`; tick `Event & Patch`, `Play Effect`, `Voice` | what is ticked | yes | documented; code |
| S170 | `patt-job.21-copy-pattern` | `Copy Pattern` | PATT, MENU, F2, MENU, F4, ENTER | style and section, twice | the destination section or style | yes | documented; code |
| S172 | `patt-job.22-clear-pattern` | `Clear Pattern` | PATT, MENU, F2, MENU, F4, DOWN, ENTER | style U01–U64 or `All`, section or `All` | the sections; style `All`: **all 64** | some: yes; style `All`: **no** | documented; code |
| S174 | `patt-job.23-style-name` | `Style Name` | PATT, MENU, F2, MENU, F4, DOWN x2, ENTER | as `Song Name` | the name, at once; on a preset style it is lost with the next style | **no** | documented; code |

The places in the two lists, needed for the routes: 01–14 are the event jobs; song 15–16 measure, 17–21 track, 22–24
song; pattern 15–17 phrase, 18–20 track, 21–23 pattern.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S77 | `song-list.00-undo` | `00 Undo/Redo` highlighted | MENU, F2, MENU, F1, UP | nothing; ENTER opens it | documented; code |
| S79 | `song-list.01-quantize` | `01 Quantize` highlighted | MENU, F2, MENU, F1 | nothing; ENTER opens it | documented; code |
| S81 | `song-list.02-modify-velocity` | `02 Modify Velocity` highlighted | MENU, F2, MENU, F1, DOWN | nothing; ENTER opens it | documented; code |
| S83 | `song-list.03-modify-gate-time` | `03 Modify Gate Time` highlighted | MENU, F2, MENU, F1, DOWN x2 | nothing; ENTER opens it | documented; code |
| S85 | `song-list.04-crescendo` | `04 Crescendo` highlighted | MENU, F2, MENU, F1, DOWN x3 | nothing; ENTER opens it | documented; code |
| S87 | `song-list.05-transpose` | `05 Transpose` highlighted | MENU, F2, MENU, F1, DOWN x4 | nothing; ENTER opens it | documented; code |
| S89 | `song-list.06-shift-clock` | `06 Shift Clock` highlighted | MENU, F2, MENU, F1, DOWN x5 | nothing; ENTER opens it | documented; code |
| S91 | `song-list.07-chord-sort` | `07 Chord Sort` highlighted | MENU, F2, MENU, F1, DOWN x6 | nothing; ENTER opens it | documented; code |
| S93 | `song-list.08-chord-separate` | `08 Chord Separate` highlighted | MENU, F2, MENU, F1, DOWN x7 | nothing; ENTER opens it | documented; code |
| S95 | `song-list.09-copy-event` | `09 Copy Event` highlighted | MENU, F2, MENU, F1, DOWN x8 | nothing; ENTER opens it | documented; code |
| S97 | `song-list.10-erase-event` | `10 Erase Event` highlighted | MENU, F2, MENU, F1, DOWN x9 | nothing; ENTER opens it | documented; code |
| S99 | `song-list.11-extract-event` | `11 Extract Event` highlighted | MENU, F2, MENU, F1, DOWN x10 | nothing; ENTER opens it | documented; code |
| S101 | `song-list.12-create-continuous` | `12 CreateContinuous Data` highlighted | MENU, F2, MENU, F1, DOWN x11 | nothing; ENTER opens it | documented; code |
| S103 | `song-list.13-thin-out` | `13 Thin Out` highlighted | MENU, F2, MENU, F1, DOWN x12 | nothing; ENTER opens it | documented; code |
| S105 | `song-list.14-time-stretch` | `14 Time Stretch` highlighted | MENU, F2, MENU, F1, DOWN x13 | nothing; ENTER opens it | documented; code |
| S107 | `song-list.15-create-measure` | `15 Create Measure` highlighted | MENU, F2, MENU, F2 | nothing; ENTER opens it | documented; code |
| S109 | `song-list.16-delete-measure` | `16 Delete Measure` highlighted | MENU, F2, MENU, F2, DOWN | nothing; ENTER opens it | documented; code |
| S111 | `song-list.17-copy-track` | `17 Copy Track` highlighted | MENU, F2, MENU, F3 | nothing; ENTER opens it | documented; code |
| S113 | `song-list.18-mix-track` | `18 Mix Track` highlighted | MENU, F2, MENU, F3, DOWN | nothing; ENTER opens it | documented; code |
| S115 | `song-list.19-clear-track` | `19 Clear Track` highlighted | MENU, F2, MENU, F3, DOWN x2 | nothing; ENTER opens it | documented; code |
| S117 | `song-list.20-expand-backing` | `20 Expand Backing` highlighted | MENU, F2, MENU, F3, DOWN x3 | nothing; ENTER opens it | documented; code |
| S119 | `song-list.21-normalize` | `21 Normalize` highlighted | MENU, F2, MENU, F3, DOWN x4 | nothing; ENTER opens it | documented; code |
| S121 | `song-list.22-copy-song` | `22 Copy Song` highlighted | MENU, F2, MENU, F4 | nothing; ENTER opens it | documented; code |
| S123 | `song-list.23-clear-song` | `23 Clear Song` highlighted | MENU, F2, MENU, F4, DOWN | nothing; ENTER opens it | documented; code |
| S125 | `song-list.24-song-name` | `24 Song Name` highlighted | MENU, F2, MENU, F4, DOWN x2 | nothing; ENTER opens it | documented; code |
| S127 | `patt-list.00-undo` | `00 Undo/Redo` highlighted | PATT, MENU, F2, MENU, F1, UP | nothing; ENTER opens it | documented; code |
| S129 | `patt-list.01-quantize` | `01 Quantize` highlighted | PATT, MENU, F2, MENU, F1 | nothing; ENTER opens it | documented; code |
| S131 | `patt-list.02-modify-velocity` | `02 Modify Velocity` highlighted | PATT, MENU, F2, MENU, F1, DOWN | nothing; ENTER opens it | documented; code |
| S133 | `patt-list.03-modify-gate-time` | `03 Modify Gate Time` highlighted | PATT, MENU, F2, MENU, F1, DOWN x2 | nothing; ENTER opens it | documented; code |
| S135 | `patt-list.04-crescendo` | `04 Crescendo` highlighted | PATT, MENU, F2, MENU, F1, DOWN x3 | nothing; ENTER opens it | documented; code |
| S137 | `patt-list.05-transpose` | `05 Transpose` highlighted | PATT, MENU, F2, MENU, F1, DOWN x4 | nothing; ENTER opens it | documented; code |
| S139 | `patt-list.06-shift-clock` | `06 Shift Clock` highlighted | PATT, MENU, F2, MENU, F1, DOWN x5 | nothing; ENTER opens it | documented; code |
| S141 | `patt-list.07-chord-sort` | `07 Chord Sort` highlighted | PATT, MENU, F2, MENU, F1, DOWN x6 | nothing; ENTER opens it | documented; code |
| S143 | `patt-list.08-chord-separate` | `08 Chord Separate` highlighted | PATT, MENU, F2, MENU, F1, DOWN x7 | nothing; ENTER opens it | documented; code |
| S145 | `patt-list.09-copy-event` | `09 Copy Event` highlighted | PATT, MENU, F2, MENU, F1, DOWN x8 | nothing; ENTER opens it | documented; code |
| S147 | `patt-list.10-erase-event` | `10 Erase Event` highlighted | PATT, MENU, F2, MENU, F1, DOWN x9 | nothing; ENTER opens it | documented; code |
| S149 | `patt-list.11-extract-event` | `11 Extract Event` highlighted | PATT, MENU, F2, MENU, F1, DOWN x10 | nothing; ENTER opens it | documented; code |
| S151 | `patt-list.12-create-continuous` | `12 CreateContinuous Data` highlighted | PATT, MENU, F2, MENU, F1, DOWN x11 | nothing; ENTER opens it | documented; code |
| S153 | `patt-list.13-thin-out` | `13 Thin Out` highlighted | PATT, MENU, F2, MENU, F1, DOWN x12 | nothing; ENTER opens it | documented; code |
| S155 | `patt-list.14-time-stretch` | `14 Time Stretch` highlighted | PATT, MENU, F2, MENU, F1, DOWN x13 | nothing; ENTER opens it | documented; code |
| S157 | `patt-list.15-copy-phrase` | `15 Copy Phrase` highlighted | PATT, MENU, F2, MENU, F2 | nothing; ENTER opens it | documented; code |
| S159 | `patt-list.16-get-phrase` | `16 Get Phrase` highlighted | PATT, MENU, F2, MENU, F2, DOWN | nothing; ENTER opens it | documented; code |
| S161 | `patt-list.17-put-phrase` | `17 Put Phrase` highlighted | PATT, MENU, F2, MENU, F2, DOWN x2 | nothing; ENTER opens it | documented; code |
| S163 | `patt-list.18-copy-track` | `18 Copy Track` highlighted | PATT, MENU, F2, MENU, F3 | nothing; ENTER opens it | documented; code |
| S165 | `patt-list.19-mix-track` | `19 Mix Track` highlighted | PATT, MENU, F2, MENU, F3, DOWN | nothing; ENTER opens it | documented; code |
| S167 | `patt-list.20-clear-track` | `20 Clear Track` highlighted | PATT, MENU, F2, MENU, F3, DOWN x2 | nothing; ENTER opens it | documented; code |
| S169 | `patt-list.21-copy-pattern` | `21 Copy Pattern` highlighted | PATT, MENU, F2, MENU, F4 | nothing; ENTER opens it | documented; code |
| S171 | `patt-list.22-clear-pattern` | `22 Clear Pattern` highlighted | PATT, MENU, F2, MENU, F4, DOWN | nothing; ENTER opens it | documented; code |
| S173 | `patt-list.23-style-name` | `23 Style Name` highlighted | PATT, MENU, F2, MENU, F4, DOWN x2 | nothing; ENTER opens it | documented; code |

### Factory test and special starts

Read in the code; the first key combination is also given by [Yamaha](https://faq.yamaha.com/usa/s/article/U0003450).

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S175 | `test.main` | `**QY70 TEST**`; `[F1]:AUTO`, `[F2]:MANUAL`, `[F3]:Factory Set`, `[F4]:Exit` | power-on: SONG+PATT+FWD | nothing | code; reported (the keys) |
| S176 | `test.auto` | `**QY70 TEST** AUTO`; the 14 tests one after the other | power-on: SONG+PATT+FWD, F1 | −1 and +1: the test to start from; ENTER starts | code |
| S177 | `test.manual` | `**QY70 TEST** MANUAL` | power-on: SONG+PATT+FWD, F2 | −1 and +1: which of the 14 tests (listed in [boot-and-firmware.md](boot-and-firmware.md)); ENTER runs it | code |
| S178 | `test.factory-set` | `13: Factory Set`, then the unit restarts by itself | power-on: SONG+PATT+FWD, F3 | nothing | code; reported |
| S179 | `test.exit` | `14: Exit`, `[NO] or [YES] ?` | power-on: SONG+PATT+FWD, F4 | nothing | code |
| S180 | `test.midi` | `**QY70 TEST** MIDI`, `[F4]:Exit` | test entry by SysEx | nothing; MIDI messages choose the test | code |
| S181 | `power.factory-reset` | nothing special, then song play with everything empty | power-on: OCT DOWN+OCT UP+first black key | nothing | code; reported |

## Moves

### The two mode keys, play and menus

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power on | `song.play` | whatever was shown at switch-off | none | code |
| M2 | `song.play` | SONG | `song.voice` |  | none | documented; code |
| M3 | `song.playing` | SONG | `song.voice` | still playing | none | code |
| M4 | `song.voice` | SONG | `song.effect` |  | none | documented; code |
| M5 | `song.effect` | SONG | `song.play` | `song.playing` if it plays | none | documented; code |
| M6 | `song.effect-send`, `song.voice-edit`, `song.drum-edit` | SONG | `song.voice` |  | none | code |
| M7 | `song.reverb-edit`, `song.chorus-edit`, `song.vari-edit` | SONG | `song.effect` |  | none | code |
| M8 | `song.play` | SHIFT+SONG | `song.effect` |  | none | documented; code |
| M9 | `song.effect` | SHIFT+SONG | `song.voice` |  | none | documented; code |
| M10 | `song.voice` | SHIFT+SONG | `song.play` | `song.playing` if it plays | none | documented; code |
| M11 | `song.groove`, `song.drum-table`, `song-edit.*`, `song-list.*`, `song-job.*`, `utility.*` | SONG | `song.play` | not while an edit list plays | none | documented; code |
| M12 | `pattern.play`, `pattern.voice`, `pattern.effect`, `pattern.effect-send`, `pattern.voice-edit`, `pattern.drum-edit`, `pattern.vari-edit`, `pattern.groove`, `pattern.drum-table`, `patt-edit.*`, `patt-list.*`, `patt-job.*`, `patt-rec.standby`, `menu.pattern` | SONG | `song.play` | stopped only | none | documented; code |
| M13 | `song.play`, `song.voice`, `song.effect`, `song.effect-send`, `song.voice-edit`, `song.drum-edit`, `song.reverb-edit`, `song.chorus-edit`, `song.vari-edit`, `song.groove`, `song.drum-table`, `song-edit.*`, `song-list.*`, `song-job.*`, `utility.*`, `song-rec.standby`, `song-rec.voice-armed`, `menu.song` | PATT | `pattern.play` | stopped only | none | documented; code |
| M14 | `pattern.play` | PATT | `pattern.voice` |  | none | documented; code |
| M15 | `pattern.playing` | PATT | `pattern.voice` | still playing | none | code |
| M16 | `pattern.voice` | PATT | `pattern.effect` |  | none | documented; code |
| M17 | `pattern.effect` | PATT | `pattern.play` | `pattern.playing` if it plays | none | documented; code |
| M18 | `pattern.effect-send`, `pattern.voice-edit`, `pattern.drum-edit` | PATT | `pattern.voice` |  | none | code |
| M19 | `pattern.vari-edit` | PATT | `pattern.effect` |  | none | code |
| M20 | `pattern.play` | SHIFT+PATT | `pattern.effect` |  | none | documented; code |
| M21 | `pattern.effect` | SHIFT+PATT | `pattern.voice` |  | none | documented; code |
| M22 | `pattern.voice` | SHIFT+PATT | `pattern.play` | `pattern.playing` if it plays | none | documented; code |
| M23 | `pattern.groove`, `pattern.drum-table`, `patt-edit.*`, `patt-list.*`, `patt-job.*` | PATT | `pattern.play` | not while an edit list plays | none | documented; code |
| M24 | `song.play` | PLAY | `song.playing` | the song has data; `MIDI SYNC` is internal | FB, see N3 | documented; code |
| M25 | `song.playing` | STOP | `song.play` |  | FC, see N3 | documented; code |
| M26 | `song.demo` | STOP | same | stops; the keys stay dead | FC, see N3 | documented; code |
| M27 | `song.demo` | PLAY | same | plays on the same screen | FB, see N3 | documented; code |
| M28 | `pattern.play` | PLAY | `pattern.playing` |  | FB, see N3 | documented; code |
| M29 | `pattern.playing` | STOP | `pattern.play` |  | FC, see N3 | documented; code |
| M30 | `song.voice`, `song.effect`, `song.groove`, `pattern.voice`, `pattern.effect`, `pattern.groove`, `song-edit.notes`, `patt-edit.notes` | PLAY | same | plays on the same page; STOP stops. The sub-pages, drum tables and phrase table do the same | none | documented; code |
| M31 | `song.play` | +1/YES to song 21 | `song.demo` | cursor on the song number | none | documented; code |
| M32 | `song.demo` | −1/NO to song 20 | `song.play` | or, once the demo is stopped, a song select message, N2 | none | code |
| M33 | `song.play` | MENU | `menu.song` |  | none | documented; code |
| M34 | `song.playing` | MENU | `menu.song-playing` |  | none | code |
| M35 | `pattern.play` | MENU | `menu.pattern` |  | none | documented; code |
| M36 | `pattern.playing` | MENU | `menu.pattern-playing` |  | none | code |
| M37 | `song.voice`, `song.effect-send`, `song.voice-edit`, `song.drum-edit` | MENU | `menu.song-voice` |  | none | documented; code |
| M38 | `pattern.voice`, `pattern.effect-send`, `pattern.voice-edit`, `pattern.drum-edit` | MENU | `menu.pattern-voice` |  | none | documented; code |
| M39 | `song.effect`, `song.reverb-edit`, `song.chorus-edit`, `song.vari-edit` | MENU | `menu.song-effect` |  | none | documented; code |
| M40 | `pattern.effect`, `pattern.vari-edit` | MENU | `menu.pattern-effect` |  | none | documented; code |
| M41 | `song.groove`, `song.drum-table` | MENU | `menu.song-fx` |  | none | documented; code |
| M42 | `pattern.groove`, `pattern.drum-table` | MENU | `menu.pattern-fx` |  | none | documented; code |
| M43 | `utility.*` | MENU | `menu.utility` |  | none | documented; code |
| M44 | `menu.*` | MENU | back | closes the menu | none | code |
| M45 | `menu.*` | EXIT | back | closes the menu | none | code |
| M46 | `menu.song`, `menu.song-playing` | F1 | `song.groove` | if it was the page last used | none | documented; code |
| M47 | `menu.song`, `menu.song-playing` | F1 | `song.drum-table` | if it was the page last used | none | code; documented (in part) |
| M48 | `menu.song` | F2 | `song-list.*` | the job last highlighted | none | documented; code |
| M49 | `menu.song` | F3 | `song-edit.notes` | cursor on track 1–16 or Tm | none | documented; code |
| M50 | `menu.song` | F3 | `song-edit.pattern` | cursor on Pt | none | documented; code |
| M51 | `menu.song` | F3 | `song-edit.chord` | cursor on Cd | none | documented; code |
| M52 | `menu.song`, `menu.pattern` | F4 | `utility.*` | the page last used | none | documented; code |
| M53 | `menu.pattern`, `menu.pattern-playing` | F1 | `pattern.groove` | if it was the page last used | none | documented; code |
| M54 | `menu.pattern`, `menu.pattern-playing` | F1 | `pattern.drum-table` | if it was the page last used | none | code; documented (in part) |
| M55 | `menu.pattern` | F2 | `patt-list.*` | the job last highlighted | none | documented; code |
| M56 | `menu.pattern` | F3 | `patt-edit.notes` | in a preset style an empty or user phrase is refused: `Preset Pattern` | none | documented; code |
| M57 | `menu.song-voice` | F1 | `song.effect-send` |  | none | documented; code |
| M58 | `menu.song-voice` | F2 | `song.voice-edit` |  | none | documented; code |
| M59 | `menu.song-voice` | F3 | `song.drum-edit` | the track has a `Ds1` or `Ds2` voice; otherwise nothing | none | documented; code |
| M60 | `menu.pattern-voice` | F1 | `pattern.effect-send` |  | none | documented; code |
| M61 | `menu.pattern-voice` | F2 | `pattern.voice-edit` |  | none | documented; code |
| M62 | `menu.pattern-voice` | F3 | `pattern.drum-edit` | the track has a `Ds3` voice; otherwise nothing | none | documented; code |
| M63 | `menu.song-effect` | F1 | `song.reverb-edit` |  | none | documented; code |
| M64 | `menu.song-effect` | F2 | `song.chorus-edit` |  | none | documented; code |
| M65 | `menu.song-effect` | F3 | `song.vari-edit` |  | none | documented; code |
| M66 | `menu.pattern-effect` | F3 | `pattern.vari-edit` |  | none | documented; code |
| M67 | `menu.song-fx` | F1 | `song.groove` |  | none | documented; code |
| M68 | `menu.song-fx` | F2 | `song.drum-table` |  | none | documented; code |
| M69 | `menu.pattern-fx` | F1 | `pattern.groove` |  | none | documented; code |
| M70 | `menu.pattern-fx` | F2 | `pattern.drum-table` |  | none | documented; code |
| M71 | `menu.utility` | F1 | `utility.system` |  | none | documented; code |
| M72 | `menu.utility` | F2 | `utility.midi` |  | none | documented; code |
| M73 | `menu.utility` | F3 | `utility.bulk-dump` |  | none | documented; code |
| M74 | `menu.utility` | F4 | `utility.fingered-zone` |  | none | documented; code |
| M75 | `song.voice`, `song.effect` | EXIT | `song.play` | `song.playing` if it plays | none | documented; code |
| M76 | `song.effect-send`, `song.voice-edit`, `song.drum-edit` | EXIT | `song.voice` |  | none | documented; code |
| M77 | `song.reverb-edit`, `song.chorus-edit`, `song.vari-edit` | EXIT | `song.effect` |  | none | code |
| M78 | `song.groove`, `song.drum-table` | EXIT | `song.play` |  | none | documented; code |
| M79 | `pattern.voice`, `pattern.effect`, `pattern.groove`, `pattern.drum-table` | EXIT | `pattern.play` | `pattern.playing` if it plays | none | documented; code |
| M80 | `pattern.effect-send`, `pattern.voice-edit`, `pattern.drum-edit` | EXIT | `pattern.voice` |  | none | documented; code |
| M81 | `pattern.vari-edit` | EXIT | `pattern.effect` |  | none | code |
| M82 | `utility.*` | EXIT | back | to song or pattern play, whichever you came from | none | code |
| M83 | `song.play`, `song.voice`, `song.effect`, `pattern.play`, `pattern.voice`, `pattern.effect`, `song-list.*`, `patt-list.*`, `song-job.*`, `patt-job.*` | SHIFT+F1 | `show.drum-keys` | stopped, not armed, no menu open. Any other page too, edit and utility included | none | documented; code |
| M84 | `song.play`, `song.voice`, `song.effect`, `pattern.play`, `pattern.voice`, `pattern.effect`, `song-list.*`, `patt-list.*`, `song-job.*`, `patt-job.*` | SHIFT+F2 | `show.memory` | stopped, not armed, no menu open. Any other page too, edit and utility included | none | documented; code |
| M85 | `show.*` | let go | back |  | none | code |
| M86 | `song.play`, `song.voice`, `song.effect`, `pattern.play`, `pattern.voice`, `pattern.effect`, `song-list.*`, `patt-list.*`, `song-job.*`, `patt-job.*` | SHIFT+F4 | same | undo or redo, at once; from sub-pages and the play effects too; not in edit or utility, while armed, nor while it plays | none | documented; code |

### Recording

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M87 | `song.play` | REC | `song-rec.standby` | stopped, song 01–20 | none | documented; code |
| M88 | `song-rec.standby` | REC | `song.play` |  | none | documented; code |
| M89 | `song-rec.standby` | EXIT | `song.play` |  | none | code |
| M90 | `song-rec.standby` | STOP | `song.play` |  | none | code |
| M91 | `song-rec.standby` | SONG | `song.voice` | recording is disarmed | none | code |
| M92 | `song-rec.standby` | PLAY | `song-rec.running` | `REPL`, `OVER` or `MULTI`; multi needs an external clock | none | documented; code |
| M93 | `song-rec.standby` | PLAY | `song-rec.step` | `STEP`, cursor on track 1–16 | none | documented; code |
| M94 | `song-rec.standby` | PLAY | `song-rec.step-pattern` | `STEP`, cursor on Pt | none | documented; code |
| M95 | `song-rec.standby` | PLAY | `song-rec.step-chord` | `STEP`, cursor on Cd | none | documented; code |
| M96 | `song-rec.running`, `song-rec.step`, `song-rec.step-pattern`, `song-rec.step-chord` | STOP | `song.play` | the only way out | FC, see N3 (running) | documented; code |
| M97 | `song-rec.step-pattern` | MENU | `menu.step-pattern` |  | none | documented; code |
| M98 | `song-rec.step-chord` | MENU | `menu.step-chord` |  | none | documented; code |
| M99 | `menu.step-pattern` | F2 | `song-rec.step-chord` |  | none | documented; code |
| M100 | `menu.step-chord` | F1 | `song-rec.step-pattern` |  | none | documented; code |
| M101 | `menu.step-chord` | F3 | `song-rec.chord-sound` |  | none | documented; code |
| M102 | `song-rec.chord-sound` | EXIT | `song-rec.step-chord` |  | none | code |
| M103 | `song.voice`, `song.effect-send`, `song.voice-edit`, `song.drum-edit` | REC | `song-rec.voice-armed` | stopped | none | code |
| M104 | `song-rec.voice-armed` | REC | `song.voice` | the same voice page | none | code |
| M105 | `song-rec.voice-armed` | EXIT | `song.voice` | the same voice page | none | code |
| M106 | `song-rec.voice-armed` | STOP | `song.voice` | the same voice page | none | code |
| M107 | `song-rec.voice-armed` | PLAY | `song-rec.voice-running` | not when the kind of recording is step | none | code |
| M108 | `song-rec.voice-running` | STOP | `song.voice` | the same voice page | none | code |
| M109 | `pattern.play` | REC | `patt-rec.standby` | stopped; user style, track with a user phrase or empty; otherwise `Preset Pattern` or `Preset Phrase` | none | documented; code |
| M110 | `patt-rec.standby` | REC | `pattern.play` |  | none | documented; code |
| M111 | `patt-rec.standby` | EXIT | `pattern.play` |  | none | code |
| M112 | `patt-rec.standby` | STOP | `pattern.play` |  | none | code |
| M113 | `patt-rec.standby` | PATT | `pattern.voice` | recording is disarmed | none | code |
| M114 | `patt-rec.standby` | PLAY | `patt-rec.running` | `OVER` | none | documented; code |
| M115 | `patt-rec.standby` | PLAY | `patt-rec.step` | `STEP` | none | documented; code |
| M116 | `patt-rec.running`, `patt-rec.step` | STOP | `pattern.play` | the only way out | FC, see N3 (running) | documented; code |

### Edit

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M117 | `song-edit.notes` | MENU | `menu.song-edit` | not while it plays | none | documented; code |
| M118 | `song-edit.pattern` | MENU | `menu.edit-pattern` |  | none | code |
| M119 | `song-edit.chord` | MENU | `menu.edit-chord` |  | none | code |
| M120 | `patt-edit.notes` | MENU | `menu.pattern-edit` | not while it plays | none | documented; code |
| M121 | `menu.song-edit` | F1 | `song-edit.insert` |  | none | documented; code |
| M122 | `menu.song-edit` | F2 | `song-edit.xg-view` |  | none | documented; code |
| M123 | `menu.song-edit` | F3 | `song-edit.view-filter` |  | none | documented; code |
| M124 | `menu.edit-pattern` | F2 | `song-edit.chord` |  | none | code |
| M125 | `menu.edit-chord` | F1 | `song-edit.pattern` |  | none | code |
| M126 | `menu.edit-chord` | F3 | `song-edit.chord-sound` |  | none | code |
| M127 | `song-edit.chord-sound` | EXIT | `song-edit.chord` |  | none | code |
| M128 | `menu.pattern-edit` | F1 | `patt-edit.insert` |  | none | documented; code |
| M129 | `menu.pattern-edit` | F2 | `patt-edit.xg-view` |  | none | documented; code |
| M130 | `menu.pattern-edit` | F3 | `patt-edit.view-filter` |  | none | documented; code |
| M131 | `menu.pattern-edit` | F4 | `patt-edit.phrase-table` |  | none | documented; code |
| M132 | `song-edit.insert`, `song-edit.xg-view`, `song-edit.view-filter` | EXIT | `song-edit.notes` |  | none | documented; code |
| M133 | `patt-edit.insert`, `patt-edit.xg-view`, `patt-edit.view-filter`, `patt-edit.phrase-table` | EXIT | `patt-edit.notes` |  | none | documented; code |
| M134 | `song-edit.notes`, `song-edit.pattern`, `song-edit.chord` | EXIT | `song.play` |  | none | documented; code |
| M135 | `patt-edit.notes` | EXIT | `pattern.play` |  | none | documented; code |
| M136 | `song-edit.notes`, `patt-edit.notes` | ENTER | same | takes the flashing change | none | documented; code |
| M137 | `song-edit.notes`, `patt-edit.notes` | F1 | same | deletes the event at the cursor, at once | none | documented; code |
| M138 | `song-edit.insert`, `patt-edit.insert` | ENTER | same | inserts the event | none | documented; code |

### Jobs, questions and messages

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M139 | `song-list.*`, `patt-list.*` | DOWN | next |  | none | documented; code |
| M140 | `song-list.*`, `patt-list.*` | UP | prev |  | none | documented; code |
| M141 | `song-list.*` | MENU | `menu.song-list` |  | none | documented; code |
| M142 | `patt-list.*` | MENU | `menu.pattern-list` |  | none | documented; code |
| M143 | `menu.song-list` | F1 | `song-list.01-quantize` |  | none | documented; code |
| M144 | `menu.song-list` | F2 | `song-list.15-create-measure` |  | none | documented; code |
| M145 | `menu.song-list` | F3 | `song-list.17-copy-track` |  | none | documented; code |
| M146 | `menu.song-list` | F4 | `song-list.22-copy-song` |  | none | documented; code |
| M147 | `menu.pattern-list` | F1 | `patt-list.01-quantize` |  | none | documented; code |
| M148 | `menu.pattern-list` | F2 | `patt-list.15-copy-phrase` |  | none | documented; code |
| M149 | `menu.pattern-list` | F3 | `patt-list.18-copy-track` |  | none | documented; code |
| M150 | `menu.pattern-list` | F4 | `patt-list.21-copy-pattern` |  | none | documented; code |
| M151 | `song-list.*` | ENTER | `song-job.=` |  | none | documented; code |
| M152 | `patt-list.*` | ENTER | `patt-job.=` |  | none | documented; code |
| M153 | `song-job.*` | EXIT | `song-list.=` |  | none | documented; code |
| M154 | `patt-job.*` | EXIT | `patt-list.=` |  | none | documented; code |
| M155 | `song-list.*` | EXIT | `song.play` |  | none | documented; code |
| M156 | `patt-list.*` | EXIT | `pattern.play` |  | none | documented; code |
| M157 | `song-job.*`, `patt-job.*` | ENTER | `msg.message` | **runs the job, no question asked**; then `Completed !` or why not. When there is no room to keep an undo copy, song jobs 02, 04, 05, 07, 10, 13, 16 and 19 and pattern jobs 02, 04, 05, 07, 10, 13, 20 and 22 ask `Can’t Undo Ok?` first; the other jobs refuse with `Memory Full`. In the two name jobs it types a character instead | none | documented; code |
| M158 | `song-job.23-clear-song` | ENTER | `ask.cant-undo` | `Al` chosen and at least one song has data; otherwise `No Data` | none | documented; code |
| M159 | `patt-job.22-clear-pattern` | ENTER | `ask.cant-undo` | style `All` chosen | none | documented; code |
| M160 | `ask.cant-undo` | +1/YES | `msg.message` | runs the job; it can’t be undone | none | documented; code |
| M161 | `ask.cant-undo`, `ask.are-you-sure` | −1/NO | back | the job isn't run, but **the previous undo is already gone** | none | documented; code |
| M162 | `ask.cant-undo`, `ask.are-you-sure` | EXIT | back | the job isn't run, but **the previous undo is already gone** | none | code |
| M163 | `utility.bulk-dump` | ENTER | `ask.are-you-sure` |  | none | documented; code |
| M164 | `ask.are-you-sure` | +1/YES | `msg.sending` |  | none | documented; code |
| M165 | `msg.sending` | wait | `msg.message` | `Completed !` | none | documented; code |
| M166 | `msg.message` | any key | back | the key does nothing else | none | code |
| M167 | `song.play`, `song.voice`, `song.effect`, `pattern.play`, `pattern.voice`, `pattern.effect` | bulk mode on by SysEx | `msg.bulk-mode` | stopped, not in a demo song | `F0 43 10 5F 00 00 00 01 F7` | documented; code |
| M168 | `msg.bulk-mode` | bulk mode off by SysEx | back | or switch off and on | `F0 43 10 5F 00 00 00 00 F7` | documented; code |

### Factory test

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M169 | `off` | power-on: SONG+PATT+FWD | `test.main` | exactly these keys | none | code; reported ([Yamaha](https://faq.yamaha.com/usa/s/article/U0003450)) |
| M170 | `off` | power-on: OCT DOWN+OCT UP+first black key | `power.factory-reset` | OCT keys and the leftmost F#, exactly these | none | code; reported ([QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)) |
| M171 | `off` | power-on: OCT DOWN+OCT UP+leftmost white key | `song.play` | starts as usual, but the unit now answers the screen request (N5) until switched off. **Can damage stored songs: H16** | none | code |
| M172 | any | test entry by SysEx | `test.midi` | restarts the unit | `F0 43 10 18 5A 00 F7` | code |
| M173 | `test.main` | F1 | `test.auto` |  | none | code |
| M174 | `test.main` | F2 | `test.manual` |  | none | code |
| M175 | `test.main` | F3 | `test.factory-set` | **no question asked** | none | code; reported ([Yamaha](https://faq.yamaha.com/usa/s/article/U0003450)) |
| M176 | `test.main` | F4 | `test.exit` |  | none | code |
| M177 | `test.auto`, `test.manual` | F4 | `test.exit` |  | none | code |
| M178 | `test.exit` | −1/NO | `test.main` |  | none | code |
| M179 | `test.exit` | +1/YES | `song.play` | restarts the unit | none | code |
| M180 | `test.midi` | F4 | `song.play` | restarts the unit; with a result showing, the first F4 only clears it. By message: `A0 31 00`, which is meant to do the same [code, untried] | none | code |
| M181 | `test.factory-set`, `power.factory-reset` | wait | `song.play` | empty memory | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Mute or solo a track | `song.voice` | `M/S` row; in play fx too | documented; code |
| T2 | Choose a track’s voice, pan, volume | `song.voice` | cursor to the track’s column | documented; code |
| T3 | Record a track from scratch | `song-rec.standby` | cursor on the track, `REPL`, PLAY; STOP to end | documented; code |
| T4 | Build a song from styles | `song-rec.standby` | cursor on Pt, PLAY, press the section keys; the same on Cd for chords | documented; code |
| T5 | Keep changes made to a preset pattern | `patt-job.21-copy-pattern` | copy to U01–U64 **before** changing the style | documented |
| T6 | Take back the last thing | `song-job.00-undo` | ENTER; or SHIFT+F4 from most pages | documented; code |
| T7 | See how full the memory is | `show.memory` | hold SHIFT+F2 | documented; code |
| T8 | Turn the metronome or the count-in off | `utility.system` | `CLICK MODE`, `REC COUNT` | documented |
| T9 | Follow another sequencer | `utility.midi` | `MIDI SYNC` external, `MIDI CONTROL` in | documented |
| T10 | Let a computer start, stop and change songs | `utility.midi` | `MIDI CONTROL` in or in/out; after a factory reset it is off | documented; code |
| T11 | Back up everything | `utility.bulk-dump` | `All`, ENTER, +1/YES, with the recorder already listening | documented |
| T12 | Receive a backup | `song.play` | nothing to press; for a single style be in `pattern.play`. **It overwrites** (H8) | documented; code |
| T13 | Turn style parts into notes you can edit | `song-job.20-expand-backing` | ENTER; tracks 9–16 are overwritten | documented |
| T14 | Free memory | `song-job.23-clear-song`, `patt-job.22-clear-pattern` | one song or style at a time can be undone | documented |
| T15 | Erase everything | see H1 and H2 | no single job does it: song job 23 with `Al` and pattern job 22 with `All` erase every song and style, and leave the settings | documented; code |
| T16 | Read the version of the sub CPU’s firmware | `test.main` | it is shown in test mode; leave with F4, +1/YES | code |

## Take care

Only two questions exist: `Are You Sure?` before a bulk dump is **sent** (which destroys nothing), and `Can’t Undo Ok?`
before a job that can’t be undone. Everything else happens on the key press.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `power.factory-reset` | **erases all songs, styles and settings without a word.** One key away from the combination of M171: the leftmost black key here, the leftmost white one there | code; reported |
| H2 | `test.factory-set`, `test.auto` | F3 in the test menu erases everything at the restart, no question. Auto runs all tests in a row and so arrives at test 13, Factory Set. Test 13 marks the memory for erasing **when it opens**; answering NO doesn’t take the mark away, and the next start erases [code]. In the manual list, don’t run 13 | code |
| H3 | `test.midi`, M172 | restarts the unit at once, and unsaved recording is lost. There, polyphonic aftertouch on channel 1 starts the tests: **`A0 30 00` erases everything with no question** | code; inferred (what is lost) |
| H4 | M160 | the only warning before Clear Song `Al`, Clear Pattern `All` styles, and some jobs when there is no room for an undo copy (M157) | documented; code |
| H5 | every job page | ENTER runs the job at once. Copy, get, put and expand jobs replace what is at the destination (see "Writes over") | documented; code |
| H6 | undo | **one step only**, shared by songs and patterns: any later job, edit or recording replaces it, even a job that is then answered NO or refused; switching off loses it too. Song Name and Style Name are never undone. Bulk mode also drops it [code] | documented; code |
| H7 | recording | replace recording wipes the track from where it starts; overdub and step change it. Undo takes it back if it is the next thing you do | documented |
| H8 | receiving a dump | there is no protection and no question: a song or style dump replaces the one with its number, or the **current** one if it is addressed that way; "all" data replaces every song, every style and the settings. It is taken only after the bulk-mode message, which a dump from a QY70 sends first; that is accepted only in the main play, voice and effect pages, stopped | documented; code (what it takes) |
| H9 | SysEx clear commands | in bulk mode, address `08 00 00` clears a song and `08 01 00` a style (`7F` = all). Address `08 02 00`, not in the List Book, **clears all songs, all styles and the settings**. No question, no undo | documented (first two); code |
| H10 | a changed preset pattern | a phrase swap, voice, or name on a preset style is lost as soon as the style number changes. `cler` on pattern play only takes the phrase off the track | documented |
| H11 | a flashing line or number | a changed event in the edit list is dropped by moving to another line; a typed number isn’t taken until ENTER | documented; code |
| H12 | a demo song | with song 21–23 selected, SONG, PATT, MENU, EXIT, REC, TOP, BWD, FWD, the F keys, the cursor, the OCT keys and the white keys do nothing. Press −1/NO down to song 20. The manual says a demo stops at its end; the code goes on to the next one, for ever | code; documented (they disagree on the end) |
| H13 | switching off | songs, styles and settings stay (battery). A recording still running is not safe. `Backup Batt.Low`: save everything by bulk dump before the battery is changed. If the unit finds its memory marker gone at the start it shows `Factory Set` and everything is empty | documented; code; inferred (recording) |
| H14 | External sync | PLAY then does nothing without an incoming clock | documented |
| H15 | choosing a song | loads its voices and effects into the sound generator; the manual asks for a second’s wait before PLAY. With `XG PARM OUT` on, they are also sent out | documented |
| H16 | M171, the start for the screen dump | while it is on, the firmware uses part of the **song memory** as its screen buffer, at every screen request and also without one, so stored songs and styles can be overwritten without a sign. Save everything by bulk dump first, and switch off and on afterwards | code |

## Remote navigation

**No message presses a key.** A script can start and stop, change song, style and section, and move data; it can’t open
a menu, a job or a voice page. The unit can send its screen, but only after a start with three keys held. All of this is
untested on a unit.

| ID | What | How | Tag |
|---|---|---|---|
| N1 | Change section | `F0 43 7E 00 ss 7F F7`: `ss` = `08` INTRO, `09` MAIN A, `0A` MAIN B, `0B` FILL AB, `0C` FILL BA, `0D` ENDING, `0E` BLANK (song mode only). The same as the white section keys. Heard in song and pattern play, song standby, and while Pt is recorded; ignored on every other page. The List Book describes it as Section Control | documented; code |
| N2 | Change song or style | `F3 nn`, `00` = song 01 or style U01. Needs `MIDI CONTROL` in. Song mode: only stopped, songs 1–20. Pattern mode: also while playing; if a preset style is showing, it picks among the presets | documented; code |
| N3 | Transport | `FA` start, `FB` continue, `FC` stop, `F2` position (song stopped). Needs `MIDI CONTROL` in or in/out, which a factory reset turns off | documented; code (the reset) |
| N4 | Data | `F0 43 10 5F 00 00 00 01 F7` turns bulk mode on, then songs, styles, settings and directory can be requested and sent; end with `… 00 F7`. See [midi-documented.md](midi-documented.md). Dump requests are ignored outside bulk mode, but `F0 43 30 5F 00 00 00 F7` is always answered, with `F0 43 10 5F 00 00 00 ss F7`: `ss` = `01` bulk mode on, `00` off [code] | documented; code |
| N5 | Read the screen | `F0 43 10 18 5A 01 F7`. **Answers only if the unit was switched on with OCT DOWN, OCT UP and the leftmost white key (E) held**, otherwise nothing happens. **Back up first: H16.** It answers on MIDI OUT or TO HOST, whichever HOST SELECT picks. The answer is `F0 43 30`, 1408 bytes, `F7`: 64 lines of 22 bytes, six pixels a byte, left pixel in bit 5; the last four columns are padding. Two stray bytes `00 23` follow the `F7` | code |
| N6 | Test mode | `F0 43 10 18 5A 00 F7` restarts into the factory test: H3 | code |
| N7 | Sounds | voice, effect and mixer settings can be set by XG messages without any page open; they can be asked for too, but the unit answers only with `XG PARM OUT` on, which a factory reset turns off [code]. See [midi-documented.md](midi-documented.md) | documented |

**Where am I?** Only the screen answer tells. Without it, the directory requests tell what is stored, not what is
shown.

**When lost, at the panel:** EXIT, STOP, STOP, EXIT, PATT, SONG. The first EXIT closes a menu, where STOP does nothing; the two
STOPs end recording and clear a message, the second EXIT answers NO, and SONG from pattern mode always lands on `song.play` [code]. It doesn’t
help in three places: a demo song (−1/NO to song 20), bulk mode (send it off, or switch off) and test mode (F4).

**When lost, from a script:** `FC` and bulk mode off are harmless to send, and in test mode `A0 31 00` should restart the unit
normally (never `A0 30 00`) [code]. The rest takes a hand.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `msg.bulk-mode` | the panel and song select are refused until bulk mode is turned off; an interrupted script leaves the unit like that | yes | send `F0 43 10 5F 00 00 00 00 F7`, or switch off and on | documented; code |
| X2 | `test.midi` | song and pattern mode are gone; one kind of message starts tests | yes | `A0 31 00` on the DIN MIDI IN (untried), F4 at the panel, or switch off and on | code |
| X3 | `song.demo` | no section, record or menu key works | no: song select stops at song 20 | `FC`, then `F3 nn`, with `MIDI CONTROL` in; or −1/NO | code |
| X4 | bulk mode refused | the unit is on another page, playing, recording or in a demo song: the message and the dump after it are dropped without an answer. Ask for the state (N4) before sending data | yes | a hand: STOP, then the song or pattern play page | code |
| X5 | MIDI control off | start, stop and song select are ignored | the setting is in the settings dump | a settings dump in bulk mode can turn it on; or a hand, in `(UTILITY)MIDI` | documented; code |
| X6 | MIDI filter on exclusive | not a trap: it only stops SysEx from being recorded or echoed; the messages above still work | no | – | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Everything: no row was seen on a unit. The rows most worth a look are the dead keys in a demo song, arming from the voice page, and EXIT doing nothing in step recording (all from the code only). |
| Q2 | The screen request (N5) and its three-key start: does it answer? Use the leftmost **white** key; the leftmost black one erases the unit, and read H16. |
| Q4 | What happens to a flashing change when EXIT or a mode key leaves the edit list? The manual speaks only of moving to another line. |
| Q5 | Does song data recorded up to a power cut survive? |
| Q6 | On which page does an arriving section message wait for the next measure? |
| Q7 | The manual calls the jobs 03 and 12 "Modify Gate Time" and "Create Continuous"; the ROM has `Modify GateTime` and `CreateContinuous Data` as page titles. The exact line breaks on the display were not checked. |


# Yamaha QY70: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | QY70 List Book | 1997 (MIDI charts dated 24 Apr 1997) | Yamaha's manual library | the XG (`4C`) and native sequencer (`5F`) SysEx, the 147-byte SEQ blocks, the identity reply, the two MIDI implementation charts |
| D2 | QY70 Owner's Manual | 1997 | Yamaha's manual library | ports, TO HOST / HOST SELECT, utility and error messages, specifications |
| D3 | QY Data Filer owner's manual | 1997 | Yamaha's manual library | the Windows/Mac librarian: bulk save and send over TO HOST or MIDI, SMF conversion |
| D4 | Yamaha XG Format Specifications | ver. 1.26, 1996 | Yamaha (the version current when the QY70 shipped) | the XG parameter model on model ID `4C` |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | QY70 main-CPU mask-ROM image, **Ver 1.10** (29 May 1997) = `XT34410` / `341MV030`, 16 Mbit | 2,097,152 | `54a21d908c3fdcd7a650f7f7a92bd89082ecfcece57e3454eb236de05c844e2a` (CRC32 `c581164b`) | a community EPROM dump; read off line only. **No image is distributed here or linked** |

The sub-CPU ROM (`XT650A0`, 8 Mbit) and the wave ROM (`XT346A00`, 32 Mbit) are **not** part of this image and were
not read. No firmware image, dump or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, H8/300H processor module | disassembling and decompiling the Ver 1.10 main-CPU ROM (H8/3002) |

## Prior art

| ID | Project / write-up | Relevance |
|---|---|---|
| R1 | [MAME `ymqy70.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (GPL-2.0+) | the QY70 machine driver; its port map (written from the service manual) is the best cross-check for the memory map and the power-on key check. Marked not working — the sub CPU, SWP00 and wave ROM are not emulated. The SWP00 is modelled separately, and the MU50 driver is the closest emulated relative of the QY70's sound side |
| R2 | [Paul Drongowski, "Yamaha QY-70 anatomy"](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) (sandsoftwaresound.net, 2018) | the reported service-manual chip list (the two H8/3002 CPUs, the SWP00, the ROM/SRAM parts) — cited as reported |
| R3 | [`doffu0000/qy100-toolkit`](https://github.com/doffu0000/qy100-toolkit) | Python tools and reverse-engineering notes for the QY100 (the QY70's successor, one SWX00 chip); its decoded sequencer SysEx format is reported to differ from the QY70's mainly in the machine-ID nibble of the address — a head start for decoding the QY70's `5F` blocks |
| R4 | [`yamaha-qy70/qy70-tools`](https://github.com/yamaha-qy70/qy70-tools) (GPL-3.0-or-later) | a Python command-line utility that backs up, verifies, restores and imports QY70 songs over the TO HOST serial port on Linux |
| R5 | [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor) | a QY70 editor for the Ableton Move; reports from a real unit that XG (`4C`) dump and parameter requests go unanswered, while `5F` bulk dumps answer when bracketed by bulk mode on and off |
