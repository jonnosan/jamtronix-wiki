# Novation Drum Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | D-Station user guide (owner's manual) | version 1.1, © 2002; MIDI chart version 1.0, 10 May 1996 | [Novation's legacy downloads](https://downloads.focusrite.com/novation/synthesisers-legacy/drumd-station) ([the PDF](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/D-Station%20User%20Guide%20-%20EN.pdf); the same file is on [archive.org](https://archive.org/download/synthmanual-novation-drum-station-owners-manual/novationdrumstationownersmanual.pdf)) | all documented MIDI, the panel and modes, the version display, specifications |
| D2 | DrumStation Rack owner's manual, first version | 1996 (a scan) | [Zoe Blade's notebook](https://notebook.zoeblade.com/Downloads/Documentation/Novation/DrumStation_Rack_V1_owners_manual.pdf) | the first version's text |
| D3 | Addendum to the first manual | 21 May 1996 | [Zoe Blade's notebook](https://notebook.zoeblade.com/Downloads/Documentation/Novation/DrumStation_Rack_V1_amendments.pdf) | 8-voice polyphony, fixed CC map, the Bass Station CC sharing, percussion-map corrections |

Facts are paraphrased from these documents, not quoted. Although D1 is titled D-Station, it calls the unit
DrumStation throughout and its MIDI chart is the 1996 one, so it fits the first version too (inferred).

## Firmware builds read

Our own reads of one unit's EPROMs (20 Dec 2026, two identical reads each; not published):

| ID | ROM | Size | CRC32 | SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| R3 | v1.3 program (28-pin EPROM) | 32,768 bytes | `37fae871` | `abffd483dc24fe2c5a92d56513488d6633d9aee3` | `3b5f864fd2138f09d5a0e890387760eddea7bed9336a2786b20335b5cc67a992` |
| R4 | v1.3 samples (32-pin EPROM) | 524,288 bytes | `dbbc9cfe` | `61474c0bc6cfff3efe95527c57e4891f886b02aa` | `990e8e617df09793b98502f568490340659792f0036210bd4e3ed9722d10b90a` |

R4 is byte-identical to R2 below. For reference, the dump that
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) uses (not read by us, not linked):

| ID | ROM | Size | CRC32 | SHA-1 |
|---|---|---|---|---|
| R1 | `v1.2.u15` (program) | 32,768 bytes | `ab9a8654` | `1914254c714d35031a456c71b1f9f9191df9126d` |
| R2 | `v1.2.u28` (samples) | 524,288 bytes | `dbbc9cfe` | `61474c0bc6cfff3efe95527c57e4891f886b02aa` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [MAME](https://github.com/mamedev/mame)'s `drumsta.cpp` driver source | the hardware and data-space memory map (read, not run) |
| T2 | [MAME](https://github.com/mamedev/mame)'s [MN1880 CPU core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880.cpp) and [disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp) | the CPU variant (no MMU) and decoding instructions; there is no Ghidra processor module for the MN1880 |
| T3 | a recursive-descent disassembler built on T2's decoder | following the program from its vectors through calls and branches (reading the big-endian program space), so data between routines does not derail the listing |
| T4 | a GQ-4X EPROM programmer | reading the two EPROMs (read only) |
| T5 | [drumstation-emulator](https://github.com/amorgan101010/drumstation-emulator) (Aileen Morgan) | running both ROMs, to follow the CPU's writes to the DSP |
| T6 | [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md)'s SysEx monitor | reading the program and the display on the unit, and loading the DSP |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's `drumsta.cpp` driver](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) (R. Belmont, AJR) | a working emulation since [26 Oct 2026](https://github.com/mamedev/mame/commit/6ec57cdad9): chips, data-space map, keys, knobs, DSP loading, DACs, the v1.2 ROMs |
| A2 | [polynominal.com: Drum Station](https://www.polynominal.com/novation-drum-station/index.html) and [Drum Station V2](https://polynominal.com/novation-drum-station-v2/index.html) | the versions, OS 1.3 in the V2, ADSP-2181 and AD1859; both pages list the service manual as wanted, and the first-version page an EPROM dump (no version given) |
| A3 | [Zoe Blade's notebook: DrumStation](https://notebook.zoeblade.com/DrumStation.html) and [her guide](https://notebook.zoeblade.com/DrumStation_guide.html) | the first manual and addendum, a program dump file and how to load it |
| A4 | [Sonicstate: Novation Drumstation](https://sonicstate.com/synth/novation_drumstation/) | owners' notes (an undersized early power supply, voice stealing) and a Windows SysEx editor, whose link is dead |
| A5 | [Sound On Sound's review](https://www.soundonsound.com/reviews/novation-drumstation) (1996) | the original unit and its polyphony |
| A6 | [drumstation-emulator](https://github.com/amorgan101010/drumstation-emulator) (Aileen Morgan) | a complete software Drum Station that runs the original ROMs |
| A7 | [drumstation-emulator-plugin](https://github.com/invexis-live/drumstation-emulator-plugin) | VST3 and AU plugin of A6 |
| A8 | [Edisyn's Drumstation / D Station editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/novationdstation) (Sean Luke) | a single-program editor and bank librarian over the documented dumps and CCs; notes that a unit on firmware 1.3 behaves as a D-Station, tested on a D-Station |
| A9 | [altstrument: Drum Station](https://altstrument.org/devices/novation-drum-station/) | the custom-firmware directory's page: lists firmware 1.4 (ours) |

We found no SysEx specification, firmware disassembly, service manual or test-mode report.
