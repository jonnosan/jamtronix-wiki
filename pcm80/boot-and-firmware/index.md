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
| F4 | Distribution | Lexicon issued no public host-ROM download; the images read here came from a community EPROM-dump source. The image is **never redistributed in this repo** — only its version, size and SHA-256 are given (see [sources.md](https://wiki.jamtronix.com/pcm80/sources/index.md)) | reported |
| F5 | PCMCIA / SIMM | the card slot takes PCMCIA Type I SRAM cards (64 KB–1 MB) and optional preset ROM cards; a card is also the route for the DSP-side software updates Lexicon later shipped as algorithm cards. SIMM expansion adds delay memory only | documented |

## Interesting strings

From host ROM V1.10 ([B1](https://wiki.jamtronix.com/pcm80/sources/index.md#B1)); curated, not every string. Addresses are 20-bit physical addresses in the
ROM window (file offset + `0xC0000`), as in [J3](#J3); for the `segment:offset` form, see [J6](#J6). In display
text, `|` splits the two lines of the display.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xE6670 | date | Aug 10 1995, 09:59:46 | the build date and time ([F3](#F3)) |
| W2 | 0xE6688 | version | %c%c    Version %u.%02u, Lexicon PCM 80, Standard Memory, %5uK SIMM Memory | the version and memory screen (inferred: shown at start-up) |
| W3 | 0xD752E, 0xD7A02 | credit | (C) Lexicon 1993 V1, (C) Lexicon 1994 V1.1 | copyright marks ([F3](#F3)) |
| W4 | 0xF14D6, 0xF2C53 | credit, version | Copyright 1994 by Lexicon Inc; Copyright 1990 Lexicon IncV#X2.00 | the second tags the embedded `V#X2.00` microcode ([F2](#F2)) |
| W5 | 0xD0216 | test mode | Stack Failure, Insert Diagnostic, DIAGNOSTIC, FAILURE OCCURRED, DO NOT CONTINUE, Memory Tests, Extended DRAM Test, Watchdog Timer Test | the power-on diagnostics' screens ([B3](#B3), [B5](#B5), [K2](#K2), [K4](#K4), [K6](#K6)) |
| W6 | 0xD033D | test mode | WARNING! Press STORE, to clear the SRAM, SRAM Cleared press, any button to cont., SRAM Clear, cancelled | the factory initialisation ([K7](#K7)) |
| W7 | 0xD056B, 0xF16F0 | errors | Non Maskable Intrpt!, Unexpected Intrpt!, Panic Code x%04x, Unexpected Int %-4u! | fault screens |
| W8 | 0xF3ECB | debug | Z80 is dead, Queue size %d, count %d, max %d, Glide stack count %d …, APRand: Run host says %d, z80 says %d …, FlyTap: …, * * * Z80 Request during 'disable' time * * * | debug prints about the Z80 side of the sound chip ([F3](#F3)) |
| W9 | 0xFEF50 | debug | %s PCM80:  UP - next level   ? - short help   HE - full help, I forgot..., What is %s?, Built at %s %s, See BuildDate, [segoff [cnt], Extension Table | the text monitor reached over SysEx ([midi-undocumented R14](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md#R14)) |
| W10 | 0xF40F9 | loader | ERROR LOADING LEXI | a failure loading the LexiChip microcode ([B4](#B4); inferred from the text) |
| W11 | 0xD3956 | errors | Need algorithm card, Card removed early, … is not a\|Lexicon card, Checksum error on\|new samples, Write-protected\|or ROM card | card messages ([F5](#F5)) |
| W12 | 0xE6722 | voices | Prime Blue (Efx/Rvb X), EkoChorus, Wet Chorus … ChorusToRvb, Round 147, RotorCabinet … DemonDescent, NonLinear 1, Deep Space | preset records in the ROM, each a 12-character name and a 9-character label (`Efx/Rvb X`, `FX Mix`, `LFO Rate` …), very likely its soft knob's (inferred) |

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
| U3 | The one POST gate | a hand-built image must still make the ROM's 8-bit sum come out to 0; both images read here already sum to `0x00`, so a replacement would need a corrected final byte (trivial) | code |

## Ghidra quick start

For your own session on your own copy of the V1.10 host ROM ([B1](https://wiki.jamtronix.com/pcm80/sources/index.md#firmware-builds-read)). The labels file
is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/pcm80/ghidra-labels.csv) (12 routines, tables, a RAM word and the DSP kernel block; all 12 import
once the J3 blocks exist), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its
addresses are 20-bit physical addresses; each note also gives the `segment:offset` form the code uses (J6).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 262,144-byte EPROM U39, V1.10 ([B1](https://wiki.jamtronix.com/pcm80/sources/index.md#firmware-builds-read)); a flat image, loaded as it is, no unpacking or container ([F1](#F1)) | code |
| J2 | Language | Ghidra's built-in `x86:LE:16:Real Mode`, compiler spec `default`, raw binary loader; the NEC V40 runs 8086 code | code |
| J3 | Memory blocks | ROM: the image at physical `0xC0000`–`0xFFFFF`. Uninitialised, from the host memory map ([A1–A8](https://wiki.jamtronix.com/pcm80/hardware/index.md#memory-map)): DRAM `0x00000`–`0x3FFFF` (it holds the key-scan word), the card window `0x80000`, the DSP host port `0x90000`–`0x90007`, the Z80 bus `0xA0000`–`0xA1FFF`, NVRAM `0xB0000`–`0xB7FFF` | code; documented: service manual (the map) |
| J4 | Entry points | the reset vector at `0xFFFF0` (ROM offset `0x3FFF0`), a far jump to `C000:0000` = `0xC0000`, the start-up ([B1, B2](#B1)); the interrupts come from the V40's on-chip controller, MIDI on INTP1 ([interrupts](https://wiki.jamtronix.com/pcm80/hardware/index.md#interrupts-v40-on-chip)) | documented: service manual; code |
| J5 | Where to start | the remote-panel SysEx receive `C000:CF1C`, the dispatch `C000:D3F9` and its 23-entry table `C000:D508`; the button command `C000:D4D3`, which sets bits in the key-scan word; the knob `C000:EC94`; the display read `C000:D6D1` and follow `C000:CBE7`; the text monitor `FE6F:062C`; the power-on keys `CF9F:030B` ([remote navigation](https://wiki.jamtronix.com/pcm80/menu-map/index.md#remote-navigation)) | code |
| J6 | Traps | Ghidra guesses the code segments wrongly (it labels a `D000` segment that isn't there), which hides the jump tables: the real code segments are `C000`, `CF9F`, `D8A9`, `F172` and `FE6F`, taken from the far calls; physical address = segment × 16 + offset, and ROM offset = physical − `0xC0000`. Start from the MIDI interrupt and the far calls. The DSP56002 kernel and effect blocks and the Z80 microcode are data inside the image, not x86 ([sound-chip.md](https://wiki.jamtronix.com/pcm80/sound-chip/index.md)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which exact POST and key-combination behaviours a unit shows (all of the above is from the service manual, untried) |
| Q2 | Whether any DSP-side / data update delivered by card is itself checksummed or signed |
