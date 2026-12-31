# Oberheim Xpander and Matrix-12: boot and firmware

## Firmware images

Two programs, each in 2764 EPROMs: the main processor's and the voice processor's; the version page also names a
cassette software version. Oberheim issued updates as replacement EPROMs.

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | Xpander main 1.0 | four 2764s, U8 to U5, parts XP 1.0-0 to -3 in the service manual | documented (parts list); reported (the set: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)); code (read, [R2](https://wiki.jamtronix.com/xpander/sources/index.md#R2)) |
| V2 | Xpander main 1.1 | named by the MIDI specification as the last with the DEFAULTS option | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| V3 | Xpander main 1.2 | four 2764s; MAME's default set; the newest Xpander main version by Oberheim's 1985 update notes as owners cite them | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp), [AH list thread](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9)); code (read, [R1](https://wiki.jamtronix.com/xpander/sources/index.md#R1)) |
| V4 | Voice 1.0 to 1.4 | two 2764s, U912 and U914, parts CA 1.0-0 and -1 in the service manual; the 1985 update notes list 1.0, 1.1, 1.2 and 1.4 and ask for an update below 1.4 | documented (parts list); reported ([AH list thread](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9)); code (1.4 read, [R4](https://wiki.jamtronix.com/xpander/sources/index.md#R4): the same bytes in both models' sets) |
| V5 | Voice 1.6 | MAME's default voice set, for both models; it differs from 1.4 by skipping 1.4's check of the voice board's revision and assuming revision D | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| V6 | Matrix-12 main 1.1 | five 2764s, U9 to U5; an owner reports a partial 1.2 set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp), [AH list thread](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9)); code (read, [R3](https://wiki.jamtronix.com/xpander/sources/index.md#R3)) |
| V7 | Main 1.4 and later | the MIDI specification describes how main software 1.4 and later, on both models, handles all-notes-off | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| V8 | Voice 1.3 | the Matrix-12 manual says Xpanders with voice software 1.3 or later take Matrix-12 patches | documented (Matrix-12 owner's manual) |

### Showing the versions

| ID | Model | How | Shows | Tag |
|---|---|---|---|---|
| W1 | Xpander | MASTER PAGE, PAGE 2, VERSION | main processor, voice and cassette software versions | documented (owner's and service manuals) |
| W2 | Matrix-12 | MASTER PAGE, PAGE 2, VERSION; PAGE 2 again | the software versions; then the copyright notice | documented (Matrix-12 owner's manual) |

## Interesting strings

From the Matrix-12 main 1.1 ([R3](https://wiki.jamtronix.com/xpander/sources/index.md#R3)) unless a row says Xpander main 1.2 ([R1](https://wiki.jamtronix.com/xpander/sources/index.md#R1)); curated,
not every string. Addresses are CPU addresses: the Matrix-12 ROM at `0x6000`, the Xpander's at `0x8000`
([J3](#J3)). Labels are fixed-width display fields with no end marker (the modulation sources are 5 characters); the
rows here are split on those widths. Row IDs use X, as W is taken above.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x6913 | version | VERSION, MAIN SOFTWARE VERSION -  ., CASS -  ., LOWER VOICE -  ., UPPER VOICE -  . | the version page, the digits filled in at run time ([W2](#W2)) |
| X2 | 0x696B | credit | HI DAD! (C) 1985, MATRIX SOFTWARE COPYRIGHT 1985 OBERHEIM | the copyright notice shown after the versions ([W2](#W2)), with a greeting before it |
| X3 | Xpander 0xFE8F, 0xFEDF | credit | MAIN PROCESSOR SOFTWARE VERSION -    ., … HI MOM! (C) 1984, XPANDER SOFTWARE COPYRIGHT 1984 OBERHEIM | the Xpander's version page ([W1](#W1)) and its notice, with the matching greeting |
| X4 | 0x63D0 | errors | VOICE 0 PROCESSOR MALFUNCTION, VOICE 1 PROCESSOR MALFUNCTION | the voice-board check's messages, one per voice CPU on the Matrix-12 ([B4](#B4)) |
| X5 | 0x6BEB | menu | MEMORY PROTECTED, RESET MEMORY?, (DOESN'T AFFECT PATCHES), YES, NO | the memory-reset question ([K1](#K1)) |
| X6 | 0x708F | test mode | SERVICE, DAC OFFSET, DAC MONO, LEDS, DISP, VMEM, MEM, UNTUNE | the SERVICE page's items ([S1](#S1) to [S7](#S7), [B7](#B7)) |
| X7 | 0x7308 | test mode | RAM, BAD, OK, TESTING - TO EXIT,, VMEM OK, VRAM BAD AND VROM BAD | the memory tests' results ([S1](#S1), [S2](#S2)) |
| X8 | 0xD680 | test mode | TUNE, VCOS, PW, RES, VCF, VCA, ALL, … PASS, FAIL, RESET | the Tune page and its results |
| X9 | 0x783C | errors | DATA COMPLETE, ABORTED, ERROR IN SINGLE PATCH DATA, … WRONG VERSION NUMBER, NOT A MATRIX-12 TAPE, CASSETTE SPEED TOO SLOW, CASSETTE SPEED TOO FAST | the cassette messages ([B7](#B7)) |
| X10 | 0x600C | parameters | KEYBD, LAG, VEL, R VEL, PRESS, TRK 1 … RAMP1 … ENV 1 … PED 1, LFO 1 … VIB, LEV 1, LEV 2 | the modulation sources, then the destinations (VCO1 FRQ, VCF RES, LFO1 SPD …) |
| X11 | 0xB939 | errors | COMPARING - CAN'T STORE, EDITING MULTIPLE VOICES - CAN'T STORE, … COMPARING - CAN'T CHANGE PATCHES; MAXIMUM OF 20 MODULATIONS PER VOICE (0xD04A) | edit-state refusals and the modulation limit |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | A power-up/down detection circuit on the processor board guards the battery RAM while the supply rises and falls | documented (service manual); reported (it gates the RAM write lines: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| B2 | The unit comes back as it was switched off: patch, page, edits, MIDI settings and auto-tune values (stated for the Matrix-12) | documented (Matrix-12 owner's manual) |
| B3 | At power-on the unit sends the pedal positions as SysEx | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| B4 | If the voice CPU does not answer a halt request within a second outside tuning and cassette work, the main CPU shows a voice processor malfunction message | documented (service manual) |
| B5 | A tune is advised after switching on; tuning everything takes about a minute | documented (owner's manual) |
| B6 | Start (Matrix-12 main 1.1): reset `0x620B`, which sets up the panel latch; the IRQ at `0x686F` moves MIDI bytes between the ACIA and two RAM rings (send `0x1EF0`–`0x1F67`, receive `0x1F68`–`0x2115`); the FIRQ at `0x6425` (the timer) not traced. Xpander main reset `0xB526` (1.2), `0xB5ED` (1.0); voice reset `0xC675`, IRQ `0xC946` | code |
| B7 | The main program's menus as found in its code: the SERVICE page (`0x708F`) with its RAM and ROM tests, the calibrations (`0xD67D`), the cassette pages (`0x749F`) and the MIDI pages (`0x8933` on); the voice board check behind the malfunction message | code |

### Keys at power-on and reset chords

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | CLEAR held at power-on | asks whether to reset memory; YES resets everything but the patches, selects single patch 00 with the OBERHEIM basic patch and default global settings; NO cancels | settings, not patches | documented (owner's and service manuals, both models) |
| K2 | STORE held, CLEAR pressed | recalls the fixed basic patch OBERHEIM into the edit buffer (two modulations only) and jumps to the VCO 1 page | the edit buffer | documented |

No other key held at power-on is documented, and no hidden test mode is described beyond the SERVICE page.

### SERVICE page

MASTER PAGE, PAGE 2, SERVICE. The Matrix-12's has seven test routines (documented: Matrix-12 owner's manual). For
the Xpander the service manual gives:

| ID | Item | What it does | Tag |
|---|---|---|---|
| S1 | MEM | tests RAM 0 to 2 and ROM 0 to 3 of the main CPU, naming any bad chip; Memory Protect must be off | documented |
| S2 | VMEM | tests the voice CPU's memory in about 20 seconds | documented |
| S3 | LED | lights all 16 LEDs, then each in turn | documented |
| S4 | DISP | lights every segment of the 120 display digits, then digit by digit and segment by segment | documented |
| S5 | UNTUNE | sets every auto-tune correction (VCO, pulse width, resonance, VCF) to 0 until the next tune all | documented |
| S6 | DAC OFFSET | holds the DAC output for its zero trim | documented |
| S7 | DAC MONO | a DAC monotonicity check: a beep on the audio output marks a fault | documented |

The Tune page holds the auto-tune for all, or only VCOs, pulse widths, filters or resonance (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The cassette interface and MIDI carry patches, chains and global settings only; no loader for a program is documented | documented (contents); inferred (no loader) |
| U2 | Updates are EPROMs fitted by an authorised Oberheim service centre, for either model | documented (both owner's manuals) |
| U3 | Check the versions on the VERSION page before and after ([W1](#W1)) | documented |
| U4 | Matrix-12 tapes made on a newer software version are refused with a version error | documented (Matrix-12 owner's manual) |
| U5 | The service manual ends with engineering change orders; their contents were not read here | documented (listed) |

## Ghidra quick start

For your own session on your own copy of the images ([R1–R4](https://wiki.jamtronix.com/xpander/sources/index.md#firmware-builds-read)). The labels files are
[ghidra-labels-m12main.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/xpander/ghidra-labels-m12main.csv) (the Matrix-12 main 1.1) and [ghidra-labels-voice.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/xpander/ghidra-labels-voice.csv)
(voice 1.4), first-pass files naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | each set's 2764s joined in socket order, lowest address first: Matrix-12 main U9 to U5 (40,960 bytes), Xpander main 4 chips (32,768 bytes), voice U912 then U914 (16,384 bytes); the per-chip sums match the sets' own notes. Hashes in [sources.md](https://wiki.jamtronix.com/xpander/sources/index.md#firmware-builds-read) | code |
| J2 | Language | Ghidra's built-in `6809:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | Matrix-12 main: ROM at `0x6000`–`0xFFFF` (the ROM bank of `0x8000` up, [A22](https://wiki.jamtronix.com/xpander/hardware/index.md#A22)), RAM `0x0000`–`0x3FFF`, I/O `0x4000`–`0x5FFF` (ACIA at `0x5606`/`0x5607`). Xpander main: ROM at `0x8000`. Voice: ROM at `0xC000`, RAM `0x0000`–`0x1FFF`, I/O `0x8000` up ([hardware.md](https://wiki.jamtronix.com/xpander/hardware/index.md#memory-map)) | code; reported (MAME's maps) |
| J4 | Entry points | the 6809 vectors at the top of each image: Matrix-12 main reset `0x620B`, IRQ `0x686F`, FIRQ `0x6425`; Xpander main reset `0xB526`; voice reset `0xC675`, IRQ `0xC946` | code |
| J5 | Where to start | the MIDI IRQ `0x686F` and its RAM rings; the system-message split `0x8087`; the SysEx sender: header `0xEF84`, byte `0xEFA2`, end `0xEFC0`, page echo `0xF0B3` (gated by the flag at `0x1EDD`); the receive dispatch's RAM table at `0x0ED0`; the menus' text from `0x6000` (modulation names) to `0x9CB6` | code |
| J6 | Traps | the large text and data tables (`0x6000` on, `0x7000` on, `0x8900` on) disassemble as code: read them as text; the region `0x8381`–`0x8391` that the system-message split seems to reach is a parameter table, not the SysEx dispatch | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether main 1.3 or 1.4 was ever issued, as the MIDI specification's all-notes-off note implies ([V7](#V7)) |
| Q2 | Whether the cassette software is part of the main EPROMs or separate |
| Q3 | The Matrix-12's seven SERVICE routines |
| Q4 | Which voice-board revisions need which voice software |
| Q5 | Whether any disassembly of either program exists in owners' groups; the Xpantastic group's archive refuses scripts, so it was not searched |
