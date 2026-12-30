# MFB Tanzbär (mk1): documented MIDI implementation

What MFB documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI chapter (p. 24–25), the setup functions (p. 28–29) and the MIDI implementation chart (p. 30) of the
[Tanzbär user manual](https://r2.gear4music.com/media/21/210442/download_210442.pdf) (EN, file dated Sep 2013). The
chart's text layer is scrambled; it was read from the page image. Details in [sources.md](https://wiki.jamtronix.com/tanzbar/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In 1 (notes, CCs: keyboards and pads), MIDI In 2 (clock only), MIDI Out (the notes of all tracks) | documented |
| N2 | Note channels | fixed: track CV1 (lead) sends and receives on channel 1, CV2/3 (bass) on 2, every drum track on 3 | documented |
| N3 | Drum note learn | Setup 1 learns a note and a channel (3–16) for each drum instrument in turn, starting at BD1; Select stores the result, Shift keeps it until power-off only | documented |
| N4 | CC channel | every controller is received on channel 10, whatever the note channels | documented |
| N5 | CCs on In 2 | not received: CCs come in at MIDI In 1 only | reported ([Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar)) |
| N6 | SysEx | a bank dump only; maker ID and frame not given in the manual | documented |
| N7 | Note output | switched on and off for all tracks together in the setup menu (step 8) | documented |

## Messages

### Transmitted

| ID | Message | Function | Tag |
|---|---|---|---|
| T1 | Note on/off, channel 1 | track CV1's notes, 36–72 | documented |
| T2 | Note on/off, channel 2 | track CV2/3's notes, 36–72, with velocity | documented |
| T3 | Note on/off, channel 3 | each drum step, when note output is on (setup 8) | documented |
| T4 | Clock `F8` | always sent; no setting | documented |
| T5 | SysEx bank dump | the current bank's 16 patterns, on Shift + Dump (step 9); 114,848 bytes in all | documented |

### Received

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Note on, channel 3 (or the learned channel) | plays the drum with that note; velocity sets its level. Works as a sound module in Manual Trigger mode; with Roll Record on, incoming notes are recorded | documented |
| R2 | Note on, channels 1 and 2 | the note tracks' voices | documented |
| R3 | Control change, channel 10 | the sound parameters, track delays and set select (table below) | documented |
| R4 | Clock, start, stop | always received, at MIDI In 2; the Play key still starts and stops the unit while it follows, at the next bar | documented |
| R5 | SysEx bank dump | always accepted, with no function to arm it: it **overwrites the current pattern bank**. On an error every step light flashes red | documented |

### Drum notes

All rows: documented (manual p. 30), unless a row says otherwise.

| ID | Note | Instrument |
|---|---|---|
| D1 | 36 | BD1, bass drum 1 |
| D2 | 37 | BD2, bass drum 2 |
| D3 | 38 | SD, snare |
| D4 | 39 | RS, rim shot |
| D5 | 40 | CY, cymbal |
| D6 | 41 | OH, open hi-hat |
| D7 | 42 | HH, closed hi-hat |
| D8 | 43 | CL, claves |
| D9 | 44 | CP, claps |
| D10 | 45 | LTC, low tom/conga |
| D11 | 46 | MTC, mid tom/conga |
| D12 | 47 | HTC, high tom/conga |
| D13 | 48 | CB, cowbell |
| D14 | 49 | MA, maracas |

The two note tracks play notes 36–72 on their own channels (documented).

### Control changes (channel 10)

All rows: documented (manual p. 30), each 0–127 unless a row says otherwise.

| ID | Instrument | Parameter: CC |
|---|---|---|
| CC1 | BD1 | attack 2, decay 64, pitch 65, tune 3, noise 4, filter 5, distortion 6, trigger (attack transient) 66 |
| CC2 | BD2 | decay 8, tune 9, tone 10 |
| CC3 | SD | tune 11, detune 12, snappy 13, snappy decay 67, tone 14, tone decay 68, pitch 69 |
| CC4 | RS | tune 88 |
| CC5 | CY | decay 70, tone 15, tune 71 |
| CC6 | OH, HH | OH decay 72; HH tune 73, HH decay 74 |
| CC7 | CL | tune 16, decay 17 |
| CC8 | CP | decay 75, filter 18, attack 76, trigger 77 |
| CC9 | HTC | tune 19, decay 20, noise on/off 78, tom/conga 79 |
| CC10 | MTC | tune 21, decay 22, noise on/off 80, tom/conga 81 |
| CC11 | LTC | tune 23, decay 24, noise on/off 82, tom/conga 83 |
| CC12 | Toms | noise level 84 (all three) |
| CC13 | CB, MA | CB tune 85, CB decay 86; MA decay 87 |
| CC14 | Set select | CC 0, values 0–2 (sets A to C) |
| CC15 | Track delay | 89 CV1, 90 CV2/3, 91 BD1, 92 BD2, 93 SD, 94 RS, 95 CY, 96 OH, 97 HH, 98 CL, 99 CP, 100 LTC, 101 MTC, 102 HTC, 103 CB, 104 MA: shifts a whole track by fractions of a tick |

## Where the unit differs from the documents

Nothing was tried on a unit. From reading the documents side by side:

| ID | Point | Tag |
|---|---|---|
| X1 | Clock is always sent and received, with no switch, so a Tanzbär on a shared MIDI line always adds its clock to MIDI Out | documented; consequence inferred |
| X2 | The manual does not say whether the bank dump is one message or many, nor which maker ID it carries | documented (absence) |
