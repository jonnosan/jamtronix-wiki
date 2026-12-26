# iConnectivity mio4 and iConnectMIDI4+: menu map

These units have no screen and one control, the power button. The states below are what the button and the LEDs
show, from the two owner's manuals; every setting lives in the maker's configuration protocol
([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md)), which a script can drive in full. The button states were not watched on a unit; of the moves, only the application restart has been tried
([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md#where-the-unit-differs-from-the-documents)). The format is
explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER (button) | held 2 s: sleep; a touch: wake; held 4 s: boot loader; held 7 s: hard reset; iConnectMIDI4+: held while power comes on: boot loader | SysEx Reset `0x10` (ID 1 application, ID 2 boot loader); no sleep command known | documented |
| P2 | Power LED | green: running; red: about to enter the boot loader; iConnectMIDI4+: off in the boot loader | the operating mode is read with GetDevice (`0x01`) | documented |
| P3 | MIDI 1–4, USB host, USB device, network LEDs | traffic on those ports; all light together at start-up and before a hard reset; MIDI 1 and 2 (iConnectMIDI4+: 1–4 and USB device) flash in the boot loader | MIDI monitor `0x70` reports port activity | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> running
    off --> bootloader
    running --> sleep
    sleep --> running
    running --> bootloader
    bootloader --> running
    running --> hard_reset
    hard_reset --> running
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `running` | power LED green; port LEDs show traffic | (home) | everything, by the protocol | documented |
| S2 | `sleep` | power LED off | `POWER hold 2 s` | nothing | documented |
| S3 | `bootloader` | power LED red, then mio4: MIDI 1 and 2 alternate; iConnectMIDI4+: power LED off, MIDI 1–4 and USB device LEDs flash | `POWER hold 4 s` | nothing but a firmware load (update command `0x3FF`) | documented |
| S4 | `hard-reset` | all LEDs light, then a restart | `POWER hold 7 s` | — (what it clears is not stated) | documented |
| S5 | `test-mode` | not described | unknown | not described | documented (exists as operating mode 3) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | documented |
| M2 | `off` | power-on: POWER | `bootloader` | iConnectMIDI4+ only: held until the LEDs flash | none | documented |
| M3 | `running` | POWER hold 2 s | `sleep` | | none | documented |
| M4 | `sleep` | POWER | `running` | a touch | none | documented |
| M5 | `sleep` | POWER hold at wake | `bootloader` | iConnectMIDI4+ only | none | documented |
| M6 | `running` | POWER hold 4 s | `bootloader` | release when the power LED turns red | `F0 00 01 73 7E pp pp ss ss ss ss ss 00 00 40 10 00 01 02 cs F7` (Reset, ID 2) | documented |
| M7 | `bootloader` | POWER hold | `running` | mio4: press and hold to leave | `F0 00 01 73 7E pp pp ss ss ss ss ss 00 00 40 10 00 01 01 cs F7` (Reset, ID 1) | documented |
| M8 | `bootloader` | POWER hold 2 s | `sleep` | iConnectMIDI4+: sleep, then wake, to leave | none | documented |
| M9 | `running` | POWER hold 7 s | `hard-reset` | release when all LEDs light | none | documented |
| M10 | `hard-reset` | wait | `running` | it restarts by itself | none | inferred |

`pp pp` is the product ID (`00 0A` mio4, `00 06` iConnectMIDI4+), `ss` the serial (zeros for all units), `cs` the
checksum ([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md)).

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | update the firmware | `bootloader` | send the maker's update file's messages one by one, each after its ACK ([boot-and-firmware.md](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md)) | documented (maker's source) |
| T2 | return to factory settings | `running` | SaveRestore `0x11` with ID 3 | documented |
| T3 | keep the current settings over a power cycle | `running` | SaveRestore `0x11` with ID 1 | documented |
| T4 | see which mode the unit is in | `running` | GetDevice `0x01`: the answer's mode byte is 1, 2 or 3 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `bootloader` | MIDI routing stops until the unit is back in the application | inferred |
| TC2 | `hard-reset` | what it clears is not stated; assume the stored setup may be lost | inferred |
| TC3 | `test-mode` | undescribed; may change settings or need a power cycle to leave | inferred |

## Remote navigation

**Yes, for everything but sleep.** The configuration protocol reads and writes every setting, reports the operating
mode and restarts the unit into the application or the boot loader; the maker's app does nothing a script cannot.
There is no screen to read and no button to press over MIDI.

### Traps for a script

| ID | Trap | Why | Way out | Tag |
|---|---|---|---|---|
| TR1 | `sleep` | no wake command is known; a sleeping unit may not answer MIDI | a touch of the power button | inferred |
| TR2 | `test-mode` | undescribed | unknown | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | How test mode is entered (a Reset with ID 3 is untried) and what it shows on the LEDs |
| Q2 | What the 7-second hard reset clears |
| Q3 | Whether a sleeping unit answers SysEx |
