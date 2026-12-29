# BOSS VF-1: menu map

Every page group of the front panel, for system versions 1.10 to 1.13 (1.00 lacks the 101st patches and Speaker
Modeling, and 1.12 adds NRM(TAP) to the Assign pages). The rows come from the owner's manual and Roland's update
readmes; **nothing was watched on a unit, and the rows do not draw on the firmware**, except where a row says code
(the take-care rows on the update and the power-on keys, and Remote navigation). The map is complete at the level of pages: the
patch-edit row is mapped by kind of page (each Assign, category, name, algorithm display, effect pages, master),
because the manual shows the split of every effect's parameters across screens only by example.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route vf-1 STATE` prints a
route.

## Panel

Six buttons, one knob that turns and pushes, and the input knob whose push is the power switch. Status is on the
LCD; there are no LEDs.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (push the INPUT knob) | on and off | none | documented |
| C2 | INPUT L, INPUT R (the concentric knob, turned) | analogue input levels; not stored | none | documented |
| C3 | UTILITY | opens the row of utility icons from Play mode; from inside a utility function, back to Play mode | none | documented |
| C4 | WRITE | opens the copy / write screen; pressed there, writes. On the PC MAP page, stores the map | none | documented |
| C5 | EXIT | back one level; a cancel | none | documented |
| C6 | CATEGORY | opens Category Search. Held while turning NUMBER/VALUE: fast. Held with WRITE on an effect page: Effect Copy | none | documented |
| C7 | PARAMETER ◄, PARAMETER ► | the next or previous field and page. **SKIP**: hold the one for the way you want and press the other, to jump to the first parameter of the next or previous effect | none | documented |
| C8 | NUMBER/VALUE (turned) | in Play mode the patch (order PA → PB → UA → UB → PA); elsewhere the value or choice under the cursor | a program change, in Play mode only (M8) | documented |
| C9 | EFFECTS/ENTER (the knob, pushed) | in Play mode EFFECTS on or off; elsewhere ENTER; on the algorithm display and effect pages it switches the chosen effect on or off | a CC, through an Assign with target Effects On/Off (M10) | documented |
| C10 | CTL 1, CTL 2 (footswitches on the pedal jack) | what SYSTEM page 3 says: EFFECTS ON/OFF, TUNER, NUMBER DOWN, NUMBER UP or ASSIGNABLE | the same functions by CC through an Assign, where one exists | documented; inferred (remote) |
| C11 | EXP PEDAL | a source for the Assigns (foot volume in many presets) | a CC through an Assign | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: POWER
    off --> version: EFFECTS ENTER held
    off --> flash: WRITE and PARAMETER left held
    version --> play: after 5 s
    flash --> off: switch off after 40 s
    play --> category: CATEGORY
    category --> play_category: ENTER on a patch
    play_category --> play: EXIT
    play --> edit: PARAMETER right
    edit --> play: EXIT from the algorithm display
    edit --> effect_copy: CATEGORY and WRITE
    play --> write: WRITE
    edit --> write: WRITE
    write --> play: WRITE or EXIT
    play --> utility: UTILITY
    utility --> tuner: ENTER
    utility --> system: ENTER
    utility --> global: ENTER
    utility --> reset: ENTER
    utility --> midi: ENTER
    midi --> dumping: ENTER on BULK DUMP
    midi --> receiving: data on BULK LOAD
    reset --> play: ENTER twice
```

## States

The display has a level meter at the left and, at the top, a MIDI indicator and the fields `EFFECTS:` and
`CATEGORY:`. "Set here" gives ranges; on any value page, holding CATEGORY while turning goes faster.

### Play, power-on and update

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank and number (PA, PB, UA, UB; underlined when edited and not stored), the patch name, the algorithm name, the category icon, `EFFECTS: On` or `OFF`, `CATEGORY: OFF` | (home) | the patch (turn); EFFECTS on or off (push). Patch changes from the panel, the footswitches and MIDI work only here | documented |
| S2 | `play-category` | as `play`, with `CATEGORY: On` and the category's icon | CATEGORY, EFFECTS/ENTER, EFFECTS/ENTER | turning steps only through that category's patches | documented |
| S3 | `version` | `VF-1 Ver x.xx` | power-on: EFFECTS/ENTER | nothing; about five seconds | documented |
| S4 | `flash.update` | `Flash Update` | power-on: WRITE+PARAMETER ◄ | nothing: it waits for the update files on MIDI IN | documented |
| S5 | `flash.receiving` | a digit for each piece (`1` … `E`) and longer numbers; the MIDI indicator flickers | power-on: WRITE+PARAMETER ◄, send the first update file | nothing | documented (Roland Germany's readme); reported |
| S6 | `flash.done` | `NOW initializing! TURN OFF, After 40 seconds.` | power-on: WRITE+PARAMETER ◄, send the first update file, send the other update files | nothing: wait 40 s and switch off | documented |

### Category Search

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S7 | `category.list` | eighteen categories on three screens of six, a marker at the right edge | CATEGORY | the category: E.GUITAR, A.GUITAR, BASS, KEYBOARD, VOCAL, GROOVE, REVERB, RSS, STUDIO, MASTER, OTHERS1–3, ALL, PRESET-A, PRESET-B, USER-A, USER-B; PARAMETER changes the screen | documented |
| S8 | `category.patches` | the patches of that category, with `SELECT: PUSH(ENT)` | CATEGORY, EFFECTS/ENTER | the patch | documented |

### Patch edit row

The pages form one row, left to right: Assign 1–4, category, name, algorithm display, the effect pages, master.
PARAMETER ◄ and ► step through the fields of a page and then on to the next page; EXIT from any page returns to the
algorithm display, and EXIT there to Play mode with the edits kept. Every change is to the edit buffer until it is
written.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S9 | `edit.assign-1` | Assign 1 on four screens: on/off and TARGET; TARGET MIN and MAX; SOURCE TYPE and MODE; SOURCE MIN and MAX | PARAMETER ►, PARAMETER ◄ to page | target (per algorithm), its range, source (EXP pedal, CONTROL 1/2, MIDI CC 1–31 and 64–95), mode (NORMAL, TOGGLE; NRM(TAP) from 1.12), source range. A push on any field switches the Assign on or off | documented; reported (NRM(TAP)) |
| S10 | `edit.assign-2` | Assign 2, the same four screens | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S11 | `edit.assign-3` | Assign 3 | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S12 | `edit.assign-4` | Assign 4 | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S13 | `edit.category` | the patch's category | PARAMETER ►, PARAMETER ◄ x2 | E.GUITAR … OTHERS3 (not ALL, the bank groups or the presets) | documented |
| S14 | `edit.name` | the name, 13 characters, with a cursor | PARAMETER ►, PARAMETER ◄ | PARAMETER moves the cursor, turning changes the character, a push changes its kind (capitals, small letters, digits and signs, space) | documented |
| S15 | `edit.algorithm` | the algorithm's blocks in signal order, ending in MASTER; the chosen block highlighted; off blocks marked | PARAMETER ► | which block (turn); that block on or off (push; some blocks can't be switched) | documented |
| S16 | `edit.effect` | the pages of each block in turn. The first page of a block has its on/off and, where the block has them, SELECT (its type) and a list of ready settings past ON; MOD, SFX and PREAMP/speaker-simulator blocks of GUITAR MULTI 1, 2 and BASS MULTI have a POSITION page | PARAMETER ►, PARAMETER ► | the parameters; a push switches the block on or off; POSITION moves the block in the chain (never after MASTER); a new SELECT resets that block's parameters | documented |
| S17 | `edit.master` | MASTER LEVEL 0–100, MASTER BPM (40–250, MIDI, GLOBAL) where the algorithm has tempo-synced parameters, FOOT LEVEL; the meter shows the final output | PARAMETER ►, PARAMETER ► to page | those | documented |
| S18 | `effect-copy` | the source patch for the effect on this page (patches with the same algorithm only) | PARAMETER ►, PARAMETER ►, CATEGORY+WRITE | the source patch | documented |
| S19 | `write` | `WRITE TO EXECUTE`, the destination number and its name | WRITE | the destination: user banks only (UA, UB); the current patch by default when editing | documented |

### Utility

UTILITY opens a row of five icons; turning chooses one, a push opens it. Inside, PARAMETER moves the cursor across the
fields and on to the next page; EXIT returns to the icon row, UTILITY to Play mode.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S20 | `utility` | five icons: TUNER, SYSTEM, GLOBAL, FACT RESET, MIDI | UTILITY | which icon | documented |
| S21 | `tuner` | the note name and a ±50-cent guide; PITCH and LEVEL | UTILITY, EFFECTS/ENTER | PITCH 435–445 Hz, LEVEL MUTE or 1–100 (output while tuning) | documented |
| S22 | `system.page-1` | CONTRAST, ASSIGN HOLD, EFFECTS OFF MD | UTILITY, EFFECTS/ENTER | 1–16; OFF, ON; DIRECT or MUTE (what EFFECTS off does) | documented |
| S23 | `system.page-2` | NUMBER U/D MIN, MAX | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | the range of patches the footswitches step through (they wrap at the ends) | documented |
| S24 | `system.page-3` | CONTROL1, CONTROL2 | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | EFFECTS ON/OFF, TUNER, NUMBER DOWN, NUMBER UP, ASSIGNABLE | documented |
| S25 | `system.page-4` | USER SCALE: USER#, KEY, INPUT, OUTPUT | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | five user scales for the harmonist | documented |
| S26 | `global.page-1` | OUT LEVEL, OUTPUT SELECT | UTILITY, EFFECTS/ENTER | 0–200 %; guitar amp (combo, stack), power amp (combo, stack), line | documented |
| S27 | `global.page-2` | NS THRESHOLD, GLOBAL BPM | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | −20 to +20 dB; 40–250 or MIDI | documented |
| S28 | `global.page-3` | REVERB LEVEL, DIRECT MIX | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | 0–200 %; OFF, PATCH | documented |
| S29 | `reset.select` | `SELECT TYPE`, `[ENTER] TO EXECUTE` | UTILITY, EFFECTS/ENTER | ALL, UTILITY or PATCH (the user banks) | documented |
| S30 | `reset.confirm` | `Are you sure?` | UTILITY, EFFECTS/ENTER, EFFECTS/ENTER | nothing: ENTER resets, EXIT stops | documented |
| S31 | `midi.channel` | CH, OMNI MODE, DEV. ID | UTILITY, EFFECTS/ENTER | 1–16 (default 1); OFF, ON (default ON); 1–32 (default 1) | documented |
| S32 | `midi.pc-map` | `PC#n:` and a bank and patch, three rows at a time | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | for each incoming program 1–128, the patch; **kept only if WRITE is pressed here** | documented |
| S33 | `midi.bulk-dump` | `SELECT TYPE` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | ALL, UTILITY, PATCH, TEMP | documented |
| S34 | `midi.bulk-load` | `NOW WAITING...` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | nothing. Bulk data and data requests are taken only here | documented |
| S35 | `dumping` | `Bulk Dump...`, then `Complete!` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page, EFFECTS/ENTER | nothing; the panel is ignored | documented |
| S36 | `receiving` | `NOW RECEIVING...`, then `Complete !` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page, a bulk dump arrives | nothing; the panel is ignored | documented |

### Messages

| ID | Text | When | Tag |
|---|---|---|---|
| E1 | `Keep Power ON !` | while writing to memory | documented |
| E2 | `Complete !` | after a write, copy, reset, dump or load | documented |
| E3 | `MIDI FORMAT ERR!` | a malformed SysEx | documented |
| E4 | `CHECK SUM ERROR!` | a SysEx with a wrong checksum | documented |
| E5 | `MIDI RXBUF ERR!` | the receive buffer overran | documented |
| E6 | `MIDI RX ERROR!` | a receive error, or the cable pulled | documented |
| E7 | `Flash Chksum Err` | seen in failed updates | reported ([owners' group thread 1699](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1699/)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `play` | the last patch used; muted for a few seconds | none | documented |
| M2 | `off` | power-on: EFFECTS/ENTER | `version` | | none | documented |
| M3 | `version` | wait | `play` | after about five seconds | none | documented; inferred (then Play mode) |
| M4 | `off` | power-on: WRITE+PARAMETER ◄ | `flash.update` | | none | documented |
| M5 | `flash.update` | send the first update file | `flash.receiving` | | the update's DT1 messages, `F0 41 00 00 23 12 10 …` | documented; code (the messages) |
| M6 | `flash.receiving` | send the other update files | `flash.done` | all of them, in number order | the same | documented |
| M7 | `flash.done` | wait 40 s then POWER | `off` | | none | documented |
| M8 | `play` | NUMBER/VALUE | same | the next or previous patch; edits are dropped | a program change on the unit's channel, through the PC MAP: `Cn pp` | documented |
| M9 | `play-category` | NUMBER/VALUE | same | the next or previous patch of the category | a program change, as M8 | documented; inferred (remote) |
| M10 | `play`, `play-category` | EFFECTS/ENTER | same | EFFECTS on or off | a CC, through an Assign with target Effects On/Off: `Bn cc vv` | documented |
| M11 | `play`, `play-category` | CATEGORY | `category.list` | | none | documented |
| M12 | `category.list` | EFFECTS/ENTER | `category.patches` | | none | documented |
| M13 | `category.list` | EXIT | `play` | | none | documented |
| M14 | `category.patches` | EXIT | `category.list` | | none | documented |
| M15 | `category.patches` | EFFECTS/ENTER | `play-category` | a category other than ALL; the chosen patch is loaded | none | documented |
| M16 | `category.patches` | EFFECTS/ENTER | `play` | ALL; the chosen patch is loaded | none | documented |
| M17 | `play-category` | EXIT | `play` | | none | documented |
| M18 | `play`, `play-category` | PARAMETER ► | `edit.algorithm` | | none | documented |
| M19 | `edit.*` | PARAMETER ► | next | on a page with several fields the cursor crosses them first; from the algorithm display, to the highlighted block's first page | none | documented |
| M20 | `edit.*` | PARAMETER ◄ | prev | as M19 | none | documented |
| M21 | `edit.assign-1`, `edit.assign-2`, `edit.assign-3`, `edit.assign-4`, `edit.category`, `edit.name`, `edit.effect`, `edit.master` | EXIT | `edit.algorithm` | | none | documented |
| M22 | `edit.algorithm` | EXIT | `play` | the edits are kept in the edit buffer; the number shows underlined | none | documented |
| M23 | `edit.algorithm` | NUMBER/VALUE | same | highlights another block | none | documented |
| M24 | `edit.algorithm`, `edit.effect` | EFFECTS/ENTER | same | the block on or off | none | documented |
| M25 | `edit.effect` | PARAMETER ►+PARAMETER ◄ | same | SKIP: the first parameter of the next block | none | documented |
| M26 | `edit.effect` | PARAMETER ◄+PARAMETER ► | same | SKIP: the first parameter of the previous block | none | documented |
| M27 | `edit.effect` | CATEGORY+WRITE | `effect-copy` | | none | documented |
| M28 | `effect-copy` | WRITE | `edit.effect` | copies the chosen patch's settings of this effect into the edit buffer, and returns to the page | none | documented |
| M29 | `effect-copy` | EXIT | `edit.effect` | cancels | none | inferred |
| M30 | `play`, `play-category` | WRITE | `write` | the patch is not edited: copying it | none | documented |
| M31 | `edit.*` | WRITE | `write` | writing the edits | none | documented |
| M32 | `write` | WRITE | `play` | writes to the destination | none | documented |
| M33 | `write` | EXIT | `play` | cancels; edits stay in the edit buffer | none | documented; inferred (edits stay) |
| M34 | `play`, `play-category` | UTILITY | `utility` | | none | documented |
| M35 | `utility` | UTILITY | `play` | | none | documented |
| M36 | `utility` | EXIT | `play` | | none | documented |
| M37 | `utility` | NUMBER/VALUE | same | chooses an icon | none | documented |
| M38 | `utility` | EFFECTS/ENTER | `tuner` | TUNER chosen | none | documented |
| M39 | `utility` | EFFECTS/ENTER | `system.page-1` | SYSTEM chosen | none | documented |
| M40 | `utility` | EFFECTS/ENTER | `global.page-1` | GLOBAL chosen | none | documented |
| M41 | `utility` | EFFECTS/ENTER | `reset.select` | FACT RESET chosen | none | documented |
| M42 | `utility` | EFFECTS/ENTER | `midi.channel` | MIDI chosen | none | documented |
| M43 | `system.*`, `global.*`, `midi.*` | PARAMETER ► | next | the cursor crosses the page's fields first | none | documented |
| M44 | `system.*`, `global.*`, `midi.*` | PARAMETER ◄ | prev | as M43 | none | documented |
| M45 | `tuner`, `system.*`, `global.*`, `reset.select`, `midi.*` | EXIT | `utility` | | none | documented |
| M46 | `tuner`, `system.*`, `global.*`, `reset.select`, `midi.*` | UTILITY | `play` | | none | documented |
| M47 | `reset.select` | EFFECTS/ENTER | `reset.confirm` | | none | documented |
| M48 | `reset.confirm` | EFFECTS/ENTER | `play` | resets what was chosen, then `Complete !` | none | documented |
| M49 | `reset.confirm` | EXIT | `reset.select` | stops without resetting | none | documented; inferred (where it returns) |
| M50 | `midi.pc-map` | WRITE | same | stores the map | none | documented |
| M51 | `midi.bulk-dump` | EFFECTS/ENTER | `dumping` | sends the chosen type | none | documented |
| M52 | `dumping` | wait | `midi.bulk-dump` | when it has sent everything | none | documented |
| M53 | `midi.bulk-load` | a bulk dump arrives | `receiving` | SysEx with the unit's device ID | `F0 41 dd 00 23 12 aa bb cc … sum F7` | documented |
| M54 | `receiving` | wait | `midi.bulk-load` | when the data stops | none | documented |
| M55 | `play`, `play-category` | CTL 1 | `tuner` | CONTROL1 set to TUNER (CTL 2 likewise) | a CC, through an Assign with target Tuner On/Off | documented; inferred (that this page shows) |
| M56 | `tuner` | CTL 1 | `play` | as M55 | as M55 | documented; inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Choose a patch | `play` | turn; or a program change, or the footswitches set to NUMBER UP / DOWN | documented |
| T2 | Choose within one kind of patch | `category.list` | turn to the category, push, turn to the patch, push | documented |
| T3 | Bypass or mute | `play` | push the knob; SYSTEM page 1 decides which (EFFECTS OFF MD) | documented |
| T4 | Tune | `tuner` | play one string; LEVEL sets what you hear meanwhile | documented |
| T5 | Switch one effect on or off | `edit.algorithm` | turn to the block, push | documented |
| T6 | Edit a parameter | `edit.effect` | PARAMETER to it, turn | documented |
| T7 | Use a ready setting of an effect | `edit.effect` | on the block's first page, turn past ON | documented |
| T8 | Move a block in the chain | `edit.effect` | GUITAR MULTI 1, 2 or BASS MULTI only: PARAMETER ► to POSITION, turn | documented |
| T9 | Name a patch | `edit.name` | then store it (T12) | documented |
| T10 | Give a patch a category | `edit.category` | then store it | documented |
| T11 | Control a parameter from a pedal or a MIDI CC | `edit.assign-1` | switch it on, choose the target and its range, the source and its range | documented |
| T12 | Store the edits | `write` | turn to a user patch (or keep the current one), WRITE | documented |
| T13 | Copy a patch | `write` | from Play mode with the patch unedited: turn to a user patch, WRITE | documented |
| T14 | Copy one effect's settings from another patch | `effect-copy` | turn to the source (same algorithm only), WRITE | documented |
| T15 | Drop the edits | `play` | choose another patch | documented |
| T16 | Use another algorithm | `write` | not possible on a patch: copy one that uses that algorithm (the preset list in the manual says which) and edit the copy | documented |
| T17 | Set the MIDI channel, omni or device ID | `midi.channel` | turn | documented |
| T18 | Choose which patch each program change loads | `midi.pc-map` | PARAMETER to PC#, turn; PARAMETER to the patch, turn; WRITE | documented |
| T19 | Back up everything | `midi.bulk-dump` | ALL, push; record the SysEx | documented |
| T20 | Restore a backup | `midi.bulk-load` | send it with the same DEV. ID it was made with | documented |
| T21 | Let an editor read or write patches | `midi.bulk-load` | stay here: requests are answered and user patches are taken only on this page | documented |
| T22 | Footswitch functions | `system.page-3` | CONTROL1, CONTROL2 | documented |
| T23 | Match the output to an amp or a line input | `global.page-1` | OUTPUT SELECT | documented |
| T24 | Back to factory settings | `reset.select` | ALL, UTILITY or PATCH, push, push | documented |
| T25 | Read the system version | `version` | switch on holding the knob in | documented |
| T26 | Update the system | `flash.update` | send the update files in order (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M32 | the destination user patch is overwritten at once; nothing asks. Don't switch off while `Keep Power ON !` shows | documented |
| H2 | M48 | ALL: every setting and user patch back to the factory; UTILITY: the settings only; PATCH: the user banks. There is a question first (`reset.confirm`), and no undo | documented |
| H3 | `midi.bulk-load` | anything that arrives with the unit's device ID is taken: the edit buffer is replaced at once, and user patches and the PC MAP once a write request (PWR) follows; a dump usually carries one. Nothing asks | documented; inferred (a dump carries the PWR) |
| H4 | `receiving` | as H3; the panel is ignored until the data stops | documented |
| H5 | `flash.*` | the update rewrites the system. Each block is erased and reprogrammed in place, with no second copy, so switched off midway or fed a bad file the unit may not start again; a failure in the last file (16) can take the loader with it, and owners report that it can then need a new main board ([owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/); [the loader](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader)). Roland Germany's readme says the update initialises the unit | documented; reported; code |
| H6 | M8, M9 | a new patch drops unstored edits without a question; a program change or a footswitch does the same | documented |
| H7 | M50 | replaces the stored PC MAP | documented |
| H8 | `off` | keys held at power-on start modes not in the manual: PARAMETER ◄ + ► is a factory reset with no question, and EXIT + UTILITY opens a factory menu with items that erase flash ([K9, K11](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#boot-sequence)) | code |

## Remote navigation

**No remote panel: the display can be read, but no button can be pressed.** No message is documented that presses a
button or reads the display [documented (absence)]. In the 1.13 program an `RQ1` to `7F 00 00` returns the screen as
a bitmap, on any page, and no message reaches the keys [code; untested]
([midi-undocumented.md](https://wiki.jamtronix.com/vf-1/midi-undocumented/index.md#U6)). What MIDI can do without a hand on the panel:

| ID | What | Message | Tag |
|---|---|---|---|
| N1 | Press a button | none documented, and none in the program: no message reaches the key ports or the key state | documented (absence); code |
| N2 | Read the display or the page | none documented; the program answers `RQ1` to `7F 00 00` with the whole screen, 136 × 32 pixels, on any page. Reading it tells a script where it is | documented (absence); code; untested |
| N3 | Load a patch | a program change, through the PC MAP or after a bank select; only in Play mode | documented |
| N4 | Switch the tuner or the effects, or move a parameter | a CC, only through an Assign of the current patch set up for it | documented |
| N5 | Set any parameter | a DT1 to the UTILITY area or the edit buffer, on any page; the edit buffer needs an SCR after a bulk write | documented |
| N6 | Is it on the BULK LOAD page? | send an RQ1 (for example 4 nibbles of `08 00 00`): an answer means yes, since requests other than the screen read are answered only there | documented; code (the gate); inferred (as a test) |

Lost, a hand gets back: EXIT once or twice, or UTILITY from a utility page, returns to Play mode, the only state in
which patch changes work [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing on this page has been watched on a unit: screens, order and wording all come from the manual. |
| Q2 | How each effect's parameters are split across screens; the manual shows examples only. |
| Q3 | Which icon is chosen when UTILITY opens the row, and does the row wrap? |
| Q4 | Do UTILITY, CATEGORY and WRITE work from the edit pages and from `play-category` as from `play`? Only the documented starts are mapped. |
| Q5 | The manual's Assign steps say to press PARAMETER ◄ in Play mode; its overview starts the row at the algorithm display. Does PARAMETER ◄ in Play mode do anything? |
| Q6 | Is Assign 1 at the left end of the row, as assumed here? |
| Q7 | Does the tuner switched by a footswitch or a CC show the same page as the one from UTILITY? |
| Q8 | Where does EXIT on `reset.confirm` return to? |
| Q9 | The power-on modes of the code (TEST MODE, Hard Check and the rest) are not mapped here as states; their menus are in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#boot-sequence) only as far as the code shows them. |
