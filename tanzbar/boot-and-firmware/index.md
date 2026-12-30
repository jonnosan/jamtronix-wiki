# MFB Tanzbär (mk1): boot and firmware

## Firmware images

None is held or public. The manual names no version, and owners report that MFB sent the update to those who asked
rather than posting it (reported: [Gearspace, MFB Tanzbär thread](https://gearspace.com/board/electronic-music-instruments-and-electronic-music-production/865929-mfb-tanzbar.html)).
MFB's site, where its other updates were posted, is gone (reported); web-archive copies of the maker's old pages are
the only place a posted file could survive, and none for the mk1 has been found.

| ID | Build | Where | Tag |
|---|---|---|---|
| V1 | the factory program, version not known | in the unit | documented (that a program exists) |
| V2 | at least one later update, sent by MFB on request | not posted | reported ([Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar), [Gearspace](https://gearspace.com/board/electronic-music-instruments-and-electronic-music-production/865929-mfb-tanzbar.html)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | after power-on the unit is in Manual Trigger mode: the Rec/ManTrg light is green, the step keys play the sounds | documented |
| B2 | to play patterns, press Rec/ManTrg until its light is off (Play mode), then choose a pattern | documented |
| B3 | the global settings (MIDI learn, synth tuning and switches, clock divider, mute group, note send, start/stop type) are kept through power-off once confirmed with Select | documented |

### Power-on keys

None are documented. The resets are in the setup menu (Shift + Setup, step 16), with the unit running:

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | Shift + Setup, then step 10 twice, then Select | factory reset of the global settings | global settings only; patterns are kept | documented |
| K2 | Shift + Setup, then step 7 twice | clears the current pattern bank | the 16 patterns of the current bank | documented |
| K3 | Shift + Cl Patt (step 5) | clears the current pattern | the current pattern | documented |

The factory patterns are restored only by sending MFB's dump of them back by SysEx; MFB offered it on its site
(documented). No copy of that site is known to us.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the update goes over USB, with a USB cable cut and soldered directly onto the circuit board; there is no SysEx or MIDI-file route | reported ([Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar)) |
| U2 | the computer side used an Atmel USB driver and a Java program | reported ([Gearspace, MFB Tanzbär thread](https://gearspace.com/board/electronic-music-instruments-and-electronic-music-production/865929-mfb-tanzbar.html)) |
| U3 | from U2, the controller is probably an Atmel microcontroller with a USB boot loader (for example an AVR with USB) | inferred, unchecked |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which controller the mk1 uses; a photo of the main board, or the USB IDs it shows to a computer during an update, would settle it |
| Q2 | Whether the update file still exists anywhere the maker put it (a web-archive copy of mfberlin.de) |
| Q3 | Which version a unit runs, and how to see it on the panel |
| Q4 | How the board enters its USB loader: a key at power-on, a jumper or the cable alone |
