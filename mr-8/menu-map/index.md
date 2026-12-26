# Fostex MR-8: menu map

The front-panel pages of firmware v1.21. The setup-menu pages come from the on-screen text strings in the image
(code); the panel controls come from the printed legends on a unit's top panel (measured 22 Dec 2026). **On a
powered unit only the boot version display and USB mode were seen (24 Dec 2026), and the owner's manual's menu tree
was not used**, so this is complete at the level
of *which pages exist*, but the stepping between setup pages is not yet known — those states carry the path
`unknown`. A script cannot navigate the MR-8 at all (it has no MIDI IN); see Remote navigation.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | transport (PLAY, STOP, REC, FF, REW) | tape-style transport; drives the MIDI sent out (see [undocumented MIDI](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md)) | none | code |
| C2 | input A select | mic simulation (dynamic / condenser / tube) or amp simulation (Brit stack / US metal / 60s combo) on input A | none | measured 22 Dec 2026 |
| C3 | record-select 1–4, 5/6, 7/8 | arm a track or stereo pair for recording | none | measured 22 Dec 2026 |
| C4 | effect-type keys | choose the one effect (room, plate, hall, delay) and its send | none | measured 22 Dec 2026 |
| C5 | bounce | 1–4 → 5/6, 1–6 → 7/8, or 7/8 → a stereo WAV file | none | measured 22 Dec 2026 |
| C6 | mastering | mastering preset (powerful / natural / bright) | none | measured 22 Dec 2026 |
| C7 | locate A/B, auto punch, undo/redo | set and jump to locate points, auto punch-in/out, undo/redo | none | measured 22 Dec 2026 |
| C8 | MENU | open the setup menu | none | measured 22 Dec 2026 |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power on
    main --> setup: MENU
    setup --> main: back
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the normal record/playback home screen (level meters and the song position) | (home) | nothing stored: the transport and mixer act from here | code; inferred |
| S2 | `setup.card-format` | `Card Format` | unknown | formats the CompactFlash card | code |
| S3 | `setup.midi-sync` | `Midi Sync Out` = Off / On / MTC | unknown | what the MIDI OUT sends for sync | code |
| S4 | `setup.mtc-framerate` | `MTC FrameRate` | unknown | the MTC frame rate | code |
| S5 | `setup.bar-offset` | `Bar Offset` | unknown | the bar number assigned to the song start (offsets the transmitted/displayed bar) | code |
| S6 | `setup.init-memory` | `Init Memory` | unknown | reinitialises the unit's memory | code |
| S7 | `setup.version` | `Version` | unknown | shows the software version (read-only); 1.21 is also shown at boot | code; measured 24 Dec 2026 (at boot) |
| S8 | `setup.card-info` | `Card Info` | unknown | shows card information (read-only) | code |
| S9 | `setup.usb-mode` | `USB Mode` | unknown | enters USB card-access mode (menu item `USB`) | code; measured 24 Dec 2026 |
| S10 | `setup.song-mode` | `Song Mode` | unknown | normal / long-record song mode | code |
| S11 | `test.key-pcb-test` | `RED LED` / `GREEN LED` / `KEY:` / `OK` / `NG` | unknown | a factory LED-and-key test; unreachable in v1.21 (see [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md)) | code |
| S12 | `test.mode-1` | `Test Mode 1` | unknown | a factory test screen; unreachable in v1.21 | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power on | `main` | | none | inferred |
| M2 | `main` | MENU | `setup.*` | opens the setup menu; which page shows first is not known | none | inferred |
| M3 | `main` | PLAY | same | plays; sends Start from the top, or Song Position Pointer then Continue from a locate point | none | code |
| M4 | `main` | STOP | same | stops; sends Stop | none | code |
| M5 | `main` | LOCATE A/B | same | jumps to a locate point; sends an MTC Full Message and Song Position Pointer | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the software version | `setup.version` | read the version shown | code |
| T2 | Choose what MIDI sync sends | `setup.midi-sync` | set Off, On or MTC | code |
| T3 | Set the MTC frame rate | `setup.mtc-framerate` | choose the frame rate | code |
| T4 | Offset the transmitted bar number | `setup.bar-offset` | set `Bar Offset` | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `setup.card-format` | formats the CompactFlash card: every song on it is erased | code |
| K2 | `setup.init-memory` | reinitialises the unit's memory | code |

## Remote navigation

No. The MR-8 has no MIDI IN and no inbound USB command surface (see [undocumented MIDI](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md)), so
no message can press a key, change a page or read the screen, and nothing reports which page is showing. The MIDI
it puts out is sync information only.

## Open questions

| ID | Question |
|---|---|
| Q1 | The stepping between the setup pages (which key moves between them, and the order), and the exact layout of the `main` home screen — not watched on a unit |
| Q2 | Whether the factory pages `test.key-pcb-test` and `test.mode-1` can be reached at all: the code that would show them is orphaned in v1.21 (see [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md)) |
| Q3 | What `setup.bar-offset` does to the transmitted bar, exactly |
