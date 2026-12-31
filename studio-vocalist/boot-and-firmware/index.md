# DigiTech Studio Vocalist: boot and firmware

## Firmware images

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | 1.02 | one NM27C010 EPROM, 128 KB, labelled with IVL, 1995 and the version | public: `digitech_studio_vocalist_v1-02.bin` (131,072 bytes) in `digitech_studio_vocalist.zip` of the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)) |
| V2 | 3.02 (EX) | an EPROM in DigiTech's EX upgrade kit | none found | reported ([a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)) |

DigiTech published no image. V1 was read for these pages ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)).

## Interesting strings

From v1.02 ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)); curated, not every string. Addresses are file offsets in the 128 KB EPROM image,
not the banked CPU addresses of the Ghidra load image ([J1](#J1)). Each text is stored with a length byte in front
(often with a position code), so a 20-character display line is a length `0x14` and the line.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x07C97 | credit, version | Studio Vocalist, Version 1.02, Copyright 1995, IVL Technologies Ltd | four 20-character lines: the name, version and maker, IVL ([README F4](https://wiki.jamtronix.com/studio-vocalist/index.md#F4)); shown at start-up (inferred) |
| W2 | 0x17EC4 | errors | Error Condition, Call Stew at IVL | an internal-error screen that tells the user to call Stew at IVL |
| W3 | 0x17F13 | errors | Invalid Sysex Header; Vocalist II or VHM 5 factory custom harm. dumps not supported | the SysEx receiver's refusals ([midi-undocumented U3](https://wiki.jamtronix.com/studio-vocalist/midi-undocumented/index.md#U3)) |
| W4 | 0x1567F | menu | Press [Store] to perform factory initialization; !!! Warning !!! [Store] will clear all user programs, songs and styles! | the panel's factory initialisation, the one reset in the code ([README I12](https://wiki.jamtronix.com/studio-vocalist/index.md#I12)) |
| W5 | 0x151E4 | menu | UTILITIES; 'Ess' Sensitivity, Bass rejection Threshold, Harmony Gating Threshold, Anti-feedback Control, Tuning Reference, Output Mode, Synthesizer Mode, LCD Contrast, … Footswitch Controls for DigiTech FS300 | the utility menu's pages |
| W6 | 0x19227 | algorithms | Chromatic, Scalic, Chordal, Vocoder, PitchCorr; Major, Minor, Whole, Dimin, Blues, Dorian, HarMin, MelMin | the harmony types ([hardware K1](https://wiki.jamtronix.com/studio-vocalist/hardware/index.md#K1)) and the scales of scalic harmony |
| W7 | 0x0B84F | parameters | Detu Detune, Gend Gender, Vibr Vibrato, Scoop, Time Timing, Mix, Harm Harmony | the voice-style pages, each with a short and a long name |
| W8 | 0x1E8EA | voices | Studio Toolkit, Parallel Voices, Third Above, … Pitch Corrector, U Are A Baritone, U Are A Soprano, … Male Quartet, Jazz Quartet | 16-character program names, each followed by its number; the factory programs (inferred) |
| W9 | 0x18ED9 | menu | Verse, Chorus, Solo, Intro, Outro, Bridge | song section names, 8-character fields |
| W10 | 0x19948 | status | Amazing Grace, Greensleeves | two 16-character song names; factory songs (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| K1 | Reset jumps to `0x002E`: the stack is set, RAM is cleared and the hardware is set up | code |
| K2 | No key is read at power-on: the start-up path reads no panel port before the main loop | code |
| K3 | The serial interrupt (`0x6887` for receive) fills the MIDI ring; the main loop empties it into the SysEx receiver `0x0E7B` | code |

### Power-on keys

None: no test, diagnostic, calibration or service mode is in the code. The one reset is a factory initialisation in
the menus, which asks for Store before it runs (code). A self-test of the DSP, if any, would be in the DSP's own
program, not this image.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the update path is an EPROM swap: DigiTech's EX kit replaced the program EPROM with 3.02; the code has no loader over MIDI | reported ([a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); code (no loader) |
| U2 | save the user programs over MIDI before a swap, as a new version may not keep them | inferred |

## Ghidra quick start

For your own session on your own copy of v1.02 ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/studio-vocalist/ghidra-labels.csv), a first-pass file for the fixed half and the MIDI window, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | a 64 KB load image: EPROM `0x00000`–`0x07FFF` then `0x10000`–`0x17FFF` (the MIDI and menu window); hash in [sources.md](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B2). Load the `0x08000` or `0x18000` window the same way as its own program for the rest | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`, the image; EXTMEM for XDATA, uninitialised, with the latches at `0x9008`–`0xA800` ([A6, A7](https://wiki.jamtronix.com/studio-vocalist/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000` (`LJMP 0x002E`); the serial interrupt, receive branch `0x6887` | code |
| J5 | Where to start | the SysEx receiver `0x0E7B` and its state table `0x0E8F`; the header check in state 0, `0x0F27`; the header set-up `0x78AF` and sender `0x793D`; the dump sender `0x3988` and bulk receiver `0x18C9`; the bank setter `0x7CEA` | code |
| J6 | Traps | auto-analysis leaves much of the code undisassembled: disassemble the fixed half and the window in full. Calls into a window go through a trampoline (`0x7D14`) that writes the latch, so they look like jumps to `0x7CF1`. `0x5C61` is the MIDI send routine, not a parser | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The DSP part and where its program lives |
| Q2 | What changed between 1.02 and the EX's 3.02, and whether any version between them shipped |
| Q3 | Whether the program EPROM is socketed |
