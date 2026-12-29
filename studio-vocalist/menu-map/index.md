# DigiTech Studio Vocalist: menu map

For no named version: the panel as DigiTech's [1997 product page](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm)
and the [Sound On Sound review](https://www.soundonsound.com/node/4925530) describe it. Controls only; the pages behind
the soft keys are not known, as the owner's manual was not read. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Data wheel | changes the value or program shown, faster when turned faster | sent as MIDI (front-panel moves are transmitted) | documented |
| C2 | 8 soft keys | pick a parameter or a chord type on the page shown | sent as MIDI | documented; reported (chord types) |
| C3 | 2 paging keys | step through the pages | sent as MIDI | documented |
| C4 | One-octave keyboard | sets the key or chord root, and the target note in pitch correction | MIDI notes | documented |
| C5 | Display | 4 lines of 20 characters | none | documented |
| C6 | Footswitch | steps the song list | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> edit: keys not known
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the program shown; harmony follows the keyboard, MIDI notes or the song list | (home) | program, key, chord | inferred |
| S2 | `edit` | the edit pages: detune, vibrato, time, scoop, mix, harmony, name | unknown | the program's parameters | documented (the parameters); the pages not known |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | inferred |
| M2 | `play` | Data wheel | same | next or previous program | none | inferred |
| M3 | `play` | keyboard key | same | sets the key or chord root | MIDI note | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Correct a vocal's pitch | `play`, a pitch-correction program | hold the target note on the keyboard or send it by MIDI | documented; reported ([Sound On Sound](https://www.soundonsound.com/node/4925530)) |
| T2 | Automate a mix | `play` | record the unit's MIDI output on a sequencer, play it back to the unit | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `play` | a received program dump replaces stored programs | inferred |

## Remote navigation

Partly, by DigiTech's account: the unit sends its front-panel moves as MIDI so a sequencer can replay them, which
suggests it also accepts them (documented: the sending; inferred: the accepting). Whether the display can be read back
is not known.

## Open questions

| ID | Question |
|---|---|
| Q1 | The page list behind the paging keys and soft keys |
| Q2 | Whether the key-press messages it sends are accepted, and what they look like |
| Q3 | Every row here comes from a product page or a review, not from a unit or the manual |
