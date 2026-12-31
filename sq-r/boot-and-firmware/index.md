# Ensoniq SQ-R: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 128 KB | two 64 KB EPROMs, upper (even bytes) and lower (odd bytes) | SQ-R 1.02 named by MAME; "1.2" reported as the SQ-R's last, perhaps 1.02 written short; 1.15 the SQ-R Plus's, 2.03 the SQ-R/32's | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp), [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/)) |
| V2 | Wave ROMs | two 512 KB, the SQ-1's; the 32-voice keyboards add two 1 MB | one per model | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| V3 | Effects programs | in the program, loaded into the ES5510 at run time | — | inferred (the ES5510 has no program ROM of its own) |

Ensoniq published no image. The SQ-2's upper EPROM is 128 KB in MAME's set, so the later builds are larger (reported).
The 1.02 image read here starts its text with "  ENSONIQ SQ-R  ", "  Sound Module  " and "1.02" at `0xC05524` (code).

## Interesting strings

From 1.02, the two EPROMs interleaved ([R1](https://wiki.jamtronix.com/sq-r/sources/index.md#R1), [R2](https://wiki.jamtronix.com/sq-r/sources/index.md#R2)); curated, not every string.
Addresses are CPU addresses, the image at `0xC00000` ([J3](#J3)). The texts are one table looked up by number
([J6](#J6)): byte `9F` ends each string, and `9E` followed by a byte appears to insert another string by number and
`87` followed by a byte to place the cursor (inferred), so some strings read with a stray letter or a gap; such
places are shown here as `…`.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xC05524 | version | ENSONIQ SQ-R, Sound Module, 1.02, OS Version | the unit's name and the OS version ([V1](#V1)) |
| W2 | 0xC05560 | debug | Unexpected EventID = | an internal error message |
| W3 | 0xC05589 | status | WARNING! Batterylow. See manual. | the low-battery warning at power-up ([B3](#B3)) |
| W4 | 0xC055AC | test mode | Analog Tests; … to stop demo. | a test page's title and the demo's prompt ([K2](#K2)); entry not found |
| W5 | 0xC0563C | menu | Re-initialize all RAM? | the reinitialise prompt ([K1](#K1)) |
| W6 | 0xC05210 | parameters | MIDI, Base, Channel, CARD, Ftsw, Time, Glide, Wave, Filter, FC1, FC2, Cutoff … | short words shared by many screens |
| W7 | 0xC05415 | algorithms | Chorus, Flange, Phaser, Rotor, Detune, Rate, Feedback, Delay … HF Damping, Diffusion … Compression, Distortion, Reverb to Cmprss | effect types and their parameters |
| W8 | 0xC059B6 | parameters | Controllers, System Excl, Retransmit, All Note Off, Master Tune, Global Bend, Touch | MIDI and system settings |
| W9 | 0xC05FF4 | status | *EMPTY SEQ/PSET*, *  EMPTY SONG  *, * END OF SONG *, *EDITED PRESET * | 16-character placeholders for empty and edited slots |
| W10 | 0xC056DD | errors | SysEx error, … Download retry. | SysEx receive messages |
| W11 | 0xC0587F | errors | CANNOT APPEND!, Exceeds 999 bars, Seq state error | sequencer messages |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 68000 reads its vectors from the ROM, which the board maps at address 0 for supervisor fetches: stack `0`, reset `0xC0FEF2`; every exception vector points into the image | code (the vectors); the mapping reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| B4 | reset `0xC0FEF2` checks a word at `0x000144` for `0x102` (1.02) and counts boots; a missing signature, or too many boots, reinitialises RAM | code |
| B2 | the last sound or preset comes back; settings kept by the battery | documented |
| B3 | a low battery gives a warning at power-up | documented (the manual's battery section) |

### Power-on and reset keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SYSTEM held, then Down arrow** (not at power-on); answer Up arrow (yes) | asks to reinitialise all RAM, then reloads the 80 ROM sounds into internal memory | yes: every internal sound and preset | documented ([SQ-R musician's manual](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html)) |
| K2 | not traced | the image holds "Analog Tests" (`0xC055AC`), a demo mode ("… to stop demo.", the key named by a display code before it) and "Re-initialize all RAM?" (`0xC0563C`) | not known | code (the text) |

No test mode is documented or reported for the SQ-R; the 1.02 image holds the text of one ([K2](#K2)). The SQ-1 Plus and SQ-2 reinitialise with SYSTEM and Screen 9 in
Edit Sequence/Preset mode instead (documented: [SQ-1 Plus/SQ-2 musician's manual](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in two EPROMs and no loader is documented, so an update is a pair of new chips | inferred |
| U2 | Save sounds and presets to a card or by SysEx first; a new OS very probably needs a reinitialise | documented (saving); reinitialise inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | How "Analog Tests" is reached ([K2](#K2)) |
| Q2 | Whether "1.2" is 1.02 or a later SQ-R build, and what changed if so |
| Q3 | Whether the SQ-R Plus/32 runs on the KS-32's faster clock and larger ROMs |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | 1.02: lower EPROM 65,536 bytes, SHA-256 `a6c89e2a91d72327a4b520d9ff36ca071a3c131bbf9f13f490475a36a3473642`; upper 65,536 bytes, SHA-256 `52ac500f071bb3ae88dba64129c8eaf992334216630adb15b3a88b6f36ec4b89` (the CRC32s match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)). Interleave them, upper byte first: image[2i] = upper[i], image[2i+1] = lower[i], giving 131,072 bytes | code |
| J2 | Language | `68000:BE:32:default`, built into Ghidra | code |
| J3 | Memory blocks | the image at `0xC00000`; RAM `0x000000`–`0x03FFFF`, `0x330000`–`0x3BFFFF` and `0xFF0000`–`0xFFFFFF`; ES5505 `0x200000`, ES5510 `0x260000`, DUART `0x280000` (odd bytes) | code (the base); the rest reported (MAME) |
| J4 | Entry points | reset `0xC0FEF2`; the exception vectors at the image's start | code |
| J5 | Where to start | MIDI receive `0xC10D4C` and its channel-message table `0xC111FE`; the SysEx type reader `0xC12288`; the nibble reader `0xC12398`; the string table near `0xC05200`; the labels file [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sq-r/ghidra-labels.csv) | code |
| J6 | Traps | the wrong interleave gives byte-swapped garbage; the vectors at address 0 are the ROM seen by supervisor fetches, so the code's base is `0xC00000`; `0xC0EA66`–`0xC0EAAE` decompile as empty but return buffer pointers in A1 and A2; the strings are a table looked up by number, so they have no direct references | code |
