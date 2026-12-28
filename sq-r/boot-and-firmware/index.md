# Ensoniq SQ-R: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 128 KB | two 64 KB EPROMs, upper (even bytes) and lower (odd bytes) | SQ-R 1.02 named by MAME; "1.2" reported as the SQ-R's last, perhaps 1.02 written short; 1.15 the SQ-R Plus's, 2.03 the SQ-R/32's | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp), [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/)) |
| V2 | Wave ROMs | two 512 KB, the SQ-1's; the 32-voice keyboards add two 1 MB | one per model | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| V3 | Effects programs | in the program, loaded into the ES5510 at run time | — | inferred (the ES5510 has no program ROM of its own) |

Ensoniq published no image. The SQ-2's upper EPROM is 128 KB in MAME's set, so the later builds are larger (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 68000 reads its vectors from the ROM, which the board maps at address 0 for supervisor fetches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| B2 | the last sound or preset comes back; settings kept by the battery | documented |
| B3 | a low battery gives a warning at power-up | documented (the manual's battery section) |

### Power-on and reset keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SYSTEM held, then Down arrow** (not at power-on); answer Up arrow (yes) | asks to reinitialise all RAM, then reloads the 80 ROM sounds into internal memory | yes: every internal sound and preset | documented ([SQ-R musician's manual](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html)) |

No test mode is documented or reported for the SQ-R. The SQ-1 Plus and SQ-2 reinitialise with SYSTEM and Screen 9 in
Edit Sequence/Preset mode instead (documented: [SQ-1 Plus/SQ-2 musician's manual](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in two EPROMs and no loader is documented, so an update is a pair of new chips | inferred |
| U2 | Save sounds and presets to a card or by SysEx first; a new OS very probably needs a reinitialise | documented (saving); reinitialise inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the SQ-R has a hidden diagnostic like the ASR's and EPS's |
| Q2 | Whether "1.2" is 1.02 or a later SQ-R build, and what changed if so |
| Q3 | Whether the SQ-R Plus/32 runs on the KS-32's faster clock and larger ROMs |
