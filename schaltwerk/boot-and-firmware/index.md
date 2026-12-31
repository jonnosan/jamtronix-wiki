# Doepfer Schaltwerk: boot and firmware

## Firmware images

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | The program | one EPROM in a socket, with a sticker giving the version | documented |
| V2 | Doepfer's files | `v110.zip`, `v120.zip`, `v130.zip`, `v131.zip` on the [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm), one binary each to burn into the chip | documented |
| V3 | Boards | first main board, to autumn 1998: 27C512 (V1.10, V1.30); second board: 27C010 (V1.20, V1.31) | documented |

V1.10 and V1.30 were read for these pages ([R1, R2](https://wiki.jamtronix.com/schaltwerk/sources/index.md#firmware-builds-read)): plain 8051 code from address 0 (code). The download page describes the boards as the Regelwerk's in places;
the dates and chip types are the Schaltwerk's own (documented).

### Versions

| ID | Version | Date | Board | What changed | Tag |
|---|---|---|---|---|---|
| W1 | V1.0 | before April 1997 | first | the first software: no per-track program change, the hold controllers fixed at 64 and 66, Store not first in the Pattern Tools menu | documented (the manual's notes on 1.0) |
| W2 | V1.10 | 3 Apr 1997 | first (27C512) | a program change per track, sent when its pattern is selected; free choice of the arpeggio and chord hold controllers; Store first in Pattern Tools. Owners updating from 1.0 should check every track's program change is off | documented ([manual](https://doepfer.de/pdf/sw_man.pdf), which calls the version 1.1; [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)); that the manual's 1.1 is V1.10 inferred |
| W3 | V1.11 | — | — | named once on the download page beside V1.10, as the base of V1.30; nothing else is said of it | documented (named only) |
| W4 | V1.20 | 1 Dec 1998 | second (27C010) | identical to V1.10, for the larger chip | documented |
| W5 | V1.30 / V1.31 | summer 2000 | first / second | the same code on both. The V1.30 file carries its own date, 26 Jul 1999 (`DOEPFER(c)260799`), and also holds a `SCHALTWERK V1.22` string (code). External sync: a slave no longer runs at half tempo, and the clock output no longer drops out under MIDI clock sync. Needed only for DIN-sync use; nothing else changed, Doepfer says, though it does not rule out side effects | documented |

The V1.30 text on the download page is the same as the Regelwerk's V1.10 entry (documented: compare the
[Regelwerk download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)), so the sync code is probably shared (inferred).

## Interesting strings

From V1.30 ([R2](https://wiki.jamtronix.com/schaltwerk/sources/index.md#R2)); curated, not every string. Addresses are the image's own (it runs from 0, [J2](#J2)).
The display texts are 16-character fields, one per display line, with `___` where a value is filled in; they are
reached through pointer tables ([J6](#J6)). The page's other table already uses W, so rows here are X.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x0100 | credit, version, date | SCHALTWERK ** VERSION 1.30 ** VOM 26.07.99 ** PROGRAMMED BY DIPL.ING.CHRISTIAN ASSALL ** FOR DOEPFER MUSIKELEKTRONIK (C)1996 | the banner: version, date ("vom" is German for "of"), programmer and maker ([J1](#J1)) |
| X2 | 0xD6F1 | version | SCHALTWERK V1.22, DOEPFER(c)260799 | very likely the start-up screen's two lines ([B2](#B2); inferred); the version reads 1.22 although the file is V1.30 ([W5](#W5)) |
| X3 | 0xD704 | test mode | SCHALTWERK-TEST | the test mode's title ([B5](#B5)); entry not found |
| X4 | 0xE4CB | test mode | TASTER-___GEDRKT, taster-___prellt | German for "key ___ pressed" and "key ___ bounces": very likely the test mode's key check (inferred; entry not found) |
| X5 | 0xE50F | menu | INITMENUE! <OK>, FORMAT PRESETRAM, Format total Ram, Init Part:___, Init Song:___ | the power-on init menu ([K1](#K1)) |
| X6 | 0xD772 | parameters | MidiEvent, MidiChannel, EndStep, StartStep, EventNr, MainVel, StepTim, GateTim, DelayTi, MastClk(bpm) … Panorama | the edit parameters |
| X7 | 0xD8D7 | menu | Arpeggiator, Record-Step, Overdub-Rec, Transpose, Chord-Trig. | what a track does with MIDI input |
| X8 | 0xD9BF | menu | Midi-Assign-Menu, PatternChan, SongChannel, -->PrgChange, ArpHoldCtrl, ChordHoldCtr | the MIDI assignment menu: the program-change table and the hold controllers ([W2](#W2)) |
| X9 | 0xDA47 | status | not implemented!, SysEx Track=  NO | a menu item without code; a track SysEx transfer's result reads NO where pattern and song read OK (inferred: tracks are not sent alone) |
| X10 | 0xE36E | parameters | Intern, Ext.Mcl1, Ext.Mcl2, ExtDinSync, Start; Cont, Start=Cont, no Mcl-Out, Mcl1 & Mcl2 | the sync choices: internal, MIDI clock from IN 1 or 2, DIN sync, and the clock outputs |
| X11 | 0xE0FB | parameters | Up 1 Oct. … Down-5 Oct. … Alt. 1 Oct. … Pend.5 Oct. | the arpeggiator's octave modes |
| X12 | 0xD726 | errors | MidiReceiveError, >  SysEx-Dump  < | a MIDI receive error, and the dump in progress |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The 230 V version starts at its mains switch; the export version as soon as its supply is plugged in | documented |
| B2 | The display shows `SCHALTWERK VX.XX` over `DOEPFER(c)` and the release date, day, month, year (example `210397`) | documented |
| B3 | Pattern 1 is loaded into the edit buffer, with its LED lit; the step LEDs blink slowly at step 1 | documented |
| B4 | Song mode is off; sync settings are at their defaults | documented |
| B5 | The code holds a test mode, named `SCHALTWERK-TEST`; no document mentions it, and its entry was not traced | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | START held at power-on | `Init Menu! <OK>` / `FormatPresetRAM`; OK (its LED does not blink here) shows `Format total RAM`, then `Init Part:1-128` and `Init Song:1-16`, and the unit starts as at power-on | all patterns and songs | documented |

No other power-on key is documented; the code's test mode ([B5](#B5)) is very probably entered at power-on too (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Get the new EPROM: burn Doepfer's file into a 27C512 or 27C010 to match the board, or ask a dealer | documented |
| U2 | Save the patterns and songs by SysEx first | documented ([update page](https://doepfer.de/pub/epromupdate.htm), written for the Regelwerk) |
| U3 | Disconnect the supply, open the case, note the notch, lift the chip evenly from both ends, straighten the new chip's pins, press it in the same way round; a reversed chip is destroyed and can damage the board | documented |
| U4 | Close the case before powering on | documented ([update page](https://doepfer.de/pub/epromupdate.htm)) |
| U5 | When the front panel gains labels for new functions, the update comes with stickers for the free places | documented |
| U6 | Recovery: refit the old EPROM (inferred); for corrupt memory, START at power-on (K1) | inferred; documented |

## Ghidra quick start

For your own session on your own copy of V1.30 ([R2](https://wiki.jamtronix.com/schaltwerk/sources/index.md#firmware-builds-read)); we publish no image. The
labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/schaltwerk/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). V1.10 is a separate build (Q4): these
addresses are V1.30's only.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `schalt.130` as Doepfer publishes it: 58,723 bytes, SHA-256 `5af559f102db856446c1871b6b352a8825b79d2eb9080efba9b4d586b2ea2868`; its banner at `0x0100` reads `SCHALTWERK VERSION 1.30` with the date 26.07.99 | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader, base 0 | code |
| J3 | Memory blocks | CODE `0x0000`–`0xE562`, the image; external data memory (`EXTMEM`) holds the MIDI receive ring at `0x2000`–`0x5BC0` and the parameters (near `0x0928`) | code |
| J4 | Entry points | reset `0x0000` jumps to `main` at `0x01A0`; the interrupt vectors at `0x0003`–`0x002B` each jump on: serial (MIDI in) to `0x7CA5`, timer 0 `0xCE28`, timer 1 `0x022B`, timer 2 `0xCE97`, external 0 `0x0234`, external 1 `0x0237` | code |
| J5 | Where to start | the MIDI receive interrupt `0x7CA5`, which handles real-time bytes itself (clock `0xCC4A`, start `0xCC53`, continue `0xCC5C`, stop `0xCC65`: the sync path V1.30 changed, W5) and queues the rest at `0x7F53`; the SysEx handler, very probably `0x857A`, which gates on the maker byte `20` ([N1](https://wiki.jamtronix.com/schaltwerk/midi-documented/index.md#N1)); the test-mode banner `SCHALTWERK-TEST` at `0xD704` ([B5](#B5)) and the INIT menu texts from `0xE50F` | code; inferred (the SysEx handler) |
| J6 | Traps | texts are reached through pointer tables, not loaded by address, so search the table for a text's address, not the code; the test mode's entry and the exact dump and request commands are not traced yet; V1.30 also holds a `SCHALTWERK V1.22` string at `0xD6F1` beside its 1.30 banner | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which 8051 part runs the program (an 8051 family CPU, laid out as the Regelwerk's: code) |
| Q2 | How the patterns and songs are kept at power-off |
| Q3 | Whether V1.11 was a release, and whether V1.0 survives |
| Q4 | V1.10's matching real-time handlers: V1.30's are found by function ([J5](#ghidra-quick-start)), but the two builds differ in 77% of their bytes |
| Q5 | How the code's test mode is entered, and what it offers |
