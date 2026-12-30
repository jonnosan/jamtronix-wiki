# Korg electribe 2: menu map

The panel's screens at page level, for the stock firmware (2.02). The rows come from Korg's
owner's manual and Parameter Guide; **nothing was watched on a unit**, and the stock 2.02 image was read only for its
header and its strings, not disassembled. The pattern and part
parameters are many pages stepped with < and >; they are grouped here as one state each, and the Parameter Guide
lists them. The order of the edit-menu sections follows the Parameter Guide's chapters (inferred for the unit).
Sampler-only pages (sampling, sample edit) are not mapped. One panel drawing serves both models: the sampler's panel
differs only in its printing, Oscillator reading Sample (documented).

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route electribe-2 STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | held to switch on or off | none | documented |
| C2 | MENU/ENTER | from the pattern screen, opens the edit menu; on a section title, enters it; confirms | none | documented |
| C3 | EXIT | back one level; pressed a few times, back to the pattern screen | none | documented |
| C4 | <, > | step through the pages of a menu; SHIFT + < undoes the last operation (2.00 and later) | none | documented |
| C5 | VALUE | change the value shown; on the pattern screen, select the pattern (SHIFT: steps of 10) | bank select + program change selects the pattern | documented |
| C6 | WRITE | save the pattern; on the global pages, save the globals; SHIFT + WRITE, rename | none | documented |
| C7 | SHIFT | with another control, its second function (Parameter Guide shortcut list); SHIFT + a trigger pad opens one parameter page directly | none | documented |
| C8 | PLAY/PAUSE, REC, STOP, TAP | transport, record, tap tempo | Start, Continue, Stop | documented |
| C9 | Pad mode buttons (Trigger, Sequencer, Keyboard, Chord, Step Jump, Pattern Set) | what the 16 trigger pads do | none | documented |
| C10 | Trigger pads 1–16, step buttons | play parts or notes, select steps, pattern-set slots | notes on the global channel | documented |
| C11 | Synth knobs, touch pad, Master Fx, MFX Hold, Gate Arp, Touch Scale | play and edit the sound; MFX Hold keeps the master effect where the touch pad left it | CCs ([midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md)) | documented |
| C12 | Part Mute, Part Erase, Part Select | part mutes, erase notes, choose the part | none | documented |
| C13 | Volume, Input Level | output level at Line Out and headphones; Audio In level | none | documented |
| C14 | Display | pattern, part and parameter pages | none on stock firmware | documented |
| C15 | LPF, HPF, BPF, MFX Send, Amp EG, IFX On | filter type (pressed again, the next type of that filter); part to the master effect; amp envelope on or off; insert effect on or off | CC 104 (IFX on), CC 105 (MFX send) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: POWER
    pattern --> edit: MENU/ENTER
    edit --> pattern: EXIT
    edit --> part_utility: MENU/ENTER
    edit --> global: MENU/ENTER
    edit --> data: MENU/ENTER
    edit --> event: MENU/ENTER
    part_utility --> edit: EXIT
    global --> edit: EXIT
    data --> edit: EXIT
    event --> edit: EXIT
    pattern --> rename: SHIFT+WRITE
    rename --> pattern: EXIT
    off --> test: PATTERN_SET+1
```

## States

### Top level

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern` | the pattern-select screen: number and name | (home) | the pattern (VALUE); play, record, pads | documented |
| S2 | `rename` | the pattern name, one character at a time | SHIFT+WRITE | the name | documented |
| S14 | `test` | Korg's factory test pages: switch and LED, LCD, knob, encoder, XY pad, trigger pad, battery and power checks, memory, MIDI loop-back, card, sync and audio loop-back checks, and the versions of the main, boot, PCM, user and panel programs | power-on: PATTERN SET+1 | none known: it is a factory check | reported ([Hacktribe wiki: Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode)); code (the page names are strings in the 2.02 image; the code that draws them was not read) |

### Edit menu (stepped with < and >)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S3 | `edit.pattern-params` | one pattern parameter per page | MENU/ENTER | BPM, swing, beat, length, pattern level, MFX type, key, scale, chord set, gate arp, alternate 13-14 and 15-16, chain to, chain repeat | documented |
| S4 | `edit.part-params` | one part parameter per page | MENU/ENTER, > to page | last step, groove type and depth, voice assign, part priority, motion seq, pad velocity, scale mode | documented |
| S5 | `edit.step-edit` | the target step and its note, gate, velocity | MENU/ENTER, > to page | per-step trigger, note, gate time, velocity | documented |
| S6 | `edit.part-utility` | `PART UTILITY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S7 | `edit.global` | `GLOBAL PARAMETER` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S8 | `edit.data` | `DATA UTILITY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S9 | `edit.event` | `EVENT REC/PLAY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented; inferred (that it sits in the edit menu) |

### Sections

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S10 | `part-utility.page` | a utility | MENU/ENTER, > to page, MENU/ENTER | copy part, copy part sound, clear sequence, clear motion | documented |
| S11 | `global.page` | a global parameter | MENU/ENTER, > to page, MENU/ENTER | trigger mode, velocity curve, clock mode, knob mode, global MIDI channel, MIDI receive and send filters, sync polarity and unit, tempo lock, chain mode, touch scale range, LCD contrast, audio in thru, battery type, auto power off | documented |
| S12 | `data.page` | a data utility | MENU/ENTER, > to page, MENU/ENTER | export / import pattern, export / import all patterns, initialise pattern, export audio, export pattern-set audio, export chain audio, card format, factory reset, software update | documented |
| S13 | `event.page` | the event recorder or player | MENU/ENTER, > to page, MENU/ENTER | record a performance to the card, or play one back (CLOCK MODE = Internal only) | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `pattern` | hold until the screen lights; don't touch the panel while it starts | none | documented |
| M2 | `pattern` | MENU/ENTER | `edit.pattern-params` | | none | documented; inferred (the first page) |
| M3 | `edit.*` | > | next | | none | documented |
| M4 | `edit.*` | < | prev | | none | documented |
| M5 | `edit.*` | EXIT | `pattern` | | none | documented |
| M6 | `edit.part-utility` | MENU/ENTER | `part-utility.page` | | none | documented |
| M7 | `edit.global` | MENU/ENTER | `global.page` | | none | documented |
| M8 | `edit.data` | MENU/ENTER | `data.page` | | none | documented |
| M9 | `edit.event` | MENU/ENTER | `event.page` | | none | documented |
| M10 | `part-utility.page`, `global.page`, `data.page`, `event.page` | EXIT | back | | none | documented; inferred (one level) |
| M11 | `pattern` | SHIFT+WRITE | `rename` | | none | documented |
| M12 | `rename` | EXIT | `pattern` | | none | inferred |
| M13 | `pattern` | VALUE | same | selects another pattern; an unsaved edit is lost | bank select + program change | documented |
| M14 | `pattern` | SHIFT+TAP | `edit.pattern-params` | opens the BPM page | none | documented |
| M15 | `off` | power-on: PATTERN SET+1 | `test` | keys held while POWER is pressed; +1 gives the ALL group, PATTERN SET + 2, 3 or 4 SHIP, MAIN or PNL, MFX SEND + 1 or 2 EXT or SERV; MFX HOLD alone the XY calibration, PATTERN SET + STEP JUMP the XY test, PATTERN SET + MFX SEND the pad pressure measurement; stock and patched units alike | none | reported ([Hacktribe wiki: Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode)); code (the six group names are strings in the 2.02 image) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `global.page` | > to GLOBAL MIDI CH., VALUE, WRITE | documented |
| T2 | Follow external clock | `global.page` | CLOCK MODE = Auto or External | documented |
| T3 | Back up everything to the card | `data.page` | EXPORT ALL PATTERN | documented |
| T4 | Update the firmware | `data.page` | SOFTWARE UPDATE, with the update file on the card | documented |
| T5 | Export stems | `data.page` | EXPORT AUDIO | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `data.page` | FACTORY RESET returns every setting and pattern to the factory state | documented |
| K2 | `data.page` | CARD FORMAT erases the card; IMPORT ALL PATTERN replaces every pattern and the globals | documented |
| K3 | `data.page` | SOFTWARE UPDATE rewrites the firmware; recovery from a failed write is by JTAG ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) | documented; reported (the recovery) |
| K4 | M13 | selecting another pattern drops unsaved edits | documented |
| K5 | `test` | the test strings include WRITE CALIBRATION: the XY calibration writes its result to the unit; what the other checks write is not known | code (strings only); inferred (that it writes) |

## Remote navigation

Not on stock firmware. MIDI selects patterns and sets sound parameters, but nothing documented opens a page or reads
the screen. With BLECH patches installed, [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) presses buttons
and reads the display over SysEx (reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact order of the edit-menu sections on the unit, and which page MENU/ENTER opens first |
| Q2 | Whether EXIT from a section returns to its title or to the pattern screen |
| Q3 | How to leave the test pages, and which keys move between them |
