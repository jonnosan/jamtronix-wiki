# Alesis DM Pro: menu map

For the software in the [reference manual](https://www.alesis.com/rscdn/1578/documents/DM_Pro_RefManual.pdf) (1.00).
Pages: the three modes and the function buttons, each as one state; the pages inside them are not listed. Every row is
from the manual. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | KIT | Drumkit Mode, the top level; load a kit | program change | documented |
| C2 | DRUM, EDIT | pick a drum or note; Drum Edit Mode | SysEx `18` (note chase) | documented |
| C3 | TUNE, MIX, FX | kit functions: pitch; level, pan, output and bus; the five effects | SysEx `10` | documented |
| C4 | TRIG, TRIGGER < > | Trigger Mode; pick a trigger input | SysEx `10` mode 4 | documented |
| C5 | MIDI | channels, controllers, pedals | SysEx `10` mode 0 | documented |
| C6 | STORE | save, copy, initialise, send, card and restore functions | none | documented |
| C7 | CHASE | pick notes by playing them | SysEx `18` | documented |
| C8 | CURSOR < > | functions and pages; both sides with KIT show the versions | none | documented |
| C9 | VALUE encoder, PREVIEW, VOLUME | values; audition; level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> kit: power-on
    kit --> drumedit: DRUM, EDIT
    kit --> trigger: TRIG
    kit --> store: STORE
    kit --> version: KIT+CURSOR
    kit --> cardseq: KIT+CURSOR >
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `kit` | the kit's name and number | (home) | kit; TUNE, MIX, FX, MIDI pages | documented |
| S2 | `drumedit` | Drum Edit: sound number, function and value | DRUM, EDIT | the drum's sounds | documented |
| S3 | `trigger` | Trigger Mode pages | TRIG | gains, curves, crosstalk, thresholds | documented |
| S4 | `store` | Store functions, chosen with CURSOR | STORE | | documented |
| S5 | `version` | DMPro version and trigger version | KIT+CURSOR | | documented |
| S6 | `cardseq` | Play Card Seq and a number 00–49 | KIT+CURSOR > | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `kit` | | none | documented |
| M2 | `off` | power-on: < CURSOR > | `kit` | re-initialised; user bank kept | none | documented |
| M3 | `kit` | DRUM | same | the drum to edit | SysEx `18` | documented |
| M4 | `kit` | EDIT | `drumedit` | after DRUM | none | documented |
| M5 | `kit`, `drumedit` | TRIG | `trigger` | | none | documented |
| M6 | `kit`, `drumedit`, `trigger` | STORE | `store` | | none | documented |
| M7 | `drumedit`, `trigger`, `store`, `cardseq` | KIT | `kit` | | none | documented |
| M8 | `kit` | KIT+CURSOR | `version` | held | none | documented |
| M9 | `version` | release CURSOR | `kit` | | none | documented |
| M10 | `kit` | KIT+CURSOR > | `cardseq` | | none | documented |
| M11 | `cardseq` | STORE | same | plays the chosen card sequence; KIT stops it | none | documented |
| M12 | `store` | STORE | `kit` | runs the chosen function | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `kit` | send SysEx `0C`, or use the Store send functions | documented |
| T2 | Save the user bank to a card | `store` | CURSOR to Save USER to CardBnk, pick the bank, STORE | documented |
| T3 | Read the versions | `version` | read them | documented |
| T4 | Restore the factory user bank | `store` | CURSOR to Load USER from Factory, STORE | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M12 | Save USER to card overwrites that card bank | documented |
| K2 | M12 | Load USER from a card bank or from the factory replaces all kits, drums and trigger setups | documented |

## Remote navigation

Partly. SysEx `10` edits any parameter in any mode and the display follows it, `18` moves the display to a note, and
the dumps read everything back, so a script can do nearly all editing without the panel. Nothing documented presses
STORE or reads the display, so Store functions need a hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages inside each mode, page by page |
| Q2 | Whether a `10` message that changes mode moves the panel out of Store |
