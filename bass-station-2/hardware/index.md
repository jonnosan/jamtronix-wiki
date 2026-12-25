# Bass Station II: hardware

No service manual or schematic for the Bass Station II was found, and the MCU part number is in no primary source
(the published teardown photos are too low-resolution to read the markings). The facts below are from the firmware
image unless tagged otherwise.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LINE OUTPUT (MONO) | out | 1/4" jack | analogue audio, mono unbalanced | |
| IO2 | HEADPHONES | out | 1/4" TRS | analogue audio, stereo jack carrying the mono synth; balanced or not: not stated | level follows VOLUME |
| IO3 | EXT IN | in | 1/4" jack | analogue audio, mono unbalanced (mic, instrument, line) | gain −10 to +60 dB |
| IO4 | SUSTAIN | in | 1/4" TS | footswitch (sustain pedal) | N/O or N/C, sensed at boot |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | USB | in, out | USB-B | USB MIDI and power | **powers the whole unit: runs on USB alone**; USB 1.1; no USB audio |
| IO8 | POWER IN | in | DC barrel (9 V) | power | 500 mA, centre positive; the guide's box list says a 12 V PSU |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **ARM Cortex-M3** (Thumb-2 throughout; the vector table and reset handler are textbook Cortex-M) | code |
| H2 | CPU class | **STM32F1-class**: 48 KB SRAM, flash at `0x08000000`, the F1 backup domain and peripheral layout | code; inferred (exact part) |
| H3 | Synth | fully analogue monophonic (paraphonic mode) voice: 2 oscillators + sub, noise, ring mod, external in, multimode filter, amp/mod envelopes, 2 LFOs, distortion/overdrive | documented |
| H4 | Controls | 25-key velocity keyboard with aftertouch; arpeggiator; 32-step sequencer; near-complete CC/NRPN control surface | documented |
| H5 | Ports | 5-pin DIN MIDI In/Out (no Thru); class-compliant USB-B (MIDI + power, no USB audio; MIDI does not bridge USB↔DIN) | documented |
| H6 | Variants | Bass Station II, AFX Station, Bass Station II Swifty Edition — same hardware, variant firmware/panel graphics | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F1-class MCU | host CPU, MIDI, panel, voice control | flash `0x08000000`; SRAM `0x20000000` (48 KB; initial SP `0x2000C000`) | code; inferred (part) |
| C2 | Backup domain | holds the bootloader-entry flag | BKP_DR1 `0x40006C04`, PWR_CR `0x40007000` | code |
| C3 | Cortex-M system control | the reset used by the reboot-to-loader command | SCB AIRCR `0xE000ED0C` (key+SYSRESETREQ `0x05FA0004`) | code |
| C4 | Analogue voice | the oscillators, filter and VCAs are analogue, controlled by the MCU ("digital modulators" for the LFOs); no separate sound DSP in the image | — | documented; code (no DSP code) |

## Memory map

The application starts at flash `0x08003000`, above the bootloader. Offsets below are offsets in the decoded file, whose
first byte belongs at `0x08003020`; the file's last 32 bytes are the start of the vector table and belong at `0x08003000`.

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `0x08003000`–`0x08010A9F` | the application (build 675; 673 ends at `0x08010A7F`, 696 at `0x0801077F`, the pre-AFX build at `0x0801015F`) | code |
| A2 | `0x08003020`–`0x0800312F` (image `+0x000`–`+0x10F`) | the live vector table from entry 8 on. Entries 0 to 7, with the SP and reset vector, are the file's last block | code |
| A3 | `0x08003130` (image `+0x110`) | the version word, which is the build number: 605 = `0x0605`, 673 = `0x0673`, 675 = `0x0675`, 696 = `0x0696` | code |
| A4 | `0x08003134` (image `+0x114`) | ASCII `"Main"` — the application-partition name | code |
| A5 | `0x08003138` (image `+0x118`) | a second copy of the vector table: initial SP `0x2000C000`, reset handler (675 `0x080034C1`; 696 `0x080032C5`). In the live table at `0x08003000` the reset entry is `0x08003475` (696: `0x08003271`) | code |
| A6 | SRAM `0x20000000` | 48 KB; the stack top is `0x2000C000`; the MIDI parser keeps two per-port receive structs here | code |
| A7 | flash above the app | not part of the firmware file: `0x0801A800` analogue calibration; `0x0801B000` patches, 128 × 128 bytes; `0x0801F000` globals; `0x0801F800` the four sequences; `0x08020000` tuning tables 1–8; `0x08020800` greeting | code |
| A8 | flash, AFX overlays | 8 banks at `(bank+0x41)*0x800`, bank 1–8, so `0x08021000`–`0x08024FFF`, 2,048 bytes each, 25 overlay slots of 81 bytes per bank ([file-formats.md](https://wiki.jamtronix.com/bass-station-2/file-formats/index.md)); v4.15 adds a 400-byte table per bank at `(bank+0x49)*0x800` | code |

The SysEx header templates and the Identity-Reply template are constant data in flash (the Identity template reads
directly in every build).

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | The firmware images (pre-AFX v1.605, 4.14/673, 4.14.19/675, 4.15/696), decoded and disassembled | every address |
| Z2 | Novation, Bass Station II User Guide and the v2.5 / v4.14 New-Features guides | specifications, the documented surface |

Details in [sources.md](https://wiki.jamtronix.com/bass-station-2/sources/index.md).
