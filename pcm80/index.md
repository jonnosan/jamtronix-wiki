# Lexicon PCM 80

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Lexicon (effects processor shipped 1994–95; this build dated 1995) |
| I2 | Model(s) covered | the **PCM 80** (1U stereo effects processor). Its sibling **PCM 90** (the reverb-focused model) shares the SysEx family frame, and a **PCM 81** also exists; much of the architecture probably carries across, but only the PCM 80 image was read [inferred] |
| I3 | Firmware studied | **Host ROM OS V1.10** (build string "Aug 10 1995"), with **V1.00** kept for comparison. The 256 KB image was read in Ghidra as **16-bit real-mode x86** (the host CPU is an 8086-family NEC V40). Addresses in this folder are ROM-window addresses (the ROM maps at `$C0000`) or Ghidra's own `FUN_` labels for that build |
| I4 | Units examined | the OS was read **off line**; nothing was sent to a unit for this write-up. Earlier, a unit answered a Universal Identity Request (measured 13 Dec 2026) and its program-change load behaviour was observed (measured 30 Nov 2026); both are carried in below. The architecture and memory map are from the **service manual**, not from a unit |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | from the User Guide and its MIDI chart; the full SysEx bytes live in a separate Lexicon document that was not available | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the host ROM is **x86**, not 68000; the SysEx frame and command set read from the code, including commands that press buttons, turn knobs and return the display. None has been tried on a unit | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | a multi-processor design (NEC V40 host + LexiChip-2 + Tacochip + DSP56002 + slave Z80); the full host memory map from the service manual | [hardware.md](hardware.md) |
| S4 | Boot and firmware | the V40 boots straight from a socketed EPROM, power-on diagnostics and key combinations, the error log, and why "custom firmware" means burning a new EPROM | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | storage mapped; on-media byte layouts not read | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete, with the Edit matrix of all ten algorithms, from the manuals and the code; **by the code a script can press every button, turn both knobs and read the display** (not tried on a unit) | [menu-map.md](menu-map.md) |

## Main findings

1. **The host ROM reads as 16-bit x86, not 68000.** The reset vector at ROM offset `0x3FFF0` is `EA 00 00 00 C0`
   = `JMP C000:0000`, and the whole image decompiles cleanly as 8086-family code. The host CPU is a **NEC V40
   (µPD70208)** running the user interface, MIDI and the boot-time download of the DSP side [documented: service
   manual; code].
2. **One 256 KB Host ROM holds everything**: the V40 program and, as downloaded blocks, the DSP56002 code and the
   Z80/LexiChip-2 microcode. The high-entropy, non-x86 regions of the image are that downloaded code and data
   [documented: service manual; code].
3. **Register dumps are sent as half-bytes**, low one first, with a 7-bit sum at the end, and **received ones ignore memory
   protect** [code].
4. **The ROM 8-bit checksum is 0.** The power-on "ROM Checksum Test" adds the whole ROM and expects an 8-bit sum
   of 0; both images sum to `0x00` exactly, so a hand-built EPROM would need a corrected final byte to pass POST
   [measured, 16 Dec 2026].
5. **The SysEx frame is `F0 06 07 <device> <command> … F7`**: `06` Lexicon, `07` the PCM 80, device 0–126 or `7F` for any
   [code]. The PCM 90 has `08` in place of `07` [reported: [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor)].
6. **The code has a full remote panel over SysEx**: press any button, turn either knob, read the display as text, and have
   display and LED changes sent as they happen. Not tried on a unit. The messages are in
   [menu-map.md](menu-map.md#remote-navigation) [code].
7. **The V40 boots straight from a socketed 27C020 EPROM**; there is no in-field update path for the host code, so
   custom host firmware would mean burning a replacement EPROM [documented: service manual; code].
8. **Documented SysEx**: Lexicon is manufacturer `06`; device IDs 0–126, whole-unit bulk dumps (current effect, banks,
   maps, chains and setups) at three speeds, plus SysEx automation — the surface is described in the User Guide but
   its exact bytes are in a separate Lexicon document that was not available [documented].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Lexicon PCM 80: documented MIDI implementation

What Lexicon documents, restated in our own words. The last section says where a unit, or the code, adds to or
differs from the documents. The exact SysEx byte layout is in a separate Lexicon document that was not available,
so the SysEx rows describe the surface, not the bytes.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | PCM 80 User Guide (Lexicon 070-11263 Rev 1, 1997) | channels, program change, Dynamic MIDI, clock/sync, the dump surface |
| D2 | the User Guide's MIDI Implementation Chart | what is sent and received at a glance |
| D3 | a separate Lexicon "MIDI Implementation Details" document (not available) | the exact SysEx command and dump bytes — described, not reproduced, here |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU, 31250 baud | documented |
| C2 | Channels | Receive Off / 1–16 / OMNI; Transmit Off / 1–16 (the chart gives channel 1 as the default both ways) | documented |
| C3 | SysEx manufacturer | Lexicon, `06`; the PCM 80 is product `07`; device ID selectable **0–126** (default 0) | documented; code (the product) |
| C4 | Clock | MIDI clock is both received and sent (selectable); the unit can slave its delays and LFOs to incoming clock | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | with Pgm Change on, program change 0–49 loads effects 0.0–4.9 of the current bank; 50–127 are ignored. A program change loads one effect, one map entry, or one chain depending on the MIDI map mode | D1 | documented |
| M2 | Bank select | selects the bank a following program change loads: 0–3 = preset banks P0–P3, 4 = the internal register bank, 5–9 reserved, 10–56 = card banks. The document doesn't say which bank-select CC: the code takes **CC 32** and ignores CC 0 | D1 | documented; code |
| M3 | Program-change map | two internal 128-entry maps translate incoming program changes to effect numbers; more maps can live on a RAM card | D1 | documented |
| M4 | Chains | a program change can load one of 10 chains of up to 10 effects, stepped by the Pgm+ / Pgm− patch sources | D1 | documented |

### Controllers ("Dynamic MIDI")

| ID | Item | Function | Tag |
|---|---|---|---|
| Y1 | Patch sources | CC 1–119, pitch bend, aftertouch, note velocity, last / low / high note, tempo (40–400 BPM scaled to 0–127) and clock commands can each drive patched parameters; up to 10 patches per effect, each with up to 8 pivot points | documented |
| Y2 | Soft-knob CC | the front-panel ADJUST knob, the foot pedal and the two footswitches can each be assigned a CC to send; once assigned, the unit also responds to that CC as if its own control had moved | documented |
| Y3 | Reset All Controllers | received (patched parameters return to their stored values) and sendable | documented |
| Y4 | All Notes Off | received | documented |

### Sync

| ID | Message | Function | Tag |
|---|---|---|---|
| K1 | Clock | received to drive tempo delays and LFOs; sendable when the internal clock is enabled | documented |
| K2 | Start / Stop / Continue | recognised **only as patch sources** (Start and Continue read as 127, Stop as 0); they do not start or stop anything by themselves | documented |
| K3 | Song Position Pointer | not recognised | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | Bulk dump | whole-unit dumps of the current effect, banks, maps, chains and setups, at three selectable speeds | documented |
| X2 | SysEx automation | front-panel moves mirrored out as SysEx to another PCM 80 or an editor | documented |
| X3 | Universal Identity Request / Reply | the unit answers a Universal Device Inquiry with its Lexicon identity | documented |

## Where the unit differs from the documents

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | Program-change load gap | loading a new effect **mutes the output for about a second** while it loads, so a program change should fall between songs or in a gap, never under a held tail | measured, 30 Nov 2026 |
| W2 | Identity reply bytes | a unit answered a Universal Identity Request with `F0 7E 00 06 02 06 00 00 07 00 01 00 00 00 F7` (manufacturer `06` = Lexicon, device 0) | measured, 13 Dec 2026 |
| W3 | SysEx bytes | the document with the exact bytes was not available; the frame and commands were read from the code: see [midi-undocumented.md](midi-undocumented.md) | code |


# Lexicon PCM 80: undocumented MIDI

What the host firmware does beyond the documents that could be had. The User Guide says that SysEx exists and leaves the bytes
to a separate Lexicon document, which was not available; the frame, the command set and a **remote front panel** below were
read from the code of OS 1.10. **None of the commands has been tried on a unit.**

## Summary

- **The frame is `F0 06 07 <device> <command> … F7`**, and the code accepts 23 commands [code].
- **There is a full remote panel**: press any button, turn either knob, read the display as text, and have display and LED
  changes sent as they happen. How to use it is in [menu-map.md](menu-map.md#remote-navigation) [code].
- **Received dumps ignore memory protect.** They can replace or delete registers, maps, chains and setups [code].
- **A small text monitor** answers over SysEx: help, build date, memory dump; it can't write [code].
- **The host ROM is 16-bit x86, not 68000.** The reset vector decodes as `JMP C000:0000` and the whole image decompiles as
  8086-family (NEC V40) code. This is the key to reading any of the rest [code].
- **The ROM 8-bit checksum is 0**: a hand-built EPROM must carry a corrected final byte to pass the power-on test [measured].

## Messages

### Frame

`F0 06 07 <device> <command> <data…> F7`

| ID | Byte | Meaning | Tag |
|---|---|---|---|
| N1 | `06` | Lexicon, the maker | code; measured 13 Dec 2026 (the identity reply) |
| N2 | `07` | the PCM 80. The PCM 90 has `08` in [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor) | code; reported (the PCM 90) |
| N3 | `<device>` | 0–126, the unit's ID (Control 3.7, factory 0), or `7F` for any | code |
| N4 | `<command>` | below. `7F` = a request: the next byte says what is wanted, then five data bytes | code |
| N5 | length | only a minimum is checked: with too few bytes the message is dropped, extra ones are ignored. No checksum on `0C`, `14`, `1E` and `7F` | code |

SysEx receive must be on at Control 3.7, as it is from the factory. The MIDI channel and memory protect play no part. While an
effect loads, messages wait and are then handled all at once [code].

### Commands received

| ID | Command | What it does | Risk | Tag |
|---|---|---|---|---|
| R1 | `0C <n>` | presses a button, `00`–`0B`. **Don't send higher numbers** | `0C 05` is Store | code |
| R2 | `14 <knob> <a b c d>` | turns SELECT (`00`) or ADJUST (`01`) | changes values | code |
| R3 | `7F <what> …` | a request; see below | none seen | code |
| R4 | `1E 02`, `1E 00` | sends display and LED changes as they happen, on and off. Not in OS 1.00 | none seen | code |
| R5 | `01`, `02` | a bank; one register. A special marker in the data **deletes** the register | **overwrites, protect or not** | code |
| R6 | `03`, `04` | a program map; one entry of it | **overwrites, protect or not** | code |
| R7 | `05`, `06`, `07` | chains and chain entries | **overwrites, protect or not** | code |
| R8 | `18` | the running settings, or a stored setup | **overwrites, protect or not** | code |
| R9 | `0B` | sets any parameter or system setting, SysEx off and the device ID included | can end remote control | code |
| R10 | `12`, `13` | a soft-row slot; a patch. `13` was read only in part | changes the running effect | code |
| R11 | `15` | loads an effect | unsaved edits are lost | code |
| R12 | `19` | stores the running effect under a name. Read only in part; no protect check was seen | **overwrites** | code |
| R13 | `23` | sets a value of 0–127, probably the soft knob. Not in OS 1.00 | changes a value | code; inferred |
| R14 | `0D`, `0E`, `0F <text>` | the text monitor: output on, off, and a line of text for it. It knows help, repeat, build date, dump an address and list extensions, and **can't write**. It answers `F0 06 7E 07 <device> <text> F7`. A dump over the hardware windows (`$80000`–`$BFFFF`) could disturb the unit | read only | code; inferred (the disturbance) |
| R15 | `00`, `08` | accepted; not followed | unknown | code |

MIDI Sample Dump Standard messages (`7E <device>` with `01`, `02`, `03`, `05`) reach handlers that do nothing unless an
extension from a card is loaded [code].

### Requests

After `7F` the code accepts: `00`, `02`–`08`, `0A`, `0B`, `12`, `13`, `16`–`18`, `1A`, `21`, `22`, `24` and `87` [code]. A refused
request gets `F0 06 07 <device> 7C F7` [code]. `08` is the display. For the others, the PCM 90 editor gives these names:

| ID | Request | In the PCM 90 | Tag |
|---|---|---|---|
| Q11 | `02` | current program dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q12 | `03` | table dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q13 | `05` | chain dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q14 | `0B`, `16`, `17` | parameters | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q15 | `1A` | algorithm and name | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |

Dumps travel as **half-bytes, low one first**, with a 7-bit sum at the end [code].

## How it was found

- The image was read in Ghidra with its **built-in x86 16-bit real-mode** processor module. The reset entry at ROM
  offset `0x3FFF0` is `EA 00 00 00 C0` (`JMP C000:0000`); the init code sets `SS=0x200`, `SP=0x800` and far-jumps
  into the start-up [code].
- Ghidra guesses the code segments wrongly, which hides the jump tables. Taking the segments from the far calls (`C000`, `CF9F`,
  `D8A9`, `F172`, `FE6F`) and disassembling from the MIDI interrupt on leads straight to the parser and its table of 23
  commands; two separate reads agreed [code].
- The button command sets one bit in the word that the front-panel scan also writes, so a remote press and a real one are the same
  thing to the rest of the program [code].
- The image is a **debug build**: it carries assert and debug strings (for example `Z80 is dead`), the build date
  `Aug 10 1995`, and the version string `(C) Lexicon 1994 V1.1`. A second copyright, `Copyright 1990 Lexicon Inc`,
  tags an embedded `V#X2.00` blob, the downloaded DSP/LexiChip microcode [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the commands work on a unit? None has been sent. The display request is the safest first try |
| Q2 | What commands `00` and `08` do when received, and what each byte of the dumps means |


# Lexicon PCM 80: hardware

The architecture and the memory map are from the PCM 80 **service manual** (Lexicon part number 070-10348); the
host ROM contents are read from the image. The PCM 80 is a multi-processor design on a host board and a DSP board.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **NEC V40 (µPD70208), 10 MHz** — an 8086-family part: 16-bit real-mode x86 with an 8-bit external bus, plus an on-chip interrupt controller, DMA, three timers and an async serial port. It runs the UI, the MIDI serial port, the footswitch/pedal and S/PDIF, and downloads the DSP-side code at boot | documented: service manual; code |
| H2 | DSP engine | Lexicon's proprietary **LexiChip-2** and **Tacochip** ASICs plus a **Motorola DSP56002**; a **Zilog Z80** slave processor does housekeeping for the LexiChip-2 | documented: service manual |
| H3 | Host program memory | one **256 KB ROM** (a 27C020 EPROM): the V40 program plus the downloaded DSP56002 code and the Z80/LexiChip microcode | documented: service manual; code |
| H4 | Host RAM | **256 KB DRAM** working memory (V40 auto-refresh) and **32 KB battery-backed NVRAM** for user data and the error log | documented: service manual |
| H5 | Slave RAM | **8 KB** SRAM on the Z80 slave bus | documented: service manual |
| H6 | Audio | 18-bit A/D and D/A; DSP 18–24 bit; S/PDIF coax in/out (44.1 / 48 kHz); relays mute the outputs at power on/off | documented |
| H7 | Analogue I/O | 2 × balanced combined XLR / 1/4" TRS inputs; 2 × 1/4" TRS and 2 × XLR balanced outputs; FOOTSWITCH (TRS, two switches) and FOOT CONTROLLER (TRS pedal) jacks | documented |
| H8 | Expansion | a PCMCIA Type I SRAM card slot (64 KB–1 MB) for user storage and software updates; up to 4 MB of 30-pin true-parity SIMM delay memory | documented |

## Chips

| ID | Part | Role | Designator / address | Tag |
|---|---|---|---|---|
| C1 | NEC V40 (µPD70208) | host CPU | U46 | documented: service manual |
| C2 | LexiChip-2 | reverb/effects DSP ASIC | U19 | documented: service manual |
| C3 | Zilog Z80 | slave processor, housekeeping for the LexiChip-2 | U33, on the `$A0000` bus | documented: service manual |
| C4 | Motorola DSP56002 | DSP, reached through its host port | at `$90000` | documented: service manual |
| C5 | Tacochip | Lexicon ASIC (host↔Z80 link; a POST fault here reads `FFH`) | — | documented: service manual |
| C6 | NVRAM (battery-backed SRAM, 32 KB) | user registers, setups and the error log; 3 V lithium backup | U38, at `$B0000` | documented: service manual |
| C7 | Program EPROM (27C020 / 27C2001, 256 K×8) | host ROM; a 27C040 (512 K×8) may be fitted, its lower half mapping to `$40000` | U39, at `$C0000` | documented: service manual |
| C8 | DRAM (two HM514280) | V40 working RAM (the memory-map text also calls these 44256-type parts) | at `$00000` | documented: service manual |
| C9 | GAL20V8 | address decode for the host memory map | U49 | documented: service manual |
| C10 | Crystals | 16 MHz (V40), 25.8 MHz (LexiChip), plus Y2 12.28 MHz and Y3 11.28 MHz (the 44.1 / 48 kHz audio clocks) | — | documented: service manual |

## Memory map

The host V40 address space, decoded by the GAL20V8 (U49). From the service manual's "Host Memory"; the reset-vector
contents were confirmed against the ROM image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `$00000`–`$3FFFF` | **DRAM, 256 KB** — the V40's working RAM (auto-refresh) | documented: service manual |
| A2 | `$40000`–`$7FFFF` | ROM / SRAM expansion (reserved) | documented: service manual |
| A3 | `$80000`–`$8FFFF` | **PCMCIA memory card** — a 64 KB window; the page (up to 1 MB) is selected by Control Register 3 | documented: service manual |
| A4 | `$90000`–`$90007` | **DSP56002 host port** (8 locations) | documented: service manual |
| A5 | `$A0000`–`$A1FFF` | **Z80 slave memory bus** (8 KB) | documented: service manual |
| A6 | `$B0000`–`$B7FFF` | **battery-backed NVRAM, 32 KB** — user registers, setups and the error log | documented: service manual |
| A7 | `$B8000`–`$BFFFF` | SRAM expansion (32 KB) | documented: service manual |
| A8 | `$C0000`–`$FFFFF` | **ROM, 256 KB** — the program EPROM (U39). The reset vector at ROM offset `0x3FFF0` is `EA 00 00 00 C0` = `JMP C000:0000`, so the V40 starts at the bottom of the ROM window | documented: service manual; code (the reset bytes) |

### Interrupts (V40 on-chip)

| ID | Line | Source | Tag |
|---|---|---|---|
| A9 | NMI | digital-audio-receiver error | documented: service manual |
| A10 | INTP0 | 1 ms LFO tick | documented: service manual |
| A11 | INTP1 | **MIDI** (the async serial port) | documented: service manual |
| A12 | INTP2 | display | documented: service manual |
| A13 | INTP3 | DSP56002 DMA done | documented: service manual |
| A14 | INTP4 | DSP (Z80 or 56002) | documented: service manual |
| A15 | INTP5 | patch calculation | documented: service manual |
| A16 | INTP7 | front-panel process | documented: service manual |

The V40's three on-chip timers serve the MIDI UART clock, a 2 ms display tick and a 1 ms tick; one DMA channel
serves the DSP56002 host port [documented: service manual].

## Sources

The PCM 80 service manual (Lexicon part number 070-10348) and the host ROM image. Details in [sources.md](sources.md).


# Lexicon PCM 80: boot and firmware

From the host ROM image and the PCM 80 service manual. The V40 host CPU boots straight from a socketed EPROM, so
host firmware is a chip, not a downloadable file. **The power-on key combinations below are from the service
manual; they are also in the code, and were not tried on a unit.**

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Host ROM | one 256 KB EPROM (U39, a 27C020): the V40 x86 program plus, as embedded blocks, the DSP56002 code and the Z80/LexiChip-2 microcode that the V40 downloads at boot | documented: service manual; code |
| F2 | Image contents | an x86 region (the V40 program) and high-entropy, non-x86 regions (the downloaded DSP/Z80 microcode and data). A second copyright string, `Copyright 1990 Lexicon Inc`, tags the embedded `V#X2.00` microcode blob | code |
| F3 | Build marks | the image is a debug build: assert/debug strings, the date `Aug 10 1995`, and `(C) Lexicon 1994 V1.1` | code |
| F4 | Distribution | Lexicon issued no public host-ROM download; the images read here came from a community EPROM-dump source. The image is **never redistributed in this repo** — only its version, size and SHA-256 are given (see [sources.md](sources.md)) | reported |
| F5 | PCMCIA / SIMM | the card slot takes PCMCIA Type I SRAM cards (64 KB–1 MB) and optional preset ROM cards; a card is also the route for the DSP-side software updates Lexicon later shipped as algorithm cards. SIMM expansion adds delay memory only | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The V40 resets to the vector at ROM offset `0x3FFF0`, `EA 00 00 00 C0` = `JMP C000:0000`, and begins at the bottom of the ROM window (`$C0000`) | documented: service manual; code |
| B2 | The init code sets `SS=0x200`, `SP=0x800` and far-jumps into the start-up | code |
| B3 | **Power-On Diagnostics** run, each test's id shown on the headroom LEDs while it runs (table below). The ROM Checksum Test (02) sums the whole ROM and expects an 8-bit total of 0 | documented: service manual |
| B4 | The V40 downloads the DSP56002 code and the Z80/LexiChip-2 microcode from the ROM into the DSP side | documented: service manual; code |
| B5 | Failures are written to a 20-record ring buffer in the NVRAM. After a failed test the unit stops; Load/✱ runs the remaining tests, then it waits at `DIAGNOSTIC FAILURE OCCURRED` | documented: service manual; code |

### Power-on diagnostics

| ID | Test | What it checks | Tag |
|---|---|---|---|
| T1 | 01 | V40 CPU | documented: service manual |
| T2 | 02 | ROM checksum (8-bit sum, expected 0) | documented: service manual |
| T3 | 03 | V40 SRAM | documented: service manual |
| T4 | 04 | display | documented: service manual |
| T5 | 05 | timer / counter | documented: service manual |
| T6 | 06 | interrupt mask | documented: service manual |
| T7 | 07 | 56k CPU + DRAM | documented: service manual |
| T8 | 08 | LexiChip DRAM | documented: service manual |
| T9 | 09 | host DRAM | documented: service manual |
| T10 | 0AH | battery | documented: service manual |
| T11 | 0BH | Tacochip (`FFH` = host↔Z80 link fault) | documented: service manual |

The error log holds 20 records in the NVRAM, each with the test number, the tested and failed values, an address
and a failure type (00 = none, up to 1CH). To see it, hold **Control + Tempo** at power-on and, with no
diagnostic card in, press them again at `Insert Diagnostic Card` [documented: service manual; code].

### Power-on key combinations

Held from power-up until the display pixels go out, but for K6. From the service manual, and also found in the code; not
tried on a unit.

| ID | Keys held | Result | Tag |
|---|---|---|---|
| K1 | Up + Bypass | bypass some diagnostics / fast boot | documented: service manual; code |
| K2 | Compare | extended DRAM test | documented: service manual; code |
| K3 | Up + Control | loop POST forever | documented: service manual; code |
| K4 | Control + Tempo | card diagnostics / error-log viewer | documented: service manual; code |
| K5 | Down (only after a CPU/ROM/SRAM failure) | address/data bus walk | documented: service manual; code |
| K6 | Up + Tempo, pressed at `DIAGNOSTIC FAILURE OCCURRED` (not held at power-on) | shows a warning; Down + Tap then starts the unit in spite of the fault | documented: service manual; code |
| K7 | Down + Tap | **initialize to factory settings** — erases the NVRAM and the error log (asks "Press STORE to clear the SRAM") | documented: service manual; code |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Host code | the V40 **boots straight from the socketed EPROM**; there is no in-field update path for the host program. Card/host updates reload the DSP side and data, not the V40 ROM | documented: service manual; code |
| U2 | Custom host firmware | would mean **burning a replacement EPROM** (U39) | inferred |
| U3 | The one POST gate | a hand-built image must still make the ROM's 8-bit sum come out to 0; both images read here already sum to `0x00`, so a replacement would need a corrected final byte (trivial) | measured, 16 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which exact POST and key-combination behaviours a unit shows (all of the above is from the service manual, untried) |
| Q2 | Whether any DSP-side / data update delivered by card is itself checksummed or signed |


# PCM 80: file and filesystem formats

Where the PCM 80 keeps user data. The storage is documented in Lexicon's service manual; the on-media byte
layouts have not been read from the host ROM. The firmware EPROM and the error log are in
[boot-and-firmware.md](boot-and-firmware.md); the SysEx dump and the screen-read are in
[midi-documented.md](midi-documented.md) and [midi-undocumented.md](midi-undocumented.md).

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | battery-backed NVRAM (32 KB, at `$B0000`) | the user **registers**, **setups** and the **error log** | documented: service manual |
| M2 | PCMCIA Type I SRAM card (64 KB–1 MB, windowed at `$80000`) | user storage and software updates | documented: service manual |
| M3 | program EPROM (27C020, at `$C0000`) | the firmware, the DSP56002 code and the Z80/LexiChip microcode (not user data) | documented: service manual; code |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | a **register / setup** | travels as the documented SysEx dump ([midi-documented.md](midi-documented.md)), in half-bytes with a 7-bit sum; what each byte means is not decoded | documented; code |
| C2 | the **error log** | a 20-record structure in NVRAM ([boot-and-firmware.md](boot-and-firmware.md)) | code |
| C3 | the on-NVRAM and on-card byte layouts | **not decoded** from the host ROM | — |

The display can be read back as ASCII over SysEx ([midi-undocumented.md](midi-undocumented.md)), but that is a
screen read, not a stored file.


# Lexicon PCM 80: menu map

Every mode, matrix row, question and power-on mode of the front panel, for **OS 1.10**. The pages and buttons come
from the User Guide and the power-on modes from the service manual; both were checked against the code, which also holds the
Edit matrices of all ten algorithms. Very little was seen on a unit. The code also has SysEx commands that press every button,
turn both knobs and send the display back;
**none of them has been tried on a unit**.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route pcm80 STATE` prints a
route.

## Panel

A button acts when it is **let go**. Held, it shows a line of help instead, and letting go then does nothing
[documented; code]. A pair is pressed as hold the first, press the second. The messages are for device ID 0, the
default; `7F` in place of the second `00` reaches any ID [code].

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT | moves along the row, stopping at both ends; picks the position or character in naming and assigning | `F0 06 07 00 14 00 01 00 00 00 F7` (one step right) | documented; code (the ends, remote) |
| C2 | ADJUST | changes the value shown. In the two bank modes it works the effect's own soft knob | `F0 06 07 00 14 01 01 00 00 00 F7` (one step up); as soft knob also the controller set at Control 3.5 | documented; code (remote) |
| C3 | Up | one row up (in the bank modes: 10 effects back) | `F0 06 07 00 0C 00 F7` | documented; code |
| C4 | Down | one row down (in the bank modes: 10 effects on) | `F0 06 07 00 0C 01 F7` | documented; code |
| C5 | Up+Down | to 0.0 of the matrix; in a name: clears from the cursor to the end | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| C6 | Program Banks | the preset banks; again: next bank. LED lit in this mode | `F0 06 07 00 0C 02 F7` | documented; code |
| C7 | Register Banks | the user banks, then the card's; again: next bank. LED lit in this mode | `F0 06 07 00 0C 04 F7` | documented; code |
| C8 | Edit | the running effect's parameters. LED lit in this mode, flashing while soft-row positions are assigned | `F0 06 07 00 0C 06 F7` | documented; code |
| C9 | Control | the system settings. LED lit in this mode | `F0 06 07 00 0C 08 F7` | documented; code |
| C10 | Tempo | tempo settings. The LED flashes at the tempo **in every mode** (off at Tempo 1.3), so it doesn't show this mode: there, none of the four mode LEDs is lit | `F0 06 07 00 0C 0A F7` | documented; code |
| C11 | Load/✱ | loads the effect shown; where the display has a `✱`, steps through the sub-parameters. LED lit when there is a `✱` | `F0 06 07 00 0C 03 F7` | documented; code |
| C12 | Store | stores the running effect; on some Control items it does that item's job instead | `F0 06 07 00 0C 05 F7` | documented; code |
| C13 | Compare | swaps between the edited and the stored effect. LED lit: there are edits; flashing: the stored effect is heard | `F0 06 07 00 0C 07 F7` | documented; code |
| C14 | Bypass | bypass on or off, from any page. LED lit: bypassed. What it mutes is set at Control 1.3 | `F0 06 07 00 0C 09 F7` | documented; code |
| C15 | Tap | twice: sets the tempo, from any page; once: restarts the LFO and the effect's switches | `F0 06 07 00 0C 0B F7` | documented; code (remote) |
| C16 | INPUT | analogue input level | none | documented |
| C17 | HEADROOM LEDs | input level, two columns; during the power-on tests, the number of the test in binary | can be reported, N6 | documented |
| C18 | Memory Card slot | effects and setups on a card, as extra register banks | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> bank_program: power on
    off --> power: buttons held at power on
    bank_program --> bank_register: Register Banks
    bank_register --> bank_program: Program Banks
    bank_program --> edit: Edit
    bank_program --> control: Control
    bank_program --> tempo: Tempo
    bank_program --> compare: Compare
    edit --> soft_row_assign: hold Edit on the soft row
    edit --> control: Edit on 0.0, global mix
    tempo --> control: Tempo on 0.0, global rate
    bank_program --> store_effect: Store
    edit --> store_effect: Store
    store_effect --> confirm: Store
    control --> bank_copy: Store on 2.0
    control --> format_card: Store on 2.2
    control --> store_setup: Store on 4.0
    control --> confirm: Store on 1.8
    bank_copy --> confirm: Store
    format_card --> confirm: Store
    store_setup --> confirm: Store
    power --> bank_program: boot goes on
```

## States

Edit, Control and Tempo are matrices: the lower left of the display has the place as `row.column`. Up and Down change
the row, going round; SELECT changes the column. Each mode reopens at the place you left [documented; code]. Locations
are the factory ones of OS 1.10. In "Set here", ✱ = more under Load/✱, which steps round; Up+Load or Down+Load steps
back.

Any digital input error covers the display with an `Error:` message until a button is pressed [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `bank.program` | Program LED; algorithm name above, `P0 0.0 Prime Blue` below; a `✱` before the name = shown, **not loaded**; `■` = the soft knob has a job | (home) | which preset (banks P0–P3, 50 each); ADJUST = soft knob | documented; code |
| S2 | `bank.register` | Register LED; the same with the register bank, or `C0`… for a card; `available` = empty | Register Banks | which register or card effect; ADJUST = soft knob | documented; code |
| S3 | `edit.soft-row` | Edit LED; in Pro, place `S.0`–`S.9`. `■` top left: the parameter drives a patch; top right: a patch drives it | Edit, Up to page | up to 10 chosen parameters. **In Go mode, the factory setting, this is all that Edit has** | documented; code |
| S4 | `edit.controls` | Edit LED; `0.n` | Edit, Down to page | mix, FX adjust, ✱input level and pan, FX mix, FX width, ✱soft knob; see R13 | documented; code |
| S5 | `edit.reverb-time` | `1.n` | Edit, Down to page | low and mid decay, crossover, high cut, pre-delay, ✱reflections; see R14 | documented; code |
| S6 | `edit.reverb-design` | `2.n` | Edit, Down to page | size, diffusion, shape, spin, link, ✱reverb in and out (Inverse: in only; Chorus+Rvb and M-Band+Rvb: out only); see R15 | documented; code |
| S7 | `edit.glide-fx` | `3.n`, Glide>Hall only | Edit, Down to page | glide level, ✱A and B left and right, ✱feedback, ✱cross-feedback | documented; code |
| S8 | `edit.levels` | row number in R4 | Edit, Down to page | master, then each voice (4 or 6). In Res1>Plate and Res2>Plate each has a ✱: level, then feedback | documented; code |
| S9 | `edit.delay-time` | row number in R5 | Edit, Down to page | ✱master (with clear; with glide in the 4-voice algorithms and Chorus+Rvb), then each voice | documented; code |
| S10 | `edit.chorus` | `5.n`, Chorus+Rvb only | Edit, Down to page | ✱master and ✱each voice: depth, rate | documented; code |
| S11 | `edit.filters` | `5.n`, M-Band+Rvb only | Edit, Down to page | ✱master and ✱each voice: high cut, low cut | documented; code |
| S12 | `edit.resonance` | `5.n`, Res1>Plate and Res2>Plate only | Edit, Down to page | ✱master resonance and high cut, then ✱each voice | documented; code |
| S13 | `edit.feedback` | row number in R9; in Res1>Plate and Res2>Plate it is under `edit.levels` | Edit, Down to page | master and each voice; in Glide>Hall each has a ✱: feedback, cross-feedback | documented; code |
| S14 | `edit.pitch` | `6.n`, Res1>Plate and Res2>Plate only | Edit, Down to page | Res1: assign, tuning, active, unison. Res2: ✱master (also key, scale, root, rule), then each voice | documented; code |
| S15 | `edit.panning` | row number in R11 | Edit, Down to page | master and each voice | documented; code |
| S16 | `edit.modulation` | row number in R12 | Edit, Down to page | ✱LFO, ✱AR envelope, envelopes left and right (release), ✱latch, ✱switches 1 and 2 | documented; code |
| S17 | `edit.patches` | last row; `Patch 0` with `✱Src`, `✱Dst` or `Values` | Edit, Down to page | patches 0–9: Load/✱ goes through source, destination, source values, destination values | documented; code |
| S18 | `soft-row-assign` | `Entering Soft Row assign`, then `Soft Row param:` and the position; Edit LED flashes | Edit, Up to page, hold Edit | SELECT: the position 0–9; ADJUST: the parameter that sits there | documented; code |
| S19 | `control.audio` | Control LED; `0.n` | Control, Down to page | ✱word clock (with status and error log), analogue and digital input level, auto lock, SCMS, emphasis, output level | documented; code |
| S20 | `control.system` | `1.n` | Control, Down to page | 1.0 **edit mode (Go, Pro)**, 1.1 mix mode (✱ when global), 1.2 tempo mode (✱ when global), 1.3 ✱bypass mode, 1.4 what is muted while an effect loads, 1.5 **memory protect**, 1.6 auto load, 1.7 patch update, 1.8 `Initialize` | documented; code |
| S21 | `control.card` | `2.n` | Control, Down to page | 2.0 `Bank Copy`, 2.1 `Load` (an extension from a card), 2.2 `Format` | documented; code |
| S22 | `control.midi` | `3.n` | Control, Down to page | 3.0 `Reset`, 3.1 receive, 3.2 transmit, 3.3 ✱program change, 3.4 automation (✱ when on), 3.5 ✱pedal, switches and ADJUST, 3.6 clock out, 3.7 **SysEx**, ✱device ID when on, 3.8 `Dump`, 3.9 dump speed (and sample dump size, with an extension loaded) | documented; code |
| S23 | `control.setup` | `4.n` | Control, Down to page | 4.0 `Store`, 4.1 `Load` | documented; code |
| S24 | `control.maps` | `5.0` | Control, Down to page | which effect each MIDI program number loads; SELECT runs along the numbers | documented; code |
| S25 | `control.chain` | `6.0` | Control, Down to page | chains 0–9 of effects | documented; code |
| S26 | `tempo.tempo` | **no mode LED lit**; `0.n` | Tempo, Down to page | rate (40–400 BPM), beat value, source (internal, MIDI) | documented; code |
| S27 | `tempo.tap` | no mode LED lit; `1.n` | Tempo, Down to page | tap duration, ✱tap source and level, average, tempo LED on or off | documented; code |
| S28 | `compare` | `Compare is on`, then the page you were on with the stored effect's values; Compare LED flashes | Compare | nothing: look and listen only | documented; code |
| S29 | `info` | a line of help, or the state of the thing: the running effect, the tempo, why a button won't work | hold any button | nothing | documented; code |
| S30 | `store-effect` | `Name:` above, the target location and what is in it below; `✱` marks the field | Store | Load/✱ steps name, ADJUST name, bank, location. In a name SELECT moves, ADJUST picks the character, Up and Down its kind | documented; code |
| S31 | `bank-copy` | `Card Bank copy`, `Src:` and `Dst:`; `✱` marks the field | Control, Down to page, Store | source and destination bank; Load/✱ moves between them | documented; code |
| S32 | `format-card` | `Card Name` | Control, Down to page, Store | the name: ADJUST character, SELECT position | documented; code |
| S33 | `store-setup` | the setup to store into | Control, Down to page, Store | ADJUST: one of 5 in the unit, or on the card | documented; code |
| S34 | `confirm.store-effect` | `Are you sure?` `(Press STORE)` | Store, Store | nothing | documented; code |
| S35 | `confirm.initialize` | `Are you sure?` `(Press STORE)` | Control, Down to page, Store | nothing | documented; code |
| S36 | `confirm.bank-copy` | `Are you sure?` | Control, Down to page, Store, Store | nothing | documented; code |
| S37 | `confirm.format-card` | `Are you sure?` | Control, Down to page, Store, Store | nothing | documented; code |
| S38 | `confirm.store-setup` | `Are you sure?` `(Press STORE)` | Control, Down to page, Store, Store | nothing | code |
| S39 | `power.diagnostic-card` | `Insert Diagnostic Card`, or the card's tests if one is in | power-on: Control+Tempo | nothing | documented: service manual; code |
| S40 | `power.error-log` | entry number and codes in hex, newest first | power-on: Control+Tempo, Control+Tempo | nothing; Up and Down scroll | documented: service manual; code |
| S41 | `power.extended-test` | `Extended DRAM Test`, up to two minutes | power-on: Compare | nothing | documented: service manual; code |
| S42 | `power.test-loop` | the power-on tests again and again | power-on: Up+Control | nothing | documented: service manual; code |
| S43 | `power.failure` | top red HEADROOM LEDs lit with the test number in binary; `E` and a number | power-on: a test fails | nothing; only Load/✱ is read | documented: service manual; code |
| S43a | `power.failure-stop` | `DIAGNOSTIC FAILURE OCCURRED` | power-on: a test fails, Load/✱ | nothing; the unit doesn't start by itself | documented: service manual; code |
| S44 | `power.failure-warning` | `WARNING! DO NOT CONTINUE` | power-on: a test fails, Load/✱, Up+Tempo | nothing | documented: service manual; code |
| S45 | `power.clear-memory` | `WARNING!` and a request to press Store to clear the SRAM | power-on: Down+Tap | nothing | documented: service manual; code |

**The Edit matrix by algorithm.** The row numbers, from the manual's drawings and the ROM's own tables. 4-voice = Concert Hall, Plate, Chamber,
Inverse, Infinite; each voice row is the master, then voices 1–4 (4-voice) or 1–6 (the others).

| ID | Row | 4-voice | Glide>Hall | Chorus+Rvb | M-Band+Rvb | Res1>Plate, Res2>Plate | Tag |
|---|---|---|---|---|---|---|---|
| R1 | controls, reverb time, reverb design | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | documented; code |
| R3 | glide FX | – | 3 | – | – | – | documented; code |
| R4 | levels | 3 | 4 | 3 | 3 | 3 | documented; code |
| R5 | delay time | 4 | 5 | 4 | 4 | 4 | documented; code |
| R6 | chorus | – | – | 5 | – | – | documented; code |
| R7 | filters | – | – | – | 5 | – | documented; code |
| R8 | resonance | – | – | – | – | 5 | documented; code |
| R9 | feedback | 5 | 6 | 6 | 6 | – | documented; code |
| R10 | pitch | – | – | – | – | 6 | documented; code |
| R11 | panning | 6 | 7 | 7 | 7 | 7 | documented; code |
| R12 | modulation, then patches | 7, then the last row | 8, then the last row | 8, then the last row | 8, then the last row | 8, then the last row | documented; code |

What varies inside the first three rows:

| ID | Row | Always there | Differs | Tag |
|---|---|---|---|---|
| R13 | controls | mix, FX adjust, ✱input level and pan, FX mix, FX width, ✱ADJUST | high cut: 4-voice and Chorus+Rvb. Voice diffusion: 4-voice and Glide>Hall. So the ✱ADJUST column is 0.7 in the 4-voice ones, 0.6 in Glide>Hall and Chorus+Rvb, 0.5 in the rest | documented; code |
| R14 | reverb time | low, mid, crossover, high cut, pre-delay (1.0–1.4), then ✱reflection level and delay | Inverse has slopes for the low and mid times. Infinite has the infinite switch at 1.5 and the rest one later. ✱Echo feedback and delay: all but Concert Hall, Inverse and Glide>Hall. ✱Post level and glide, last: 4-voice only | documented; code |
| R15 | reverb design | diffusion, and a way in or out of the reverb in the last column | Concert Hall, Glide>Hall: size, definition, depth, spin, chorus, link. Plate, Chorus+Rvb, Res1>Plate, Res2>Plate: size, attack, spin, link. Chamber, Infinite, M-Band+Rvb: size, shape, spread, spin, link. Inverse: duration, shape. Reverb width: 4-voice only | documented; code |

## Moves

"Mode buttons" go to the page last used in that mode. In Go mode the moves that need Pro are refused with a message
that points to Control 1.0.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `bank.program` | the last running effect is loaded, and by the code the last mode and place come back too, unless the effect is missing | none | documented; code (the mode) |
| M2 | `bank.*` | SELECT | `same` | one effect along | `F0 06 07 00 14 00 01 00 00 00 F7` | documented; code |
| M3 | `bank.*` | Up | `same` | 10 effects back | `F0 06 07 00 0C 00 F7` | documented; code |
| M4 | `bank.*` | Down | `same` | 10 effects on | `F0 06 07 00 0C 01 F7` | documented; code |
| M5 | `bank.*` | Up+Down | `same` | to 0.0 of the bank | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5a | `edit.*` | Up+Down | `edit.controls` | to 0.0; Pro only | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5b | `control.*` | Up+Down | `control.audio` | to 0.0 | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5c | `tempo.*` | Up+Down | `tempo.tempo` | to 0.0 | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M6 | `bank.*` | Load/✱ | `same` | loads the effect shown; needless if Control 1.6 auto load is on | `F0 06 07 00 0C 03 F7` | documented; code |
| M7 | `bank.program` | Program Banks | `same` | next bank, going round | `F0 06 07 00 0C 02 F7` | documented; code |
| M8 | `bank.program` | Up+Program Banks | `same` | bank before; Down+Program Banks does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 02 F7` (N4) | documented; code |
| M9 | `bank.register` | Register Banks | `same` | next register or card bank, going round | `F0 06 07 00 0C 04 F7` | documented; code |
| M10 | `bank.register` | Up+Register Banks | `same` | bank before; Down+Register Banks does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 04 F7` (N4) | documented; code |
| M11 | `bank.register`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Program Banks | `bank.program` | – | `F0 06 07 00 0C 02 F7` | documented; code |
| M12 | `bank.program`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Register Banks | `bank.register` | – | `F0 06 07 00 0C 04 F7` | documented; code |
| M13 | `bank.*`, `control.*`, `tempo.*` | Edit | `edit.*` | in Go mode always the soft row | `F0 06 07 00 0C 06 F7` | documented; code |
| M14 | `bank.*`, `edit.*`, `tempo.*`, `soft-row-assign` | Control | `control.*` | not while comparing | `F0 06 07 00 0C 08 F7` | documented; code |
| M15 | `bank.*`, `edit.*`, `control.*`, `soft-row-assign` | Tempo | `tempo.*` | – | `F0 06 07 00 0C 0A F7` | documented; code |
| M16 | `edit.*` | Down | `next, wraps` | Pro only. Rows the algorithm hasn't got are skipped | `F0 06 07 00 0C 01 F7` | documented; code |
| M17 | `edit.*` | Up | `prev, wraps` | Pro only | `F0 06 07 00 0C 00 F7` | documented; code |
| M18 | `control.*`, `tempo.*` | Down | `next, wraps` | – | `F0 06 07 00 0C 01 F7` | documented; code (wraps) |
| M19 | `control.*`, `tempo.*` | Up | `prev, wraps` | – | `F0 06 07 00 0C 00 F7` | documented; code (wraps) |
| M20 | `edit.*`, `control.*`, `tempo.*` | Load/✱ | `same` | next sub-parameter, where there is a `✱`. At Control 2.1 and 4.1 it loads instead | `F0 06 07 00 0C 03 F7` | documented; code |
| M21 | `edit.controls` | Edit | `control.*` | to 1.1, from 0.0 mix, when the mix mode at Control 1.1 is global | `F0 06 07 00 0C 06 F7` | code |
| M22 | `edit.patches` | Edit | `edit.*` | on a source: to what that source is (the ADJUST or modulation parameter); on a destination: to that parameter; on values: to the next pair | `F0 06 07 00 0C 06 F7` | documented |
| M23 | `edit.*` | Edit | `back` | to the patch, after M22, and nothing else used since | `F0 06 07 00 0C 06 F7` | documented; code |
| M24 | `edit.*` | Up+Tempo | `same` | shows a time or rate as a tempo ratio, or back; only where the parameter can. Down+Tempo does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 0A F7` (N4) | documented; code (Down+Tempo) |
| M25 | `tempo.tempo` | Tempo | `control.*` | to 1.2, from 0.0 rate, when the tempo mode at Control 1.2 is global; otherwise nothing | `F0 06 07 00 0C 0A F7` | code |
| M26 | `edit.soft-row` | hold Edit | `soft-row-assign` | Pro only | repeated, N4 | documented; code |
| M27 | `soft-row-assign` | Edit | `edit.soft-row` | Up, Down and Load/✱ also leave. If the position holds the mix and Control 1.1 is global, Edit goes to Control 1.1 instead | `F0 06 07 00 0C 06 F7` | documented; code |
| M28 | `bank.*`, `edit.*`, `tempo.*` | Compare | `compare` | only after an edit from the panel (LED lit); never in Control | `F0 06 07 00 0C 07 F7` | documented; code |
| M29 | `compare` | Compare | `back` | the edits are heard again. Meanwhile Program Banks, Register Banks, Edit and Tempo still open their modes; Up and Down in the banks, Store and Control are refused: `Not active when Compare is on` | `F0 06 07 00 0C 07 F7` | documented; code |
| M30 | `any` | Bypass | `same` | on or off | `F0 06 07 00 0C 09 F7` | documented; code |
| M31 | `any` | Tap | `same` | – | `F0 06 07 00 0C 0B F7` | documented; code (remote) |
| M32 | `bank.*`, `edit.*`, `control.*`, `tempo.*` | hold any button | `info` | – | repeated, N4 | documented; code |
| M33 | `info` | let go | `back` | – | none | documented; code |
| M34 | `bank.*`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Store | `store-effect` | memory protect off, not comparing, and in Control not on an item of M36–M41 | `F0 06 07 00 0C 05 F7` | documented; code |
| M35 | `store-effect` | Store | `confirm.store-effect` | – | `F0 06 07 00 0C 05 F7` | documented; code |
| M36 | `control.system` | Store | `confirm.initialize` | on 1.8 | `F0 06 07 00 0C 05 F7` | documented; code |
| M37 | `control.card` | Store | `bank-copy` | on 2.0; memory protect off | `F0 06 07 00 0C 05 F7` | documented; code |
| M38 | `control.card` | Store | `format-card` | on 2.2; memory protect off, a card in | `F0 06 07 00 0C 05 F7` | documented; code |
| M39 | `control.setup` | Store | `store-setup` | on 4.0 | `F0 06 07 00 0C 05 F7` | documented; code |
| M40 | `control.midi` | Store | `same` | on 3.0: resets the MIDI controllers, at once | `F0 06 07 00 0C 05 F7` | documented; code |
| M41 | `control.midi` | Store | `same` | on 3.8: sends the dump chosen with ADJUST, at once | `F0 06 07 00 0C 05 F7` | documented; code |
| M42 | `bank-copy` | Store | `confirm.bank-copy` | refused if source and destination are the same bank | `F0 06 07 00 0C 05 F7` | documented; code |
| M43 | `format-card` | Store | `confirm.format-card` | – | `F0 06 07 00 0C 05 F7` | documented; code |
| M44 | `store-setup` | Store | `confirm.store-setup` | – | `F0 06 07 00 0C 05 F7` | code |
| M45 | `confirm.store-effect` | Store | `back` | **writes**, and loads the new effect | `F0 06 07 00 0C 05 F7` | documented; code |
| M46 | `confirm.initialize` | Store | `bank.program` | **wipes** the registers and setups, then starts afresh at P0 0.0 | `F0 06 07 00 0C 05 F7` | documented; code |
| M47 | `confirm.bank-copy` | Store | `control.card` | **overwrites** the destination bank | `F0 06 07 00 0C 05 F7` | documented; code |
| M48 | `confirm.format-card` | Store | `control.card` | **wipes** the card | `F0 06 07 00 0C 05 F7` | documented; code |
| M49 | `confirm.store-setup` | Store | `control.setup` | **writes** the setup, `Setup Saved` | `F0 06 07 00 0C 05 F7` | code |
| M50 | `confirm.*` | any button but Store | `back` | cancels; the button does **not** do its own job as well | `F0 06 07 00 0C 01 F7` (Down) | documented; code |
| M51 | `store-effect` | Program Banks | `bank.program` | `Store cancelled`. Register Banks, Edit, Control and Tempo cancel too, each to its own mode | `F0 06 07 00 0C 02 F7` | documented; code |
| M52 | `bank-copy`, `format-card`, `store-setup` | Control | `control.*` | nothing written. Program Banks, Register Banks, Edit and Tempo leave too, each to its own mode; from the bank copy also Up and Down | `F0 06 07 00 0C 08 F7` | code |
| M53 | `off` | power-on: Control+Tempo | `power.diagnostic-card` | hold until the display's dots go out; so for all of M53–M57 | none | documented: service manual; code |
| M53a | `power.failure`, `power.failure-stop` | Control+Tempo | `power.diagnostic-card` | at `power.failure` only for the ROM and SRAM tests | none | documented: service manual; code |
| M54 | `off` | power-on: Compare | `power.extended-test` | – | none | documented: service manual; code |
| M55 | `off` | power-on: Up+Control | `power.test-loop` | – | none | documented: service manual; code |
| M56 | `off` | power-on: Down+Tap | `power.clear-memory` | – | none | documented: service manual; code |
| M57 | `off` | power-on: Up+Bypass | `bank.program` | a quicker start: some tests are skipped | none | documented: service manual; code |
| M58 | `off` | power-on: a test fails | `power.failure` | – | none | documented: service manual; code |
| M59 | `power.diagnostic-card` | Control+Tempo | `power.error-log` | – | none | documented: service manual; code |
| M60 | `power.error-log` | Load/✱ | `power.diagnostic-card` | – | none | documented: service manual; code |
| M60a | `power.diagnostic-card` | Load/✱ | `bank.program` | the unit restarts | none | code |
| M61 | `power.extended-test` | wait | `bank.program` | the test passes | none | documented: service manual; code |
| M62 | `power.clear-memory` | Store | `bank.program` | **wipes** every register and setup and the error log; press any button, and it restarts, with up to two minutes of the extended test | none | documented: service manual; code |
| M63 | `power.clear-memory` | any button but Store | `bank.program` | cancelled | none | documented: service manual; code |
| M64 | `power.failure` | Load/✱ | `power.failure-stop` | runs the remaining tests first; not after a processor fault | none | documented: service manual; code |
| M65 | `power.failure-stop` | Up+Tempo | `power.failure-warning` | – | none | documented: service manual; code |
| M66 | `power.failure-warning` | Down+Tap | `bank.program` | starts in spite of the fault | none | documented: service manual; code |
| M67 | `power.failure` | Down | `same` | processor, ROM or SRAM faults only: an endless bus test that only the power switch ends | none | documented: service manual; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | load an effect | `bank.program` or `bank.register` | find it with SELECT, Up and Down, then Load/✱; **the new name on the display alone changes nothing** (`✱`) | documented; code |
| T2 | load an effect by MIDI | nowhere | a program change, with bank select: [midi-documented.md](midi-documented.md). The sound drops out for about a second | measured 13 Dec 2026 (loads); measured 30 Nov 2026 (gap) |
| T3 | reach all the parameters | `control.system` | 1.0: ADJUST to Pro; then Edit | documented; code |
| T4 | put a parameter on the soft row | `soft-row-assign` | SELECT the position, ADJUST the parameter, Edit; then store the effect | documented |
| T5 | turn memory protect off | `control.system` | 1.5: ADJUST to off. It is on from the factory | documented; code |
| T6 | store an edited effect | `store-effect` | T5 first. Name it, Load/✱ to the bank and the location, Store, Store | documented; code |
| T7 | set the tempo by hand | anywhere | Tap twice. With the source at MIDI, or while comparing, Tap only restarts the LFO | documented |
| T8 | fix the mix for every effect | `control.system` | 1.1: global, then Load/✱ and set the value | documented |
| T9 | choose what Bypass does | `control.system` | 1.3: mute all, mute the input (factory), mute the output, or pass through | documented |
| T10 | send a backup | `control.midi` | 3.8: ADJUST to what, Store | documented; code |
| T11 | take SysEx, or change the device ID | `control.midi` | 3.7: on (factory); Load/✱ for the ID, 0 from the factory | documented; code (the defaults) |
| T12 | keep and recall a setup | `control.setup` | 4.0 Store, pick one, Store twice; 4.1 pick, Load/✱ | documented; code |
| T13 | factory settings without losing the registers | `control.setup` | 4.1: ADJUST back past the first setup to `Factory Settings`, Load/✱ | documented; code |
| T14 | see what is running | anywhere but a question | hold Program Banks | documented; code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `confirm.initialize`, M36, M46 | all registers and stored setups are lost. **Memory protect doesn't stop it** in the code | documented; code (the last) |
| H2 | M62 | the same from power-on, and the error log goes too | documented: service manual |
| H3 | `confirm.bank-copy`, M47 | the whole destination bank is replaced | documented; code |
| H4 | `confirm.format-card`, M48 | the card is emptied | documented; code |
| H5 | M45 | a register in use can be overwritten; only its name on the display warns you | documented |
| H6 | M49 | a stored setup is replaced, whether or not memory protect is on | code |
| H7 | M66 | a faulty unit is started: registers, and loudspeakers, are at risk | documented: service manual |
| H8 | M67, `power.test-loop` | only the power switch gets you out | documented: service manual |
| H9 | loading an effect, by panel or MIDI | the edits to the last one are lost, with no question | documented |
| H10 | the soft knob in the bank modes | turning ADJUST there changes the running effect, so it counts as an edit of its value, not a choice of effect | documented |
| H11 | output level, Control 0.6 | its two settings differ by 14 dB | documented |
| H12 | Control settings | they act at once and stay after power-off, without storing a setup | measured 29 Nov 2026 (1.1 and 3.1) |
| H13 | Anything that receives SysEx | **received dumps overwrite or delete registers, banks, maps, chains and setups even with memory protect on.** Protect guards the panel's Store only. See [midi-undocumented.md](midi-undocumented.md) | code |
| H14 | Control 3.7 | switching SysEx off or changing the device ID from a script ends its own control | code |

## Remote navigation

**The code has a full remote panel: press, turn, read the display, read the LEDs. None of it has been sent to a
unit.** These commands are read from the PCM 80's own 1.10 code. They need Control 3.7 on, as it is from the factory
[documented].

| ID | What | Message | Tag |
|---|---|---|---|
| N1 | Frame | `F0 06 07 <device> <command> … F7`: `06` Lexicon, `07` the PCM 80 (the PCM 90 has `08` in [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor)); device 0–126, or `7F` for any | code |
| N2 | Press a button | `F0 06 07 00 0C <n> F7`. n: `00` Up, `01` Down, `02` Program Banks, `03` Load/✱, `04` Register Banks, `05` Store, `06` Edit, `07` Compare, `08` Control, `09` Bypass, `0A` Tempo, `0B` Tap. It sets the same bit as the real button's scan. **Never send n above `0B`**: those bits mean other things, one of which rewrites DSP registers | code |
| N3 | Turn a knob | `F0 06 07 00 14 <knob> <a> <b> <c> <d> F7`. Knob `00` SELECT, `01` ADJUST; the steps as a signed 16-bit number in four half-bytes, low first. One step left: `F0 06 07 00 14 00 0F 0F 0F 0F F7`. Large or fast repeated ADJUST turns can be accelerated; single steps aren't | code |
| N4 | Pairs, holding, timing | a pair: its two presses back to back. A hold: the press repeated faster than every 60 ms for more than 1.2 s. **So leave 200 ms or more between single presses**, or two can merge, and send none while an effect loads | code |
| N5 | Read the display | `F0 06 07 00 7F 08 00 00 00 00 00 F7`. The answer is `F0 06 07 <device> 08`, 20 characters of the top line, 20 of the bottom one, `F7`: 46 bytes. Block characters arrive as `7E`, the `✱` as `*`. A refused request gets `F0 06 07 <device> 7C F7` | code |
| N6 | Follow the panel | `F0 06 07 00 1E 02 F7` on, `F0 06 07 00 1E 00 F7` off; off after power-on. When on, the unit sends the display (as N5) whenever it changes, `1F` and four bytes when a button LED changes, and `20` and two bytes when only the headroom LEDs do, which with sound running is all the time | code |
| N7 | LEDs in `1F` | the first byte is the low 7 bits: 0 Program, 1 Load/✱, 2 Register, 4 Edit, 5 Compare, 6 Control; the second carries on with Bypass, Tempo. The next two are the headroom LEDs | code |
| N8 | First tries, the safest first | identity request; N5; N6 on and off; one SELECT step; then the mode buttons, well spaced | inferred |
| N9 | OS 1.00 | has the buttons, the knobs and requests, but not N6 | code |

Where you are: the LED bits give the mode (none of bits 0, 2, 4, 6 = Tempo), the lower left of the display the row and
column. A `✱` before the effect's name means it isn't loaded. Messages cover the display for a moment, so read twice.

To get to row 0 without a pair: send Up until the display shows row 0, then count Down from there.

When lost: Down cancels a question, then Program Banks goes home from everywhere else. Never send Store without reading the
display first.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | SysEx switched off, or the device ID changed (Control 3.7) | the unit no longer answers | **yes** | the panel; for a changed ID also messages to device `7F` | code |
| X2 | `power.*` | these run before the SysEx reader | no: buttons held at power-on | the panel, or the power switch | code; inferred |

Documented and needing no display: program changes load effects, and the controller given to ADJUST at Control 3.5
turns the soft knob. With automation on (Control 3.4) one unit passes value changes to another; the manual says the
other's mode doesn't follow.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the remote presses, knobs, display and LED messages work on a unit? Nothing in N1–N7 has been tried |
| Q7 | None of the power-on modes has been seen on a unit; they are from the service manual and the code |
| Q8 | What the text monitor on commands `0D`, `0E` and `0F` is good for ([midi-undocumented.md](midi-undocumented.md)); untried |
| Q9 | Control 2.1 loads an extension from a card; the manual leaves it for the future and no such card is known here |


# Lexicon PCM 80: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Lexicon PCM 80 User Guide | 070-11263 Rev 1, 1997 | mirror ([archive.org, ManualsOnline copy](https://archive.org/download/manualsonline-id-9cc2a6c4-689d-431b-8629-716a4edf9117/9cc2a6c4-689d-431b-8629-716a4edf9117.pdf)); no Lexicon/Harman download exists | the documented MIDI implementation, the MIDI chart, program change, Dynamic MIDI, clock, the dump surface, I/O specs |
| D2 | Lexicon PCM 80 List Book (preset listings) | — | the same User Guide family of documents | cross-reference for the bank / program layout |
| D3 | Lexicon PCM 80 service manual | Lexicon part number 070-10348 | supplied as a scan by Jonno; **not stored in this repo** | the architecture, the chip set, the host memory map, interrupts and the power-on diagnostics |
| D4 | a separate Lexicon "MIDI Implementation Details" document | — | not available | would carry the exact SysEx command and dump bytes; cited only to mark the gap |

## Firmware builds read

Images are never in this repo, and there is no maker download to link; the files came from a community EPROM-dump
source. Version, size and SHA-256 are given so a copy can be checked.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | Host ROM OS **V1.10** (`pcm80-os-1.10.bin`), build "Aug 10 1995" | 262,144 bytes (one 27C020 / 27C2001, 256 K×8) | `1a39088e79269e770d666ae1a001393d568f8c0d3b01bc1d0414470a695f3d92` | a community EPROM-dump source; no maker download |
| B2 | Host ROM OS **V1.00** (`pcm80-os-1.00.bin`), kept for comparison | 262,144 bytes | `4b5731b4b1c2ba66a385d3ad4862304b7a523e62c13e9f0d454004db98f04099` | as B1 |

Both images 8-bit-sum to `0x00` exactly (the POST ROM Checksum Test). Neither image is distributed here.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra (built-in x86 16-bit real-mode processor module) | reading the V40 host code; about 1132 functions recovered, the SysEx commands and the reset path located |

## Prior art

| ID | Project | Relevance |
|---|---|---|
| R1 | [Cycling '74 "Lexicon PCM90 Editor + SysEx Tools"](https://cycling74.com/tools/lexicon-pcm90-editor) (Max/MSP, Olivier Sebillotte, 2013) | the only open prior art that encodes Lexicon's SysEx request/dump format, for the **PCM 90** (the PCM 80's sibling). Its patch files give the family frame `F0 06 08 00 7F <cmd> … F7` and the command bytes listed in [midi-undocumented.md](midi-undocumented.md). Read as data, never run |
| R2 | [MidiQuest](https://www.squest.com/Products/MidiQuest13/Instruments/LexiconPCM-80/index.html) / [PrimeBlue](https://payhip.com/PrimeBlue) (commercial librarians/editors) | list the PCM 80 among supported devices, so a fuller SysEx map exists in closed software; not consulted for bytes |
| R3 | [MAME](https://github.com/mamedev/mame) | checked for an existing emulation of this hardware: MAME has **no Lexicon PCM driver**, so there was no prior low-level model to build on |

No earlier public write-up of the PCM 80's x86 host or its SysEx commands was found.
