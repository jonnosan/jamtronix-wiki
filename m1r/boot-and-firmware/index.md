# Korg M1R: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 128 KB | two 27C512 EPROMs, IC23 (high bytes) and IC32 (low bytes), labelled with a six-digit Korg number per chip | M1R 1.06 (880506 / 880606); M1R EX 1.12 (880512 / 880612) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| V2 | Filter tables | mask ROMs inside the VDF chips' circuit (IC20, IC26) and the TG's (IC30) | one | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| V3 | PCM ROM | 4 MB of multisounds and drum sounds | one per model | documented |

Korg published no version list and no image. MAME names the M1 keyboard's build Rev 19 (chips 880219 / 880319) and the M1 EX's v1.29, the racks' as versions
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the V50 starts at the top of the EPROMs (`FFFF0`) | inferred (V50 reset) |
| B2 | the unit comes up in the mode and number it was in at power-off | documented |
| B3 | a low battery is reported on the display | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **INT** held at switch-on | a ROM check; what the display then shows was not found | no | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| K2 | **INT + COMBI + PROG** held at switch-on | initialises memory; Korg's preload data can then be sent back by SysEx | yes: programs, combinations, sequences, global settings | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |

No service test mode is documented or reported for the M1 family; an owner who read the M1 service manual found none
([Syntaur forum](https://forums.syntaur.com/t/does-the-korg-m1-have-a-self-test-diagnostic-mode/7941)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in EPROMs and no loader is documented, so an update is a pair of new chips | inferred |
| U2 | Insert or remove a PCM card only with the power off or no sound playing | documented |
| U3 | Save programs, combinations and sequences to a RAM card or by MIDI dump first | documented (Global 7 and 9) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROMs are socketed on the M1R board |
| Q2 | Whether any M1R or M1R EX build came after 1.06 and 1.12 |
| Q3 | How far the M1R's program differs from the keyboard's Rev 19, which the emulators run |
| Q4 | Whether the M1R EX's extra multisounds are a larger PCM ROM or a second one |
