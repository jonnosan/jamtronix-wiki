# Roland JV-880 and JV-1080: menu map

Both units' front panels, from their owner's manuals ([JV-880](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf),
[JV-1080](https://static.roland.com/assets/media/pdf/JV-1080_OM.pdf)), and the test modes from Roland's service notes.
States of the JV-880 are in the groups `jv880` and `jv880-utility`, those of the JV-1080 in `jv1080`,
`jv1080-system` and `jv1080-utility`. Complete at the level of modes, edit sections and Utility functions; parameter
pages are listed, not mapped one by one. **Nothing was watched on a unit.** The JV-1080's 1.02 program was read for its
test mode ([K2](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#K2)); the moves here are from the documents.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | JV-880: PATCH/PERFORM | switches patch play and performance play | none | documented |
| C2 | JV-880: EDIT, SYSTEM, RHYTHM, UTILITY | enter that mode; the same button again leaves | none | documented |
| C3 | JV-880: CURSOR ◄, ► | move the cursor; with PARAM SHIFT and + or −, change the value wherever the cursor is | none | documented |
| C4 | JV-880: DATA dial | change the value; pressed twice quickly, undo | none | documented |
| C5 | JV-880: TONE SELECT/PARAM SHIFT; TONE SWITCH 1–4 | pick a tone to edit, or switch tones on and off; in performance play 1–3 are MUTE, MONITOR, INFO; in Utility 3 is COMPARE and 4 is ENTER | none | documented |
| C6 | JV-1080: PATCH, PERFORM (SHIFT + PERFORM: GM), RHYTHM | play modes | none | documented |
| C7 | JV-1080: SYSTEM, UTILITY | system settings; write, copy, bulk dump and the other utilities | none | documented |
| C8 | JV-1080: FUNCTION SELECT (under the display), PAGE ▲ ▼, CURSOR ◄ ► | pick a section or command, page through, move the cursor | none | documented |
| C9 | JV-1080: VALUE knob, INC, DEC | change the value; the knob pressed plays a preview, pressed twice quickly undoes | none | documented |
| C10 | JV-1080: SHIFT, ENTER, EXIT | second functions; confirm; leave a screen | none | documented |
| C11 | JV-1080: USER/CARD, PRESET, EXP, A–D, number buttons | choose a group, bank and number; pick a part or tone | program change and bank select | documented |
| C12 | JV-1080: EFFECT ON/OFF, PREVIEW | the effect switches; a test note | none | documented |
| C13 | JV-1080: PARAMETER, PALETTE, 1-8/9-16 | PARAMETER lit: FUNCTION SELECT picks a parameter group to edit (the way into the edit pages); PALETTE: one parameter for several tones or parts; 1-8/9-16: the part group | none | documented |
| C14 | JV-1080: VOLUME knob | the level of MIX OUT and PHONES | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> jv880_patch_play: power, JV-880
    off --> jv880_test: power-on EDIT+COMPARE
    jv880_patch_play --> jv880_perform_play: PATCH/PERFORM
    jv880_patch_play --> jv880_patch_edit: EDIT
    jv880_patch_play --> jv880_system: SYSTEM
    jv880_patch_play --> jv880_rhythm: RHYTHM
    jv880_patch_play --> jv880_utility: UTILITY
    off --> jv1080_patch: power, JV-1080
    jv1080_patch --> jv1080_perform: PERFORM
    jv1080_patch --> jv1080_gm: SHIFT+PERFORM
    jv1080_patch --> jv1080_rhythm: RHYTHM
    jv1080_patch --> jv1080_patch_edit: PARAMETER
    jv1080_patch --> jv1080_system: SYSTEM
    jv1080_patch --> jv1080_utility: UTILITY
    jv1080_patch --> jv1080_rom_play: SHIFT+ENTER
    jv1080_rom_play --> jv1080_test: two buttons held + VALUE
```

## States

### JV-880

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `jv880.patch-play` | the patch group, number and name | (home) | choose a patch | documented; home inferred |
| S2 | `jv880.perform-play` | the performance and its parts | PATCH/PERFORM | choose a performance; mute, monitor, part info | documented |
| S3 | `jv880.patch-edit` | a patch parameter page: common, then per tone wave, LFO, pitch, TVF, TVA, output | EDIT | every patch parameter | documented |
| S4 | `jv880.perform-edit` | a performance parameter page: common, effects, each part's MIDI, patch, level, pan, key range | PATCH/PERFORM, EDIT | every performance parameter | documented |
| S5 | `jv880.system` | the system pages: master tune, MIDI switches and channels, unit number, outputs | SYSTEM | system settings | documented |
| S6 | `jv880.rhythm` | the rhythm setup, key by key | RHYTHM | rhythm tones | documented |
| S7 | `jv880-utility.write` | Patch, Perf or Rhythm Write | UTILITY | store the temporary data | documented |
| S8 | `jv880-utility.copy` | Patch, Perf or Rhythm Copy | UTILITY, DATA dial | copy between memories | documented |
| S9 | `jv880-utility.initialize` | Patch, Perf or Rhythm Initialize | UTILITY, DATA dial x2 | reset the temporary data | documented |
| S10 | `jv880-utility.card` | Data Card | UTILITY, DATA dial x3 | format and use a DATA card | documented |
| S11 | `jv880-utility.temporary-dump` | Temporary Dump | UTILITY, DATA dial x4 | send the temporary data as DT1 | documented |
| S12 | `jv880-utility.load-patch` | Load Patch, single or group | UTILITY, DATA dial x5 | load patches into a performance | documented |
| S13 | `jv880-utility.protect` | Memory Protect | UTILITY, DATA dial x6 | internal memory write protect | documented |
| S14 | `jv880-utility.factory` | Factory Preset | UTILITY, DATA dial x7 | ENTER resets all memory to the factory data | documented |
| S15 | `jv880-utility.rom-play` | ROM Play | UTILITY, DATA dial x8 | pick a demo song, play it | documented |
| S16 | `jv880.test` | the ROM version and date, then the test menu | power-on: EDIT+TONE SWITCH 3 | eleven tests by the DATA dial and CURSOR | documented |

The order of the JV-880's Utility functions is the manual's; that the DATA dial steps through them in this order is
inferred.

### JV-1080

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S17 | `jv1080.patch` | the patch group, bank, number and name | (home) | choose a patch | documented; home inferred (the power-up mode sets it) |
| S18 | `jv1080.perform` | the performance and part | PERFORM | choose a performance | documented |
| S19 | `jv1080.gm` | GM mode | SHIFT+PERFORM | a General MIDI module | documented |
| S20 | `jv1080.rhythm` | the rhythm set | RHYTHM | choose a rhythm set | documented |
| S21 | `jv1080.patch-edit` | the patch sections: COMMON, WAVE, LFO, PITCH, TVF, TVA and the control and effect pages, by FUNCTION SELECT | PARAMETER | every patch parameter | documented |
| S22 | `jv1080.perform-edit` | the performance sections: COMMON, EFFECTS, MIDI, PART, PITCH, PAN, LEVEL | PERFORM, PARAMETER | every performance parameter | documented |
| S23 | `jv1080.rhythm-edit` | the rhythm sections: COMMON, EFFECTS, CONTROL, WAVE, PITCH, TVF, TVA | RHYTHM, PARAMETER | every rhythm parameter | documented |
| S24 | `jv1080-system.setup` | SETUP: display, power-up mode, outputs | SYSTEM | | documented |
| S25 | `jv1080-system.midi` | MIDI: unit number, channels, receive switches | SYSTEM, PAGE ▼ | | documented; the page key inferred |
| S26 | `jv1080-system.tune` | TUNE: master tune, scale tune | SYSTEM, PAGE ▼ x2 | | documented; the page key inferred |
| S27 | `jv1080-system.preview` | PREVIEW: the test notes | SYSTEM, PAGE ▼ x3 | | documented; the page key inferred |
| S28 | `jv1080-utility.write` | WRITE: destination (user or card) | UTILITY | ENTER stores | documented |
| S29 | `jv1080-utility.copy` | COPY | UTILITY, PAGE ▼ | | documented; the page key inferred |
| S30 | `jv1080-utility.initialize` | INITIALIZE | UTILITY, PAGE ▼ x2 | | documented; the page key inferred |
| S31 | `jv1080-utility.protect` | PROTECT | UTILITY, PAGE ▼ x3 | internal write protect | documented; the page key inferred |
| S32 | `jv1080-utility.card` | CARD | UTILITY, PAGE ▼ x4 | DATA card functions | documented; the page key inferred |
| S33 | `jv1080-utility.block-copy` | BLOCK COPY | UTILITY, PAGE ▼ x5 | copy a range of memories | documented; the page key inferred |
| S34 | `jv1080-utility.bulk-dump` | BULK DUMP | UTILITY, PAGE ▼ x6 | send memories as DT1 | documented; the page key inferred |
| S35 | `jv1080-utility.factory` | FACTORY PRESET | UTILITY, PAGE ▼ x7 | ENTER returns everything to the factory data | documented; the page key inferred |
| S36 | `jv1080.rom-play` | the ROM Play screen | SHIFT+ENTER | play the three demo songs | documented |
| S37 | `jv1080.test` | the test menu with the version at the top right | SHIFT+ENTER, PAGE ▲+PAGE ▼+VALUE | six tests by the number buttons | documented; the held buttons inferred |

The JV-1080's Utility functions are on Utility menu screens chosen with FUNCTION SELECT; their order here is the
manual's, and stepping them with PAGE is inferred.

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `jv880.patch-play` | JV-880 | none | documented; the landing state inferred |
| M2 | `off` | power-on: EDIT+TONE SWITCH 3 | `jv880.test` | JV-880; TONE SWITCH 3 is COMPARE | none | documented |
| M3 | `jv880.patch-play` | PATCH/PERFORM | `jv880.perform-play` | | none | documented |
| M4 | `jv880.perform-play` | PATCH/PERFORM | `jv880.patch-play` | | none | documented |
| M5 | `jv880.patch-play` | EDIT | `jv880.patch-edit` | | none | documented |
| M6 | `jv880.perform-play` | EDIT | `jv880.perform-edit` | | none | documented |
| M7 | `jv880.patch-play`, `jv880.perform-play` | SYSTEM | `jv880.system` | | none | documented |
| M8 | `jv880.patch-play`, `jv880.perform-play` | RHYTHM | `jv880.rhythm` | | none | documented |
| M9 | `jv880.patch-play`, `jv880.perform-play` | UTILITY | `jv880-utility.write` | | none | documented; the first function inferred |
| M10 | `jv880-utility.*` | DATA dial | next | the cursor on the function name | none | documented; the order inferred |
| M11 | `jv880-utility.*` | DATA dial back | prev | | none | inferred |
| M12 | `jv880.patch-edit`, `jv880.system`, `jv880.rhythm`, `jv880-utility.*` | the same mode button again | back | | none | documented |
| M13 | `jv880-utility.write`, `jv880-utility.copy`, `jv880-utility.factory` | TONE SWITCH 4 | same | ENTER: the operation runs | none | documented |
| M14 | `jv880.test` | test 11, DATA | `jv880.patch-play` | exit test mode | none | documented |
| M15 | `off` | power | `jv1080.patch` | JV-1080 | none | documented; the landing state inferred |
| M16 | `jv1080.patch`, `jv1080.rhythm`, `jv1080.gm` | PERFORM | `jv1080.perform` | | none | documented |
| M17 | `jv1080.perform`, `jv1080.rhythm`, `jv1080.gm` | PATCH | `jv1080.patch` | | none | documented |
| M18 | `jv1080.patch`, `jv1080.perform`, `jv1080.rhythm` | SHIFT+PERFORM | `jv1080.gm` | | none | documented |
| M19 | `jv1080.patch`, `jv1080.perform`, `jv1080.gm` | RHYTHM | `jv1080.rhythm` | | none | documented |
| M20 | `jv1080.patch` | PARAMETER | `jv1080.patch-edit` | | none | documented |
| M21 | `jv1080.perform` | PARAMETER | `jv1080.perform-edit` | | none | documented |
| M22 | `jv1080.rhythm` | PARAMETER | `jv1080.rhythm-edit` | | none | documented |
| M23 | `jv1080.patch-edit` | EXIT | `jv1080.patch` | | none | documented |
| M24 | `jv1080.perform-edit` | EXIT | `jv1080.perform` | | none | documented |
| M25 | `jv1080.rhythm-edit` | EXIT | `jv1080.rhythm` | | none | documented |
| M26 | `jv1080.patch`, `jv1080.perform`, `jv1080.rhythm` | SYSTEM | `jv1080-system.setup` | | none | documented |
| M27 | `jv1080.patch`, `jv1080.perform`, `jv1080.rhythm` | UTILITY | `jv1080-utility.write` | | none | documented |
| M28 | `jv1080-system.*`, `jv1080-utility.*` | PAGE ▼ | next | | none | inferred |
| M29 | `jv1080-system.*`, `jv1080-utility.*` | PAGE ▲ | prev | | none | inferred |
| M30 | `jv1080-system.*`, `jv1080-utility.*` | EXIT | back | | none | documented |
| M31 | `jv1080-utility.write`, `jv1080-utility.copy`, `jv1080-utility.factory`, `jv1080-utility.bulk-dump` | ENTER | same | the operation runs | none | documented |
| M32 | `jv1080.patch`, `jv1080.perform` | SHIFT+ENTER | `jv1080.rom-play` | | none | documented |
| M33 | `jv1080.rom-play` | EXIT | `jv1080.patch` | stopped | none | documented; the landing state inferred |
| M34 | `jv1080.rom-play` | PAGE ▲+PAGE ▼+VALUE | `jv1080.test` | internal memory initialised | none | documented; the held buttons inferred |
| M35 | `jv1080.test` | 8/16, VALUE | `jv1080.perform` | factory data loaded | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the JV-880's program version and date | `jv880.test` | read the first screen, then test 11 to leave | documented |
| T2 | Back up the JV-1080's user memory | `jv1080-utility.bulk-dump` | ENTER, with a computer recording SysEx | documented |
| T3 | Back up the JV-880's edit | `jv880-utility.temporary-dump` | run it | documented |
| T4 | Let SysEx write user memory | `jv880-utility.protect` or `jv1080-utility.protect` | protect off | documented |
| T5 | Set the unit number (device ID + 1) | `jv880.system` or `jv1080-system.midi` | unit number | documented |
| T6 | Hear the demo songs | `jv880-utility.rom-play` or `jv1080.rom-play` | play | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M34 | the JV-1080's test mode initialises internal memory when entered | documented |
| K2 | M35 | leaving the JV-1080's test mode loads the factory data | documented |
| K3 | `jv880.test` | test 10 initialises memory to the factory presets | documented |
| K4 | `jv880-utility.factory`, `jv1080-utility.factory` | ENTER returns every memory to the factory data | documented |
| K5 | `jv880-utility.write`, `jv1080-utility.write` | overwrites the destination memory | documented |
| K6 | `jv880-utility.card`, `jv1080-utility.card` | formatting erases the card | documented |

## Remote navigation

No. Neither unit has a documented or reported message that presses a key or reads the screen. A script doesn't need
to navigate, though: DT1 messages set every parameter of the temporary and stored memories directly, RQ1 reads them
back, and program changes with bank select choose any patch or performance
([midi-documented.md](https://wiki.jamtronix.com/jv-1080/midi-documented/index.md#messages)). What mode the panel is in can't be read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The screen text of each page; nothing here was seen on a unit |
| Q2 | The two buttons held for the JV-1080's test mode; the scan shows two arrows |
| Q3 | How the JV-1080's Utility functions are laid out over its Utility menu screens |
| Q4 | Which mode each unit starts in when the power-up setting is left at its default |
