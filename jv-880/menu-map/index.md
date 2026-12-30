# Roland JV-880: menu map

The front panel of firmware 1.01, from the [owner's manual](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf)
and, for the test mode, Roland's service notes; the screen text of every page is also in IC17 (code). Complete at the
level of modes, edit sections and Utility functions; parameter pages are listed, not mapped one by one. Nothing was
watched on a unit. The same map sits beside the JV-1080's in [jv-1080/menu-map.md](https://wiki.jamtronix.com/jv-1080/menu-map/index.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATCH/PERFORM | switches patch play and performance play; its light is on in patch play | none | documented |
| C2 | EDIT, SYSTEM, RHYTHM, UTILITY | enter that mode; the same button again leaves | none | documented |
| C3 | CURSOR ◄, ► | move the cursor; with PARAM SHIFT and + or −, change the value wherever the cursor is | none | documented |
| C4 | DATA dial | change the value; turned while pressed, larger steps; pressed twice quickly, undo | none | documented |
| C5 | TONE SELECT/PARAM SHIFT; TONE SWITCH 1–4 | pick a tone to edit, or switch tones on and off; in performance play 1–3 are MUTE, MONITOR, INFO; in Utility 3 is COMPARE and 4 is ENTER | none | documented |
| C6 | VOLUME knob | the output level; pressed, it plays the current sound (preview) | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> patch_play: power
    off --> test: power-on EDIT+COMPARE
    patch_play --> perform_play: PATCH/PERFORM
    patch_play --> patch_edit: EDIT
    perform_play --> perform_edit: EDIT
    patch_play --> system: SYSTEM
    patch_play --> rhythm: RHYTHM
    patch_play --> utility: UTILITY
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `patch-play` | the patch group, number and name | (home) | choose a patch | documented; home inferred |
| S2 | `perform-play` | the performance and its parts | PATCH/PERFORM | choose a performance; mute, monitor, part info | documented |
| S3 | `patch-edit` | a patch parameter page: common, then per tone wave, LFO, pitch, TVF, TVA, output | EDIT | every patch parameter | documented |
| S4 | `perform-edit` | a performance parameter page: common, effects, each part's MIDI, patch, level, pan, key range | PATCH/PERFORM, EDIT | every performance parameter | documented |
| S5 | `system` | the system pages: master tune, MIDI switches and channels, unit number, outputs | SYSTEM | system settings | documented |
| S6 | `rhythm` | the rhythm setup, key by key | RHYTHM | rhythm tones | documented |
| S7 | `utility.write` | Patch, Perf or Rhythm Write | UTILITY | store the temporary data | documented |
| S8 | `utility.copy` | Patch, Perf or Rhythm Copy | UTILITY, DATA dial | copy between memories | documented |
| S9 | `utility.initialize` | Patch, Perf or Rhythm Initialize | UTILITY, DATA dial x2 | reset the temporary data | documented |
| S10 | `utility.card` | Data Card | UTILITY, DATA dial x3 | format and use a DATA card | documented |
| S11 | `utility.temporary-dump` | Temporary Dump | UTILITY, DATA dial x4 | send the temporary data as DT1 | documented |
| S12 | `utility.load-patch` | Load Patch, single or group | UTILITY, DATA dial x5 | load patches into a performance | documented |
| S13 | `utility.protect` | Memory Protect | UTILITY, DATA dial x6 | internal memory write protect | documented |
| S14 | `utility.factory` | Factory Preset | UTILITY, DATA dial x7 | ENTER resets all memory to the factory data | documented |
| S15 | `utility.rom-play` | ROM Play | UTILITY, DATA dial x8 | pick a demo song, play it | documented |
| S16 | `test` | the version and date, then the test menu | power-on: EDIT+TONE SWITCH 3 | eleven tests by the DATA dial and CURSOR | documented |

The order of the Utility functions is the manual's; that the DATA dial steps through them in this order is inferred.

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `patch-play` | | none | documented; the landing state inferred |
| M2 | `off` | power-on: EDIT+TONE SWITCH 3 | `test` | TONE SWITCH 3 is COMPARE | none | documented |
| M3 | `patch-play` | PATCH/PERFORM | `perform-play` | | none | documented |
| M4 | `perform-play` | PATCH/PERFORM | `patch-play` | | none | documented |
| M5 | `patch-play` | EDIT | `patch-edit` | | none | documented |
| M6 | `perform-play` | EDIT | `perform-edit` | | none | documented |
| M7 | `patch-play`, `perform-play` | SYSTEM | `system` | | none | documented |
| M8 | `patch-play`, `perform-play` | RHYTHM | `rhythm` | | none | documented |
| M9 | `patch-play`, `perform-play` | UTILITY | `utility.write` | | none | documented; the first function inferred |
| M10 | `utility.*` | DATA dial | next | the cursor on the function name | none | documented; the order inferred |
| M11 | `utility.*` | DATA dial back | prev | | none | inferred |
| M12 | `patch-edit`, `perform-edit`, `system`, `rhythm`, `utility.*` | the same mode button again | back | | none | documented |
| M13 | `utility.write`, `utility.copy`, `utility.factory` | TONE SWITCH 4 | same | ENTER: the operation runs | none | documented |
| M14 | `test` | test 11, DATA | `patch-play` | exit test mode | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the program version and date | `test` | read the first screen, then test 11 to leave | documented |
| T2 | Back up the current edit | `utility.temporary-dump` | run it with a computer recording SysEx | documented |
| T3 | Let SysEx write user memory | `utility.protect` | protect off | documented |
| T4 | Set the unit number (device ID + 1) | `system` | unit number | documented |
| T5 | Hear the demo songs | `utility.rom-play` | play | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `test` | test 10 initialises memory to the factory presets | documented |
| K2 | `utility.factory` | ENTER returns every memory to the factory data | documented |
| K3 | `utility.write` | overwrites the destination memory | documented |
| K4 | `utility.card` | formatting erases the card | documented |

## Remote navigation

No. The 1.01 code has no message that presses a key or reads the screen: the LCD is written and never read back, and
the panel is scanned locally (code; [midi-undocumented.md](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md)). A script doesn't need to navigate,
though: DT1 messages set every parameter of the temporary and stored memories, RQ1 reads them back, and program changes
with bank select choose any patch or performance ([midi-documented.md](https://wiki.jamtronix.com/jv-880/midi-documented/index.md#messages)). What mode the
panel is in can't be read.

### Traps for a script

None: no script can drive the panel.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact screen text of each page as the unit shows it; IC17 holds the templates, nothing was seen on a unit |
| Q2 | Which mode the unit starts in after power-on |
