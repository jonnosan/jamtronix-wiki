# Akai S5000 and S6000: menu map

For OS 2.x. Only the mode level: the eight mode keys and the boot-time OS prompt. The key names and codes come from Akai's SysEx
specification as cited by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), the boot prompt from
[Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md); the owner's manual was not read and no unit was watched. The pages inside each
mode, reached by the soft keys F1–F16 around the screen, are not mapped. A few pages named in the OS v2.14 image are listed
by name (tagged code); where they sit in the menus was not found.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MULTI, EDIT PROGRAM, EDIT SAMPLE, RECORD, FX, UTILITIES, LOAD, SAVE | choose a mode; each key has a light | SysEx `20 01 <key>` then `20 02 <key>`, keys `44`, `43`, `42`, `41`, `40`, `45`, `47`, `46` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| C2 | F1–F16 | soft keys beside and below the screen; their meaning is on the screen | keys `48`–`57` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| C3 | Data wheel | change the selected value | `20 03 <dir> <n>` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| C4 | 0–9, −, + | enter values | keys `58`–`63` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| C5 | Cursor left, right, WINDOW, MARK, JUMP, EXIT, ENT/PLAY | move, open a window, leave, play | keys `64`, `65`, `67`–`6B` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| C6 | USER 1–3 (S6000) | user keys | keys `6C`–`6E` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |

## Overview

```mermaid
stateDiagram-v2
    off --> startup: power
    off --> boot_write_flash: power with an OS floppy
    boot_write_flash --> startup: NO, or YES and done
    startup --> mode: a mode key
    mode --> mode: another mode key
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `startup` | the first page after the boot screen; which mode it is was not found | (home) | — | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| S2 | `boot.write-flash` | the Write Flash OS question, after booting an OS from floppy | unknown | YES writes the OS to flash | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| S3 | `mode.multi` | MULTI lit: the multi and its parts | MULTI | parts, channels, levels | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S4 | `mode.program` | EDIT PROGRAM lit | EDIT PROGRAM | keygroups, zones, filters, envelopes | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S5 | `mode.sample` | EDIT SAMPLE lit | EDIT SAMPLE | trim, loop, sample tools | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S6 | `mode.record` | RECORD lit: the record page and input meter | RECORD | source, levels | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| S7 | `mode.fx` | FX lit | FX | effects | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S8 | `mode.utilities` | UTILITIES lit | UTILITIES | global settings, save settings to flash | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| S9 | `mode.load` | LOAD lit: disks, folders and files | LOAD | what to load | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S10 | `mode.save` | SAVE lit | SAVE | what to save, where | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| S11 | `memory-test` | `MEMORY TEST`; `Testing SIMM memory slots…`, then `SIMMs memory test complete` | unknown | — | code |
| S12 | `test-tone` | `TEST TONE` | unknown | — | code |
| S13 | `usb-setup` | `USB SETUP`; the image also names `ak.Sys Mode`, `USB/MIDI Name` and `USB Read/Write Timeout`, page not found | unknown | — | code |
| S14 | `midi-setup` | `MIDI SETUP`; the image also names `Midi Channel`, `Midi Control` and `MIDI CLOCK`, page not found | unknown | — | code |
| S15 | `midi-song-file` | `MIDI SONG FILE` | unknown | — | code |
| S16 | `scsi-copy` | `SCSI COPY`, `SCSI Disk Copy`, `SCSI ID#` | unknown | — | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `startup` | no OS floppy in the drive | none | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| M2 | `off` | power with an OS floppy in the drive | `boot.write-flash` | | none | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| M3 | `boot.write-flash` | NO | `startup` | runs the floppy's OS for this session | none known | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| M4 | `boot.write-flash` | YES | `startup` | after the flash is written and the unit restarted | none known | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| M5 | any | MULTI | `mode.multi` | | `F0 47 5E 20 00 00 20 01 44 F7`, then `F0 47 5E 20 00 00 20 02 44 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M6 | any | EDIT PROGRAM | `mode.program` | | `F0 47 5E 20 00 00 20 01 43 F7`, then `F0 47 5E 20 00 00 20 02 43 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M7 | any | EDIT SAMPLE | `mode.sample` | | `F0 47 5E 20 00 00 20 01 42 F7`, then `F0 47 5E 20 00 00 20 02 42 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M8 | any | RECORD | `mode.record` | | `F0 47 5E 20 00 00 20 01 41 F7`, then `F0 47 5E 20 00 00 20 02 41 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M9 | any | FX | `mode.fx` | | `F0 47 5E 20 00 00 20 01 40 F7`, then `F0 47 5E 20 00 00 20 02 40 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M10 | any | UTILITIES | `mode.utilities` | | `F0 47 5E 20 00 00 20 01 45 F7`, then `F0 47 5E 20 00 00 20 02 45 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M11 | any | LOAD | `mode.load` | | `F0 47 5E 20 00 00 20 01 47 F7`, then `F0 47 5E 20 00 00 20 02 47 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M12 | any | SAVE | `mode.save` | | `F0 47 5E 20 00 00 20 01 46 F7`, then `F0 47 5E 20 00 00 20 02 46 F7` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M13 | `mode.*` | F1–F16, wheel, cursor | same | the mode's own pages and values | keys `48`–`57`, `20 03` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

Over USB each message also needs the `10 <len lo> <len hi>` frame ([U2](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#usb-framing)).

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Install an OS | `off` | power on with the OS floppy, answer YES | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| T2 | Try an OS without installing it | `off` | power on with the OS floppy, answer NO | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| T3 | See what the panel shows from a computer | any | raw `01` over USB returns the screen ([X1](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#raw-commands-not-sysex)) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M4 | the flash is rewritten; switching off during it can leave the unit without an OS | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| H2 | SysEx 02 32 | deletes everything in memory, without asking | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| H3 | SysEx 10 01 | restarts the sampler; it can hang until switched off | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

## Remote navigation

Yes. Akai's specification gives every key a press and a release message, the data wheel a turn and the name fields a typed character
(section `20`); over the USB board the whole screen and the mode-key lights can be read back with raw `01`, so a script can always see
where it is (reported: [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)). A mode key always leads to
its mode, which is the way back from anywhere known. Panel commands are queued: "done" means queued, not processed, so a script should
read the screen before the next step. In the OS v2.14 code the PC-host task has a key resource (`RCB_PCKEY`), the likely
route for these presses; its handler was not traced (code; inferred).

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | the restart after SysEx 10 01 | no reply comes, and the boot can hang | yes, by sending `10 01` | switch off and on | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| R2 | "USB Write Timeout" on the screen | the host stopped in the middle of a transfer or screen read | yes | press OK on the panel | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools)); code (a `USB Read/Write Timeout` string) |
| R3 | a held key | every press must be followed by its release | yes, if the release is lost | send the release | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which mode the sampler starts in |
| Q2 | The pages in each mode and their soft keys; from the owner's manual ([Internet Archive](https://archive.org/details/manualzilla-id-7334038)), not read here |
| Q3 | Whether the screen can be read over the MIDI sockets |
| Q4 | Where the pages S11 to S16 sit in the menus |
