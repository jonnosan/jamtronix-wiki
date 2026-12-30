# Roland Juno-106: documented MIDI implementation

What Roland documents, restated in our own words. Rows say where the unit was found to differ.

## Sources

The MIDI implementation and chart at the back of the Juno-106 owner's manual (PDF pages 34 and 35), and the same
implementation in the service notes (first edition, 31 Jul 1984); details in [sources.md](https://wiki.jamtronix.com/juno-106/sources/index.md). The manual is
a scan without text; our reading is from an OCR checked against the page images.

## Conventions

All rows: documented (owner's manual, MIDI implementation), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| N1 | Channel | one channel, 1–16, for both sending and receiving; set with MIDI CH held and a BANK (1–8) or PATCH NUMBER (9–16) button; 1 at power-on |
| N2 | MIDI function switch (rear panel) | **I**: keys, hold and mode messages; **II**: adds program change, bender and modulation; **III**: adds the SysEx messages. Each position is a superset of the one before |
| N3 | Mode at power-on | receives OMNI ON, POLY; sends OMNI OFF and POLY ON on channel 1 at power-on and whenever the channel is set |
| N4 | SysEx header | `F0 41 tt 0n …`: Roland's ID `41`, a function type `tt` (`30`, `31` or `32`) where later Roland SysEx has an operation code, then the channel `0n` (n = channel − 1). No model ID, no checksum |
| N5 | Values | 7-bit, 0–127, one byte a parameter; two of the 18 parameters are bit fields for the panel switches ([B1](#B1)–[B9](#B9)) |
| N6 | Note range | sends notes 24–108, the keyboard's five octaves moved by up to an octave with the transpose; receives 0–127 and folds notes outside its seven octaves into range. The transpose does not act on notes received |
| N7 | MIDI THRU | a THRU jack copies MIDI IN; MIDI IN is not merged to MIDI OUT |

## Messages

### Channel messages

All rows: documented (owner's manual, MIDI implementation), unless a row says otherwise.

| ID | Message | Function | Sent | Received |
|---|---|---|---|---|
| M1 | `9n kk 40` | note on, velocity fixed at 64 | function I and up | velocity ignored |
| M2 | `9n kk 00`, `8n kk vv` | note off | sent as note on with velocity 0 | both, velocity ignored |
| M3 | `Bn 40 7F` / `Bn 40 00` | hold on / off, from the rear-panel pedal jack | yes | any value 1–127 is on |
| M4 | `Bn 7B 00` | All Notes Off | when all notes are released | yes; `7C`–`7F` also act as All Notes Off |
| M5 | `Bn 7C 00`, `Bn 7D 00` | OMNI OFF, OMNI ON | OMNI OFF at power-on and channel change | yes |
| M6 | `Bn 7E mm` | MONO ON | no | taken only as its OMNI effect: the unit stays polyphonic (with M ≠ 1 it sets OMNI ON) |
| M7 | `Bn 7F 00` | POLY ON | at power-on and channel change | yes |
| M8 | `Cn pp` | program change: 0–63 group A 11–88, 64–127 group B 11–88 | function II only (not in III) | functions II and III |
| M9 | `En ll mm` | pitch bend from the lever | functions II and III | functions II and III; the low 6 bits are ignored |
| M10 | `Bn 01 7F` / `Bn 01 00` | modulation from pushing the lever (LFO on or off) | functions II and III, only these two values | functions II and III, 0–127 |
| M11 | — | no aftertouch, clock, song position, song select, local control or active sensing in either direction | — | — |

The bend and modulation depth on the receiving unit is set by its own BEND SENS and LFO controls.

### SysEx

All rows: documented (owner's manual, MIDI implementation, section 3), unless a row says otherwise. Sent and received
only with the function switch on III.

| ID | Message | Function | When it is sent |
|---|---|---|---|
| X1 | `F0 41 30 0n pp v0 … v17 F7` | **patch**: the program number `pp` (0–127) and the 18 parameter values (24 bytes in all) | when the group, bank or patch is changed |
| X2 | `F0 41 31 0n 00 v0 … v17 F7` | **manual**: `00` in place of a program number, then the 18 values of the panel | when MANUAL is pressed |
| X3 | `F0 41 32 0n pp vv F7` | **one parameter**: number `pp` 0–17 ([P1](#P1)–[P18](#P18)), value `vv` | when a slider or switch under the red line is moved |

The manual's examples: a patch message on channel 1 for program `00`, a manual message, and `F0 41 32 00 03 04 F7`
(DCO PWM to 4). A unit receiving X1 or X2 takes the sound but keeps its own patch number; its display shows the edit
dots (documented: owner's manual, page 28). That the 18 values run in parameter order 0–17 is inferred: the count
matches and the manual's examples fit.

### Parameter numbers

All rows: documented (owner's manual, parameter number table), unless a row says otherwise. Sliders send 0–127.

| ID | Number | Parameter |
|---|---|---|
| P1 | `00` | LFO rate |
| P2 | `01` | LFO delay time |
| P3 | `02` | DCO LFO (vibrato depth) |
| P4 | `03` | DCO PWM |
| P5 | `04` | noise level |
| P6 | `05` | VCF cutoff frequency |
| P7 | `06` | VCF resonance |
| P8 | `07` | VCF envelope depth |
| P9 | `08` | VCF LFO depth |
| P10 | `09` | VCF keyboard follow |
| P11 | `0A` | VCA level |
| P12 | `0B` | envelope attack |
| P13 | `0C` | envelope decay |
| P14 | `0D` | envelope sustain |
| P15 | `0E` | envelope release |
| P16 | `0F` | sub oscillator level |
| P17 | `10` | switches 1 ([B1](#B1)–[B5](#B5)) |
| P18 | `11` | switches 2 ([B6](#B6)–[B9](#B9)); bits 5 and 6 are 0 |

### Switch bits

All rows: documented (owner's manual, parameter number table), unless a row says otherwise.

| ID | Parameter | Bits | Meaning |
|---|---|---|---|
| B1 | `10` | 0–2 | DCO range: `001` 16', `010` 8', `100` 4' |
| B2 | `10` | 3 | pulse wave on (1) or off |
| B3 | `10` | 4 | sawtooth on (1) or off |
| B4 | `10` | 5 | chorus off (1) or on (0) |
| B5 | `10` | 6 | chorus I (1) or II (0) |
| B6 | `11` | 0 | PWM source: manual (1) or LFO (0) |
| B7 | `11` | 1 | VCF envelope polarity: inverted (1) or normal (0) |
| B8 | `11` | 2 | VCA control: gate (1) or envelope (0) |
| B9 | `11` | 3–4 | HPF: `11` position 0, `10` position 1, `01` position 2, `00` position 3 (the bits count down as the switch goes up) |

## Where the unit differs from the documents

| ID | Behaviour | Tag |
|---|---|---|
| W1 | Changing patch sends two patch messages back to back: first the patch being left, then the new one | reported ([williamweston/jamrouter](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt)) |
| W2 | The note-off of the last key still held is sent as All Notes Off; keys released together can end with All Notes Off and no note-offs of their own | reported ([williamweston/jamrouter](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt)) |
| W3 | The modulation message is sent only as 0 or 127, although the chart lists the controller | documented (chart remark); reported ([williamweston/jamrouter](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt)) |
| W4 | In function III a patch change sends X1 but no program change (M8), though program changes are still received | documented (owner's manual, page 27) |
| W5 | Notes shorter than about 5 ms from note on to note off are not received | documented (chart remark) |
