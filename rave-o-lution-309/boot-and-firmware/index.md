# Quasimidi Rave-O-Lution 309: boot and firmware

## Firmware images

| ID | Build | What is known | Tag |
|---|---|---|---|
| V1 | First OS (1996) | its version number was not found; no song position pointer, a track plays either the internal sound or MIDI OUT, and sounds, patterns and motifs cannot be named | reported ([Sound On Sound, May 1997](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309), [December 1997](https://www.soundonsound.com/node/4922609)) |
| V2 | OS 2.0 (by December 1997) | needed by all three expansions and shipped with each as a new chip; adds song position pointer when synced, internal and external track mode together, copying motifs (also between sections), and loop recording into patterns while editing | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| V3 | OS 2.0E | the build in MAME's `qmrave` set: a 512 KB image, CRC32 `b0872f0b`, SHA-1 `db71b3654981ef82eeaa2c999453824ea7d2676e` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)); code (read, [R1](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md#R1): it carries the version text 2.00e) |
| V4 | OS 3.00a | the newest version seen on a sold unit, with all three expansions; no release note found | reported ([MATRIXSYNTH, 2025 listing](https://www.matrixsynth.com/2025/06/quasimidi-raveolution309.html)) |

What 2.0E and 3.00a change over 2.0 is not published. MAME also has the Quasimidi Sirius (2.03, 2.05a) on the same
machine, and the Quasar and TechnoX on an 8052-class one ([qmquasar.cpp](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmquasar.cpp)), which may share code (inferred).

## Interesting strings

From OS 2.0E ([R1](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md#R1)); curated, not every string. Addresses are file offsets; every row is in bank 0
(`0x00000`–`0x0FFFF`), where they equal the CPU's code addresses ([J3](#J3)). The board test's words are German.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x2176 | version | 2.00e | the version text ([V3](#V3)), also sent in the identity reply ([midi-undocumented U6](https://wiki.jamtronix.com/rave-o-lution-309/midi-undocumented/index.md#U6)) |
| W2 | 0x217C | version, credit | RAVE-O-LUTION309 by QUASIMIDI, Version No., Expanded: | the start-up and version screens ([K2](#K2)) |
| W3 | 0x21BC | errors | DSP Init Error! | shown when the effects DSP fails to start (inferred) |
| W4 | 0x21CE | status | Initialize All?, Initialize... | the power-on initialise ([K1](#K1)) |
| W5 | 0xE0DA | test mode | QM309 Board-Test, Display-Test, RAM-Test, RAM-Datenfehler, RAM-Adressfehler, RAM ok, ROM-Test, ROM-Fehler, Eprom ok | the board test's first steps: data and address errors in RAM, then the ROM ([K2](#K2), [J5](#J5)) |
| W6 | 0xE15E | test mode | EXP1-Test, kein EXP1?, EXP1-Fehler, EXP1 ok, EXP2-Test …, MIDI-IN/OUT Fehler, MIDI-THRU Fehler, MIDI ok, Panel-Test, Panel-Fehler, Panel ok, Board-Test Ende | the board test's later steps: the two expansion slots ("kein": none fitted), a MIDI loop and the panel ([K2](#K2)) |
| W7 | 0x299C | status | System-Exclusive message received | the SysEx receive message |
| W8 | 0x1CE8 | menu | Select Edit, [Snd][Set] [Mix], [Pattern] [Song], [FX1] [FX2] [EQ], [Pads] [System] | the edit-select page |
| W9 | 0x7E6B | menu | Edit System/Midi, Sys.Chan:, Local:, MidiSync:, RxPrgChg:, RxParam:, TxPrgChg:, TxParam:, TxClock:, M.Tune: | the system and MIDI page |
| W10 | 0x84D8 | algorithms | Room1, Room2, Room3, Hall1, Hall2, Plate, Delay, PanDelay, Chorus1 … Chorus4, FbChorus, Flanger, ShDelay, FbDelay | the effect types, 8 characters each |
| W11 | 0x9C6E | voices | D_Kick1, 808Kick1, 909Kick1, … MoogBDrm, … 606Snare, 808Snar1, … MS20_Snr, … 909HiHat, 606HiHat, … Metronom, MoogWav1 | the drum and wave names, 8 characters each |
| W12 | 0xBCB5 | menu | Store Patt.?, Init Song?, Send Temp?, Send Sounds?, Send Songs?, Send All?, Copy Motif?, Clear Seq?, Init Ext?, [ok] [cancel] | the store, send and init prompts ([U3](#U3)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Switch on at the rear; the footswitch's polarity is sensed at this point | documented |
| B2 | The display shows the song and tempo, e.g. song 1 Untitled, stopped, tempo 140; PLAY starts pattern P01 | documented |
| B3 | A reversed display plug stops the unit booting (its socket has one hole more than the plug has pins) | reported ([MATRIXSYNTH](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | WRITE held while switching on | asks Initialize All?; F1 [ok] clears memory and sets everything to the factory state, [cancel] leaves it. Quasimidi advises it only after a battery change, or when service asks | yes: all user memory, back to the factory patterns and sounds | documented; reported ([MATRIXSYNTH](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html): the factory presets return) |
| K2 | two keys held at power-on (the panel codes `9D` and `93`) | QM309 Board-Test: display, RAM, ROM, expansion slot 1 and 2, a MIDI loop and panel tests ([W6](#W6)); another pair (`A3` and `A2`) shows the version; which panel keys the codes are is not known | nothing known | code |

No other power-on key, test mode or diagnostic was found in the documents or reported anywhere.

### Key combinations in use

The manual lists these as its key tricks; none is a hidden mode.

| ID | Keys | Where | What happens | Tag |
|---|---|---|---|---|
| G1 | Footswitch | anywhere | acts as SHIFT | documented |
| G2 | SHIFT/TAP × 4 | anywhere | sets the tempo from the taps | documented |
| G3 | SELECT held + a knob | play | the synth section's knobs act on the selected section | documented |
| G4 | LOOP-FADE | recording | metronome level | documented |
| G5 | SHIFT + PAGE | drum grid, step sequencer | grid resolution | documented |
| G6 | SHIFT + SONG/PATTERN | step sequencer | keyboard up or down an octave | documented |
| G7 | SHIFT + SELECT | pattern edit | a random choice of motifs | documented |
| G8 | SELECT + dial | play | fine choice of the sound number | documented |
| G9 | SHIFT + VELOCITY | drum grid | choose one of the four velocity levels, then double-press a step | documented |
| G10 | PLAY again while a song plays | song play | freezes the current pattern; again to go on | documented |
| G11 | F1 or F2 held; double-pressed | with the Synth expansion | the expansion voices' panel controls; their full edit pages | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| G12 | F3 double-pressed; held | with the Audio expansion | edit the stereo input; its real-time controls | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Take off the plate on the base, lift the old OS chip with the tool supplied, fit the new one; no update by MIDI or card is documented | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| U2 | Expansion boards go in the socket and slots beside the OS chip; fitting them yourself keeps the warranty. The Audio expansion is the hardest to fit | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| U3 | Back up by Send Sounds and Send Songs before a chip swap; whether a new OS keeps the battery RAM is not documented | documented (the dumps); inferred (the need) |
| U4 | Third-party modules void the warranty and may harm the unit, says Quasimidi | documented |
| U5 | Recovery: put the old chip back (inferred). A Quasimidi service site, quasimidi.eu, sold ROM upgrades and expansions in 2012 (reported: [MATRIXSYNTH](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html)); the domain is parked now | inferred; reported |

## Ghidra quick start

For your own session on your own copy of OS 2.0E ([R1](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md#R1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rave-o-lution-309/ghidra-labels.csv),
a first-pass file for bank 0 naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 512 KB OS chip as read; hash in [sources.md](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md#R1), the same bytes as MAME's `qmrave` | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`: one 64 KB bank of the image at a time; port 1 picks it (reset sets `0x1F`). Bank 0 (`0x00000`–`0x0FFFF`) holds the vectors, the start and the MIDI code; `0x40000` up holds samples. External data: the MIDI rings at `0x0400` (in), `0x0500`, `0x0600` (out) | code; inferred (the sample area) |
| J4 | Entry points | reset `0x0000` (`LJMP 0xE213`); the serial (MIDI) interrupt handler at `0x33E0` | code |
| J5 | Where to start | the MIDI parser `0x2851` and the SysEx state machine's table at `0xD017`; the dump sender `0xD2F3`; the identity reply `0xCF51`; the board test `0xDB16` | code |
| J6 | Traps | the 80C552's extra registers (ADC, ports 4 and 5, Timer 2) are not in the plain 8051 register map, so name them by hand | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The first OS's version number, and every version between 2.0 and 3.00a with what each changed |
| Q2 | The OS chip's type (package, size), and whether 3.00a needs a bigger chip than 2.0E |
| Q3 | Which panel keys the codes in [K2](#K2) are |
| Q4 | Whether a new OS keeps or wipes the battery RAM, and whether K1 is needed after it |
| Q5 | What banks 1 and 2 of the image hold in full |
