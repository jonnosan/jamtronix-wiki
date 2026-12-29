# Lexicon 300 (M300): documented MIDI implementation

What Lexicon documents, restated in our own words. Nothing was tried on a unit.

## Sources

Lexicon's [300 V3.0 owner's manual](https://archive.org/details/Lexicon_300_V3.0_owners_manual) (also
[mirrored](https://freeverb3-vst.sourceforge.io/doc/Lexicon/300_v3.0.pdf)): Control mode's MIDI page, Mod Edit,
chapter 7 (MIDI operation) and chapter 9 (the chart, version 3.0). The manual says the SysEx details are in a
separate Lexicon document, "Model 300 MIDI Implementation Details", which was not read. Details in
[sources.md](https://wiki.jamtronix.com/m300/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | three: a System channel (SysEx, dumps, setup changes and the two setup patches) and one each for Machine A and Machine B (Dynamic MIDI patches, NRPNs, effect changes); each 1–16 or omni | documented |
| N2 | Off | with the channel set to off the unit ignores all MIDI | documented |
| N3 | Automation output | off, SysEx, NRPN, or program change only: what the unit sends as parameters are changed | documented |
| N4 | SysEx header | not in the owner's manual; Lexicon's ID is `06` ([midi.org](https://midi.org/sysexidtable)), and the code queues a message only when its second byte is `06` | documented (the ID); code (the header) |
| N5 | Memory protect | when on, incoming MIDI loads of setups, effects, the map and the event list are refused | documented |

## Messages

### Program change

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Table mode OFF | program changes ignored | documented |
| M2 | Table mode FIX, System channel | 0–99 load setup presets 1–100; 100–127 load setup registers 1–28 | documented |
| M3 | Table mode FIX, machine channels | 0–99 load effect presets 1–100 into that machine, 100–127 effect registers 1–28; effects not allowed in the setup are refused with a message | documented |
| M4 | Table mode MAP | a table of program changes 1–128 to any setup (S), effect for A (EA) or effect for B (EB) | documented |
| M5 | Sent | program changes go out on the machine (PARAM) channel whatever the automation mode; in program-change-only mode, 0–99 are effect presets 1–100 and 100–127 effect registers 1–28 | documented |

### Dynamic MIDI and controllers

| ID | Message | Function | Tag |
|---|---|---|---|
| D1 | Patches | four per effect and two per setup, each linking a source to a parameter, with a threshold and a scale from −200 % to +200 % | documented |
| D2 | Sources | controllers 0–31 by name and number, switches 64–79 and 84–95, pitch wheel (MSB only), aftertouch, last note, last velocity, MIDI clock, the soft knob, the two meters, the LFO | documented |
| D3 | CC 96, 97 | data increment and decrement, sent and received | documented |
| D4 | CC 98, 99 | NRPN number, sent and received; with D3, the NRPN automation path | documented |
| D5 | Notes | numbers 0–127 and note-on velocity, received as patch sources only | documented |
| D6 | MIDI clock | received as a patch source | documented |

### System exclusive

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | Parameter change | sent as each parameter is changed when automation is set to SysEx; played back, it makes the same change; all of an effect's parameters are sent when the effect changes | documented; bytes not given |
| X2 | Dump: all registers | from Control mode's MIDI page, DUMP, STORE | documented; bytes not given |
| X3 | Dump: current setup | as X2 | documented; bytes not given |
| X4 | Dump: MIDI map table | as X2 | documented; bytes not given |
| X5 | Dump: time code event list | as X2 | documented; bytes not given |
| X6 | Pre-dump delay | 2, 50, 100 or 200 ms | documented |
| X7 | Master and slaves | a master's SysEx or NRPN output drives slaves on the same channel and automation mode; it fails when master and slaves have different input sources | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's troubleshooting page names a table mode "TABLE" where the MIDI page names
"MAP" (documented).
