# Doepfer Regelwerk: boot and firmware

## Firmware images

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | The program | one EPROM in a socket on the main board, the board carrying the MIDI and sync sockets | documented |
| V2 | Doepfer's files | `v170.zip` (for the 27C512) and `v171.zip` (for the 27C010) on the [download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm); each holds a plain binary, named `REGEL.1XX` after the version, to burn straight into the chip | documented ([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm), [update page](https://doepfer.de/pub/epromupdate.htm)) |
| V3 | Boards | first main board, to autumn 1998: 27C512, last own version V1.50; second board, from autumn (shipped from the end of) 1998: 27C010, first version V1.60 | documented |

Both were read for these pages ([R1, R2](https://wiki.jamtronix.com/regelwerk/sources/index.md#firmware-builds-read)): plain 8051 code from address 0, not wrapped in SysEx (code). V1.71 is twice V1.70's size; very probably the 27C010's second 64 KB is a second bank (inferred), and the two were not compared.

### Versions

All dates as Doepfer gives them. Doepfer's page lists the changes; they are restated here.

| ID | Version | Date | Board | What changed | Tag |
|---|---|---|---|---|---|
| W1 | V1.0x | before May 1998 | first | the first shipped software; the manual still names V1.0 behaviour in places | documented (the version named in the manual) |
| W2 | V1.10 | 11 May 1998 | first | external sync: a slave no longer runs at half tempo, and the clock output under MIDI clock sync no longer drops out; faders 9–24 in sequencer mode are now independent of their fader-mode function, and changes made to them there show when going back to fader mode | documented |
| W3 | V1.20 | 22 May 1998 | first | key on/off events no longer tied to mute: the switch mode now offers momentary and toggle with or without fader mute (`Mom&Mute`, `Tog&Mute`, `Moment.`, `Toggle`) | documented |
| W4 | V1.30 | 8 Jul 1998 | first | the String Edit strings for preset, START, STOP, CONT, FORW and REW can be edited; learn mode works more than once (its pointer is reset when the learn mode is chosen or OK pressed) | documented |
| W5 | V1.40 | 14 Jul 1998 | first | a preset received by SysEx shows its own number, not 64 more; getting an empty preset clears the old strings | documented |
| W6 | V1.50 | 24 Jul 1998 | first | catch and relative modes keep working after a preset is recalled | documented |
| W7 | V1.60 | — | second | the same as V1.50, renumbered for the 27C010 board | documented |
| W8 | V1.70 / V1.71 | 30 Jul 1999 | first / second | the same code on both. Slave faders keep their state through store and recall; relative mode works with a negative offset; timing jitter of the running sequencer while faders move is gone; key on/off events can send the slider value; two-byte events go out as two bytes; the pattern tempo follows a newly recalled preset. Stray characters left on the display stay (no memory left to fix it): FADER MODE redraws it | documented |

The manual's PDF edition (13 Oct 2000) calls itself user manual V1.0 for Regelwerk software V1.2 (documented); no later
version than V1.70/V1.71 is listed. Doepfer planned a paid V2 on the larger board (documented: [mailing-list summary](https://doepfer.de/faq/rw_faq.htm)); no sign that it was released was found.

## Interesting strings

From V1.70 ([R1](https://wiki.jamtronix.com/regelwerk/sources/index.md#R1)); curated, not every string. Addresses are the image's own (it runs at 0, as in
[J3](#J3)). Screen texts are 16-character display lines, each ended by a zero byte; `___` marks where a number is
written in.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x0100 | credit, version, date | REGELWERK ** VERSION 1.70 * VOM 30.07.99 ** PROGRAMMED BY DIPL.ING.CHRISTIAN ASSALL ** FOR DOEPFER MUSIKELEKTRONIK (C)1997 | the banner near the start of the image: version, build date (30 Jul 1999), programmer and copyright |
| X2 | 0xF547, 0xF569 | version, date | REGELWERK  V1.70, DOEPFER(c)300799 | the two start-up lines ([B2](#B2)) |
| X3 | 0xF558 | test mode | REGELWERK -TEST | the test mode's title ([B6](#B6)); its entry not found |
| X4 | 0xF6EC | test mode | NoteNr(___):___, Veloc.(___):___, TASTER-___LOS | screens next to the test title; `TASTER … LOS` is German for "key … released", very probably a key check (inferred) |
| X5 | 0xFF29 | menu | INITMENUE! <OK>, FORMAT PRESETRAM, Format total Ram, Format RAM:___ | the power-on format screens ([K1](#K1)) |
| X6 | 0xF763 | errors | MidiReceiveError, >  SysEx-Dump  <, Sorry !!TO BIG!!, !!! RAM FULL !!! | dump receive messages ([midi-documented D5, D6](https://wiki.jamtronix.com/regelwerk/midi-documented/index.md#D5)) |
| X7 | 0xF57A | parameters | MidiEvent, MidiChannel, LowerVal., UpperValue, Threshold, Actmode … Slave/Master, MuteValue, DemuteValue, StepTim, GateTim | the fader and sequencer edit lines |
| X8 | 0xFA38 | parameters | FaderEvt KeyOnEvt KeyOfEvt FaderStr KeyOnStr KeyOfStr | the kinds of event or string an assignment can hold (8-character names) |
| X9 | 0xFAEA | parameters | NoteOf NoteEv PolAft Contrl PrgChn MonAft PitBen String | the MIDI event types (6-character names) |
| X10 | 0xFC8F | menu | Immediat, Relative, Catch | the fader actuation modes ([file-formats P6](https://wiki.jamtronix.com/regelwerk/file-formats/index.md#P6)) |
| X11 | 0xFD73 | menu | Intern, Ext.Mcl1, Ext.Mcl2, ExtDinSync | the sync sources |
| X12 | 0xF8C6 | status | not implemented! | shown for a function that was never written (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Power is applied by plugging in the supply; there is no switch | documented |
| B2 | The display shows `REGELWERK V x.xx` over `DOEPFER (c)` and a date written day, month, year (the manual's example `210397` is the Schaltwerk's) | documented |
| B3 | Preset 1 and pattern 1 are loaded; a corrupt preset 1 can crash the unit at start | documented |
| B4 | The unit comes up in fader mode | reported ([Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| B5 | Sync settings start at their defaults (internal, real-time out on both outputs) | documented |
| B6 | The code holds a test mode, named `REGELWERK -TEST`; no document mentions it, and its entry was not traced | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | START held at power-on | `INIT MENUE! <OK>` / `FORMAT PRESET RAM`; OK (its LED does not blink here) formats the whole memory, `Format total RAM`, `Init Ram 1-128`, then the unit starts as usual | all presets, patterns, strings and snapshots | documented |

No other power-on key is documented; the code's test mode ([B6](#B6)) is very probably entered at power-on too (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Before anything, dump every preset and pattern by SysEx: the memory may be damaged during the swap | documented |
| U2 | Burn the binary into a new 27C512 or 27C010 (whichever the board takes); Doepfer advises keeping the original chip untouched, so there is still a working one if the burn fails | documented |
| U3 | Unplug the supply, open the case, find the EPROM on the main board, note its notch, lever it out evenly from both ends, straighten the new chip's pins and press it in the same way round; a reversed chip is destroyed at switch-on | documented |
| U4 | Check no cable came loose, close the case, then power on | documented |
| U5 | Alternatively Doepfer or a distributor supplies a programmed EPROM; for bug fixes Doepfer reprogrammed a sent-in chip free of charge (the German page asks for DM 20 in cash) | documented |
| U6 | No update over MIDI on either board | documented ([mailing-list summary](https://doepfer.de/faq/rw_faq.htm)) |
| U7 | Recovery from a bad chip: refit the old EPROM (inferred from U2); from corrupt memory: START at power-on (K1) | inferred; documented |

## Ghidra quick start

For your own session on Doepfer's V1.70 file ([R1](https://wiki.jamtronix.com/regelwerk/sources/index.md#R1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/regelwerk/ghidra-labels.csv),
a first-pass file naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `regel.170` from Doepfer's V1.70 zip, 65,388 bytes, a plain image; hash in [sources.md](https://wiki.jamtronix.com/regelwerk/sources/index.md#R1) | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000` up, the image; the external data space for RAM and I/O as the code uses it (not mapped here) | code |
| J4 | Entry points | reset at `0x0000` (`LJMP 0x01A0`); the 8051's interrupt vectors: timer 0 `0x000B`, timer 1 `0x001B`, serial (MIDI) `0x0023` | code |
| J5 | Where to start | the SysEx matcher `0xBDF7` and its header template `0xBDEF`; the dump builder near `0x073E` | code |
| J6 | Traps | the V1.71 file is twice the size, very probably two banks: start with V1.70 | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which 8051 part runs the program (an 8051 family CPU: code), and how the second board's 27C010 is banked |
| Q2 | How the user memory is kept at power-off (battery-backed RAM, EEPROM) |
| Q3 | The exact differences between the V1.70 and V1.71 binaries beyond the chip size |
| Q4 | What V1.0x was, and whether any copy of it or of V1.10 to V1.60 survives |
| Q5 | How the code's test mode is entered, and what it offers |
