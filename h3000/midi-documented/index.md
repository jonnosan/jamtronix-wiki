# Eventide H3000 family: documented MIDI implementation

What Eventide documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | H3000 manual, [Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Manual.pdf): "Using MIDI" and Appendices A to E | every table below | documented |
| R2 | H3000 D/SX manual, [Eventide](https://cdn.eventideaudio.com/uploads/2024/05/04252024113325-0001-1.pdf) | the D/SX's own features; not read in detail | documented |

Details in [sources.md](https://wiki.jamtronix.com/h3000/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Channel | a base channel 1–16, or omni; master receive switch (Rcv) | documented |
| V2 | Eventide exclusive leader | `F0 1C 60 dd 00`: `1C` Eventide, `60` the model code, `dd` the device number 0–99 set on the panel, `00` the route code | documented |
| V3 | SysEx gate | the SysX switch (Expert MIDI) turns off all Eventide exclusive, dumps included; universal SysEx such as bank select still gets through | documented |
| V4 | Program numbers | a program's ID is a bank digit (0–9) and a program change (0–99); bank 10 with any program loads the last edit; program changes 100–127 load programs 100–127 and ignore the bank | documented |
| V5 | Parameter control | parameters, levels and bypass travel as non-registered parameter numbers (NRPN) with data entry, increment and decrement | documented |

## Messages

### Program change and bank select

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | program change | loads a program; three modes: off, ID (bank and number as V4) or Map (through the program change map) | R1 | documented |
| P2 | `F0 7F nn 02 01 0c 00 00 00 00 0b 00 F7` | bank select as the then-proposed universal real-time SysEx: `nn` device number, `c` channel 0–15, `b` bank 0–10 | R1 | documented |
| P3 | bank select by NRPN | the same, for old sequencers that drop SysEx (Bank=Par); the unit takes either form and sends the one chosen | R1 | documented |
| P4 | sent on a program load | the bank select, then the program change, so a sequencer can record and replay program changes | R1 | documented |

### Controllers and parameters

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| N1 | NRPN + data entry | set any parameter, the input and output levels (0 to −48 dB), bypass (0 bypassed, 1 through) and some values as fifty times the displayed number | R1 | documented |
| N2 | controller 7 (volume), MSB only | scales the output levels; full scale at power-on | R1 | documented |
| N3 | notes, velocity, pitch wheel, modulation and other controllers, aftertouch | patchable to effect parameters through the modulation patches (Appendix A's controller list) | R1 | documented |
| N4 | MIDI clock | received; the MIDI monitor shows a number that follows its rate | R1 | documented |
| N5 | note-off handling | Expert MIDI chooses whether a note off is a true note off, a note on of velocity 0, or either | R1 | documented |

### Dumps

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | from the panel: FUNCTION ×5, Dumps | Dump Pre (every user program), DumpEdit (the current edit), Dump Map (the program change map) | R1 | documented |
| D2 | `F0 1C 60 dd 00 7C 46 45 34 36 42 43` | dump edit: the current program | R1 | documented |
| D3 | `F0 1C 60 dd 00 7C 46 45 34 32 43 30` | dump presets: all user programs | R1 | documented |
| D4 | `F0 1C 60 dd 00 7C 46 45 34 34 42 45` | dump patch: the program change map | R1 | documented |
| D5 | receiving a dump | replaces the unit's user programs, map or edit with the dump's | R1 | documented |

The manual says the dump begins as soon as the last request byte arrives; its requests end without `F7` (documented).

### Expert MIDI

| ID | Item | Function | Tag |
|---|---|---|---|
| E1 | Dev | the device number, 0–99, so up to a hundred units can share one line | documented |
| E2 | SysX | Eventide exclusive on or off | documented |
| E3 | MIDI-mon | a monitor of incoming bytes: the last 13 in hex, and a clock counter; BYPASS twice leaves it | documented |
| E4 | Err | set on when the unit has lost a MIDI byte | documented |
| E5 | Off= | the note-off form, N5 | documented |
| E6 | Bank= | bank select sent as SysEx (SyX) or NRPN (Par) | documented |

### Implementation chart

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Modes | 2 or 4 (omni on or off, mono); the mode set before power-off is kept | documented |
| C2 | Program change | 0–127, patchable to any program | documented |
| C3 | Control change | patchable to effect parameters; parameters, levels and bypass by NRPN | documented |
| C4 | System exclusive | yes | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Owners report, in the [Eventide forum's thread on the SysEx format](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/):

| ID | Item | Tag |
|---|---|---|
| X1 | the layout of a program dump depends on the algorithm, and Eventide never published it | reported ([Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/)) |
| X2 | in algorithms 102 and 103, delays above 500 ms sent over MIDI are ignored, though the panel can set up to 1,000 ms on some units | reported ([Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/)) |
| X3 | the same NRPN value sent twice is ignored, and the panel's knob and arrow keys step a parameter by different amounts | reported ([Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/)) |
