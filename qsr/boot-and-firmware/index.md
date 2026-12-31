# Alesis QSR: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 512 KB | one 16-bit EPROM; the QS7's is a 2-31-0069 part labelled with its version, date and checksum, the QS6.1's 1.01 is dated March 1999 with checksum `1C56` | QSR builds not found; QS7 1.02 (Sept 1996), QS6.1 1.01 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp), [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| V2 | Sound ROM, 16 MB | mask ROMs on the SG chip's bus | one | documented (size) |
| V3 | Effects microcode | in the program; uploaded to the FX chip for each configuration | — | reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61)) |

| V4 | QSR program 1.02, read here | 524,288 bytes, "QSR  V1.02      April 22, 1997" at `0x9ECA` after the byte swap; SHA-256s in [sources.md](https://wiki.jamtronix.com/qsr/sources/index.md#firmware-builds-read) | 1.02 | code |

Alesis published no image and no version list for the QSR. The dump has each 16-bit word's two bytes the wrong way
round for the big-endian H8/510; swapping every byte pair gives the image the CPU sees (code; [J1](#J1)).

## Interesting strings

From QSR 1.02 after the byte swap ([R2](https://wiki.jamtronix.com/qsr/sources/index.md#R2), [J1](#J1)); curated, not every string. Addresses are the
CPU's, which equal offsets in the swapped image (it runs at `000000`). Labels sit back to back in fixed-width fields,
16 characters for display lines, 6 to 14 for value names, so the lists below are split on that width.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x9ECA | version, date | QSR V1.02 April 22, 1997 | the version and build date, shown by both CURSOR keys ([V4](#V4), [K2](#K2)) |
| W2 | 0x1A5AA | test mode | 0:TEST EPROM, 1:TEST SRAM, 2:TEST MIDI I/O, 3:TEST PC I/O, 4:TEST FX DRAM, 5:TEST SOUND ROM, 6:TEST SWITCHES, 7:TEST Encdr/LED, 8:TEST Display, 9:TEST AUDIO, (Press STORE) | the self-test menu ([K4](#K4)) |
| W3 | 0x1AE7F | test mode | PC IN/OUT, EPROM CHECKSUM, PROCESSOR SRAM, EFFECTS DRAM..., MIDI IN/OUT, SOUND ROM 1, SWITCH TEST, AUDIO TEST | the self-test's result screens ([K4](#K4)) |
| W4 | 0x7F5D | errors | INVALID INTERUPT, INVALID INSTRCTN, DIVIDE-0 ERROR, TRAP/VS INSTRCTN, ADDRESS ERROR | messages for the CPU's exceptions (inferred) |
| W5 | 0xB799 | status | Play Autodemo 1 <STORE>, PLAYING DEMO....<MIX>=STOP | the demo ([menu-map S7](https://wiki.jamtronix.com/qsr/menu-map/index.md#S7)) |
| W6 | 0xC34B | errors | NO CARD A IN SLOT, CRDA BANK IS ROMONLY. CANT STR, CARD A IS WRITE PROTECTED., NOT QS BANK., CARD A IS FLASH MEM. CANT STR. | card messages: a Flash card can't be stored to from the panel ([U3](#U3)) |
| W7 | 0xF022 | parameters | MIDI, MAC 1MHz, PC 38.4Kbd, PC31.25Kbd | the I/O Mode choices ([menu-map S19](https://wiki.jamtronix.com/qsr/menu-map/index.md#S19)) |
| W8 | 0x92D8 | voices | Piano, Chrmtc, Organ, Guitar, Bass, String, Brass, Wdwind, Synth, Wave, Noise, Voice, Ethnic, Drums, Percus, SndFX, … Kick, Snare, Toms, Cymbal | the sound categories, 6 characters each |
| W9 | 0x10004 | voices | GrndPianoR, … VibesWave, NylonGuitr, … Flute, … Hat Beat 1, … TunePipeHi | the sample names, 10 characters each |
| W10 | 0xF12B | algorithms | 1 REVERB, 2 REVRBS, LEZLIE+REVERB, 1 REVERB + EQ, OVERDRIVE+LZLY, CONFIG 5 … CONFIG 8 | the effects configurations, four named and four spare |
| W11 | 0xF319 | algorithms | PLATE 1, PLATE 2, ROOM, HALL, LARGE, GATE, REVERSE, SPARE 1, SPARE 2 | the reverb types |
| W12 | 0x94E4 | menu | :VOICE, :LEVEL, :PITCH, :FILTER, … :PITCH LFO, :TRACK GEN, then :CONFIG, :EQ, :MOD, :LEZLIE, :PITCH, :DELAY, :REVERB, :OVERDRV, :MIX | the program and effects edit pages' titles |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the H8/510 starts at the vector in `000000`: `0001F4` in the QSR's 1.02, as on the QS6.1 1.01; the start-up code sets the on-chip ports, both serial units (MIDI at 31.25 kbaud), the timers and the bus controller | code; reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| B2 | the last program or mix comes back | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **both CURSOR keys** held at switch-on | reinitialises: Global settings to defaults, the program, mix and effects edit buffers cleared; stored programs, mixes and effects kept | settings and edit buffers only | documented |
| K2 | both CURSOR keys pressed together while running (not at power-on) | shows the software version for a moment | no | documented |
| K3 | MIX held, then BANK SELECT UP | the demo songs | no | documented |

| K4 | **MIDI CH ← and →** held | the self-test menu: Cursor ← or → picks a test, STORE runs it, either Cursor key leaves it. Tests 0–9: EPROM, SRAM, MIDI I/O (a cable from MIDI OUT to IN), PC I/O (pins 3 and 5 of the serial port joined), F/X DRAM, sound ROM, switches, encoder and LEDs, display, audio. The 1.02 menu text is at `0x1A5AA`, its result labels at `0x1AE7F` | the SRAM and F/X DRAM tests write their memory (inferred) | documented ([QS service manual](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/Alesis%20QS%20Service%20Manual.pdf) 3.13); code |

The service manual gives this as the QSR's own self test (there is no automated run on the QSR); whether the keys must
be held at power-on, as on the keyboards, it doesn't say.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in an EPROM and no loader is documented or found in the 1.02 code (no SysEx opcode or card routine that writes it), so an update is a new chip | code; inferred (the new chip) |
| U2 | Save the user bank to a card or by MIDI first | documented |
| U3 | The serial port and the Flash-card SysEx write cards, not the program | documented (Sound Bridge); reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |

## Ghidra quick start

| ID | Row | Detail |
|---|---|---|
| J1 | Image | QSR 1.02, 524,288 bytes (SHA-256 in [sources.md](https://wiki.jamtronix.com/qsr/sources/index.md#firmware-builds-read)). **Swap the bytes of every 16-bit word first** (in Python: `bytes(b for i in range(0, len(d), 2) for b in (d[i+1], d[i]))`), then import the swapped file; the dump as it is reads text in pairs ("iPna" for "Piano") and disassembles to nothing (code) |
| J2 | Language | `H8:BE:16:H8520Max` from the H8/500 module [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) (installed into Ghidra's Processors folder; not built in), compiler `default` (code) |
| J3 | Memory blocks | one block, file offset 0 at `000000`, length `0x80000`; the H8/510 runs in maximum mode with 24-bit linear addresses and no bank register (code). Add RAM `100000`–`11FFFF` and the on-chip registers `00FE80`–`00FFFF` as uninitialised blocks before importing the labels |
| J4 | Entry points | reset `0001F4` from the 4-byte vector at `000000`; the vector table runs to `0000F3`, unused entries pointing at `007F24`; handlers at `007C0C`, `000E32`, `000E43`, `000E98`, `000F0E`, `000F1F`, `000F6D` and `009EF0` (code) |
| J5 | Where to start | the SysEx dump header template `0xE35E`, the Flash ACK and NACK templates `0xEB59` and `0xEB60`, the opcode-`17` template `0xE7DE`, the identity-reply prefix `0xE473`, the serial units at `00FEC8` and `00FED0`, the self-test text `0x1A5AA` (code); the full list is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qsr/ghidra-labels.csv) |
| J6 | Traps | the byte swap above: reset is `0001F4`, while `0xF401` in the unswapped dump is part of a text table. The H8/500 decompiler is unreliable here (the handler at `009EF0` doesn't decode): read each function from its own start in the listing (code) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The QSR's builds and the last one; whether a 2.00 build exists for the rack |
| Q2 | Whether the QSR's EPROM is socketed, and its part number |
| Q3 | Whether the K4 keys are read at power-on or at any time, and where the 1.02 code tests them |
| Q4 | Whether the code's accesses to `09xxxx` (about 140) read the EPROM mirror (A2) or are RAM, as one reading of the code has it |
