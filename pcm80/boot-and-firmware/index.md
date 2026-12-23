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

## Open questions

| ID | Question |
|---|---|
| Q1 | Which exact POST and key-combination behaviours a unit shows (all of the above is from the service manual, untried) |
| Q2 | Whether any DSP-side / data update delivered by card is itself checksummed or signed |
