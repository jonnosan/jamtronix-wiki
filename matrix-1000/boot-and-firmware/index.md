# Oberheim Matrix-1000: boot and firmware

## Firmware images

No image was read here. Oberheim never published one; the custom firmwares below are published by their authors as
EPROM images on their own pages (not linked here as files).

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | System EPROM, 32 KB (27C256) | socket U804 on the processor board; seen at 8000–FFFF | Oberheim 1.03, 1.10 (the manual's Identity Reply example), 1.11; Nordcore 1.13, 1.14; GliGli 1.16 (also a 1.23 r2 beta for a faster CPU); Tauntek 1.20, 1.21 | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)); 1.10 documented |
| V2 | Patch EPROM, 64 KB (27C512) | socketed; banks 2–9, the 800 factory patches, as eight 8 KB pages of 100 records of 80 bytes | one image, the same on black and white units | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| V3 | Expansion socket (U802) | empty; would be seen at 4000–5FFF by the schematic | none known | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |

Every Matrix-1000 release starts at its reset vector with an instruction that clears the bank latch at 1D80; a loader
can use that to recognise a system image (reported: [MTRX-1K's ROM loader](https://github.com/gprmusicproject/mtrx-1k/blob/main/source/matrixLib/romloader.cpp)).
Vectors on 1.11: RESET 8003, IRQ 85E3 (the system tick), FIRQ 84B4 (MIDI), the rest unused (reported:
[ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000)).

### Custom firmware

| ID | Build | By | What it changes | Tag |
|---|---|---|---|---|
| W1 | 1.13, 1.14 | Nordcore | three and four bug fixes over 1.11, one of them NRPN; shipped with a byte-patch list | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000)) |
| W2 | 1.16 | GliGli | Nordcore's fixes, an NRPN fix, faster handling of changes that rebuild the matrix (the last of a burst is applied), unison detune on CC 94 (0–127, always active) | reported ([GliGli's blog](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html)) |
| W3 | 1.23 r2 | GliGli | for a unit with an HD63C09 at twice the clock: MIDI read four times per update, then one synth update per tick; a "turbo" mode doubling envelope and LFO speed, on **+** held at power-on | reported ([GliGli's blog](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html)) |
| W4 | 1.20 (1.21) | Bob Grieb, Tauntek | rebuilt from a source that assembles byte-identical to Oberheim's: parameter changes patch only the part of the update stack that changed, NRPN addressing and increment/decrement fixed, values shown on the display, GliGli's detune added; nothing dropped | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm), [Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| W5 | 1.16 against 1.11 | GliGli | 174 bytes differ, in 16 places: the IRQ entry and the head of the MIDI handler (`0x85E3`–`0x8619`) and one- to five-byte fixes at `0x8043`, `0x8948`, `0x8B5F`, `0x8DC1`, `0x8F34` and `0x97CA`; two spots in the SysEx engine's region (`0xC607`–`0xC609`, `0xC694`); the sustain byte at `0xDE48` (`0x38` in 1.11, `0x2D` in 1.16); and the largest change, about 139 bytes of new code at `0xE200`–`0xE350` (unison detune, the NRPN fix and the faster matrix rebuild) | code (the places); which change is which, inferred from GliGli's list |

[altstrument](https://altstrument.org/devices/oberheim-matrix-1000/) lists Tauntek's 1.20 and two tools for the
Matrix-1000; the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware) has no Oberheim heading
(both searched 28 Dec 2026).

## Interesting strings

From Oberheim 1.11 ([R1](https://wiki.jamtronix.com/matrix-1000/sources/index.md#R1)); curated, not every string. Addresses are CPU addresses, file offset +
`0x8000` ([J3](#J3)). There is no string table ([J6](#J6)): the display's words sit as short upper-case fields right
after the routine that shows them, two or three characters to a field, and the 3-digit display draws some as lower
case (`0db`, `tst`).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0xC338 | test mode | TST, GO, CAL | the test page's words: `tst`, then `CAL` while test 0 calibrates ([S13](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S13), [T1](#T1)) |
| X2 | 0xB1C4 | test mode | BAD OSC, BAD VCF, BAD RES, BAD WAVE | the voice self-test's failure messages, 16-character fields ([T4](#T4)) |
| X3 | 0xC07B | menu | DB, DO, DA, DR, GO | the dump page's words: `0db`, `1do`, `2dA` ([S5](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S5)); DR and GO are not among the documented choices (inferred: a further step, entry not found) |
| X4 | 0xC1EF | menu | OF, ON | the endings of `Uon`/`Uof`, `Eon`/`Eof`, `ion`/`iof`, `Pon`/`Pof` ([S6](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S6), [S8](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S8), [S9](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S9), [S12](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S12)) |
| X5 | 0xBE7B, 0xBFCE | menu | ON, G; OFF | omni `on` and the mono groups `G1`–`G9` on the channel page ([S2](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S2)); `off` on the units page ([S4](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S4)) |
| X6 | 0xC380, 0xC428 | menu | PED, BND | the pedal and bend-range pages ([S10](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S10), [S14](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md#S14)) |
| X7 | 0xBD8D | menu | STO, PRO | two three-character words shown by one routine; very likely "store" and "protect" (inferred) |
| X8 | 0xDB3F | menu | CALIBRATE, FINE TUNE, NUMB UNITS, PATCH NUM, BASIC CHAN, DATA DUMP, EXT FUNCT | seven 10-character function names, each followed by its number 0–6 and read by the code at `0xDA77`; the 3-digit display can't show them, and where they go was not traced (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The version is shown on switching on (an early unit shows 1.03) | reported ([untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/)) |
| B2 | Reset at 8003 clears the bank latch, mutes the voices through 1D00, writes mid-scale to the six DAC channels, programs the four DCO timer chips as square-wave dividers and the system tick timer at 1600, builds six 300-byte voice blocks at 6000, initialises the ACIA (control 95) and loads the power-on patch, then releases the mute | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)) |
| B3 | During init the next step's address is kept at 7FFD, so a hung boot shows where it stopped | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)) |
| B4 | The calibration program reads a comparator on the voice output through the ACIA's CTS input; units shipped with 1.03 lack that connection (ECO 1207) and do not run later firmware until it is added | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| B5 | Vectors in 1.11: reset `0xFFFE` → `0x8003`, IRQ `0xFFF8` → `0x85E3`, FIRQ `0xFFF6` → `0x84B4` (the ACIA); NMI and SWI unused. The IRQ code is reached through a RAM vector at `0x79F9`, set during init at `0x806B` | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ENTER** held at power-on | reinitialises the globals: patch 000 shown with a test tone until a patch is chosen, channel 1 omni on, poly, fine tune 0, units off, unison and transpose off, echo off, volume on CC 7, pedal 1 on CC 4, memory protect off. Patches are kept | settings, not patches | documented ([owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)) |
| K2 | the key read at 1801 bit 2 (ENTER, by [gligli/m1k-emu](https://github.com/gligli/m1k-emu)'s key map) | arms the default reset: globals to defaults and the built-in init patch at B11D loaded | settings | reported ([ugufru, autotune and self-test](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/autotune-selftest.md)); the key inferred |
| K3 | keys read as 1801 bit 1 with 1800 = 24: by the same key map 9 with 2 and 5 | gates a calibration wait loop at boot | not known | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)); the keys inferred, untried |
| K4 | **+** held at power-on, GliGli's 1.23 r2 only | turbo: envelopes and LFOs twice as fast | no | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html)) |

### Test mode

Extended Function 7 (display `tst`), then ENTER: + and − choose a test, ENTER runs it (documented: [owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)).

| ID | Test | What it does | Tag |
|---|---|---|---|
| T1 | 0 | auto-calibration of oscillators, filters and VCAs; shows `CAL` for several seconds | documented |
| T2 | 1 | voice display: shows the highest gated voice, until test 1 is entered again or the power is cycled | documented |
| T3 | 2 | DAC zero: a service adjustment of VR701 at the DACOUT test point; any key ends it | documented |
| T4 | voice self-test | messages BAD OSC, BAD VCF, BAD RES, BAD WAVE at B1C4 name a failing stage; the driver is not traced | reported ([ugufru, autotune and self-test](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/autotune-selftest.md)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No loader: the system EPROM is reprogrammed or replaced; the CPU itself is soldered, the EPROMs, timer chips and CEM3396s are socketed | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |
| U2 | A custom build is burned to a 27C256 and fitted in U804 in place of the system EPROM; keeping the old chip undoes it | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U3 | Back up RAM patches 000–199 by Data Dump first; the RAM battery is a soldered CR2032 | documented (dump); reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| U4 | A faster CPU (HD63C09) needs a socket and clock changes, and the firmware adapted to it | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |
| U5 | Development without burning chips: GliGli replaced the system EPROM with RAM loaded by a microcontroller; Tauntek ran a Verilog simulation of the board | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |

## Ghidra quick start

For your own session on your own copy of 1.11 ([R1](https://wiki.jamtronix.com/matrix-1000/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/matrix-1000/ghidra-labels.csv) (45 routines, tables, RAM and I/O addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 32,768-byte system EPROM, Oberheim 1.11; a flat image, loaded as it is, no unpacking | code |
| J2 | Language | Ghidra's built-in `6809:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | ROM: file `0x0000`–`0x7FFF` at `0x8000`–`0xFFFF`, read and execute; RAM `0x0000`–`0x7FFF`, uninitialised, for the I/O and RAM below; I/O: ACIA `0x1406` (control and status) and `0x1407` (data), timer control words at `0x0003`, `0x0403`, `0x0803`, `0x0C03`, the panel at `0x1600`–`0x1603`. The factory patches are in the other EPROM, not this image | code |
| J4 | Entry points | vectors at `0xFFF0`–`0xFFFF`: reset → `0x8003`, IRQ → `0x85E3`, FIRQ → `0x84B4` (the ACIA); the IRQ entry jumps through the RAM vector `0x79F9`, which init sets to `0x85E7`, the real IRQ code | code |
| J5 | Where to start | the SysEx engine `0xC87D` and its opcode table `0xC9E6` (16 words), the request table `0xCB57` (5 words), the byte readers `0xC457` and `0xC43D`, the pass-on routine `0xC9C9`, the Identity Reply builder `0xC8CE`, the MIDI send primitives `0x8561`, `0x857E`, `0x85C3`; globals: patch base `0x7AD7`, edit buffer `0x7237`, Bank Lock `0x752A` | code |
| J6 | Traps | gap-filling disassembly turns the jump tables at `0xC9E6` and `0xCB57` into nonsense instructions: read them as big-endian words; there is no string table to name anything; `0xC9C9` passes bytes on, it is not a plain reject | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which keys K3 really are, and what the calibration wait loop does |
| Q2 | Whether 1.03 and 1.11 differ in anything besides the calibration input |
| Q3 | The full list of changes in Nordcore 1.13 and 1.14; and whether 1.13 is Nordcore's or Oberheim's: [Stereoping](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf) calls 1.13 the last original OS |
