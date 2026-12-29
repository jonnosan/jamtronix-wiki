# Doepfer Schaltwerk: menu map

For software 1.1 (the August 1997 manual); V1.30 changed only sync handling. Complete at the level of the sixteen menu
buttons and the real-time keys; the parameters inside each menu are listed under "Set here", in the order repeated
presses of its button step through them, not as states. The manual numbers the menu buttons 1 (top left) to 8 (top
right) and 9 to 16 below; buttons 3–8 act on the selected tracks, 9–16 globally. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Menu buttons 1, 2 (step left / dec, step right / inc) | move between steps or places; lower or raise a value | none | documented |
| C2 | Menu buttons 3–9, 11–16 | open a menu; pressing again steps through its pages; button 10 is unused | none | documented |
| C3 | Rotary encoder | change the value shown | none | documented |
| C4 | 8 x 16 step keys | switch steps on or off; in the note and velocity pages, choose the step to edit | none | documented |
| C5 | 8 track Select and 8 On keys | choose the tracks being edited; mute or solo (by the Edit/Mute mode) | none | documented |
| C6 | 32 pattern keys, 4 pattern-bank keys | load one of 128 patterns; while running, the change waits for the master track to finish | program change on the pattern channel | documented |
| C7 | 8 song keys, 2 song-bank keys | load one of 16 songs and enter song mode; pressing an active one leaves it | program change on the song channel | documented |
| C8 | Link keys 1-2, 1-2-3-4 | chain pairs or fours of patterns | none | documented |
| C9 | START, STOP, CONT | run from the tracks' start, stop (a second press clears the effect stores and sends all notes off), continue | `FA`, `FC`, `FB` at the chosen input in an external MIDI sync mode | documented |
| C10 | TEMPO | shows and sets the tempo, 50–240 BPM; pressing again toggles the master tempo | none | documented |
| C11 | Clipboard | copies the edit pattern to the clipboard, or back | none | documented |
| C12 | ENTER/OK | confirms; its LED blinks when a confirmation is due | none | documented |
| C13 | Two real-time keys | reserved, no function | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power
    off --> init: power-on START
    init --> pattern: OK
    pattern --> chnevent: CHN EVENT
    pattern --> notes: NOTE
    pattern --> veloc: VELOC
    pattern --> timing: TIMING
    pattern --> steps: STEPS
    pattern --> effect: EFFECT
    pattern --> editmode: EDIT/MUTE
    pattern --> tracktools: TRACK TOOLS
    pattern --> pattools: PATTERN TOOLS
    pattern --> songtools: SONG TOOLS
    pattern --> songseq: SONG SEQ.
    pattern --> remote: REMOTE
    pattern --> sync: SYNC
    pattern --> tempo: TEMPO
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern` | the start screen: `Track >_______m<` over `No Trk. selected`, pattern 1 loaded | (home) | nothing; the step, track, pattern and song keys act at once | documented |
| S2 | `chnevent` | button 3: channel and event | CHN EVENT | MIDI channel, event type, program change | documented |
| S3 | `notes` | button 4: note | NOTE | base note number; each step's note offset (`SNo-`) | documented |
| S4 | `veloc` | button 5: velocity | VELOC | base velocity (`MainVel`); each step's velocity (`SVe-`) | documented |
| S5 | `timing` | button 6: timing | TIMING | step time, gate time, delay time | documented |
| S6 | `steps` | button 7: end step, start step, mode | STEPS | end step, start step, run mode | documented |
| S7 | `effect` | button 8: effects | EFFECT | arpeggiator, record-step, overdub record, transpose, gater, chord trigger | documented |
| S8 | `editmode` | button 9: edit and mute modes | EDIT/MUTE | edit mode (single, multi), mute mode (multi, single, inverted single) | documented |
| S9 | `tracktools` | button 11: track tools | TRACK TOOLS | copy, exchange, initialise a track | documented |
| S10 | `pattools` | button 12: pattern tools | PATTERN TOOLS | store, copy, exchange, SysEx transfer, initialise a pattern | documented |
| S11 | `songtools` | button 13: song tools | SONG TOOLS | store, copy, exchange, SysEx transfer, initialise a song | documented |
| S12 | `songseq` | button 14: song sequence | SONG SEQ. | each song step's pattern and repeats; running song report; insert and delete steps | documented |
| S13 | `remote` | button 15: `Midi-Assign-Menu` | REMOTE | pattern and song channels; program change per pattern and per song; arpeggio and chord hold controllers | documented |
| S14 | `sync` | button 16: `Sync-Intern/Ext.` | SYNC | clock source, continue behaviour, real-time outputs | documented |
| S15 | `tempo` | the tempo, over the current page | TEMPO | 50–240 BPM; master tempo on a second press | documented |
| S16 | `init` | `Init Menu! <OK>` / `FormatPresetRAM` | power-on: START | nothing | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `pattern` | | none | documented |
| M2 | `off` | power-on: START | `init` | | none | documented |
| M3 | `init` | OK | `pattern` | formats all patterns and songs first | none | documented |
| M4 | any | CHN EVENT | `chnevent` | | none | documented |
| M5 | any | NOTE | `notes` | | none | documented |
| M6 | any | VELOC | `veloc` | | none | documented |
| M7 | any | TIMING | `timing` | | none | documented |
| M8 | any | STEPS | `steps` | | none | documented |
| M9 | any | EFFECT | `effect` | | none | documented |
| M10 | any | EDIT/MUTE | `editmode` | | none | documented |
| M11 | any | TRACK TOOLS | `tracktools` | | none | documented |
| M12 | any | PATTERN TOOLS | `pattools` | | none | documented |
| M13 | any | SONG TOOLS | `songtools` | | none | documented |
| M14 | any | SONG SEQ. | `songseq` | | none | documented |
| M15 | any | REMOTE | `remote` | | none | documented |
| M16 | any | SYNC | `sync` | | none | documented |
| M17 | any | TEMPO | `tempo` | | none | documented |
| M18 | `chnevent`, `notes`, `veloc`, `timing`, `steps`, `effect`, `editmode`, `tracktools`, `pattools`, `songtools`, `songseq`, `remote`, `sync` | the same menu button again | same | the next page of the menu | none | documented |
| M19 | `pattools`, `songtools`, `tracktools` | OK | same | runs the store, copy, exchange, transfer or initialise shown | none | documented |
| M20 | any | a pattern key (with a bank key) | same | loads that pattern into the edit buffer, overwriting it | program change on the pattern channel | documented |
| M21 | any | a song key (with a bank key) | same | loads that song and enters song mode, which overwrites the edit pattern | program change on the song channel | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up all patterns | `pattools` | to SysEx Transfer, choose `Bank1`, OK; repeat for banks 2–4 | documented |
| T2 | Back up a song | `songtools` | SysEx Transfer, choose the song, OK | documented |
| T3 | Select patterns by program change | `remote` | set the pattern channel, then for each pattern press it and set its program number | documented |
| T4 | Follow MIDI clock | `sync` | `Ext.MCL1` or `Ext.MCL2`; it resets at power-off | documented |
| T5 | Play an arpeggio from a keyboard | `effect` | on a free track on the keyboard's channel, base note 0, `Arpeggiator:IN1`, then START | documented |
| T6 | Keep an edited pattern | `pattools` | Store, choose the slot, OK | documented |
| T7 | Wipe the unit | `init` | OK | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | every pattern and song is erased | documented |
| K2 | M19 | store, copy, exchange and initialise overwrite without undo | documented |
| K3 | M20, M21 | the edit pattern (and in song mode the song edit buffer) is overwritten; unsaved edits are lost | documented |
| K4 | A received dump | replaces the slot named inside it; a failed one leaves it half-written | documented |
| K5 | Several tracks selected | opening an edit page sets every selected track to the value shown, even if nothing is changed | documented |

## Remote navigation

No. No message presses a key or reads the display. MIDI can select patterns and songs by program change, start, stop
and clock the sequencer, hold the arpeggio and chords, feed the effects, and load dumps (documented). A script cannot
know which menu is shown.

## Open questions

| ID | Question |
|---|---|
| Q1 | The first page each menu shows when opened, and whether it is the last one used |
| Q2 | What the manual's remote control of the effect menu over MIDI consists of |
| Q3 | Whether V1.30's menus differ from the 1997 manual's in any other way |
