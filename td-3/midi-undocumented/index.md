# Behringer TD-3: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Behringer documents no SysEx for the TD-3, but its editor app uses one, and the community had already published
most of the everyday commands (identity, version, settings, pattern read and write), chiefly in
[303patterns.com's "TD-3 MIDI"](https://303patterns.com/td3-midi.html) and [utajum/SynthHUB](https://github.com/utajum/SynthHUB). Reading the firmware's receive dispatch gives **every** command byte it accepts, which adds:

- **`58`: overwrite all 64 patterns with random ones**, with no confirmation;
- **`03 10` + `0D`: a pitch-CV calibration mode**, nudging five calibration points live and saving them;
- **`02`: an operation-mode query**, and `03` as the matching mode switch, with **`03 30` (the firmware loader)
  accepted under any Behringer model ID**;
- test-mode LED patterns and a GPIO check, a DIN loop-back test, and a factory-jig command;
- the exact rules: **replies go to USB only**; a wrong header or value is answered `01 00 01`, an unknown command not
  at all.

On the MIDI side it adds an undocumented **omni switch** (CC 124/125), a **CC 74** (1.3.7 only) that drives a second PWM
output on one hardware variant, and the USB–DIN bridging. All of the SysEx below is from the 1.3.7 code; 1.2.6 accepts the
same command bytes.

## Messages

### Frame and conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Header | `F0 00 20 32 00 01 0A <cmd> … F7`: Behringer, model `00 01 0A`, **no device-ID byte**, no checksum | code; measured 15 Dec 2026 |
| F2 | Model check | most commands need all seven header bytes; **`03`, `70`, `79`, `7A`, `7B` and `7C` check only `F0 00 20 32`**, so they act whatever model bytes follow (this is how Poly Chain works across models) | code |
| F3 | Replies | **sent on USB only**. A command arriving on DIN is acted on but answered nowhere (the Poly Chain messages excepted, which go out of DIN). SysEx on DIN is ignored while the sequencer runs, in TIME MODE and in calibration mode; on USB it isn't | code |
| F4 | Acknowledge | `01 00 <status>`: `00` done, `01` refused. Sent for a SysEx with another header (a Universal Identity Request, for instance) and for an out-of-range value. An unknown command byte under the right header gets **no reply** | code; measured 15 Dec 2026 |
| F5 | 8-bit data | sent as two bytes, high nibble first (pattern data) | code; measured 15 Dec 2026 |
| F6 | Storage | settings and patterns live in an I2C serial EEPROM; settings writes go to it at once | code |

### SysEx commands

"Published before" marks commands already in the community write-ups ([303patterns.com](https://303patterns.com/td3-midi.html), [utajum/SynthHUB](https://github.com/utajum/SynthHUB) and the editors listed in [sources.md](https://wiki.jamtronix.com/td-3/sources/index.md)); the rest are first described here.

| ID | Send | What it does | Kind | Published before | Tag |
|---|---|---|---|---|---|
| T1 | `04` | reply `05 "P0DTD" 00` (the model code) | read | yes | code; measured 15 Dec 2026 |
| T2 | `06` | reply `07 "TD-3" 00` | read | yes | code; measured 15 Dec 2026 |
| T3 | `08 xx` | reply `09 00 <major> <minor> <revision>`; the version is a constant and the second byte isn't checked | read | yes | code; measured 15 Dec 2026 |
| T4 | `75` | reply `76` + ten bytes: out-channel, in-channel, transpose, bend range, key priority, multi-trigger, trigger polarity, trigger rate, clock source (0 INT, 1 DIN, 2 USB, 3 TRIG), accent threshold | read | yes ([that write-up](https://303patterns.com/td3-midi.html)'s tables disagree with each other on which channel byte is which) | code; measured 15 Dec 2026 (a unit set to receive on channel 3 reported `02` in the second byte) |
| T5 | `02` | reply `03 <mode>`: `00` normal, `10` calibration, `20` Poly Chain master, `21` member. Reads `00` while a Poly Chain is still being set up | read | **no** | code; measured 15 Dec 2026 (`00`, and `10` in calibration) |
| T6 | `0E xx <out 0–15> <in 0–16>`, `0F <0–24>`, `11 <0–12>`, `12 <0–2>`, `14 <0–2>`, `19 <0–1>`, `1A <0–3>`, `1B <0–3>`, `1C <v>` | set the channels (in-channel 16 = omni), transpose, bend range, key priority, multi-trigger, trigger polarity, trigger rate, clock source, accent threshold. Each is written to the EEPROM at once; out-of-range values get status 1. Command bytes `05`, `07`, `09`–`0C`, `10`, `13`, `15`–`18` are ignored | write, persistent | yes ([one write-up](https://303patterns.com/td3-midi.html) gives 48 PPQ as `08`, which is out of range) | code; `1B` measured 15 Dec 2026 |
| T7 | `7D` | settings to factory defaults: channels 1/1, no transpose, **bend range 2**, priority 2, multi-trigger off, polarity 1, **accent threshold 0x60**, trigger rate 24 PPQ, clock INT. Patterns are kept | write, persistent | yes (SynthTribe's tables, in [utajum/SynthHUB](https://github.com/utajum/SynthHUB), give a bend default of 12, which the code contradicts) | code |
| T8 | `77 <group 0–3> <pattern 0–15>` | **USB only.** Reply `78 <group> <pattern>` + 56 bytes as 112 nibbles (123 bytes); patterns 0–7 are A, 8–15 B. Read into a separate transfer buffer: the selected pattern and the one being edited aren't touched | read | yes | code; measured 15 Dec 2026 (all 64) |
| T9 | `78 <group> <pattern>` + 112 nibbles | **USB only.** Writes the pattern | write, persistent | yes | code; measured 15 Dec 2026 (written and read back identical) |
| T10 | **`58`** | **overwrites all 64 patterns** with **random** ones, made by the same generators as the panel's RAND, with a different recipe for each group; no confirmation. The same routine runs at switch-on if the settings memory is blank | **destructive** | **no** | code |
| T11 | `50 01` / `50 00` | test mode on / off (see "Test mode" below) | state | yes | code; measured 15 Dec 2026 |
| T12 | `50 02` … `50 06` | test mode only: `02` and `03` light **all LEDs** and **none** (entries 24 and 25 of a 26-entry LED table; `02` also blinks one LED); `04`, received on DIN, sends `A5 01 00` back out of DIN; `05` stops; `06` reads two inputs and reports `A6 <pass 0/1>` (a jack or loop-back check, inferred) | state | **no** | code |
| T13 | `5C` | **DIN only**: answers `5C 02` on DIN (a factory DIN loop-back test, inferred) | state | **no** | code |
| T14 | `03 10` | **pitch-CV calibration mode**: loads the five stored calibration points (1–5 V) and drives the pitch PWM with point 0 | state | **no** | code; measured 15 Dec 2026 (entered, mode read `10`, left with `03 00`) |
| T15 | `0D <op> <point 0–4> <v0> <v1> <v2> <x>` | **calibration mode only.** Any op but `20` and `40` moves the point by `v0 + v1·128 + v2·16384`, **up if `<x>` is `01`** (ceiling 0x419F), **down if `02`** (floor 0); the CV follows at once. **Op `40` saves all five points** to the EEPROM (0x3100). Op `20` loads the **second stored copy** (0x3180), not the set saved by `40` | state; `0D 40` persistent | **no** | code |
| T16 | `70` (any Behringer model) | stops the sequencer, sets the pitch PWM to full scale, sets a mode flag and sends one raw byte `0x61` out of DIN (a factory-jig command, inferred). Afterwards notes and transport over MIDI are ignored, and bytes arriving on DIN go to a calibration routine (0x08003144) that can write both calibration copies (inferred) | state | **no** | code |
| T17 | `03 00` / `03 20` / `03 21` / **`03 30`** (any Behringer model) | operation mode: normal, Poly Chain master, Poly Chain member (answers `03 21` on DIN; master falls back to normal after about 10 s if the chain isn't completed), **firmware loader** (the unit resets into update mode) | state; `03 30` enters update mode | `03 30`, and `00`/`20`/`21` as mode values ([utajum/SynthHUB](https://github.com/utajum/SynthHUB)); `10` **no** | code |
| T18 | `79 <0/1>`, `7A <n>`, `7B <n> <index> <x>`, `7C <mode> …` (any model) | **Poly Chain set-up**: count the units, give each an index (`7B` is passed on down the chain from DIN with the index plus one), choose the voice mode (1–4); `7C` ends with All Notes Off on DIN | state | **no** | code |
| T19 | `7E` | reply `7E` + five bytes of Poly Chain state (count, index, mode); all zero when not chained. It is not a USB loop-back | read | as "loop-back" ([303patterns.com](https://303patterns.com/td3-midi.html)); as Poly Chain status ([utajum/SynthHUB](https://github.com/utajum/SynthHUB)) | code; measured 15 Dec 2026 |

There is **no command that reads or writes songs (tracks)** [code].

### Pattern data (`78`, 56 bytes)

Offsets are into the message (the nibble pairs start at 0x0A).

| ID | Offset | Contents | Tag |
|---|---|---|---|
| Q1 | 0x0A–0x0B | a flag: 1 after the pattern has been cleared on the panel; nothing was seen to read it. 1 in two of the 64 patterns of the unit examined | code |
| Q2 | 0x0C–0x2B | 16 pitches, one per **note** (not per step); 0x0C–0x30, 0x18 = the lower C of the middle octave; bit 7 marks the top C key; MIDI note sent = pitch + 12 | reported; code; measured 15 Dec 2026 |
| Q3 | 0x2C–0x4B | 16 accent flags, one per note | reported; code; measured 15 Dec 2026 |
| Q4 | 0x4C–0x6B | 16 slide flags, one per note | reported; code; measured 15 Dec 2026 |
| Q5 | 0x6C, 0x6E | triplet flag, step count | reported; code |
| Q6 | 0x72–0x75, 0x76–0x79 | two 16-bit masks, low byte first, bit 0 = step 1: the first has **1 where a new note starts** (0 = tie), the second **1 where the step is a rest**, which wins | code |

The layout is from the code; all 64 patterns of the unit examined decode with it, every field in range [code].
[file-formats.md](https://wiki.jamtronix.com/td-3/file-formats/index.md) has it by memory offset, and the tracks.

### MIDI received

| ID | Message | Handling | Tag |
|---|---|---|---|
| R1 | Channel | the in-channel; 16 = omni; in Poly Chain member mode the unit's index is its channel | code |
| R2 | Note on | velocity above the accent threshold → accented (strict `>`) | code; measured 15 Dec 2026 |
| R3 | CC 124 / 125 | **omni off / on**, until power-off | code |
| R4 | **CC 74** | **1.3.7 only: 1.2.6 has neither this controller, the strap nor the second PWM.** Scales 0–127 into a second PWM output (timer 0, channel 0; full scale 0x1A3F), **only when a hardware strap pin reads low at start-up** (the same strap picks one of two internal tables): one image serving two board variants, inferred. What the PWM drives, and which variant a given unit is, unknown | code |
| R5 | CC 120 | All Sound Off: stops the voice; passed down a Poly Chain | code |
| R6 | Realtime from DIN | bridged to USB (Start and clock measured; Stop was not seen on USB) | measured 15 Dec 2026 |
| R7 | Note range | 24–72 after the transpose setting; others are ignored | code |

### Test mode (`50 01`)

On entry it runs an EEPROM read-back self-test: it takes a fixed 19-byte pattern (the string
`metalorAfoxmailDcom`, see [interesting strings](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#interesting-strings)), flips one byte at a
pseudo-random position — so a stale cell cannot pass the check — writes the 19 bytes to unused EEPROM (0x3FC0),
reads them back, compares, restores the original byte, and reports `A3 <1 = passed> 00` [code]. It then reports the
three analogue controls; after that panel events go to USB as polyphonic-aftertouch messages. Measured on a unit,
15 Dec 2026.

| ID | Message | Control | Tag |
|---|---|---|---|
| K1 | `A0 <lo> <hi>` | TEMPO knob, 12-bit (7–4094 seen) | measured 15 Dec 2026 |
| K2 | `A1 <lo> <hi>` | TRACK / PATTERN GROUP switch: seven positions, about 512 apart (515 … 3584) | measured 15 Dec 2026 |
| K3 | `A2 <lo> <hi>` | MODE switch: four positions, about 819 apart (820, 1636, 2457, 3275) | measured 15 Dec 2026 |
| K4 | `A4 <id> <1/0>` | key down / up. `00` CLEAR, `01` START/STOP, `02` PITCH MODE, `03` FUNCTION, `04`–`10` the 13 note keys C to high C, `11` TRANSPOSE DOWN, `12` TRANSPOSE UP, `13` ACCENT, `14` TIME MODE, `15` SLIDE, `16` BACK, `17` WRITE/NEXT | measured 15 Dec 2026 (the ids); code (the names of `00`, `01`, `03` and `16`); reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |
| K5 | — | the sound and distortion knobs report nothing: they are not read by the processor | measured 15 Dec 2026 |

## How it was found

The 1.3.7 update file was unpacked (see [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md)) and loaded into Ghidra as a
Cortex-M image at 0x08002800. The SysEx dispatch is the function at **0x0800A148** (1.3.7; 0x08009DA4 in 1.2.6),
called with the message and its port; each comparison of the command byte was read off the code, and each
handler followed to what it writes and sends. The MIDI receive handler is at 0x080061F0, the DIN byte parser at
0x08009B00. Then, on a unit running 1.2.6: the read commands and all 64 pattern dumps, a pattern write and
read-back, calibration and test mode entered and left, notes and accent by ear, and Start and clock over DIN.

## Open questions

| ID | Question |
|---|---|
| O1 | Does it follow a **USB** clock? A test with the clock source on USB did nothing, but it was run while the sequencer was stuck (see [README](https://wiki.jamtronix.com/td-3/index.md), finding 8), so it proves nothing. By the code, clock source USB accepts a USB clock |
| O2 | DIN OUT: the THRU, the USB→DIN pass-through and the sequencer's own notes on DIN are read from the code but untested |
| O3 | CC 74 (1.3.7): which units have the strap set, and what the second PWM drives. CC 124/125 untried |
| O4 | Which of test mode and calibration mode left the sequencer stuck, and why. The code shows no cause |
| O5 | The `79`–`7C` bytes in full |
