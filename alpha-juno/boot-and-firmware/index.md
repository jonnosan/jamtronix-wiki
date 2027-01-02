# Roland Alpha Juno-1 and Alpha Juno-2: boot and firmware

## Firmware images

JU-1 2.6U and JU-2 2.5U were read here ([sources.md](https://wiki.jamtronix.com/alpha-juno/sources/index.md#firmware-builds-read)); both show their version from
`0x3FE8`: `Ver 3.2  2.04 86` (JU-1 2.6U) and `Ver 4.3  2.12 86` (JU-2 2.5U) (code). Each model runs one 16 KB program from a socketed 27128 beside a ROM-less 8032
(documented: [JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985)). Dumps are known
to exist: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp) names one image for the JU-1,
three for the JU-2 and its relatives, and owners' copies circulate in owners' communities. Roland never published one.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | JU-1 program, 16 KB | IC10, an M5L27128K-2; seen at code 0000–3FFF | 1.4, 1.5, 2.3U, 2.5U, 2.6U (the last); the version shown on the LCD differs from the label (2.5U shows 3.1, 2.6U shows 3.2) | documented (part, IC); reported (versions: [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| V2 | JU-2 program, 16 KB | IC24 (an NEC D27128D or M5M27C128) | 1.1, 1.2, 1.4, 2.1U, 2.2U, 2.4U, 2.5U (the last; 2.5U shows 4.3); late boards and service parts carry a "DOM 5.0" label, reported as the same program; the 5.0 image MAME names (for the HS-80, [V6](#V6)) has a different CRC from its JU-2 2.5 ([Q4](#Q4)) | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| V3 | The image MAME's ajuno1 set names | JU-1 2.6, 16,384 bytes, CRC32 `9797fd5b`, SHA-1 `0d2e24f8c5f646279985a34ac8bf7c0b9354d32b` | | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| V4 | The images MAME's ajuno2 set names | JU-2 2.5 (CRC32 `13b9e68e`, SHA-1 `28a8207a5cd63ababd61d7a46df102ea7116a898`) and 2.4 (CRC32 `bfedda17`, SHA-1 `27eee472befdbc7d7ed0caaf359775d8ff3c836a`), each 16,384 bytes | | reported |
| V5 | JU-2 2.5 OLED build | 16,384 bytes, CRC32 `1bca5bc6` in MAME's ajuno2 set | [Jeroen Oldenhof](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/)'s patch: the display writes changed for a one-line OLED | reported |
| V6 | Relatives | the image MAME's hs80 set names, labelled 5.0 (CRC32 `94e85807`); MAME's mks50 set, MKS-50 1.02 (CRC32 `a342f90e`); the MKS-50 has an MSM80C31F and an M5L27128K-2 at IC7 (documented: [MKS-50 service notes](https://archive.org/details/roland_MKS-50_SERVICE_NOTES)) | | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |

The bug fixes [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms) lists for JU-1 1.5 and JU-2 1.4: 14-bit
pitch bend sent (JU-1), an LCD error writing against memory protect, the SysEx receiver no longer disturbed by another
unit's tone-name messages, the alpha dial overrunning a parameter's end, and (JU-2) chord memory switched on by a received
mono mode message (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on the program sends a program change for the current tone; a flat battery or lost RAM shows `Check Battery!!` | documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf)) |
| B2 | The 8032 runs the EPROM from reset at code `0x0000` (the 8051 family's reset address) | inferred (the part) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **OCT TRANSPOSE DOWN + MIDI** | RAM read and write check: `RAM CHECK OK!!` or `RAM wr/rd ERR!!`, memory kept; MIDI then lights every LCD segment, and again clears them | no | documented ([JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985), p. 11) |
| K2 | **PORTAMENTO + DATA TRANSFER**, memory protect off | `Initlz Funct ram`: the tune/function and MIDI settings to defaults | settings | documented (p. 11) |
| K3 | **PORTAMENTO + KEY TRANSPOSE**, memory protect off | `Copy Prest > Memry`: the 64 factory tones are copied over the memory group | the 64 memory tones | documented (p. 12) |
| K4 | **OCT TRANSPOSE DOWN + TUNE/FUNCTION** | test mode, `$ADJ/INS MODE!!`: MOD RATE puts voice assignment in rotary order (it starts on); MOD DEPTH a VCF adjustment tone (a sine); BRILLIANCE hold on or off; ENV TIME a basic test setting, whose parameters ENV TIME and PARAMETER SELECT with the dial show | no | documented (p. 12) |
| K5 | **PORTAMENTO + MOD RATE** | shows the program version and a date for a moment (JU-1 and JU-2) | no | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| K6 | **BRILLIANCE + DATA TRANSFER** | on the HS-10 and HS-80: the version display, or a RAM initialisation; the two reports differ | not known | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms), [RAM init](https://llamamusic.com/mks50/mks-50_info.html#RAMinit)) |

The service notes cover the JU-1 and HS-10 together and name the keys by function; that the JU-2 takes the same keys is
not confirmed (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the EPROM (JU-1 IC10, JU-2 IC24); a "U" on the old label means the replacement must be ordered as a U part | documented (service notes, parts list) |
| U2 | A third-party build goes on a burnt 27128, or on a 256-kbit EEPROM (W27E257) with the program in its upper half from `0x4000` | reported ([Jeroen Oldenhof](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/)) |
| U3 | Back up the memory tones before a swap or K2/K3: by bulk dump to MIDI, or by tape | documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf)) |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels files, one a model, are
[ghidra-labels-ju1.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/alpha-juno/ghidra-labels-ju1.csv) (18 addresses) and [ghidra-labels-ju2.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/alpha-juno/ghidra-labels-ju2.csv) (13 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | JU-1 2.6U ([R1](https://wiki.jamtronix.com/alpha-juno/sources/index.md#R1)) or JU-2 2.5U ([R2](https://wiki.jamtronix.com/alpha-juno/sources/index.md#R2)), 16,384 bytes each, one Ghidra program each | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary | code |
| J3 | Memory blocks | the image at CODE `0x0000` | code |
| J4 | Entry points | reset `0x0000`, on to `0x0215` (JU-1) or `0x0054` (JU-2) | code |
| J5 | Where to start | the SysEx receiver `0x201D` and the tone parameters' table `0x21EC`, the same in both; the header sender, `0x28EF` and `0x2BF4` | code |
| J6 | Traps | a raw import sets no entry point: disassemble at `0x0000` and the vectors `0x0003` to `0x0023` by hand. The handlers from `0x2102` are reached by a computed jump, so Ghidra leaves them as bytes: each pair at `0x21EC` gives a RAM address and an offset from `0x2102` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the K1–K4 keys work the same on the JU-2, whose service notes were not found? |
| Q2 | What the HS-80's 5.0 program changes against JU-2 2.5U, given the HS-80's extra switches and inputs |
| Q3 | What the test mode's basic setting writes, and whether it has more pages than the service notes list |
| Q4 | Whether a "DOM 5.0" JU-2 EPROM holds 2.5U byte for byte, as [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms) reports, when MAME's 5.0 and 2.5 images differ |
