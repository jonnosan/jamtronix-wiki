# Roland R-8, R-8M and R-8 MkII: menu map

For the R-8, from its [owner's manual](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf); the R-8 MkII works the same
way with more functions. The R-8 has six main modes, each chosen by its MODE button (SONG, PATTERN, MIDI, INST ASSIGN,
CARD, UTILITY), and three edit modes (SOUND, PERFORM, FEEL) that can be opened from any main mode and are left with
the same button or any MODE button. Each mode opens on a menu page of numbered functions: a numerical key opens one,
EXIT goes back to the menu, PAGE shows the next page of the menu. Values change with -1/OFF and +1/ON, the VALUE
slider or the numerical keys. Mapped here: the modes, the MIDI menu, the card and utility functions named in the
manual, the sync page, the initialise keys of all three models and the R-8 MkII test mode as far as it is known.
The pattern, song and edit functions are not listed one by one. The R-8M (patches instead of patterns) is not mapped
beyond its initialise keys. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Pads 1–16, PAD BANK | play instruments, with velocity and pressure; banks A–M of pad assignments. With SHIFT, pad 16 opens the sync page | notes on the basic channel | documented |
| C2 | MODE buttons: SONG, PATTERN, MIDI, INST ASSIGN, CARD, UTILITY | choose a main mode and show its menu | program change selects patterns or feel patches, not modes | documented |
| C3 | EDIT buttons: SOUND, PERFORM, FEEL | open an edit mode; pressed again, back to the main mode | none | documented |
| C4 | Numerical keys 0–9 | choose a menu function; enter numbers | none | documented |
| C5 | EXIT, ENTER | back to the menu; confirm | none | documented |
| C6 | PAGE, CURSOR ◀ ▶, SELECT | next menu page; move the cursor; choose a parameter or section | none | documented |
| C7 | -1/OFF, +1/ON, VALUE slider | change the value | VALUE pedal jack | documented |
| C8 | START/STOP, SHIFT | run and stop (SHIFT + START/STOP starts a song in the manual's examples); the second functions | Start, Stop, Continue in MIDI sync | documented |
| C9 | MULTI, SCOPE, MACRO, DEFINE, CANCEL, FUNCTION, ROLL, FLAM, TEMPO, LEVEL | multi assign, editing scope, macro notes, user functions, rolls and flams, tempo, level | none | documented |
| C10 | POWER | on and off | none | documented |
| C11 | Function display, graphic display | the LCD: menu and parameter text above, a grid of the pattern below; contrast set by a knob on the rear edge | none (no screen read found in the code) | documented; remote code |
| C12 | VOLUME slider | the overall output level | none | documented |
| C13 | Tempo indicator | a light by START/STOP | none | documented |
| C14 | Sockets: PHONES, OUTPUT L (MONO) and R, MULTI OUTPUT 1–8, MIDI IN, OUT and THRU, TAPE SYNC IN and OUT, START/STOP, VALUE, DC IN | audio out, MIDI, tape sync, footswitch, expression pedal, power | — | documented |
| C15 | ROM card slot, RAM card slot | an SN-R8 sound card; an M-256E RAM card for data | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> song: power-on
    off --> init: power-on, PAGE+SELECT
    song --> pattern: PATTERN
    pattern --> song: SONG
    song --> midi: MIDI
    song --> inst: INST ASSIGN
    song --> card: CARD
    song --> util: UTILITY
    song --> edit: SOUND, PERFORM, FEEL
    song --> sync: SHIFT+16
    midi --> midi: 1-8, EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `song.menu` | the Song mode menu: PLAY, WRITE and more pages | (home) | the song | documented; home inferred |
| S2 | `pattern.menu` | the Pattern mode menu | PATTERN | the pattern; real-time writing (3) and step writing (2) | documented |
| S3 | `midi.menu` | the MIDI mode menu | MIDI | | documented |
| S4 | `midi.txch` | TX CH | MIDI, 1 | each instrument's transmit channel (tap its pad) | documented |
| S5 | `midi.rxch` | RX CH | MIDI, 2 | receive channel of the instrument section (the basic channel) and of performance sections 1–4 | documented |
| S6 | `midi.note` | NOTE # | MIDI, 3 | each instrument's note number | documented |
| S7 | `midi.switch` | FUNCTION | MIDI, 4 | channel message, note off, pan, program change, exclusive receive | documented |
| S8 | `midi.ctrl` | CTRL CHG | MIDI, 5 | which instrument and parameter each controller carries | documented |
| S9 | `midi.perf` | PFM SECT | MIDI, 6 | each performance section's instrument, parameter, centre note, key follow | documented |
| S10 | `midi.noteinit` | NT # INIT | MIDI, 7 | | documented |
| S11 | `midi.bulk` | BLK DUMP | MIDI, 8 | ALL, SEQ, SETUP or one pattern, then ENTER, ENTER | documented |
| S12 | `inst.menu` | the Instrument Assign menu | INST ASSIGN | assignments; INIT (3) | documented |
| S13 | `card.menu` | the Card mode menu | CARD | | documented |
| S14 | `card.loadram` | LOAD RAM | CARD, 1 | group and bank | inferred (numbering from the R-8 MkII service notes) |
| S15 | `card.saveram` | SAVE RAM | CARD, 2 | group and bank | documented |
| S16 | `card.format` | FORMAT | CARD, 3 | card name | documented |
| S17 | `card.loadrom` | LOAD ROM | CARD, 4 | sound only, or sound and demo | documented |
| S18 | `util.menu` | the Utility menu | UTILITY | | documented |
| S19 | `util.songclr` | SONG CLR | UTILITY, 1 | | documented |
| S20 | `util.ptnclr` | PTN CLR | UTILITY, 2 | | documented |
| S21 | `util.avail` | AVAIL: memory left for songs and patterns, in per cent | UTILITY, 3 | | documented |
| S22 | `edit.sound` | Sound Edit | SOUND | pitch, decay, nuance, output, assign type, curve; ENTER also sends the instrument's parameters as SysEx | documented |
| S23 | `edit.perform` | Performance Edit | PERFORM | each pad's pitch, decay, nuance, pan | documented |
| S24 | `edit.feel` | Feel Edit | FEEL | groove, random factors, instrument switches | documented |
| S25 | `sync` | Sync Mode | SHIFT+16 | INTERNAL, MIDI or TAPE | documented |
| S26 | `init.page` | the initialise page | power-on: PAGE+SELECT | | documented |
| S27 | `init.confirm` | Are you sure? | power-on: PAGE+SELECT, ENTER | | documented |
| S28 | `test.menu` | the test mode's first page, LED orange (R-8 MkII) | unknown | | reported (MkII service notes) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `song.menu` | | none | inferred |
| M2 | `off` | power-on: PAGE+SELECT | `init.page` | R-8, R-8 MkII | none | documented |
| M3 | `off` | power-on: CURSOR ▶+ENTER | `init.page` | R-8M (shows INITIALIZE) | none | documented |
| M4 | `init.page` | ENTER | `init.confirm` | | none | documented |
| M5 | `init.confirm` | ENTER | `song.menu` | erases and restores everything | none | documented; end state inferred |
| M6 | `init.page`, `init.confirm` | EXIT | `song.menu` | leaves without initialising | none | documented (R-8M); end state inferred |
| M7 | `any` | SONG | `song.menu` | | none | documented |
| M8 | `any` | PATTERN | `pattern.menu` | | none | documented |
| M9 | `any` | MIDI | `midi.menu` | | none | documented |
| M10 | `any` | INST ASSIGN | `inst.menu` | | none | documented |
| M11 | `any` | CARD | `card.menu` | | none | documented |
| M12 | `any` | UTILITY | `util.menu` | | none | documented |
| M13 | `any` | SOUND | `edit.sound` | | none | documented |
| M14 | `any` | PERFORM | `edit.perform` | | none | documented |
| M15 | `any` | FEEL | `edit.feel` | | none | documented |
| M16 | `edit.sound` | SOUND | back | the same edit button again (likewise PERFORM, FEEL) | none | documented |
| M17 | `midi.menu` | 1 | `midi.txch` | | none | documented |
| M18 | `midi.menu` | 2 | `midi.rxch` | | none | documented |
| M19 | `midi.menu` | 3 | `midi.note` | | none | documented |
| M20 | `midi.menu` | 4 | `midi.switch` | | none | documented |
| M21 | `midi.menu` | 5 | `midi.ctrl` | | none | documented |
| M22 | `midi.menu` | 6 | `midi.perf` | | none | documented |
| M23 | `midi.menu` | 7 | `midi.noteinit` | | none | documented |
| M24 | `midi.menu` | 8 | `midi.bulk` | | none | documented |
| M25 | `midi.*` | EXIT | `midi.menu` | | none | documented |
| M26 | `card.menu` | 1 | `card.loadram` | | none | inferred |
| M27 | `card.menu` | 2 | `card.saveram` | | none | documented |
| M28 | `card.menu` | 3 | `card.format` | | none | documented |
| M29 | `card.menu` | 4 | `card.loadrom` | | none | documented |
| M30 | `card.*` | EXIT | `card.menu` | | none | documented |
| M31 | `util.menu` | 1 | `util.songclr` | | none | documented |
| M32 | `util.menu` | 2 | `util.ptnclr` | | none | documented |
| M33 | `util.menu` | 3 | `util.avail` | | none | documented |
| M34 | `util.*` | EXIT | `util.menu` | | none | documented |
| M35 | `song.menu`, `pattern.menu` | SHIFT+16 | `sync` | stopped | none | documented |
| M36 | `sync` | EXIT | back | | none | inferred |
| M37 | `test.menu` | EXIT | `song.menu` | then ENTER at "Are you sure?" | none | reported (MkII service notes); end state inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything over MIDI | `midi.bulk` | 1 (ALL), ENTER, ENTER | documented |
| T2 | Let a computer send data in | `midi.switch` | exclusive ON; the R-8 must be stopped | documented |
| T3 | Follow MIDI clock | `sync` | MIDI | documented |
| T4 | Change patterns from a sequencer | `midi.switch` | program change ON; Pattern Play mode | documented |
| T5 | Load a sound card's instruments | `card.loadrom` | 1 (sound) or 2 (sound and demo) | documented |
| T6 | Save to a RAM card | `card.saveram` | protect switch off first | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M5 | erases all data and restores the factory set | documented |
| K2 | `util.songclr`, `util.ptnclr` | clear all songs or all patterns | documented |
| K3 | `card.format` | erases the card | documented |
| K4 | `card.loadram`, `card.loadrom` | replace the matching data in memory | documented |
| K5 | `test.menu` | entering the test mode erases the user data (R-8 MkII) | reported |
| K6 | `midi.switch` | with exclusive ON, received data replaces memory whenever the R-8 is stopped | documented |

## Remote navigation

No. Notes, controllers, program change (patterns and feel patches), clock and transport reach the R-8 over MIDI,
and SysEx reads and writes its memory, but nothing presses a button or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which mode the R-8 starts in after power-on |
| Q2 | The Song, Pattern and edit menus page by page |
| Q3 | The R-8 MkII test mode's entry keys, and the R-8M's menus |
