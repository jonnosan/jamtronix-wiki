# Roland SP-404 family: menu map

The SP-404MKII's front panel on system program 5.50 and later, at the level of modes and utility pages, from Roland's
[Reference Manual 5.50](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/index.html) and its
[shortcut list](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/8003597978584715.html); nothing was
watched on a unit. Edit screens inside each mode (sample edit, effect parameters, TR-REC) are not mapped. The SX and A
are given in outline at the end; the SP-404's power-on keys are in [boot-and-firmware.md](https://wiki.jamtronix.com/sp-404/boot-and-firmware/index.md#boot-sequence).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Pads 1–16, SUB PAD | play samples or patterns; with SHIFT, open the functions below | MIDI notes (see [midi-documented.md](https://wiki.jamtronix.com/sp-404/midi-documented/index.md#mkii-notes)) | documented |
| C2 | Bank A/F to E/J | choose a bank; SHIFT changes the bank's volume | none | documented |
| C3 | SHIFT | second functions; held at power-on, the update screen | none | documented |
| C4 | VALUE (turn and push) | select and confirm in menus | none | documented |
| C5 | CTRL 1–3 | effect and edit values | CC#16–18 on the bus channel | documented |
| C6 | EXIT | back; to the top screen | serial short command `3A` | documented; the command reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C7 | PATTERN SELECT | pattern mode | program change selects a pattern | documented |
| C8 | REC, RESAMPLE, DEL, COPY, MARK | sampling and editing; disabled in live mode | Looper CCs 87–89 in looper mode | documented |
| C9 | BUS FX, MFX, effect buttons 1–5 | effects | CC#19, 83 on the bus channel | documented |
| C10 | REMAIN, HOLD, ROLL, GATE, LOOP, REVERSE, BPM SYNC, START/END, PITCH/SPEED | play modes and edits | none | documented |
| C11 | EXT SOURCE | input monitoring | note 35 (mode A) or 0 (mode B) | documented |
| C12 | PATTERN EDIT, RECORD SETTING | pattern editing; pattern recording settings | none | documented |
| C13 | VOLUME | output level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> home: power
    off --> update: power with SHIFT
    home --> pattern: PATTERN SELECT
    pattern --> home: EXIT
    home --> dj: D/I + E/J
    dj --> home: D/I + E/J
    home --> utility: SHIFT + pad 13
    home --> io: SHIFT + pad 14
    home --> project: SHIFT + SUB PAD
    utility --> home: EXIT
    io --> home: EXIT
    project --> home: EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `home` | the sample-mode top screen: bank, pad, tempo | (home) | play samples, sample, edit | documented |
| S2 | `pattern` | the pattern SELECT screen; pads with patterns light purple | PATTERN SELECT | play, chain and record patterns | documented |
| S3 | `dj` | DJ MIXER: two decks, CH1 and CH2 | D/I+E/J | the decks, cue, crossfade | documented |
| S4 | `project` | SELECT PROJECT | SHIFT+SUB PAD | the project (1–16), or one from the card | documented |
| S5 | `utility.menu` | UTILITY MENU | SHIFT+pad 13 | — | documented |
| S6 | `utility.system` | SYSTEM: five tabs (GENERAL, CLICK, MIDI, GAIN, VERSION) chosen with CTRL 3 | SHIFT+pad 13, VALUE on SYSTEM | every system setting; the version | documented |
| S7 | `utility.padset` | PAD SETTING | SHIFT+pad 15 | pad settings | documented |
| S8 | `utility.efxset` | EFX SETTING | SHIFT+pad 16 | bus routing, BUS 3 and 4, side chain, direct FX, input FX | documented |
| S9 | `utility.backup` | UTILITY / BACKUP RESTORE | SHIFT+pad 13, VALUE on BACKUP | backup or restore, sets 01–64 | documented |
| S10 | `utility.factory` | UTILITY / FACTORY RESET | SHIFT+pad 13, VALUE on FACTORY | ALL DATA or SYSTEM DATA | documented |
| S11 | `io.menu` | IMPORT/EXPORT MENU | SHIFT+pad 14 | import from card, export to card, format card | documented |
| S12 | `io.import` | IMPORT SAMPLE / PROJECT | SHIFT+pad 14, VALUE on IMPORT from SD-CARD | sample, project, or SX project | documented |
| S13 | `io.export` | EXPORT SAMPLE / PROJECT | SHIFT+pad 14, VALUE on EXPORT to SD-CARD | sample, project, multipad stems | documented |
| S14 | `io.format` | the format confirmation | SHIFT+pad 14, VALUE on FORMAT SD-CARD | — | documented |
| S15 | `update` | the update screen asking for confirmation | power-on: SHIFT | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `home` | | none | documented |
| M2 | `off` | power-on: SHIFT | `update` | | none | documented |
| M3 | `update` | VALUE | `off` | writes the system program, then asks to switch off | none | documented |
| M4 | `home` | PATTERN SELECT | `pattern` | | program change selects and plays a pattern | documented |
| M5 | `pattern` | EXIT | `home` | | none | documented |
| M6 | `home` | D/I+E/J | `dj` | | none | documented |
| M7 | `dj` | D/I+E/J | `home` | | none | inferred |
| M8 | `home` | SHIFT+SUB PAD | `project` | | serial command `9A` switches project | documented; the command reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| M9 | `home` | SHIFT+pad 13 | `utility.menu` | | none | documented |
| M10 | `utility.menu` | VALUE on SYSTEM | `utility.system` | | none | documented |
| M11 | `utility.menu` | VALUE on PAD SET | `utility.padset` | | none | documented |
| M12 | `utility.menu` | VALUE on EFX SET | `utility.efxset` | | none | documented |
| M13 | `utility.menu` | VALUE on BACKUP | `utility.backup` | | none | documented |
| M14 | `utility.menu` | VALUE on FACTORY | `utility.factory` | | none | documented |
| M15 | `utility.menu` | VALUE on IMPORT | `io.menu` | | none | documented |
| M16 | `home` | SHIFT+pad 14 | `io.menu` | | none | documented |
| M17 | `home` | SHIFT+pad 15 | `utility.padset` | | none | documented |
| M18 | `home` | SHIFT+pad 16 | `utility.efxset` | | none | documented |
| M19 | `io.menu` | VALUE on IMPORT from SD-CARD | `io.import` | | none | documented |
| M20 | `io.menu` | VALUE on EXPORT to SD-CARD | `io.export` | | none | documented |
| M21 | `io.menu` | VALUE on FORMAT SD-CARD | `io.format` | | none | documented |
| M22 | `utility.*` | EXIT | `utility.menu` | from a page opened from the menu | none | documented |
| M23 | `utility.menu` | EXIT | `home` | | serial command `3A` | documented; the command reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| M24 | `io.*` | EXIT | `home` | | serial command `3A` | inferred |
| M25 | `project` | EXIT | `home` | | serial command `3A` | inferred |
| M26 | `utility.factory` | VALUE on OK | `off` | after the confirmation; the unit asks to be switched off | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the system version | `utility.system` | turn CTRL 3 fully clockwise | documented |
| T2 | Set the MIDI mode, channels and sync | `utility.system` | the MIDI tab | documented |
| T3 | Turn live mode on or off (DEL, REC, RESAMPLE, COPY, MARK locked) | `home` | hold SHIFT and REMAIN for 3 s | documented |
| T4 | Import an SX or A project | `io.import` | PROJECT(SX), then a project pad | documented |
| T5 | Play a project from the card without importing it | `project` | SUB PAD, OK, then a pad | documented |
| T6 | Stop every sample | `home` | SHIFT+EXIT | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `utility.factory` | ALL DATA returns every sample and pattern to the factory set; SYSTEM DATA resets only settings and effects | documented |
| K2 | `io.format` | the card is erased | documented |
| K3 | `utility.backup`, restore | everything on the unit is replaced by the backup | documented |
| K4 | `update`, M3 | rewrites the system program from the card; never switch off during it | documented |
| K5 | M26 | a factory reset, then a restart | documented |

## Remote navigation

Only in part. Over MIDI, notes play pads, program changes choose patterns and CCs set the bus effects, but no message
presses a key or reads the screen. Over the undocumented USB serial link, Roland's app and the tools built on it can
press EXIT, select a project and audition pads, and reading the status reply tells a program the project, bank and
selected pad ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md),
[moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md); reported). No screen read or other key press has been
published, so a script cannot tell which page is open; EXIT a few times is the way back to `home` (inferred).

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `update` | entered only at power-on; leaving without updating is not described | no | power off | documented |
| R2 | the app's remote screen | while the serial link is connected the unit shows a remote screen and leaves it a few seconds after the keepalive stops | yes | stop the keepalive, or send the disconnect command `9D` | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |

## SX and A in outline

The SX has no menus: FUNC plus a pad opens one setting at a time, shown on the three-character display, confirmed with
REC and left with CANCEL ([SP-404SX Owner's Manual](https://static.roland.com/assets/media/pdf/SP-404SX_egfsipd02_W.pdf), documented).

| ID | Keys | Setting | Tag |
|---|---|---|---|
| X1 | FUNC + TAP TEMPO | pause all sound | documented |
| X2 | FUNC + pad 1, 2 | copy, exchange | documented |
| X3 | FUNC + pad 3 | import from `/ROLAND/IMPORT` | documented |
| X4 | FUNC + pad 4 | auto trigger level | documented |
| X5 | FUNC + pad 5, 6 | backup load, backup save | documented |
| X6 | FUNC + pad 7 | display illumination and sleep | documented |
| X7 | FUNC + pad 8 | effect limit | documented |
| X8 | FUNC + pad 9, 10 | MIDI channel, MIDI sync (AUt, tNp, oFF) | documented |
| X9 | FUNC + pad 11, 12 | input gain, output gain | documented |
| X10 | CANCEL + REMAIN | format the card (`FMt`, then a bank button and DEL) | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The order of the UTILITY MENU items on the unit |
| Q2 | How DJ mode is left (M7 is a guess) and whether EXIT leaves the import, export and project pages straight to the top screen |
| Q3 | Whether the update screen can be left without updating |
| Q4 | The edit screens inside sample, pattern and effect modes |
