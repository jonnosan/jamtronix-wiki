# Future Retro Zillion: documented MIDI implementation

What the maker documents, restated. There is no MIDI implementation chart and no SysEx document.

## Sources

The Zillion owner's manual (2014) and the two-page addendum (the RND source and OS V1.02's channel modes). Details in
[sources.md](https://wiki.jamtronix.com/zillion/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | DIN MIDI IN, MIDI THRU (a copy of everything at IN), MIDI OUT; no USB | documented |
| N2 | Channels | four MIDI OUT channel slots and four MIDI IN channel slots on the soft keys; one of each is active, and switching slots live moves the output to another channel | documented |
| N3 | Sync | Internal or External clock, crossed with what MIDI OUT sends (notes only, or notes and clock): four settings in the Sync mode | documented |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on/off | the generated melody, on the active MIDI OUT channel; velocity from the Velocity part (16 even steps) | manual | documented |
| T2 | Clock | when the Sync setting includes clock out | manual | documented |
| T3 | Channel from the pattern (V1.02) | MIDI OUT channel modes **VL1** (the Velocity part picks the channel, velocity fixed at 127), **VL2** (it picks both), **THM** (the Theme part picks it), **RND** (a random channel 1–16) | addendum | documented |

### Received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Clock, Start, Stop | with External sync, the master's Start and Stop start and stop it and its clock sets the tempo; the display shows that sync is external and the internal tempo can't be edited | manual | documented |
| R2 | Note on | on the active MIDI IN channel, while the Note, Pitch or X (global transpose) field of Program mode is selected, whatever mode is showing: enters a scale pitch or the transpose | manual | documented |

## Where the unit differs from the documents

Nothing has been checked on a unit. Not documented either way: whether Start and Stop are sent with clock out, and
whether Continue or Song Position Pointer do anything. Counters reset on stop and start (documented), so it plays
from the top (inferred).
