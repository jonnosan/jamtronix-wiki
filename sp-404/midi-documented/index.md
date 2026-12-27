# Roland SP-404 family: documented MIDI implementation

What Roland documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Covers |
|---|---|---|
| R1 | [SP-404MKII Reference Manual 5.50, MIDI implementation chart](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/8010996378593163.html) (chart dated 1 Jul 2025, version 5) | MKII messages, CC numbers, DJ and looper controllers |
| R2 | [SP-404MKII Reference Manual 5.50, MIDI note map](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/8012353178593931.html) | MKII note numbers in modes A and B |
| R3 | [SP-404MKII Reference Manual 5.50, effect numbers for CC#83](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/8002420378583179.html) | the effect lists per bus |
| R4 | [SP-404MKII Reference Manual 5.50, SYSTEM parameters](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/7964634778545547.html) | the MIDI tab of UTILITY > SYSTEM |
| R5 | [SP-404SX Owner's Manual](https://static.roland.com/assets/media/pdf/SP-404SX_egfsipd02_W.pdf) (2009), MIDI pages and chart (dated 1 Jul 2009, version 1.00) | SX notes, channel and sync |
| R6 | [SP-404 Service Notes](https://music-electronics-forum.com/filedata/fetch?id=981354) (Sep 2005; Oct 2006 edition) | the SP-404's MIDI IN socket only |

Details in [sources.md](https://wiki.jamtronix.com/sp-404/sources/index.md).

## Conventions

| ID | Item | MKII | SX and A | SP-404 | Tag |
|---|---|---|---|---|---|
| V1 | Sockets | MIDI IN and OUT on 3.5 mm stereo mini jacks (TRS, for Roland/BOSS BMIDI cables); USB-C carries MIDI too | MIDI IN only, 5-pin DIN | MIDI IN only | documented |
| V2 | Channels | mode A: channels 1–10 are banks A–J; mode B: a channel pair (1/2 up to 10/11), the first for banks A–E, the second for F–J | a base channel (1–16, set by FUNC + pad 9) for banks A–E, base + 1 for F–J | not stated in the documents read | documented |
| V3 | SysEx | neither sent nor received | neither sent nor received | not stated | documented |
| V4 | Velocity | note-on velocity is used; note-off velocity is not | note-on velocity used | not stated | documented |
| V5 | USB and DIN | the manual gives one map for both; a USB-MIDI Thru setting bridges them | no USB | no USB | documented |

## Messages

### MKII: notes

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| N1 | Note on, mode A, channels 1–10, notes 36–51 | plays a pad of the bank named by the channel: notes 48–51 are pads 1–4, 44–47 pads 5–8, 40–43 pads 9–12, 36–39 pads 13–16 (the bottom row of the panel is the lowest notes) | R2 | documented |
| N2 | Note on, mode A, note 35 | switches EXT SOURCE | R2 | documented |
| N3 | Note on, mode B, notes 12–91 | pads of five banks per channel: pad 1 of bank A (or F) is note 24, and each bank is 16 notes above the last; within a bank the same 4 × 4 layout as mode A (bank A: pads 13–16 on 12–15, 9–12 on 16–19, 5–8 on 20–23, 1–4 on 24–27). A note offset (−11 to 35) shifts the whole map | R2, R4 | documented |
| N4 | Note on, mode B, note 0 | switches EXT SOURCE | R2 | documented |
| N5 | Note on, channel 16, notes 36–60 | plays the sample in chromatic mode | R1 | documented |
| N6 | Note on, channel 11, notes 0–127, and pitch bend | plays the vocoder, when INPUT FX is the vocoder | R1 | documented |
| N7 | Note on sent | pad notes with PAD Note Out on; pattern notes with SEQ Note Out on; on the same map | R1, R4 | documented |
| N8 | Note off | marked not used in the chart, yet the MIDI EXT SRC setting GATE turns EXT SOURCE off on a note off | R1, R4 | documented |

### MKII: control change

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| K1 | CC#16, 17, 18 on channel 1–4 (BUS 1–4) or 5 (INPUT) | CTRL 1, 2, 3 of that bus's effect; sent and received | R1 | documented |
| K2 | CC#80, 81, 82, same channels | CTRL 4, 5, 6 (the second page of parameters) | R1 | documented |
| K3 | CC#19, same channels | effect on (64–127) or off (0–63) | R1 | documented |
| K4 | CC#83, same channels | selects the effect by number: BUS 1 and 2 have 42 numbers (1–5 the Direct FX buttons, then Scatter to DJFX Delay), BUS 3 and 4 have 40, INPUT FX has 17; 0 is off | R1, R3 | documented |
| K5 | CC#7, DJ mode, channels 1, 2, 3 | volume of deck 1, deck 2 and the pattern sequencer | R1 | documented |
| K6 | CC#8, DJ mode | crossfader | R1 | documented |
| K7 | CC#20–27, DJ mode | sent only: play/pause, cue-style press, SYNC, CUE, BEND+, BEND−, BPM+, BPM− | R1 | documented |
| K8 | CC#85–91, looper mode, channel 1 | EXIT (four quick presses stop everything), PITCH/SPEED (tempo reset), DEL, REC (127 starts, 0 stops), RESAMPLE (overdub), CTRL 3 (BPM or play rate), undo (127) and redo (0) | R1 | documented |
| K9 | CC#16–18, sent from the panel | since 5.00 the CTRL 1–3 knobs can be given other CC numbers to send | [Roland 5.52 update history](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/) | documented |

### MKII: other messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| O1 | Program change 0–15 | selects pattern 1–16 of the bank given by the channel; received only, and only with PC Rx on | R1, R4 | documented |
| O2 | Clock, Start, Stop, Continue sent | only with MIDI Sync Out on and no external tempo coming in; out of the MIDI OUT socket | R1, R4 | documented |
| O3 | Clock, Start, Stop, Continue received | only while the unit follows an external tempo; MIDI Sync chooses Auto, Internal, MIDI socket or USB | R1, R4 | documented |
| O4 | Start and Stop received while sampling | since 4.04 they can start and stop sampling | [Roland 5.52 update history](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/) | documented |
| O5 | Active sensing | sent and received; all samples stop when the cable is pulled | R1 | documented |
| O6 | All Sound Off | received | R1 | documented |
| O7 | Song position, song select, tune request, aftertouch, reset all controllers, local, all notes off, system reset | not used | R1 | documented |

### MKII: MIDI settings (UTILITY > SYSTEM > MIDI)

| ID | Setting | Values | Tag |
|---|---|---|---|
| G1 | MIDI Sync | Auto, Internal, MIDI, USB | documented |
| G2 | MIDI Sync Out | off, on | documented |
| G3 | SEQ Note Out, PAD Note Out | off, on each | documented |
| G4 | SYNC Delay | 0–20 ms | documented |
| G5 | Bend SYNC (DJ) | off, on: whether outgoing clock follows the BEND pads | documented |
| G6 | Soft Through | off, on: MIDI IN copied to MIDI OUT | documented |
| G7 | USB-MIDI Thru | off, on: USB in to MIDI OUT and MIDI IN to USB, both also played | documented |
| G8 | PC Rx | on, off | documented |
| G9 | MIDI Mode, Pad MIDI Channels, Note offset | A or B; channel pair; −11 to 35 | documented |
| G10 | MIDI EXT SRC | TOGGLE, GATE, THROUGH | documented |

### SX and A

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Note on, base channel, notes 47–106 | pads of banks A–E: note 47 is pad 1 of bank A, each bank 12 notes above the last (B pad 1 = 59, C = 71, D = 83, E = 95) | R5 | documented |
| X2 | Note on, base channel + 1, notes 47–106 | the same for banks F–J | R5 | documented |
| X3 | Note on, note 46 | EXT SOURCE | R5 | documented |
| X4 | Clock | followed with MIDI SYNC at AUt or tNp | R5 | documented |
| X5 | Start, Stop, Continue, song position | followed with MIDI SYNC at AUt, except while recording a pattern | R5 | documented |
| X6 | All Sound Off | silences every note on any channel | R5 | documented |
| X7 | Active sensing | received | R5 | documented |
| X8 | Anything sent | nothing: the SX has no MIDI OUT | R5 | documented |
| X9 | Control change, program change, pitch bend, SysEx | not used | R5 | documented |

### SP-404

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | MIDI IN | present; the test procedure needs a device that sends active sensing | R6 | documented |
| Y2 | Note and channel map | not found in the documents read | — | — |

## Where the unit differs from the documents

Nothing has been tried by us. Others report:

| ID | Point | Tag |
|---|---|---|
| D1 | [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md) lists a MIDI CC map (CC#80–84 as bus switches, 85–88 as effect type, hold and pattern play) that does not match Roland's chart (K1 to K4). Its pad notes 36–51 on channels 1–10 agree with mode A. The chart is taken here as correct; the difference has not been settled on a unit | reported; inferred |
| D2 | Over USB MIDI the unit sends a note on channel 13, note 48, at each pattern loop start, and a Stop then Start within about 10–40 ms when a pattern is started with SUB PAD; a pattern change sends nothing | reported ([moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md)) |
| D3 | The printed mode B map seems to show bank I where H is expected for some bank C rows | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/midi.md)) |
| D4 | On the SX, the firmware handles note off as well as note on for the pads, and running status works | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/midi.md), in its emulator) |
