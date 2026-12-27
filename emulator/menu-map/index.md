# Emulator (Emulator I): menu map

The panel's functions, from the retrospective review in [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784);
no owner's manual was read and no unit was watched. There is no display: the states are what the buttons and their
LEDs select. Complete only at the level of the functions that article names; how each set-up state is left is inferred.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Keyboard, four octaves | plays; the lower and upper halves hold one sound each | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C2 | SAMPLE | arms sampling into the chosen half, starting at a threshold | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C3 | LOWER SET, UPPER SET | the two sliders then set that half's start point and loop length | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C4 | TRUNCATE/FILTER | the two sliders then set truncation and filter cutoff | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C5 | GET UPPER, GET LOWER, SAVE, SWAP | disk: load one half, save both; what SWAP does is not described | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C6 | Tune knobs, vibrato rate, vibrato UPPER and LOWER buttons, mix level | performance settings | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C7 | Pitch and modulation wheels; release, access and vibrato pedals | performance | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| C8 | Input gain switch and level knob | sampling level | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> sampling: SAMPLE
    sampling --> play: sound taken
    play --> set: LOWER SET, UPPER SET or TRUNCATE/FILTER
    set --> play: the same button
    play --> disk: GET UPPER, GET LOWER or SAVE
    disk --> play: done
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | no display; LEDs of the functions in use | (home) | tuning, vibrato, mix | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S2 | `sampling` | SAMPLE lit, waiting for the threshold | SAMPLE | input gain and level | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S3 | `set.lower` | LOWER SET lit | LOWER SET | lower half's start point and loop length, by ear | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S4 | `set.upper` | UPPER SET lit | UPPER SET | the same for the upper half | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S5 | `set.truncate-filter` | TRUNCATE/FILTER lit | TRUNCATE/FILTER | truncation, filter cutoff | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S6 | `disk.get-upper` | drive busy, about 7 s | GET UPPER | nothing | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S7 | `disk.get-lower` | drive busy, about 7 s | GET LOWER | nothing | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| S8 | `disk.save` | drive busy, about 20 s | SAVE | nothing | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | inferred |
| M2 | `play` | SAMPLE | `sampling` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M3 | `sampling` | wait | `play` | the input passes the threshold and the sound is taken | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)); inferred (return) |
| M4 | `play` | LOWER SET | `set.lower` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M5 | `play` | UPPER SET | `set.upper` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M6 | `play` | TRUNCATE/FILTER | `set.truncate-filter` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M7 | `set.lower` | LOWER SET | `play` | | none | inferred |
| M8 | `set.upper` | UPPER SET | `play` | | none | inferred |
| M9 | `set.truncate-filter` | TRUNCATE/FILTER | `play` | | none | inferred |
| M10 | `play` | GET UPPER | `disk.get-upper` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M11 | `play` | GET LOWER | `disk.get-lower` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M12 | `play` | SAVE | `disk.save` | | none | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M13 | `disk.*` | wait | `play` | the drive finishes | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a sound into the upper half | `play` | GET UPPER, with the disk in the drive | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| T2 | Loop a sound | `set.lower` or `set.upper` | move the two sliders while playing, by ear | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| T3 | Play lower notes on the upper sound too | `play` | hold the access pedal (doubling) | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk.save` | writes both halves over what the disk held | inferred |
| K2 | `sampling` | replaces the sound in that half of memory | inferred |
| K3 | M10, M11 | replace that half's sound in memory | inferred |

## Remote navigation

No. A stock unit has no MIDI, and nothing is known of commands over the RS-232 port; E-mu's computer interface
needed the owner to write the program (reported: [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)).

## Open questions

| ID | Question |
|---|---|
| Q1 | How each set-up state is left, and what SWAP does |
| Q2 | What a multisampling unit adds to the panel |
| Q3 | How the panel works on a MIDI-retrofitted unit |
