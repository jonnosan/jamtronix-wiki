# Korg DSM-1: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Where the program lives | internal; the unit starts and offers Get System before any disk is read, so the program is not loaded from disk | documented (start-up); inferred (in ROM) |
| V2 | Versions | none found: no Korg document names one, and the owner's manual has no version page | — |
| V4 | Speed | Korg called the system faster than the DSS-1's: a DSM-1 system loads in under half the DSS-1 time, a full 1 M-word disk in under a minute | reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |
| V3 | Relative | the DSS-1 runs from ROM too; MAME lists DSS-1 program versions 31, 34 and 36 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Korg_DSS-1)) |

No image was read, and none is linked: Korg never issued one for download.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the display shows the KORG DSM-1 banner | documented |
| B2 | after a few seconds: System mode, function 1 (Get System), asking for a Performance disk and ENTER | documented |
| B3 | ENTER loads the system (programs, combinations, multisounds, samples) into wave memory; nothing is kept over power-off | documented |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | none known | no power-on key combination or test mode was found in public sources | — |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no owner update route found; a change of program would mean changing chips | inferred |
| U2 | a third-party upgrade (new board, faster CPU, more memory, SCSI) was offered for a short time | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| U3 | Korg announced a SCSI hard-disk upgrade that would not add memory | reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program versions shipped, which is the last (upgrade EPROMs labelled version 13 are mentioned in resale listings; no Korg or other checkable source found), and whether the unit shows its version anywhere (the manual's System mode has no such function) |
| Q2 | Whether the DSM-1 has a test mode at power-on, as many Korg units of the time do |
| Q3 | Whether Korg's SCSI upgrade was ever delivered |
