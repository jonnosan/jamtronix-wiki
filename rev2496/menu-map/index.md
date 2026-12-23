# Behringer REV2496: menu map

Every page of the front panel and what moves between them, from Behringer's user manual (2003) and MIDI
implementation (2004), for firmware 1.0 to 1.2: the manual names no version, and none of this has been checked on a
unit. The map is complete for the levels, menus and power-on modes the manual describes; the EDIT tabs are the
same four page slots for every algorithm, with their names and contents in a table under States. By the MIDI
implementation, a script can press every key and turn every encoder, and read the screen back.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route rev2496 STATE` prints a
route.

## Panel

"Remote" is an NRPN number, sent on the **combination** channel: CC 99 = number ÷ 128, CC 98 = the rest, then CC 6
and CC 38 carry the value (1 for a key; for a turn, the number of steps) [documented].

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | ENGINE A | engine A's recall level: its memory and four quick parameters. Also leaves SETUP and STORE, and drops a memory number turned but not loaded | NRPN 220 | documented |
| C2 | ENGINE B | the same for engine B | NRPN 224 | documented |
| C3 | COMBI. | the combination's recall level; also leaves SETUP and STORE | NRPN 228 | documented |
| C4 | EDIT | all parameters of the engine shown, or the combination's routing and levels | NRPN 221 | documented |
| C5 | GRAPH | the graphic page that goes with the EDIT tab shown; again to go back | NRPN 225 | documented |
| C6 | PAGE ◄, PAGE ► | previous and next page (at most four) of EDIT, GRAPH or SETUP | NRPN 222, 223 | documented |
| C7 | COMPARE | the stored memory against the edit; while lit, editing is locked | NRPN 226 (0 off, 1 on) | documented |
| C8 | BYPASS | effects off (dry signal) with WET/DRY MIX internal; the outputs muted with it external | NRPN 227 (0 off, 1 on) | documented |
| C9 | STORE | opens the store page; on it, stores. Held at power-on: factory reset | NRPN 229 | documented |
| C10 | SETUP | the global settings, four pages | NRPN 230 | documented |
| C11 | OK/TAP | loads the memory number turned to; confirms; tapped, sets the tempo of parameters marked T (the average of four taps) | NRPN 231 | documented |
| C12 | A, B, C, D | push encoders under the screen: turn to change the value labelled above; push to switch between two stacked values, to apply a SETUP value, to mute in COMBI EDIT, and on the SETUP MIDI page to dump | turn: NRPN 236–239 (left), 241–244 (right); push: NRPN 232–235 | documented |
| C13 | PRESET | the large wheel: memory number, routing in COMBI EDIT, destination in STORE | NRPN 240 (left), 245 (right) | documented |
| C14 | POWER | mains switch | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> recall_a: power on
    off --> boot_update: SETUP held
    off --> boot_reset: STORE held
    boot_reset --> recall: OK/TAP
    recall_a --> recall_b: ENGINE B
    recall_a --> recall_combi: COMBI.
    recall_a --> edit: EDIT
    edit --> graph: GRAPH
    graph --> edit: GRAPH
    recall_combi --> combi_edit: EDIT
    recall_a --> store: STORE
    store --> recall: OK/TAP twice
    recall_a --> setup: SETUP
    setup --> recall_a: ENGINE A
```

## States

The unit starts on the memory last used [documented]; which level it shows is not said, so `recall.a` stands as home.
`edit.1`–`edit.4` are the EDIT tabs of the engine whose recall page you came from, and `graph.1`–`graph.4` their
graphic pages; an algorithm has two to four tabs (table E). The screen's left edge shows A, B or A+B for the engine or
combination in hand, and an E once something is edited [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `recall.a` | a routing sketch, `BANK ROM` or `USER` and the number, the memory's name and algorithm; four parameters over A–D | (home) | PRESET then OK/TAP: memory. A–D: the quick parameters (D is always the output level) | documented |
| S2 | `recall.b` | as `recall.a`, for engine B | ENGINE B | as `recall.a` | documented |
| S3 | `recall.combi` | A+B; routing sketch; combination number and name; engine A's algorithm over A–B, engine B's over C–D | COMBI. | PRESET then OK/TAP: combination. A–D: two quick parameters per engine | documented |
| S4 | `edit.1` | the tab bar along the top (the open tab inverted), the algorithm's name, two rows of four values | EDIT | A–D: the four values of the row in hand; push: the other row | documented |
| S5 | `edit.2` | the second tab | EDIT, PAGE ► | as `edit.1` | documented |
| S6 | `edit.3` | the third tab (four-tab algorithms and the three-tab ones) | EDIT, PAGE ► x2 | as `edit.1` | documented |
| S7 | `edit.4` | the fourth tab (four-tab algorithms) | EDIT, PAGE ► x3 | as `edit.1` | documented |
| S8 | `graph.1` | the same tab bar over a graph of the tab's settings, up to four values on A–D | EDIT, GRAPH | A–D | documented (one is pictured; which tabs have a graph is not said) |
| S9 | `graph.2` | the second tab's graph | EDIT, PAGE ►, GRAPH | A–D | documented; inferred (that each tab has one) |
| S10 | `graph.3` | the third tab's graph | EDIT, PAGE ► x2, GRAPH | A–D | documented; inferred |
| S11 | `graph.4` | the fourth tab's graph | EDIT, PAGE ► x3, GRAPH | A–D | documented; inferred |
| S12 | `combi.edit` | `ROUTING` and its name; the combination's name; two level values per engine | COMBI., EDIT | PRESET then OK/TAP: routing (parallel 1–6, serial 1–4). A–D: dry and FX level of each engine; push: mute it until you leave | documented |
| S13 | `store.name` | `STORE ENGINE A`, `STORE ENGINE B` or `STORE COMBINATION`; a character table; the destination number and name | STORE | PRESET or A: destination; B: cursor; C, D: the character | documented |
| S14 | `store.confirm` | `OVERWRITE` and the destination's name, with a question mark | STORE, OK/TAP | — | documented |
| S15 | `setup.io` | tabs `I/O DIGI GAIN MIDI`, `SETUP`; the sample rate | SETUP | A: master input; B: input mode; C: wet/dry mix; D: LCD contrast. Some values apply only when their encoder is pushed | documented |
| S16 | `setup.digi` | the second SETUP tab | SETUP, PAGE ► | A: clock; B: digital input; C: dither; D: output format | documented |
| S17 | `setup.gain` | the third SETUP tab | SETUP, PAGE ► x2 | A–D: analog in, analog out, digital in, digital out (±6 dB) | documented |
| S18 | `setup.midi` | the fourth SETUP tab | SETUP, PAGE ► x3 | top row A–C: the engine A, engine B and combination channels; bottom row B: SEND, C: RECEIVE, D: dump ALL or EDIT; push D: dump | documented |
| S19 | `boot.reset` | a question: restore the factory presets? | power-on: STORE | — | documented |
| S20 | `boot.update` | the boot loader waiting for an update | power-on: SETUP | — | reported |

### Table E: EDIT tabs per algorithm

| ID | Algorithm | Tab 1 | Tab 2 | Tab 3 | Tab 4 | Tag |
|---|---|---|---|---|---|---|
| E1 | V-Verb | MIX | ER | RV1 | RV2 | documented |
| E2 | Concert, Cathedral, Theater | MIX | ER | REV | MOD | documented |
| E3 | Gold Plate | REV | EQ | ER1 | ER2 | documented |
| E4 | Ambience, Gated, Reverse | REV | EQ | — | — | documented |
| E5 | Delay | MIX | DL1 | DL2 | FDB | documented |
| E6 | XOver Delay | MIX | DL1 | DL2 | DL3 | documented |
| E7 | Chorus/Flanger | MIX | LFO | FDB | ENV | documented |
| E8 | Phaser | MIX | LFO | ENV | — | documented |
| E9 | Tremolo | LFO | ENV | — | — | documented |
| E10 | Compressor | DYN | FLT | — | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `recall.*` | the memory last used | none | documented |
| M2 | `off` | power-on: STORE | `boot.reset` | | none | documented |
| M3 | `off` | power-on: SETUP | `boot.update` | | none | reported |
| M4 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | ENGINE A | `recall.a` | leaves STORE without storing | `NRPN 220` | documented |
| M5 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | ENGINE B | `recall.b` | | `NRPN 224` | documented |
| M6 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | COMBI. | `recall.combi` | | `NRPN 228` | documented |
| M7 | `recall.a`, `recall.b` | EDIT | `edit.1` | | `NRPN 221` | documented |
| M8 | `recall.combi` | EDIT | `combi.edit` | | `NRPN 221` | documented |
| M9 | `edit.*`, `setup.*` | PAGE ► | next | past the algorithm's last tab: not documented | `NRPN 223` | documented |
| M10 | `edit.*`, `setup.*` | PAGE ◄ | prev | | `NRPN 222` | documented |
| M11 | `edit.*` | GRAPH | `graph.=` | | `NRPN 225` | documented |
| M12 | `graph.*` | GRAPH | `edit.=` | | `NRPN 225` | documented |
| M13 | `recall.*`, `edit.*`, `graph.*`, `combi.edit` | STORE | `store.name` | | `NRPN 229` | documented |
| M14 | `store.name` | OK/TAP | `store.confirm` | STORE does the same | `NRPN 231` | documented |
| M15 | `store.confirm` | OK/TAP | `recall.*` | stores, over the destination | `NRPN 231` | documented |
| M16 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*` | SETUP | `setup.io` | whether SETUP reopens its last page is not documented | `NRPN 230` | documented |
| M17 | `recall.*` | OK/TAP | same | after PRESET is turned: loads that memory; otherwise taps the tempo | `NRPN 231`; or bank select and program change | documented |
| M18 | `combi.edit` | OK/TAP | same | after PRESET is turned: the routing | `NRPN 231` | documented |
| M19 | `setup.midi` | D push | same | sends the dump chosen on D | `NRPN 235` | documented |
| M20 | `recall.*`, `edit.*`, `graph.*`, `combi.edit` | COMPARE | same | the stored memory sounds and editing locks; again to return | `NRPN 226` | documented |
| M21 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `setup.*` | BYPASS | same | toggles | `NRPN 227` | documented |
| M22 | `boot.reset` | OK/TAP | `recall.*` | factory presets restored. How to decline is not documented | none | documented |
| M23 | `boot.update` | POWER | `off` | after the update has been sent, or to abandon waiting | none | reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a memory on one engine | `recall.a` or `recall.b` | PRESET, OK/TAP; or bank select and program change on that engine's channel | documented |
| T2 | Load an algorithm afresh | `recall.a` or `recall.b` | ROM memories 1–14 are the 14 algorithms in order | documented |
| T3 | Choose the routing | `combi.edit` | PRESET, OK/TAP; store the combination to keep it | documented |
| T4 | Store an edit | `store.name` | PRESET for the destination, B and C/D for the name, OK/TAP, OK/TAP | documented |
| T5 | Set the MIDI channels | `setup.midi` | A, B, C (top row); or SysEx `22`–`24` | documented |
| T6 | Let a script work the unit | `setup.midi` | RECEIVE to a setting that includes controllers and SysEx (ALL ON) | documented |
| T7 | Back up every user memory | `setup.midi` | SEND with SysEx, D to ALL, push D | documented |
| T8 | Use the digital input | `setup.io`, then `setup.digi` | A: master input digital; then the clock from the digital input and the connector | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `boot.reset`, M22 | every user memory is replaced by the factory set | documented |
| H2 | M15 | the destination memory is overwritten | documented |
| H3 | `boot.update` | waits for flash blocks; only a power cycle leaves it | reported |
| H4 | a dump received (SysEx 20 or 21) | written at once with no question; a whole dump replaces the USER bank | documented |
| H5 | SysEx 34 | writes flash. Never send it except as an update | documented |
| H6 | BYPASS with WET/DRY MIX external | mutes the outputs entirely | documented |

## Remote navigation

**Yes, by Behringer's document: every key and encoder can be worked by NRPN, and the screen can be read back** —
but none of it has been tried on a unit, and an owner reports that NRPNs other than COMPARE and BYPASS did nothing on
1.2 ([midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md), D1). It needs RECEIVE set to include controllers (and SysEx, for the
screen) by hand on `setup.midi`.

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Press**: NRPN 220–235 with the value 1, on the combination channel ([midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md), R1–R12). **Turn**: NRPN 236–245, the value being the number of steps | documented |
| N2 | **Where am I**: SysEx `F0 00 20 32 7F 16 76 F7`; the answer, command `36`, is the 128 × 64 screen, 16 × 128 bytes. The tab bar names the page; an inverted tab is the one open | documented (the message); inferred (reading the page from the picture) |
| N3 | **Lost**: ENGINE A (NRPN 220) leaves every menu, unstored edits stay in the edit buffer | documented |
| N4 | **Values without the panel**: every parameter has its own NRPN on the engine's channel, so a script need not walk the pages to set one | documented |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `boot.update` | waits for flash data | no: only by a key held at power-on | power cycle | reported |
| X2 | `boot.reset` | a question at power-on | no | OK/TAP (which resets); a way to decline is not documented | documented |

## Open questions

- Every page here comes from the manual; none has been seen on a unit.
- Whether PAGE stops at the last tab or goes round, and whether EDIT and SETUP reopen the page last used.
- Which EDIT tabs have a GRAPH page.
- How to decline the factory-reset question.
- Whether the remote-panel NRPNs work on 1.2.
