# SP-12: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | 24 KB in EPROMs on the main board; owners describe an OS upgrade as two chips | 2.3 (the owner's manual's version), 2.4 (by May 1986), 2.6 | documented ([owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)); reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684); [SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)) |
| V2 | Debug EPROM | E-mu's service chip, version 1.6, fitted in place of IC114 | 1.6 | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)) |
| V3 | Factory sounds | six sound ROMs | — | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |

Whether 2.3 is the version of the manual or of the software it describes is not stated (inferred: the latter).

## Boot sequence

The program runs from EPROM, and sequences and user sounds are kept in battery-backed RAM, so the unit starts with
the last state (documented). No key held at power-on is documented or reported.

### The debug EPROM

| ID | Step | Tag |
|---|---|---|
| B1 | fitted in IC114, it runs on the fewest parts it can: the Z80, the EPROM, two decode chips, reset and clock circuits and one regulator | documented |
| B2 | flashes all LEDs three times, tests the sequence memory (an asterisk marks the expansion memory) and reports errors | documented |
| B3 | then asks for a test number, two digits | documented |
| B4 | tests: 01 buttons, 02 sliders, 03 display, 04 LEDs, 05 CTC, 06 SIO, 07 sound memory, 08 metronome, 09 footswitches, 10 MIDI, 11 cassette, 12 SMPTE, 13 sound and data bits, 14 battery-backed memory, 15 DAC trim, 16 dynamic buttons, 17 disk and SMPTE; ENTER leaves a test | documented |

All rows: [E-mu, SP-12 service manual 1.1](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader | documented; reported ([SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)) |
| U2 | the Turbo kit adds static RAMs and a PAL; software 2.x knows the extra memory | documented; the software link inferred |
| U3 | E-mu's Riley Smith designed a modification that lets the sample input trigger sounds; the new software carries what it needs | reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The full list of software versions and their dates |
| Q2 | Whether a factory or test mode is in the normal program |
| Q3 | What 2.6 changed |
