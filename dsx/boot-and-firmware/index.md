# Oberheim DSX: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROMs, three: U76 (`-0`), U63 (`-1`), U75 (`-2`) | processor board, in 24-pin sockets | 1.00 to 3.04, below. Two 2732s and a 2716 up to 1.01; three 2732s from 2.00, after ECO 202 rewires U75 | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=38), [ECOs](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf#page=2)) |
| V2 | Diagnostic cassette | a tape, labelled DSX DIAGNOSTIC CASSETTE | one | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=6)) |
| V3 | Test EPROM ("debug") | a 4 KB image, dumped with the 3.04 set; very probably fitted in place of EPROM `-0` at `0x0000` for service | one | code: its reset jumps to `0x00AE`, reads the panel through the input strobe at `0x3000` and runs the tests the switches choose: RAM by socket, interrupts, the synth interface, lights, display, DAC, metronome, cassette, keyboard and clock ([W1](#W1)–[W4](#W4)). It also holds a **Z80 monitor with a disassembler** ([W6](#W6)), whose entry was not found; inferred (the socket) |

No image is linked here. [Electrongate's Oberheim page](https://www.electrongate.com/obfiles/index.html) lists a DSX test EPROM image for a 2732 (reported); whether it is the debug EPROM above is not known.

### What has been read

**3.04** was read in Ghidra: the three program EPROMs, `-0`, `-1` and `-2`, each at the address the board decodes for it, `0x0000`, `0x1000` and `0x6000` ([J1](#J1); hashes in [sources.md](https://wiki.jamtronix.com/dsx/sources/index.md#R1)). One source only, a third-party dump shared publicly; there is no MAME driver or second dump to check it against. Auto-analysis from the reset and interrupt entries finds 148 functions, in all three EPROMs (code). The image carries no version string; 3.04 comes from the EPROM labels and the last documented release, ECO 217. The 4 KB debug EPROM dumped with it has not been disassembled. The code has no MIDI or serial-port handling (code), which fits a unit built before MIDI. The documented service functions, the 3 + 5 + 7 version display ([K1](#K1)), the memory reset ([K2](#K2)) and the diagnostic tape ([B4](#B4)), are not yet located in the code; they stay documented.

### Software history

From the service manual's software history and the ECOs; all documented.

All rows: documented (the service manual's software history and the ECOs), unless a row says otherwise.

| ID | Version | Date | ECO, EPROM labels | Changes |
|---|---|---|---|---|
| H1 | 1.00 | 1981 | — | first software, 3,000-note units; shows `DSX 1.00 (C)1981` |
| H2 | 1.01 | 1981 | — | first software for 6,000-note units |
| H3 | 2.00 | February 1982 | ECOs 201–203; C0, C1, C2 | cassette interface reworked (old tapes still load) and a display when the leader tone is found; slaving to the DMX no longer falls behind; sequence and playtrack changes while playing; remote start and stop from a clock (the ring of the clock jack grounded); CVs off in stop (TRANSPOSE + DISPLAY); 3,000 or 6,000 notes recognised without new EPROMs; 3,133 notes on the basic memory (3,120 before) |
| H4 | 2.10 | 1982 | ECO 205; CA0, CA1, CA2 | remote start with a mono plug instead of a stereo one; merges past 3,000 notes on 6,000-note units; a merge insert that ran out of memory could erase all memory; quantized CV notes went to the synth |
| H5 | 2.22 | 1982 or 1983 | ECO 207; labels not legible in the copy read | inverted-cassette loading (STEP lit before the tape starts); output after a load; SELECT VOICES skipped with no record track; looping when track 0 ends first; memory lost when the synth was switched off while connected |
| H6 | 3.01 | April 1984 | ECO 213; DSX 3.01-0, -1, -2 | punch in, SELECT OPTIONS (12 options), copy and append tracks, copy sequences and merges, reassign voices after recording, single-sequence tape loads and bad-tape recovery, power-on state kept, runs without a synth, CVs echoed to an OB-8's MIDI Out; needs ECO 202 and 6,000-note memory |
| H7 | 3.02 | 18 May 1984 | ECO 214; 3.02-0, -1, -2 | the punch-in footswitch |
| H8 | 3.04 | 17 Sep 1984 | ECO 217; 3.04-0, -1, -2 | operation at high tempos; retriggering when recording CVs to MIDI |

The 3.01 operation and installation guides apply to 3.02 and 3.04 (documented).

## Interesting strings

From the debug EPROM ([R5](https://wiki.jamtronix.com/dsx/sources/index.md#R5)); the three 3.04 program EPROMs hold no readable text. Addresses are offsets in
that 4 KB image. Curated, not every string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0456 | banner | DSX TEST EPROM | the debug EPROM is a test program |
| W2 | 0x0465 | test | MEMORY 71 TESTED … MEMORY 55 TESTED, MEMORY COMPLETE; ERROR MEMORY 71 … 55 | a RAM test by socket, in the order 71, 58, 70, 57, 69, 56, 68, 55 |
| W3 | 0x0575 | test | INTERRUPT TEST, INTERRUPT ERROR, INTERUPT CHECKED | an interrupt test; the misspelling is in the image |
| W4 | 0x05A6 | test | CONNECT SYNTH, INTERFACE TEST, ALL LEDS ARE ON, A/N DISPLAY TEST, DAC TEST VOLTS, METRONOME TEST, CASSETTE TEST, KBD TST NOTE, EXT CLOCK TEST | the other tests: synth interface, lights, display, CV DAC, metronome, cassette, keyboard, external clock; close to the diagnostic cassette's list ([B4](#B4)) |
| W5 | 0x03A1 | table | C C# D D# E F F# G G# A A# B | note names, very probably for the keyboard test (inferred) |
| W6 | 0x0D33 | table | RET EI DI EXX HALT CCF SCF CPL DAA … LDIR CPIR INIR OTIR … IX IY AF (IX+ (IY+ | the Z80's mnemonics and register names for the monitor's disassembler, whose decoder is at `0x0788` |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-up circuit holds RESET and gates the RAM's chip selects and write line until the supply is steady | documented (schematic); ECOs 209, 215, 216 rework it |
| B1a | the program starts at `0x0000` with `JP 0x022C`, a delay loop, then the start-up at `0x0232`, which writes `0x20` to the control latch at `0x4400` ([A1f](https://wiki.jamtronix.com/dsx/hardware/index.md#A1f)); the program runs from the EPROMs throughout, with no code copied to RAM | code (3.04) |
| B2 | the display shows `* OBERHEIM DSX *`; before 3.01 it shows CONNECT SYNTH and waits if no synth answers; from 3.01 the stars become `!` without a synth and everything else still works | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=6), [3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=10)) |
| B3 | from 3.01 the unit comes back in the state it was switched off in: sequence, merge, track, quantize, metronome, tempo | documented |
| B4 | **diagnostic cassette**: with CASSETTE on, load the diagnostic cassette as a data tape; after DATA COMPLETED turn CASSETTE off and the display reads DSX TEST PROGRAM. Buttons 0–9 pick tests (the text says 0 to 8, then lists a ninth that does nothing); every other switch lights when pressed; STOP leaves a test | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=6)) |

### Keys

No power-on key combination is documented. These work on a running unit; all documented.

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **3 + 5 + 7** held | shows the software version while held | no | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=16)) |
| K2 | **EDIT MODE, 4, ERASE** | resets all of memory; Oberheim's step after fitting new EPROMs | yes | documented ([installation guide](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf#page=18)) |
| K3 | **TRANSPOSE + DISPLAY** (2.00 to 2.22) | CV outputs on or off while stopped; on SELECT OPTIONS from 3.01 | no | documented |

### Test program

Loaded from the diagnostic cassette ([B4](#B4)); all documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=7), [page 8](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=8)).

All rows: documented (service manual pages 7–8), unless a row says otherwise.

| ID | Button | Test |
|---|---|---|
| T0 | 0 | RAM in sockets 56–62 and 68–74: shows each chip under test, then 3000 or 6000 NOTES O.K., or the failing chip's number |
| T1 | 1 | real-time clock interrupt |
| T2 | 2 | computer interface: steps the synth's program advance; needs a synth |
| T3 | 3 | all LEDs on |
| T4 | 4 | display: a condensed character set on all 16 positions |
| T5 | 5 | CV converter: 0 V on all CVs, all gates high; SPEED up and down step 1 V to 9 V for the offset and volts-per-octave trims |
| T6 | 6 | metronome, a click about every 0.3 s |
| T7 | 7 | external keyboard: shows the lowest key held |
| T8 | 8 | none (NO TEST EIGHT); 9 likewise |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Save memory to cassette; open the front panel (two screws); swap the three EPROMs, notches to the back: `-0` in U76, `-1` in U63, `-2` in U75; switch on, EDIT MODE, 4, ERASE; load the tape back. Old EPROMs went back to Oberheim | documented ([installation guide](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf#page=18)) |
| U2 | 3.01 and later need ECO 202 (U75 a 2732) and full 6,000-note memory | documented |
| U3 | Before 3.01 a DSX can't read tapes saved by 3.01; 3.01 reads all older tapes, so back up before the swap and reload after | documented ([3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=10)) |
| U4 | Hardware ECOs: 201 battery diode (1N4148 to 1N4002); 203 and 211–212 clock noise with a DMX; others for ground loops, the power-up circuit, input noise; 215 memory retention (drops memory while being fitted); 216 speaker current | documented ([ECOs](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf)) |

There is no loader for program EPROMs; an update is a chip swap (inferred from the documents).

## Ghidra quick start

All rows: code (our reading of the 3.04 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 3.04, three 4,096-byte files: `-0` (U76) at `0x0000`, `-1` (U63) at `0x1000`, `-2` (U75) at `0x6000`, as the board decodes them (code; documented by the decode, [A1](https://wiki.jamtronix.com/dsx/hardware/index.md#A1)); hashes in [sources.md](https://wiki.jamtronix.com/dsx/sources/index.md#R1) |
| J2 | Language | `z80:LE:16:default` (built into Ghidra), base `0x0000` |
| J3 | Memory blocks | ROM `0x0000`–`0x1FFF` and `0x6000`–`0x6FFF`; an uninitialised block over `0x2000`–`0x5FFF` for the memory-mapped strobes, the control latch at `0x4400` among them ([A1d](https://wiki.jamtronix.com/dsx/hardware/index.md#A1d), [A1e](https://wiki.jamtronix.com/dsx/hardware/index.md#A1e)); RAM `0x8000`–`0xF7FF` ([A2](https://wiki.jamtronix.com/dsx/hardware/index.md#A2)); the synth's RAM at `0x4010`–`0x40EF` is reached through I/O space, not memory ([A9](https://wiki.jamtronix.com/dsx/hardware/index.md#A9)) |
| J4 | Entry points | reset `0x0000` (`JP 0x022C`); NMI `0x0066`, the synth's interrupt (documented as the interface's interrupt, [K2](https://wiki.jamtronix.com/dsx/hardware/index.md#K2)); seed the `RST` vectors `0x08`–`0x38` too |
| J5 | Where to start | the start-up at `0x0232` and its write to `0x4400`; the NMI handler at `0x0066`; the writes to the synth's note locations `0x4010`–`0x4017`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsx/ghidra-labels.csv) |
| J6 | Traps | loading the three EPROMs end to end at `0x0000`–`0x2FFF` puts `-2` at the wrong address and leaves its callers pointing at an empty `0x6000`; the synth-RAM addresses belong to the synth's memory, reached only while the DSX holds its bus, not to the DSX; an `IN` or `OUT` port number is only the low byte of a synth address |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the stock software decides to run the diagnostic tape's contents as a program, and whether any tape can do the same; not yet found in the 3.04 code |
| Q2 | Whether the test EPROM listed by [Electrongate](https://www.electrongate.com/obfiles/index.html) is the diagnostic cassette's program in EPROM form |
| Q3 | The EPROM labels of 2.22 |
| Q4 | What the eight gate DIP switches set in normal use |
| Q5 | What changed in 3.03, if it existed |
| Q6 | The full synth addresses behind the NMI handler's `IN` and `OUT` (the upper byte in A or B), and what ports `2A`, `C6` and `CC` reach ([A9](https://wiki.jamtronix.com/dsx/hardware/index.md#A9)) |
| Q7 | Which key or switch opens the test EPROM's monitor and disassembler ([V3](#V3)); it is a separate program from the diagnostic cassette's ([B4](#B4)), whose tests it tests rather than loads (inferred) |
| Q8 | Where in 3.04 the version display, the memory reset and the tape-loaded test program are handled |
