# Korg M1R: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 128 KB | two 27C512 EPROMs, IC23 (high bytes) and IC32 (low bytes), labelled with a six-digit Korg number per chip | M1R 1.06 (880506 / 880606); M1R EX 1.12 (880512 / 880612) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| V2 | Filter tables | mask ROMs inside the VDF chips' circuit (IC20, IC26) and the TG's (IC30) | one | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| V4 | Program 1.06, read here | the two EPROMs interleaved, low chip on even bytes, to 131,072 bytes at `E0000`–`FFFFF`; the text "KORG INC. 1988" at offset `0xCD` ([R1](https://wiki.jamtronix.com/m1r/sources/index.md#R1)) | 1.06 | code |
| V3 | PCM ROM | 4 MB of multisounds and drum sounds | one per model | documented |

Korg published no version list and no image. MAME names the M1 keyboard's build Rev 19 (chips 880219 / 880319) and the M1 EX's v1.29, the racks' as versions
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the V50 starts at `FFFF0`, which holds `EA 00 00 00 E0`: a far jump to `E000:0000`, the start of the ROM, which runs in place | code (1.06) |
| B4 | start-up writes three bytes to RAM `0`–`2` and reads them back, compares a 16-byte signature in RAM with a copy in the ROM, then reads PIO port C (`0A02`, bits `20` and `18`) to decide whether to re-initialise memory (K1, K2); then enables interrupts and enters the main loop at `E000:09FB` | code (1.06); the keys behind the bits inferred |
| B2 | the unit comes up in the mode and number it was in at power-off | documented |
| B3 | a low battery is reported on the display | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **INT** held at switch-on | a ROM check; what the display then shows was not found | no | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| K2 | **INT + COMBI + PROG** held at switch-on | initialises memory; Korg's preload data can then be sent back by SysEx | yes: programs, combinations, sequences, global settings | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |

No service test mode is documented or reported for the M1 family, and none was found in the 1.06 code (no test text or routine beyond the start-up check, B4); an owner who read the M1 service manual found none
([Syntaur forum](https://forums.syntaur.com/t/does-the-korg-m1-have-a-self-test-diagnostic-mode/7941)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in EPROMs and no loader is documented, so an update is a pair of new chips | inferred |
| U2 | Insert or remove a PCM card only with the power off or no sound playing | documented |
| U3 | Save programs, combinations and sequences to a RAM card or by MIDI dump first | documented (Global 7 and 9) |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | M1R 1.06: interleave IC32 (low) on even bytes and IC23 (high) on odd bytes to 131,072 bytes; SHA-256 of the result and of each chip in [R1](https://wiki.jamtronix.com/m1r/sources/index.md#R1) | code |
| J2 | Language | Ghidra's built-in `x86:LE:16:Real Mode`, compiler `default` | code |
| J3 | Memory blocks | load the image at `E000:0000` (physical `E0000`–`FFFFF`); it runs in place. RAM `00000`–`0FFFF`; the memory card at `50000`. I/O space separately: VDF `0100`, `0200`; MDE `0500`; keys `0800`; ADC `0900`; PIO `0A00` (power-on keys at `0A02`); LCD `0B00`; TG `1000`; the V50's own registers at `FFF0`–`FFFE` | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| J4 | Entry points | reset at `FFFF0`: far jump to `E000:0000`; no vector table in the ROM (the interrupt table is built in RAM at start-up) | code |
| J5 | Where to start | the labels in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/m1r/ghidra-labels.csv); the exclusive dispatch `E000:D3B3`, `D533`, `D44C` (the function code at `ES:[8]`); the write path `E000:D55F`, `D70E`; the transmit header `E000:060E`; the reply builder `E000:A144`; the start-up entry `E000:0000` | code |
| J6 | Traps | the interleave the wrong way round gives garbage; the base is `E0000`, not 0; the receive buffer stores each MIDI byte as a 16-bit word, so the function code is at byte offset 8, not 4; after start-up DS, SS and ES are `F7BF` and RAM offsets wrap into the 64 KB RAM; MIDI uses the V50's own serial unit, so there is no external UART. The labels file holds functions only, at physical addresses: the I/O ports are in the x86 I/O space (J3) and the RAM variables are offsets from DS `F7BF`, so they are not given as flat labels | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROMs are socketed on the M1R board |
| Q2 | Whether any M1R or M1R EX build came after 1.06 and 1.12 |
| Q3 | How far the M1R's program differs from the keyboard's Rev 19, which the emulators run; the M1R EX 1.12 differs from 1.06 in 124,209 of 131,072 bytes (code), so it is a separate build, not a patch |
| Q5 | Which panel keys set bits `20` and `18` of PIO port C at power-on |
| Q4 | Whether the M1R EX's extra multisounds are a larger PCM ROM or a second one |
