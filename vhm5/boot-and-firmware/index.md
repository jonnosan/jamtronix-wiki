# DigiTech VHM5 Vocalist: boot and firmware

## Firmware images

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | program 1.02 | 27C512 EPROM, 64 KB, labelled with IVL and 1991 | public: `digitech_vhm5_v102.bin` (65,536 bytes) in `digitech_vhm-5.zip` of the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)); code: reset at `0x2421` |
| V2 | program 1.09 | 27C512 EPROM, 64 KB | public: `digitech_vhm5_v109.bin` (65,536 bytes), same zip | reported; code: reset at `0x232B`, a full rebuild of 1.02 that adds Anti-Feedback |
| V3 | DSP microcode 1.00, part A | CY7C281 PROM at U24, 1 KB | public: `digitech_vhm5_microcode_v100_rom-a.bin` (1,024 bytes), same zip | reported |
| V4 | DSP microcode 1.00, part B | CY7C281 PROM at U25, 1 KB | public: `digitech_vhm5_microcode_v100_rom-b.bin` (1,024 bytes), same zip | reported |
| V5 | version 1.0 | the build DigiTech's manual describes; its Utility menu shows the version | no image found | documented |

DigiTech published no image. The two program builds were read; the microcode was not.

| ID | 1.09 against 1.02 | Tag |
|---|---|---|
| D1 | 54,281 of 65,536 bytes differ: a rebuild, with addresses moved throughout, not a patch | code |
| D2 | adds an Anti-Feedback function, with a warning that it degrades the sound | code |
| D3 | adds the strings `IVL Technologies Ltd` and `Copyright 1991` | code |
| D4 | the SysEx frame, commands and dump format are unchanged | code |

## Interesting strings

From program 1.02 ([B1](https://wiki.jamtronix.com/vhm5/sources/index.md#B1)) unless a row says 1.09 ([B2](https://wiki.jamtronix.com/vhm5/sources/index.md#B2)); curated, not every string.
Addresses are code-space addresses (the image runs at 0, unbanked: [J3](#J3)). Screen text is kept as 20-character
lines padded with spaces, the width of the display; some short value names are 4-character fields.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xA613 | version | Digitech   VHM-5, --- Vocalist --- | the unit's name screen (inferred: shown at start-up) |
| W2 | 0xA894 | version | Version 1.02 | the Software Version page ([menu-map S15](https://wiki.jamtronix.com/vhm5/menu-map/index.md#S15)) |
| W3 | 1.09: 0xA6E9 | credit | Copyright 1991, IVL Technologies Ltd | the designers' credit, new in 1.09 ([D3](#D3)) |
| W4 | 1.09: 0xC61E | menu | Anti-Feedback | the function 1.09 adds ([D2](#D2)) |
| W5 | 0xBD02 | menu | Detune   (cents), Vibrato Speed, … Load New Harmony, Edit Titles, Harmony Mute, Harmony Edit, … Restore Factory, "ess" Sensitivity, … MIDI Dump Menu, CC Assignments | the edit and Utility menu titles ([menu-map S4](https://wiki.jamtronix.com/vhm5/menu-map/index.md#S4) to [S24](https://wiki.jamtronix.com/vhm5/menu-map/index.md#S24)) |
| W6 | 0x5948 | algorithms | Factory Scale, Factory Chord, Custom Scale, Custom Chord, Vocoder, Pitch Correct | the harmony types |
| W7 | 0x6E06 | parameters | Chrm Maj Min Blue Whol Dim maj maj7 min min7 dom7 m7b5 dim7 aug7 Voc1 Voc2 Voc4 PCor | short names for scales, chords, vocoder voicings and pitch correction, 4-character fields |
| W8 | 0x60A4 | parameters | 1 Above, 1 Below, 1 Above Open, 1 Below open, 2 Above, 1 Above 1 Below … 3 Above | the harmony voicings, in 20-character fields |
| W9 | 0x7345 | status | Caution: Read manual before adjusting, Caution: Loading New Harmonies | the warnings before the "ess" sub-menu and before a new harmony is loaded ([menu-map K2](https://wiki.jamtronix.com/vhm5/menu-map/index.md#K2)) |
| W10 | 0x99DA | errors | Can't copy hardware Bypass Program #256 | a store refused for the bypass program ([menu-map C8](https://wiki.jamtronix.com/vhm5/menu-map/index.md#C8)) |
| W11 | 0x8208 | errors | MEMORY FULL, Cannot save Harmony | storing a harmony with no room left |
| W12 | 0x9C6B, 0xA467 | status | --- Restoring --- in Progress, Receiving Sysex | the factory restore and a SysEx load under way |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 8052 jumps from address 0 to the start: `0x2421` in 1.02, `0x232B` in 1.09 | code |
| B2 | the start sets the hardware latches, the timers and the serial port (mode 1, Timer 2 as the 31,250 baud clock), resets the MIDI receiver and enters the main loop | code |
| B3 | the unit shows the program screen: program number, name and the four variations | inferred (the manual's start-up instructions) |
| B4 | the Utility menu's Software Version page shows the running version | documented |

### Power-on keys

None: the start reads no keys, and the panel is read only by the key scan in the Timer 2 interrupt. There is no test,
service or calibration mode in either build; Restore Factory and the factory scales and chords are the only factory
items (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update over MIDI: the code has no loader and no SysEx command takes code; a new version is a new 27C512 in the program socket | code (no loader); inferred (the route) |
| U2 | back up first: MIDI Dump sends one program or all to a sequencer or another VHM5 | documented |
| U3 | Restore Factory Programs puts programs 1–128 back to the factory copies (129–256) | documented |

## Ghidra quick start

For your own session on your own copy of v1.02 ([B1](https://wiki.jamtronix.com/vhm5/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/vhm5/ghidra-labels.csv), for v1.02 only (1.09's addresses differ throughout), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `digitech_vhm5_v102.bin`, 65,536 bytes, the whole code space; hashes in [sources.md](https://wiki.jamtronix.com/vhm5/sources/index.md#firmware-builds-read) | code |
| J2 | Language | `8051:BE:16:default`, raw binary loader, base 0 | code |
| J3 | Memory | code `0x0000`–`0xFFFF`, unbanked; external RAM holds the settings and programs ([memory map](https://wiki.jamtronix.com/vhm5/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x2421`; interrupts: timer 0 `0x42BF`, timer 1 `0x4B70`, serial `0xB1BC`, timer 2 `0x3EC7` | code |
| J5 | Where to start | the serial interrupt `0xB1BC` and the parser at `0xB1F2`; SysEx start `0xB8AB`, header check `0xB8B6`, command dispatch `0xB914`; the send routine `0xD983` | code |
| J6 | Traps | auto-analysis covers only a small part of the image, and the SysEx receiver is outside it: disassemble the rest (a linear pass over the code) before reading the MIDI code | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the 8052 loads or drives the microcoded DSP, and the microcode's format |
| Q2 | Whether builds between 1.02 and 1.09 shipped |
| Q4 | Whether the EPROM and PROMs are socketed |
