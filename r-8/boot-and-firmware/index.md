# Roland R-8, R-8M and R-8 MkII: boot and firmware

## Firmware images

Each model's program is on one 128 KB EPROM (27C010) (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)).
None was read for this page, and none is linked: Roland did not issue them as downloads.

| ID | Model | Version | Date | What changed | Tag |
|---|---|---|---|---|---|
| V1 | R-8 | 2.02 | not found | the newest R-8 build MAME names; what it changed is not documented anywhere found | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| V2 | R-8M | 1.04 | not found | not described | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| V3 | R-8 MkII | 1.0.3 | not found | not described | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |

Earlier versions of each are not listed anywhere found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit comes up in one of the main modes with the battery RAM's contents | documented |
| B2 | an SN-R8 card in a slot is checked at power-on or insertion (the R-8M shows "Checking Card" and takes no SysEx meanwhile) | documented |

### Power-on keys

| ID | Model | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|---|
| K1 | R-8, R-8 MkII | **PAGE + SELECT** | an initialise page; ENTER, then ENTER again at "Are you sure?", restores all data; demo songs, preset copies in user patterns 00–31 and feel patches are set | everything | documented ([R-8 owner's manual](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf), [R-8 MkII owner's manual](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf)) |
| K2 | R-8M | **CURSOR ▶ + ENTER** | "INITIALIZE", then ENTER twice restores the factory settings; EXIT leaves without | everything | documented ([R-8M owner's manual](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf)) |
| K3 | R-8 MkII | keys not legible in the copy found | the service test mode (below) | user data, on entry | reported ([R-8 MkII service notes, Jan 1993, p. 10](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html?page=10)) |

### The R-8 MkII test mode

From the R-8 MkII service notes, first edition, January 1993, as rendered on
[ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html) (reported; the text there is an OCR with
several key names missing). On entry the two-colour LED lights orange; a pass shows "OK!!" with the LED green, a fail
"No Good" with it red. Roland warns that a fault the program can't see may still pass. Leaving: the exit key, "Are you
sure?", the key again, "Completed", and back to normal running.

| ID | Test | What it does | Tag |
|---|---|---|---|
| T1 | 1, MIDI | a loop through MIDI OUT and IN; a note sounds | reported |
| T2 | 2, keys and footswitch | each button in turn sounds the rim shot and shows its name; then the footswitch | reported |
| T3 | 3, pads | each pad shows its pressure and number; fails if one is missed or two are hit together | reported |
| T4 | 4, RAM and RAM card | the two RAMs (ICs 10 and 81) and a card with protect off | reported |
| T5 | DAC bits | four keys play a soft tom, so distortion shows a missing or bridged data line to the PCM54 | reported |
| T6 | 5, volume pedal | an EV-5 or EV-10 in VALUE must reach 0 and 240 | reported |
| T7 | 6, 7, tape sync in and out | the LED follows incoming sync; sync goes out at a set tempo | reported |
| T8 | 8, output routing | a sine to MULTI OUT 1–8 from pads 1–8, to the stereo outputs with pan from pads 9–16 | reported |
| T9 | 9, op-amp offset | trim VR4 with the CPU board open | reported |
| T10 | 10, sound ROM and card | checks the internal ROMs (ICs 30, 31, 82) and an SN-R8-03 card | reported |
| T11 | program version | the LCD shows the program ROM's (IC9) version | reported |
| T12 | DAC MSB trim | VR5, two levels, LED green then red | reported |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | there is no loader: the program is one 27C010 EPROM, so it changes by swapping the chip | inferred from the ROM name in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) |
| U2 | a socketed EPROM can be refitted, so a bad update is undone by refitting the old chip | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The R-8 MkII test mode's entry keys, and whether the R-8 and R-8M have one (the R-8's own service notes were not read) |
| Q2 | How an R-8 or R-8M shows its program version |
| Q3 | Earlier program versions and what each changed |
