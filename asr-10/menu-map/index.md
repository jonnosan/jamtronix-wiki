# Ensoniq ASR-10 and EPS-16 Plus: menu map

The ASR-10's mode keys and the pages named in the service manual (November 1995) and by owners' and emulator notes; no unit was watched, and the OS version is not fixed (the service manual's notes run to 3.00). Partial: the mode level and a few command pages; the edit pages behind each number key are not listed.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | LOAD, EDIT, COMMAND | the three page modes | virtual button press (Load 20, Edit 19, Command 17 on the EPS) | documented; reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| C2 | INSTRUMENT, SEQ•SONG, SYSTEM•MIDI, EFFECTS, SAMPLE | choose what a mode works on | virtual button press (EPS numbers 21–24, 16) | documented; reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| C3 | 0/TRACK, 1/ENV1, 2/ENV2, 3/ENV3, 4/PITCH, 5/FILTER, 6/AMP, 7/LFO, 8/WAVE, 9/LAYER | page keys, and digits | virtual button press (48–57) | documented |
| C4 | Up, Down, Left, Right, CANCEL•NO, ENTER•YES | move, answer | virtual button press (32–37) | documented |
| C5 | Instrument•Track 1–8 | choose an instrument or track | virtual button press (0–7) | documented |
| C6 | RECORD, STOP/CONTINUE, PLAY | sequencer transport | MIDI start, stop, continue when on MIDI clock; no button code | documented; reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/006.html)) |
| C7 | EFFECT SELECT•BYPASS | effects | none known | documented |
| C8 | Data slider (keyboard) or up/down keys | values | PUT PARAMETER | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> load: power and OS disk
    load --> edit: EDIT and a page key
    edit --> load: LOAD
    load --> command: COMMAND and a page key
    command --> load: LOAD
    load --> sample: SAMPLE and an instrument
    sample --> load: CANCEL
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `load` | a file on the disk, e.g. FILE 1 TUTORIAL BNK | (home) | which file to load; Enter•Yes loads it | documented (service manual) |
| S2 | `edit.system-midi` | system and MIDI parameters | EDIT then SYSTEM•MIDI | foot switch functions, MIDI settings, SysEx enable | documented (service manual) |
| S3 | `edit.page` | the parameters of the chosen page for the chosen instrument | EDIT then a page key | envelope, pitch, filter, amp, LFO, wave or layer parameters | documented |
| S4 | `command.diagnostics` | NO COMMANDS ON PAGE, then with the arrows: SOFTWARE INFORMATION, DC OFFSET, MIDI LOOP, EXAMINE ANALOG INPUT and the others | COMMAND then ENV1 | see [boot-and-firmware.md](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#boot-sequence) | documented (service manual); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)) |
| S5 | `command.system-midi` | system commands | COMMAND then SYSTEM•MIDI | format SCSI drive, copy OS, configure audio tracks | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)); documented (copy OS) |
| S6 | `sample` | the level page | SAMPLE then an empty instrument button | sampling level, start | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `load` | an OS disk is in the drive, or on a SCSI drive | none | documented |
| M2 | `load`, `edit.*`, `command.*` | EDIT then SYSTEM•MIDI | `edit.system-midi` | | virtual button press; reported unusable on 3.53 | documented |
| M3 | `load`, `edit.*`, `command.*` | EDIT then a page key | `edit.page` | | the same | documented |
| M4 | `load`, `edit.*`, `command.*` | COMMAND then ENV1 | `command.diagnostics` | | the same | documented (service manual) |
| M5 | `load`, `edit.*`, `command.*` | COMMAND then SYSTEM•MIDI | `command.system-midi` | | the same | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| M6 | `edit.*`, `command.*`, `sample` | LOAD | `load` | | the same | documented |
| M7 | `load` | SAMPLE then an empty instrument button | `sample` | | the same | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| M8 | `sample` | CANCEL•NO | `load` | before sampling | the same | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| M9 | `command.diagnostics` | arrows to MIDI LOOP then ENTER•YES | same | counts passes and failures with a loop cable | none | documented (service manual) |
| M10 | `command.system-midi` | FORMAT SCSI DRIVE then YES | same | erases the drive | none | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS and ROM versions | `command.diagnostics` | arrows to SOFTWARE INFORMATION, ENTER•YES for RAM (OS), again for ROM, again for keyboard | documented (service manual) |
| T2 | Test MIDI | `command.diagnostics` | MIDI LOOP with OUT joined to IN | documented (service manual) |
| T3 | Check the pitch wheel and pedals | `command.diagnostics` | EXAMINE ANALOG INPUT | documented (service manual) |
| T4 | Turn SysEx on | `edit.system-midi` | the SysEx enable parameter | reported ([martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M10 | the SCSI drive is erased | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| K2 | `command.diagnostics` GPR MONITOR in write mode | can damage data in memory | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)) |
| K3 | `command.diagnostics` CALIBRATE KEYBOARD | redoes the key calibration; keep hands off the keys | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)) |

## Remote navigation

In principle. Ensoniq's specification has a virtual button press for every panel key except the transport, and PUT PARAMETER sets values; nothing reads the display. On OS 3.53 the virtual button press is reported to throw the unit onto the Edit screen, which makes it unusable for driving pages (reported: [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html)). Untried here.

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages behind every EDIT and COMMAND combination |
| Q2 | The ASR-10's button numbers (those above are the EPS's) |
| Q3 | Whether older OS versions (1.61, 2.51) accept virtual button presses properly |
