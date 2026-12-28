# Roland TR-626 and TR-505: boot and firmware

## Firmware images

Both programs are inside the CPU. None was read for this page. The TR-505's is listed as not dumped by
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) (reported), but an archive of EPROM
images lists a file named as TR-505 firmware beside its sound ROM; what it holds was not checked (reported). None is
known for the TR-626.

| ID | Model | CPU part | Units | Program | Tag |
|---|---|---|---|---|---|
| V1 | TR-505 | HD6301Y0A51P (mask ROM) | serial 630100–690699 | version 1.0 | documented ([TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)); part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| V2 | TR-505 | HD6301Y0A99P (mask ROM) | serial 690700 on | version 1.1; its test program sounds the rim shot on each key in test 1 and writes a 1,200 Hz tape test tone where 1.0 writes 2,400 Hz | documented; part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| V3 | TR-626 | HD63701Y0P, Roland 15179270 (one-time PROM) | up to serial 800199 | the first program | documented ([TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)) |
| V4 | TR-626 | HD63701Y0P, Roland 15179268 (one-time PROM) | 820200–823199 | less flicker in the tempo display; SysEx send and receive; Song Position sent when a bar is chosen from the main keys | documented |
| V5 | TR-626 | HD6301Y0D09P, Roland 15179271 (mask ROM) | 823200 on | the same program as 15179268; the only replacement part Roland supplies, compatible with the earlier ones | documented |

No version numbers are given for the TR-626 programs, and the notes don't say how a unit shows which it has
(documented).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset IC (M51958AL) holds the CPU in reset until the supply is up | documented |
| B2 | memory is kept by batteries: the owner's manuals say the AA cells must stay in even on an adaptor; the TR-626 parts list also has a 3 V lithium cell, and [Polynominal](https://www.polynominal.com/roland-tr626/) reports a soldered CR2032 | documented; reported |
| B3 | the unit comes up in one of its five modes; the manuals start their examples from Track Play | inferred |

### Power-on keys

| ID | Model | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|---|
| K1 | both | **MODE + PATTERN GROUP A** | initialises everything to the factory state; needed after the first batteries go in | all patterns, tracks and settings | documented ([TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf), [TR-505 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-505_OM.pdf)) |
| K2 | TR-626 | **LEVEL** | returns every voice's level and pitch to the factory values | level and pitch settings | documented ([TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf)) |
| K3 | TR-626 | TRACK 1 + MODE | given as the factory reset by [Polynominal](https://www.polynominal.com/roland-tr626/); the manual gives K1 | not stated | reported |
| K4 | TR-505 | **CLEAR + INST/METRO** | the service test mode (below) | test 3 erases RAM | documented ([TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)) |

### The TR-505 test mode

The LCD shows the test program's version on entry. A main key 1–10 starts a test; tests 1, 3, 4, 6 and 7 end with
a pass or fail display. Roland says to save the user data to tape first and run the tests in order (documented:
[TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)).

| ID | Key | Test | What it does | Tag |
|---|---|---|---|---|
| T1 | 1 | switches | press each of the 31 panel buttons; a mark shows each one (1.1 also sounds the rim shot); can't be left before the last | documented |
| T2 | 2 | LCD | all segments, then half, repeating | documented |
| T3 | 3 | RAM | writes, reads back and checks the battery RAM; **erases the user data** | documented |
| T4 | 4 | MIDI | with a cable from MIDI OUT to MIDI IN, compares what comes back | documented |
| T5 | 5 | tape save | a square wave on the tape output: 2,400 Hz (1.0) or 1,200 Hz (1.1) | documented |
| T6 | 6 | tape load | shows whether a 2,400 Hz test signal is arriving | documented |
| T7 | 7 | START/STOP jack | a plug in the jack pulls CPU port 26 up | documented |
| T8 | 8 | factory preset | after tests 1–7 pass, copies the factory patterns from the CPU's ROM into RAM | documented |
| T9 | 9 | tempo | shows the TEMPO knob's value | documented |
| T10 | 10 | level DAC | a staircase on the level DAC's output, for a scope | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | there is no loader: the program changes only with the CPU. Roland's service part for every TR-626 is the mask-ROM CPU 15179271 | documented ([TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)) |
| U2 | a TR-626 with the first CPU gains SysEx by fitting 15179271; Roland says the newer part is upward compatible | documented |
| U3 | the sounds change only with the sound ROM; [HKA Design](https://hkadesign.org.uk/tr626expansion.html) sells boards with switchable banks for both models | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the TR-626 has a test mode, and its keys (the TR-505's are CLEAR + INST/METRO) |
| Q2 | How to tell a TR-626's CPU program from the panel, short of opening it or trying a SysEx transfer |
| Q3 | Which of K1 and K3 the TR-626 obeys, or both |
| Q4 | Whether the TR-626 keeps memory from the lithium cell, the AA cells, or either |
