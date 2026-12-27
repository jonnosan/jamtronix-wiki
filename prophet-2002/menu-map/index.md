# Sequential Prophet 2002: menu map

Partial. The owner's manual was not obtained, so this is the scheme as reviewers describe it, not a page-by-page map: the panel has no
menus, only a grid of parameters picked by row and column, shown on a three-digit display. No unit was watched.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Row switches | choose a row of the parameter grid (for example the analogue voice row) | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| C2 | Column (number) switches | choose the parameter in that row; on the Prophet 2000 a 4 × 16 membrane matrix of 64 functions | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| C3 | Data entry knob | change the value shown | none | reported ([International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| C4 | Display | three seven-segment digits, decimal; LEDs double as a level meter when sampling | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| C5 | Keyboard (Prophet 2000) | plays; with velocity, and aftertouch after an update | MIDI notes | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |

The painted section labels on the panel do not match the grid; the row and column switches are what select (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)).

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power
    preset --> parameter: row, then column
    parameter --> parameter: another row or column
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number | (home) | the preset | reported ([International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| S2 | `parameter` | the value of the chosen parameter | row then column | that parameter | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `preset` | a disk in the drive loads at once | none | reported ([International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| M2 | `preset` | row then column | `parameter` | | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| M3 | `parameter` | row then column | same | another parameter | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the filter's sustain | `parameter` | the analogue row, then 7 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| T2 | Set a loop | `parameter` | the loop point moves from one zero crossing to the next as the value changes | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | Loading a disk | replaces the sounds, presets, maps and sample memory of the half or halves it holds | inferred (a disk is a whole memory image, [file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md)) |
| K2 | SysEx delete, F0 01 11 7E and a number | clears a sample, a half or all of sample memory; a recover message exists | reported ([wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |

## Remote navigation

No. Nothing in the sources presses a panel switch or reads the display over MIDI. Every sound, preset and map can, however, be read and
written by SysEx ([midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#parameter-dumps)), so an editor does not need the panel.

## Open questions

| ID | Question |
|---|---|
| Q1 | The full grid: every row and column and the parameter it selects |
| Q2 | How sampling, disk and MIDI functions are reached |
