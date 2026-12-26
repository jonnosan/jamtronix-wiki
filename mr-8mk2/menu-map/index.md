# Fostex MR-8mkII / MR-8HD: menu map

The front-panel pages of firmware v1.05, from the on-screen text strings in the image (code). **Nothing was watched
on a unit and the owner's manual's menu tree was not used**, so this is complete only at the level of *which pages
exist*; the stepping between them is not known (those states carry the path `unknown`). The service/test pages have
no resolved caller in the disassembly, so their entry is unknown. A script cannot navigate the unit (its MIDI is sync-out,
like the original MR-8); see Remote navigation.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

The mkII/HD panel follows the original MR-8's (shared codebase); not observed on a unit here.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | transport (PLAY, STOP, REC, FF, REW) | tape-style transport; drives the MIDI sync sent out | none | code; inferred |
| C2 | record-select / bounce / mastering | arm tracks, bounce, mastering preset | none | code; inferred |
| C3 | MENU | open the setup menu | none | inferred |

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
| S1 | `main` | the normal record/playback home screen | (home) | the transport and mixer act from here | code; inferred |
| S2 | `setup.midi-sync` | `Midi Sync Out` = Off / On / MTC | unknown | what the MIDI OUT sends for sync | code |
| S3 | `setup.mtc-framerate` | `MTC Frame Rate` | unknown | the MTC frame rate | code |
| S4 | `setup.bar-offset` | `Bar Offset` | unknown | the bar number assigned to the song start | code |
| S5 | `setup.tempo-map` | `Tempo` / `Tempo Map` | unknown | the tempo map | code |
| S6 | `setup.rhythm-guide` | `Rhythm Guide` | unknown | the metronome / rhythm guide | code |
| S7 | `setup.card-format` | `Card Format` | unknown | formats the CompactFlash card | code |
| S8 | `setup.disk-format` | `Disk Format` / `Advanced Format` | unknown | formats the hard disk (HD) | code |
| S9 | `setup.usb` | `USB` (`USB HOST` / `USB Device Mode`) | unknown | USB host or device mode | code |
| S10 | `service.service-mode` | `Service Mode` / `Service(1/1)` | unknown | the service UI (entry not known) | code |
| S11 | `service.fader-test` | `Fader Test` | unknown | a factory fader test | code |
| S12 | `service.led-test` | `LED Test` (`RED LED` / `GREEN LED`) | unknown | a factory LED test | code |
| S13 | `service.display-test` | `Display Test` | unknown | a factory display test | code |
| S14 | `service.key-sw-test` | `Key sw test` | unknown | a factory key-matrix test | code |
| S15 | `service.bus-check` | `Bus Check` | unknown | a factory bus check | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power on | `main` | | none | inferred |
| M2 | `main` | MENU | `setup.*` | opens the setup menu; which page shows first is not known | none | inferred |
| M3 | `main` | PLAY | same | plays; sends MIDI sync (as on the original MR-8) | none | code; inferred |
| M4 | `main` | STOP | same | stops | none | code; inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Choose what MIDI sync sends | `setup.midi-sync` | set Off, On or MTC | code |
| T2 | Set the MTC frame rate | `setup.mtc-framerate` | choose the frame rate | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `setup.card-format` | formats the CompactFlash card: every song on it is erased | code |
| K2 | `setup.disk-format` | formats the hard disk (HD): every song on it is erased | code |

## Remote navigation

No. Like the original MR-8, the MIDI OUT is a sync-master port; the transmit trace found no inbound command surface
that presses a key, changes a page or reads the screen, and no MIDI receive path (see
[undocumented MIDI](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The stepping between setup pages, and the home screen's layout — not watched on a unit |
| Q2 | How the `service.*` pages are entered (power-on combo? a config flag?): no caller resolved in the disassembly |
| Q3 | Whether the mkII/HD receives any MIDI that could drive the panel |
