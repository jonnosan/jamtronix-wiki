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

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a resistor-capacitor circuit holds the Z80 in reset until the supplies settle; RAM can't be selected until the power-up circuit sees mains | documented |
| B2 | a RAM check runs at every power-on: bad data makes the DMX beep and show DATA MAY BE BAD, then a prompt to press both arrows to clear (Revision 4) | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| B3 | then a data check of every sequence and song; a bad one is offered for deletion with ERASE, any other key keeps it (Revision 4; also on leaving cassette mode) | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| B4 | the unit comes up in Select Sequence | documented |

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

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two program EPROMs; there is no loader. Oberheim sold update kits (ECO 308) | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| U2 | Revision 4 came with the MIDI / Memory Expansion hardware | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| U3 | sounds are changed by swapping a voice card's EPROM; 2732 and 2764 parts and their CMOS and EEPROM equivalents are used; replacement cards ([1554E](https://www.electrongate.com/dmxfiles/dmx1554e.html)) take a switchable pair of samples | documented; reported ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) |
| U4 | recovery: nothing is written to a chip, so a failed update is undone by refitting the old EPROMs (inferred) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The version numbers of Revisions 3 and 4, and how they relate to 2.21 |
| Q2 | What changed in 2.21 |
| Q3 | Where the expansion RAM is mapped, and whether the MIDI board adds its own program EPROM |
| Q4 | Whether 3 + 5 + 7 still shows the version on Revision 4 |
