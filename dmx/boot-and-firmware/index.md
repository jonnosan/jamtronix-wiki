# DMX: boot and firmware

## Firmware images

The program is in two 2732 EPROMs, U18 ("0") and U17 ("1"), labelled with the software's revision letter (documented:
[service manual, March 1982](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)).

| ID | Version | Labels | Date | What changed | Tag |
|---|---|---|---|---|---|
| V1 | DMX 1.00 | B0, B1 | 1981 | first release; Oberheim says to update it | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)); in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) as "Revision B" (reported) |
| V2 | DMX 2.00 (Revision C) | C0, C1 | February 1982 | new cassette routine (old tapes unreadable both ways), no pause between song parts, memory-loss fixes, DMX/DSX sync-to-tape compatibility, LENGTH shows memory left, punch-in removed, erase on the fly added; ECO 308, kits for units before serial B820801 | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| V3 | DMX 2.21 (Revision F) | F0, F1 | 1982 | not described; MAME's default set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| V4 | "Revision 2" | — | — | the 2,000-note software; erase on the fly | documented ([Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| V5 | "Revision 3" | — | — | 5,000 notes (with more RAM); length on the fly, record song on the fly, digital splicing, play flam and long flam, vamp, beep and fast-response options | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| V6 | "Revision 4" | — | 1986 or earlier | MIDI / Memory Expansion: 7,000 events, MIDI, cue tempo, frames-per-beat display, song time, sequence and song transfer over MIDI; drops several Revision 3 functions | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf); date of the scan on the [Internet Archive](https://archive.org/details/JL10288)) |
| V7 | Diagnostic EPROM | goes in U18 alone | — | the service test program (below) | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)); a dump of it in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) as "debug" (reported) |

How the letter revisions (B, C, F) line up with Revisions 2 to 4 is not stated; 2.00 and 2.21 are 2,000-note
software, so probably "Revision 2" (inferred). No image is reproduced or linked here.

### What has been read

Three images were read in Ghidra: **2.21** (Revision F), **1.00** (Revision B) and the **diagnostic EPROM**, which
names itself `DMX TEST VER.E`; each matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)'s
`obdmx` set (hashes in [sources.md](https://wiki.jamtronix.com/dmx/sources/index.md#R1)). All three are **pre-MIDI**: they touch only I/O ports `00`–`60`
and contain no serial-port code (code). **The Revision 4 MIDI / Memory Expansion software has not been found as an
image**, so everything on this site about its MIDI and SysEx comes from Oberheim's addendum alone
([midi-documented.md](https://wiki.jamtronix.com/dmx/midi-documented/index.md)). Each program image starts with its version banner at `0x0003`:
`DMX 2.21 (C)1982 OBERHEIM` and `DMX 1.00 (C)1981 OBERHEIM` (code).

## Interesting strings

From the 2.21 image ([R1](https://wiki.jamtronix.com/dmx/sources/index.md#R1)) and the diagnostic EPROM ([R3](https://wiki.jamtronix.com/dmx/sources/index.md#R3)); curated, not every string.
Addresses are the Z80's own (each image runs at `0x0000`); rows from the diagnostic EPROM say so. Display messages
are 16-character fields, padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0003 | version, credit | DMX 2.21 (C)1982 OBERHEIM | the banner reset jumps over ([J6](#J6)); 1.00 ([R2](https://wiki.jamtronix.com/dmx/sources/index.md#R2)) has `DMX 1.00 (C)1981 OBERHEIM` in the same place |
| W2 | 0x1C2E | menu | SELECT SEQ, RECORD SEQ, PLAY SEQ, ERASE SEQ, SELECT SONG, COPY FROM SEQ, APPEND TO SEQ | the sequencer's main screens ([B4](#B4)) |
| W3 | 0x1CA9 | parameters | BEATS/BAR=, BEAT VALUE=1/, CLICK VALUE=1/, QUANTIZE= 1/, QUANTIZE= OFF, % SWING | the timing settings |
| W4 | 0x1D81 | errors | ! MEMORY EMPTY !, !NO MEMORY LEFT!, !MEM. PROTECTED!, WRONG QUANT | warnings; the third is the rear Memory Protect switch |
| W5 | 0x1DDA | status | CHECKING DATA, PLAYING DATA, RECORDING DATA, ! ERROR IN DATA!, DATA COMPLETED, CASSETTE MODE | the cassette messages |
| W6 | 0x0D16 (diagnostic) | version | DMX TEST VER.E | the diagnostic program's name |
| W7 | 0x07B6 (diagnostic) | test mode | 3:METRONOME TEST, SELECT TEST 0-8, 1: MEMORY TEST, 2:SWITCHBD. TEST, 7: CASSETTE TEST, 8: SYNC TO TAPE | the test selector and its menu names ([K4](#K4), [E0](#E0)) |
| W8 | 0x0B48 (diagnostic) | test mode | BEEEEEEEP!, END BEEP TEST | the beep test's screens ([E6](#E6)) |
| W9 | 0x0BA5 (diagnostic) | test mode | 5:BATTERY CHECK, TO WRITE: RECORD, TO TEST: COPY, OK: NOW TURN OFF POWER,WAIT 10SEC, BATTERY GOOD, BATTERY ERROR | the battery check's prompts ([E5](#E5)) |
| W10 | 0x0C56 (diagnostic) | test mode | EXT. BASS TRIG. … EXT. PERC2 TRIG., START FOOTSWITCH, NEXT FOOTSWITCH, SYNC FROM TAPE | the switch test's names for the rear inputs ([E2](#E2)) |
| W11 | 0x0C28, 0x0D07 (diagnostic) | test mode | BOTCH ART 1, BOTCH ART 2 | two labels whose use has not been traced |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a resistor-capacitor circuit holds the Z80 in reset until the supplies settle; RAM can't be selected until the power-up circuit sees mains | documented |
| B2 | a RAM check runs at every power-on: bad data makes the DMX beep and show DATA MAY BE BAD, then a prompt to press both arrows to clear (Revision 4) | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| B3 | then a data check of every sequence and song; a bad one is offered for deletion with ERASE, any other key keeps it (Revision 4; also on leaving cassette mode) | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| B4 | the unit comes up in Select Sequence | documented |
| B5 | in the 2.21 code: reset jumps over the banner to `0x001C`, which waits, puts the stack at `0x2080`, sets up the ports and enables interrupts; `0x003B` copies a table into RAM | code |
| B6 | the RAM check is a **valid byte at `0x2080`**: if it is not `0x55`, `0x008D` re-initialises memory (and sets interrupt mode 1). This is the code behind B2's power-on memory check, here in a pre-MIDI build | code; the link to B2 inferred |
| B7 | start-up ends in the main loop at `0x01C3` | code |
| B8 | the tempo timer (or Clock In, or tape sync) interrupts the Z80: a normal start never sets an interrupt mode, so the Z80 stays in mode 0 and, with the data bus reading `0xFF` during the acknowledge, executes `RST 38`; `0x0038` jumps to the tempo tick at `0x1926`, which toggles the click (port `50` bit 5) and steps the sequencer's counters at `0x20AB`–`0x20F1` | code |

### Power-on keys and hidden keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ERASE held at power-on** | "fail-safe erase": clears all memory and resets the edit parameters; the memory-protect switch is ignored | everything | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)); reported as a cure for DATA MAY BE BAD ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) |
| K2 | **3 + 5 + 7** on the keypad, held | shows the software version while held | no | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| K3 | ERASE + both arrows, then both arrows again | PRESS < > TO EMPTY, then clears memory but keeps the edit parameters (Revision 4) | sequences and songs | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| K4 | power-on with the diagnostic EPROM in U18 | SELECT TEST 0–8; STEP lists the tests; a digit runs one | test 5 writes a pattern into RAM | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |

### The diagnostic EPROM

| ID | Test | What it does | Tag |
|---|---|---|---|
| T0 | Display | a condensed character set on all displays; PLAY exits | documented |
| T1 | Memory | writes and reads each RAM chip, naming each socket; MEMORY OK, or MEMORY nn ERROR and a beep, waiting for RECORD | documented |
| T2 | Switches | names each switch pressed: panel, the rear Cassette Enable and Memory Protect, the trigger inputs; a plug in Sync In shows as SYNC FROM TAPE; PLAY exits | documented |
| T3 | Interrupt | a click on every interrupt; an oscillator into Clock In changes its rate; PLAY exits | documented |
| T4 | Drum triggers | all cards sound, from the bottom row up; keys 1–3 choose the variation | documented |
| T5 | Battery | RECORD writes a pattern and asks for power off for 10 s; COPY then checks it: BATTERY OK or BATTERY ERROR. The memory test leaves the same pattern, so it can pass falsely | documented |
| T6 | Beep | the metronome circuit beeps, to tell an interrupt fault from a metronome fault | documented |
| T7 | Cassette | the normal cassette routine; Cassette Enable on first, off to leave | documented |
| T8 | Sync from tape | clicks on each change of a recorded sync tone | documented |

Some tests scan the keys only between runs, so a key may need holding a few seconds (documented).

In the dumped diagnostic EPROM (`DMX TEST VER.E`) the program starts at `0x0100`, the test selector. Its menu names
two tests differently from the service manual's descriptions, and two of its tests write RAM (code):

| ID | Digit | Menu name in the image | Writes RAM | Tag |
|---|---|---|---|---|
| E0 | 0 | DISPLAY TEST; cycles digits, every panel key's name and the drum names | no | code |
| E1 | 1 | MEMORY TEST; its result messages name each memory | **yes**: a test pattern | code; documented (T1) |
| E2 | 2 | SWITCHBD. TEST | no | code |
| E3 | 3 | METRONOME TEST (the manual's interrupt test, T3) | no | code; the match inferred |
| E4 | 4 | TRIGGERS TEST | no | code |
| E5 | 5 | BATTERY CHECK: RECORD writes, COPY tests after a power cycle | **yes**: a test pattern in battery RAM | code; documented (T5) |
| E6 | 6 | TESTS BEEP | no | code |
| E7 | 7 | CASSETTE TEST | no (uses the tape) | code |
| E8 | 8 | SYNC TO TAPE | no | code |

The image also holds names for every rear switch, trigger input and footswitch (the switch test's messages), and two
unexplained labels, `BOTCH ART 1` and `BOTCH ART 2`, whose use has not been traced (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two program EPROMs; there is no loader. Oberheim sold update kits (ECO 308) | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| U2 | Revision 4 came with the MIDI / Memory Expansion hardware | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| U3 | sounds are changed by swapping a voice card's EPROM; 2732 and 2764 parts and their CMOS and EEPROM equivalents are used; replacement cards ([1554E](https://www.electrongate.com/dmxfiles/dmx1554e.html)) take a switchable pair of samples | documented; reported ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) |
| U4 | recovery: nothing is written to a chip, so a failed update is undone by refitting the old EPROMs (inferred) | inferred |

## Ghidra quick start

All rows: code (our reading of the 2.21 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 2.21 (Revision F), 8,192 bytes: U18 ("F0") at `0x0000` and U17 ("F1") at `0x1000`, joined in that order ([sources.md](https://wiki.jamtronix.com/dmx/sources/index.md#R1)) |
| J2 | Language | `z80:LE:16:default` (built into Ghidra), base `0x0000` |
| J3 | Memory blocks | ROM `0x0000`–`0x1FFF`; RAM `0x2000`–`0x3FFF`; the map repeats every 16 KB (documented, [A3](https://wiki.jamtronix.com/dmx/hardware/index.md#A3)); I/O ports `00`–`60` are Z80 I/O space, not memory ([O1](https://wiki.jamtronix.com/dmx/hardware/index.md#O1)) |
| J4 | Entry points | reset `0x0000` (jumps to `0x001C`); interrupt `0x0038` (`RST 38`; mode 0 with the bus reading `0xFF`, or mode 1 after `0x008D`) jumps to the tempo tick at `0x1926`. The diagnostic EPROM, a separate 4 KB image, starts at `0x0100` |
| J5 | Where to start | the start-up chain `0x001C` → `0x003B` → `0x01C3`; the key scan at `0x0974`; the display messages from `0x1C2E` (SELECT SEQ, RECORD SEQ, the cassette messages). Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dmx/ghidra-labels.csv) |
| J6 | Traps | everything outside ROM and RAM is on `IN`/`OUT` ports, so mark the port numbers rather than memory; the banner at `0x0003`–`0x001B` is text, not code; addresses here are for 2.21, not 1.00 |

## Open questions

| ID | Question |
|---|---|
| Q1 | The version numbers of Revisions 3 and 4, and how they relate to 2.21 |
| Q2 | What changed in 2.21 (both 1.00 and 2.21 are read; not yet compared instruction by instruction) |
| Q3 | Where the expansion RAM is mapped, and whether the MIDI board adds its own program EPROM |
| Q4 | Whether 3 + 5 + 7 still shows the version on Revision 4 |
| Q5 | The Revision 4 image itself: without it the MIDI and SysEx byte formats can't be read from code |
| Q6 | What the diagnostic EPROM's BOTCH ART 1 and 2 do |
| Q7 | The sequence and song layout in RAM (only the tempo tick's counters are placed) |
