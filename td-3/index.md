# Behringer TD-3

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe), 2019– |
| I2 | Model(s) covered | the TD-3 analogue bass line synthesizer (all the colour variants share one firmware download). The TD-3-MO has its own USB IDs and firmware and is not covered |
| I3 | Firmware studied | **1.3.7** (the latest, March 2021) read in full, and **1.2.6** (March 2020) compared: its SysEx dispatch accepts exactly the same command bytes. All firmware addresses in this folder are for **1.3.7** |
| I4 | Units examined | one TD-3 running **1.2.6**, over USB and DIN MIDI on 15 Dec 2026: read-only queries, all 64 pattern dumps, a pattern write and read-back, test mode, calibration mode (entered and left, nothing saved), notes, Start and clock |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the quick start guide's short table only; the code and the unit add a lot to it | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | **the whole SysEx dispatch read from the code** (every accepted command byte), the receive and send paths, and the main parts tried on a unit | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU and flash layout from the code; settings EEPROM map; panel controls mapped through test mode | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update file's format decoded (an unusual nibble packing); the loader itself is not in any file and the flash is read-protected | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the EEPROM map, and the **pattern and track layouts**, checked against 64 pattern dumps | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the panel, from the code and the quick start guide; what loses a pattern without warning; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **The full SysEx command set**, read from the firmware's dispatch: the commands [others had already published](https://303patterns.com/td3-midi.html)
   (identity, version, settings, pattern read and write) and **ten undocumented ones**, including a **pitch-CV
   calibration mode** (`03 10` + `0D`), an **operation-mode query** (`02`), test-mode LED patterns, a DIN loop-back
   test and a factory-jig command [code; the calibration mode and the mode query measured].
2. **`58` overwrites all 64 patterns with random ones**, with no confirmation [code]. Don't send it.
3. **`03 30` reboots the unit into its firmware loader, and is accepted with any Behringer model bytes** in the
   header, not only the TD-3's. Every Behringer update file starts with `03 30`, so sending *another* Behringer
   product's update file to a TD-3 would put it into update mode [code].
4. **The TD-3 is a two-way USB–DIN MIDI bridge**: everything arriving at DIN IN is copied to USB [measured] and to
   DIN OUT as a soft THRU [code], and USB messages it doesn't consume are passed out of DIN [code].
5. **Song Position Pointer is ignored** [code]; Start, Continue, Stop and clock are acted on only from the
   selected clock source [code], and it follows DIN Start and clock in time [measured].
6. **Accent over MIDI is velocity above a threshold** (strictly greater; factory threshold 96) [code; heard on a
   unit]. Its own sequencer sends velocity 80, or 112 for accented steps, and a slide as overlapping notes
   [measured].
7. **The firmware read-protects its own flash at every start-up** (protection level 1), so the loader can't be
   read out with a debugger [code].
8. **A probe session can leave the sequencer dead until power-off**: after test mode and calibration mode the
   unit would not start from MIDI or from its own START key until power-cycled [measured].
9. **Choosing A or B doesn't load that pattern for editing.** Stopped, with 1A chosen, pressing B and then editing works on
   1A's notes and stores them over 1B; pressing 1–8 again first avoids it ([menu-map.md](menu-map.md), H10) [code].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer TD-3: documented MIDI implementation

What the maker documents, restated in our own words. Rows say where the unit was found to differ.

## Sources

Behringer publishes only a multi-language **Quick Start Guide** (V5.0, 2024) for the TD-3; its "MIDI information"
table is the whole documented implementation. There is no SysEx document. The settings the guide mentions are
also editable in Behringer's SynthTribe app (D1 and D2 in [sources.md](sources.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN, one 5-pin DIN MIDI OUT/THRU, USB-B class-compliant MIDI (no USB audio) | documented |
| C2 | Channel | not stated how to set; the examples assume channel 1 | documented |
| C3 | Clock source | INT, MIDI (DIN), USB or TRIG (the SYNC IN jack), chosen from the panel | documented |
| C4 | Clock rate (for TRIG) | 1 pulse per step, 2, 24 or 48 PPQ | documented |
| C5 | SysEx | not mentioned | documented |

## Messages

The guide's table does not say which messages are received and which are sent.

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | `8n` / `9n` | note off / note on, velocity 0–127 | D1 | documented |
| M2 | `Bn 7B 00` | All Notes Off, the only controller listed | D1 | documented |
| M3 | `En` | pitch bend, 14-bit | D1 | documented |
| M4 | `F8` | timing clock | D1 | documented |
| M5 | `FA` / `FB` / `FC` | Start / Continue / Stop | D1 | documented |

## Where the unit differs from the documents

| ID | Item | Found | Tag |
|---|---|---|---|
| G1 | Velocity | **A note is accented when its velocity is above the accent threshold** (a strict comparison; factory threshold 0x60 = 96, settable by SysEx `1C`). On a unit, velocity 127 accented and 64 did not | code; measured 15 Dec 2026 |
| G2 | Controllers | Besides CC 123, the code acts on **CC 120** (All Sound Off), **CC 124 / 125** (omni off / on, until power-off) and, in 1.3.7 on one hardware variant only, **CC 74** (see [midi-undocumented.md](midi-undocumented.md), R4) | code |
| G3 | Program change, aftertouch, other CCs | ignored | code |
| G4 | **Song Position Pointer** | **ignored**: there is no handler for `F2`, so the sequencer can't be cued to a position | code |
| G5 | Clock and transport | acted on **only from the selected clock source** (DIN or USB); from the other port they are ignored. With the source on DIN, a unit followed DIN Start and clock in time | code; measured 15 Dec 2026 |
| G6 | External Stop | when stopped by `FC` from DIN, the unit **left its last note on hanging** on USB (no note off, no All Notes Off) and did not pass the `FC` on | measured 15 Dec 2026 |
| G7 | Channel | set by SysEx (`0E`, in [midi-undocumented.md](midi-undocumented.md)); the in-channel accepts 16 = omni | code |
| G8 | Notes the TD-3 sends | sequencer steps go out on the out-channel at **velocity 80, or 112 if accented**; MIDI note = stored pitch + 12 (+ transpose); a slide is a note on before the previous note's off; note offs carry velocity 64 | code; measured 15 Dec 2026 |
| G9 | Clock the TD-3 sends | it **converts SYNC IN pulses to MIDI clock** on both ports; a MIDI clock it is following is not regenerated, only passed on by the bridge and THRU | code |
| G10 | MIDI OUT/THRU | DIN IN is passed to DIN OUT (soft THRU) and also to USB; USB input it doesn't consume is passed to DIN OUT. Both stop while a Poly Chain mode is set | code; DIN→USB measured 15 Dec 2026 |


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
| F1 | Header | `F0 00 20 32 00 01 0A <cmd> … F7`: Behringer, model `00 01 0A`, **no device-ID byte**, no checksum | code; measured |
| F2 | Model check | most commands need all seven header bytes; **`03`, `70`, `79`, `7A`, `7B` and `7C` check only `F0 00 20 32`**, so they act whatever model bytes follow (this is how Poly Chain works across models) | code |
| F3 | Replies | **sent on USB only**. A command arriving on DIN is acted on but answered nowhere (the Poly Chain messages excepted, which go out of DIN). SysEx on DIN is ignored while the sequencer runs, in TIME MODE and in calibration mode; on USB it isn't | code |
| F4 | Acknowledge | `01 00 <status>`: `00` done, `01` refused. Sent for a SysEx with another header (a Universal Identity Request, for instance) and for an out-of-range value. An unknown command byte under the right header gets **no reply** | code; measured 15 Dec 2026 |
| F5 | 8-bit data | sent as two bytes, high nibble first (pattern data) | code; measured |
| F6 | Storage | settings and patterns live in an I2C serial EEPROM; settings writes go to it at once | code |

### SysEx commands

"Published before" marks commands already in the community write-ups ([303patterns.com](https://303patterns.com/td3-midi.html), [utajum/SynthHUB](https://github.com/utajum/SynthHUB) and the editors listed in [sources.md](sources.md)); the rest are first described here.

| ID | Send | What it does | Kind | Published before | Tag |
|---|---|---|---|---|---|
| T1 | `04` | reply `05 "P0DTD" 00` (the model code) | read | yes | code; measured |
| T2 | `06` | reply `07 "TD-3" 00` | read | yes | code; measured |
| T3 | `08 xx` | reply `09 00 <major> <minor> <revision>`; the version is a constant and the second byte isn't checked | read | yes | code; measured |
| T4 | `75` | reply `76` + ten bytes: out-channel, in-channel, transpose, bend range, key priority, multi-trigger, trigger polarity, trigger rate, clock source (0 INT, 1 DIN, 2 USB, 3 TRIG), accent threshold | read | yes ([that write-up](https://303patterns.com/td3-midi.html)'s tables disagree with each other on which channel byte is which) | code; measured: a unit set to receive on channel 3 reported `02` in the second byte |
| T5 | `02` | reply `03 <mode>`: `00` normal, `10` calibration, `20` Poly Chain master, `21` member. Reads `00` while a Poly Chain is still being set up | read | **no** | code; measured (`00`, and `10` in calibration) |
| T6 | `0E xx <out 0–15> <in 0–16>`, `0F <0–24>`, `11 <0–12>`, `12 <0–2>`, `14 <0–2>`, `19 <0–1>`, `1A <0–3>`, `1B <0–3>`, `1C <v>` | set the channels (in-channel 16 = omni), transpose, bend range, key priority, multi-trigger, trigger polarity, trigger rate, clock source, accent threshold. Each is written to the EEPROM at once; out-of-range values get status 1. Command bytes `05`, `07`, `09`–`0C`, `10`, `13`, `15`–`18` are ignored | write, persistent | yes ([one write-up](https://303patterns.com/td3-midi.html) gives 48 PPQ as `08`, which is out of range) | code; `1B` measured |
| T7 | `7D` | settings to factory defaults: channels 1/1, no transpose, **bend range 2**, priority 2, multi-trigger off, polarity 1, **accent threshold 0x60**, trigger rate 24 PPQ, clock INT. Patterns are kept | write, persistent | yes (SynthTribe's tables, in [utajum/SynthHUB](https://github.com/utajum/SynthHUB), give a bend default of 12, which the code contradicts) | code |
| T8 | `77 <group 0–3> <pattern 0–15>` | **USB only.** Reply `78 <group> <pattern>` + 56 bytes as 112 nibbles (123 bytes); patterns 0–7 are A, 8–15 B. Read into a separate transfer buffer: the selected pattern and the one being edited aren't touched | read | yes | code; measured (all 64) |
| T9 | `78 <group> <pattern>` + 112 nibbles | **USB only.** Writes the pattern | write, persistent | yes | code; measured (written and read back identical) |
| T10 | **`58`** | **overwrites all 64 patterns** with **random** ones, made by the same generators as the panel's RAND, with a different recipe for each group; no confirmation. The same routine runs at switch-on if the settings memory is blank | **destructive** | **no** | code |
| T11 | `50 01` / `50 00` | test mode on / off (see "Test mode" below) | state | yes | code; measured |
| T12 | `50 02` … `50 06` | test mode only: `02` and `03` light **all LEDs** and **none** (entries 24 and 25 of a 26-entry LED table; `02` also blinks one LED); `04`, received on DIN, sends `A5 01 00` back out of DIN; `05` stops; `06` reads two inputs and reports `A6 <pass 0/1>` (a jack or loop-back check, inferred) | state | **no** | code |
| T13 | `5C` | **DIN only**: answers `5C 02` on DIN (a factory DIN loop-back test, inferred) | state | **no** | code |
| T14 | `03 10` | **pitch-CV calibration mode**: loads the five stored calibration points (1–5 V) and drives the pitch PWM with point 0 | state | **no** | code; measured (entered, mode read `10`, left with `03 00`) |
| T15 | `0D <op> <point 0–4> <v0> <v1> <v2> <x>` | **calibration mode only.** Any op but `20` and `40` moves the point by `v0 + v1·128 + v2·16384`, **up if `<x>` is `01`** (ceiling 0x419F), **down if `02`** (floor 0); the CV follows at once. **Op `40` saves all five points** to the EEPROM (0x3100). Op `20` loads the **second stored copy** (0x3180), not the set saved by `40` | state; `0D 40` persistent | **no** | code |
| T16 | `70` (any Behringer model) | stops the sequencer, sets the pitch PWM to full scale, sets a mode flag and sends one raw byte `0x61` out of DIN (a factory-jig command, inferred). Afterwards notes and transport over MIDI are ignored, and bytes arriving on DIN go to a calibration routine (0x08003144) that can write both calibration copies (inferred) | state | **no** | code |
| T17 | `03 00` / `03 20` / `03 21` / **`03 30`** (any Behringer model) | operation mode: normal, Poly Chain master, Poly Chain member (answers `03 21` on DIN; master falls back to normal after about 10 s if the chain isn't completed), **firmware loader** (the unit resets into update mode) | state; `03 30` enters update mode | `03 30` yes; the rest **no** | code |
| T18 | `79 <0/1>`, `7A <n>`, `7B <n> <index> <x>`, `7C <mode> …` (any model) | **Poly Chain set-up**: count the units, give each an index (`7B` is passed on down the chain from DIN with the index plus one), choose the voice mode (1–4); `7C` ends with All Notes Off on DIN | state | **no** | code |
| T19 | `7E` | reply `7E` + five bytes of Poly Chain state (count, index, mode); all zero when not chained. Previously described as a USB loop-back | read | as "loop-back" ([303patterns.com](https://303patterns.com/td3-midi.html)) | code; measured |

There is **no command that reads or writes songs (tracks)** [code].

### Pattern data (`78`, 56 bytes)

Offsets are into the message (the nibble pairs start at 0x0A).

| ID | Offset | Contents | Tag |
|---|---|---|---|
| Q1 | 0x0A–0x0B | a flag: 1 after the pattern has been cleared on the panel; nothing was seen to read it. 1 in two of the 64 patterns of the unit examined | code; measured |
| Q2 | 0x0C–0x2B | 16 pitches, one per **note** (not per step); 0x0C–0x30, 0x18 = the lower C of the middle octave; bit 7 marks the top C key; MIDI note sent = pitch + 12 | reported; code; measured |
| Q3 | 0x2C–0x4B | 16 accent flags, one per note | reported; code; measured |
| Q4 | 0x4C–0x6B | 16 slide flags, one per note | reported; code; measured |
| Q5 | 0x6C, 0x6E | triplet flag, step count | reported; code; measured |
| Q6 | 0x72–0x75, 0x76–0x79 | two 16-bit masks, low byte first, bit 0 = step 1: the first has **1 where a new note starts** (0 = tie), the second **1 where the step is a rest**, which wins | code; measured |

The layout is from the code; all 64 patterns of the unit examined decode with it, every field in range [measured].
[file-formats.md](file-formats.md) has it by memory offset, and the tracks.

### MIDI received

| ID | Message | Handling | Tag |
|---|---|---|---|
| R1 | Channel | the in-channel; 16 = omni; in Poly Chain member mode the unit's index is its channel | code |
| R2 | Note on | velocity above the accent threshold → accented (strict `>`) | code; measured |
| R3 | CC 124 / 125 | **omni off / on**, until power-off | code |
| R4 | **CC 74** | **1.3.7 only: 1.2.6 has neither this controller, the strap nor the second PWM.** Scales 0–127 into a second PWM output (timer 0, channel 0; full scale 0x1A3F), **only when a hardware strap pin reads low at start-up** (the same strap picks one of two internal tables): one image serving two board variants, inferred. What the PWM drives, and which variant a given unit is, unknown | code |
| R5 | CC 120 | All Sound Off: stops the voice; passed down a Poly Chain | code |
| R6 | Realtime from DIN | bridged to USB (Start and clock measured; Stop was not seen on USB) | measured 15 Dec 2026 |
| R7 | Note range | 24–72 after the transpose setting; others are ignored | code |

### Test mode (`50 01`)

On entry it writes a short test string to unused EEPROM (0x3FC0), reads it back and reports `A3 <1 = passed> 00` [code],
then the three analogue controls; after that panel events go to USB as
polyphonic-aftertouch messages. Measured on a unit, 15 Dec 2026.

| ID | Message | Control | Tag |
|---|---|---|---|
| K1 | `A0 <lo> <hi>` | TEMPO knob, 12-bit (7–4094 seen) | measured |
| K2 | `A1 <lo> <hi>` | TRACK / PATTERN GROUP switch: seven positions, about 512 apart (515 … 3584) | measured |
| K3 | `A2 <lo> <hi>` | MODE switch: four positions, about 819 apart (820, 1636, 2457, 3275) | measured |
| K4 | `A4 <id> <1/0>` | key down / up. `00` CLEAR, `01` START/STOP, `02` PITCH MODE, `03` FUNCTION, `04`–`10` the 13 note keys C to high C, `11` TRANSPOSE DOWN, `12` TRANSPOSE UP, `13` ACCENT, `14` TIME MODE, `15` SLIDE, `16` BACK, `17` WRITE/NEXT | measured (the ids); code (the names of `00`, `01`, `03` and `16`); reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |
| K5 | — | the sound and distortion knobs report nothing: they are not read by the processor | measured |

## How it was found

The 1.3.7 update file was unpacked (see [boot-and-firmware.md](boot-and-firmware.md)) and loaded into Ghidra as a
Cortex-M image at 0x08002800. The SysEx dispatch is the function at **0x0800A148** (1.3.7; 0x08009DA4 in 1.2.6),
called with the message and its port; each comparison of the command byte was read off the code, and each
handler followed to what it writes and sends. The MIDI receive handler is at 0x080061F0, the DIN byte parser at
0x08009B00. Then, on a unit running 1.2.6: the read commands and all 64 pattern dumps, a pattern write and
read-back, calibration and test mode entered and left, notes and accent by ear, and Start and clock over DIN.

## Open questions

| ID | Question |
|---|---|
| O1 | Does it follow a **USB** clock? A test with the clock source on USB did nothing, but it was run while the sequencer was stuck (see [README](README.md), finding 8), so it proves nothing. By the code, clock source USB accepts a USB clock |
| O2 | DIN OUT: the THRU, the USB→DIN pass-through and the sequencer's own notes on DIN are read from the code but untested |
| O3 | CC 74 (1.3.7): which units have the strap set, and what the second PWM drives. CC 124/125 untried |
| O4 | Which of test mode and calibration mode left the sequencer stuck, and why. The code shows no cause |
| O5 | The `79`–`7C` bytes in full |


# Behringer TD-3: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voice | one analogue VCO (saw / square), a low-pass VCF, envelope, accent, analogue distortion | documented |
| H2 | Processor | **GigaDevice GD32F350C8T6**, an Arm Cortex-M4 | reported ([mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf)); consistent with the code |
| H3 | Program flash | 64 KB on chip (from the part number); the application is 45,764 bytes and a 10 KB loader sits below it | inferred; code |
| H4 | RAM | 8 KB on chip; the application's initial stack is 0x20001A20 | inferred; code |
| H5 | Settings and pattern storage | an I2C serial EEPROM, bus address 0xA0 (8-bit form), 16-bit addressing, 5 ms after each write | code |
| H6 | Pitch CV | a timer PWM output filtered to a voltage, not a DAC; slides are made in software | reported ([mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf)); code (the PWM compare register is written directly) |
| H7 | USB | full-speed device, class-compliant MIDI; VID 0x1397, PID **0x1226** running, **0x1227** in the loader; device release 0x0200; product "TD-3", vendor "Behringer" | code; measured 15 Dec 2026 (the loader PID reported) |
| H8 | DIN MIDI | one UART (USART0) for MIDI IN and OUT/THRU | code |
| H9 | Panel read by the processor | TEMPO, the TRACK / PATTERN GROUP and MODE switches (on ADC channels) and 24 keys; the sound and distortion knobs are not read | measured 15 Dec 2026 (test mode) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| X1 | GD32F350C8T6 | the processor | — | reported |
| X2 | serial EEPROM (part not identified) | settings, patterns, calibration | I2C 0xA0 | code |

## Memory map

From the code of firmware 1.3.7: the vector table, the linked addresses and the peripheral registers the code
touches. Internal flash and RAM follow the GD32F3x0 family map.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | 0x08000000–0x080027FF | the loader (10 KB); never in an update file | code (the application is linked above it) |
| A2 | 0x08002800–0x0800DAC3 | the application (1.3.7), starting with its vector table | code |
| A3 | 0x1FFFF800 | the flash read-protection option byte, which the application sets (see [boot-and-firmware.md](boot-and-firmware.md)) | code |
| A4 | 0x20000000–0x20001FFF | RAM (8 KB) | inferred (the family's map; the stack and every RAM address the code uses fall inside it) |
| A5 | 0x40000034 | the pitch PWM's compare register (timer 1, channel 0) | code |
| A6 | 0x40012C34 | the second PWM's compare register (timer 0, channel 0), driven by CC 74 on one variant (1.3.7 only; not used by 1.2.6) | code |
| A7 | 0x40013800 | USART0, DIN MIDI | code |
| A8 | 0x40022000 | the flash controller | code |
| A9 | 0x48000410 | GPIO B inputs: bit 15 is the hardware-variant strap read at start-up (1.3.7 only; not used by 1.2.6) | code |

The byte layout of the EEPROM — the 64 patterns, the settings block and the calibration — is in [file-formats.md](file-formats.md).

## Sources

The processor and the PWM pitch CV come from [a published mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf); everything else
from the firmware code and from tests on a unit.


# Behringer TD-3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| W1 | Releases | 1.1.1 (Apr 2019), 1.2.1, 1.2.3, 1.2.4, 1.2.5, 1.2.6 (Mar 2020), 1.3.7 (Mar 2021) | reported (the maker's cloud listing, via [utajum/SynthHUB](https://github.com/utajum/SynthHUB)) |
| W2 | Distribution | `.syx` files in Music Tribe's public download bucket; Behringer's SynthTribe app fetches and sends them | measured (the files download without a login); reported |
| W3 | Model code | `P0DTD`, in the update header and in the `04` reply | code; measured |

### The update file

| ID | Message | Contents | Tag |
|---|---|---|---|
| U1 | `F0 00 20 32 00 01 0A 03 30 F7` | first: switch the unit to its loader | code (the file) |
| U2 | `… 0A 0A …` | header: `00`, the image length as four 7-bit groups least significant first (1.3.7: 45,764), a second 28-bit field (1.3.7: 0x43442E; probably a checksum, not identified), `P0DTD` and `TD-3` (each zero-terminated), then the version as three bytes | code (the file) |
| U3 | `… 0A 0B …`, one per 256 image bytes | `00`, the block number as two 7-bit groups (low first), `00 00`, then **512 payload bytes carrying 256 image bytes** | code (the file) |

**The payload packing is unusual: one nibble per wire byte, in bits 2–5, high nibble first.** Bits 0, 1 and 6
of every wire byte are filler. None of the common seven-into-eight packings gives anything but noise. What
settled it: the header's length divided by the block count is exactly 256, so the 512 wire bytes carry two
bytes per image byte; and over the whole payload bits 0, 1 and 6 are set about half the time while bits 2–5 are
biased the way code is. Decoded this way the image starts with a valid Cortex-M vector table and contains the USB
device descriptor (VID 0x1397, PID 0x1226). 1.2.6's file decodes the same way. The image is not encrypted [code].

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The loader occupies the first 10 KB of flash and starts the application at 0x08002800 (vector table: stack 0x20001A20, reset 0x08002A91) | code |
| B2 | **Early in start-up the application checks the flash protection and, if the chip is not already at read-protection level 1, programs the option byte at 0x1FFFF800 to 0xBB (level 1) and resets.** So after a unit's first boot its flash, loader included, can't be read with a debugger. It never sets level 2 (0xCC, permanent). In 1.2.6 and 1.3.7 | code |
| B3 | 1.3.7 reads a strap pin (GPIO B bit 15) once, which selects between two internal tables and enables the CC 74 output (one image for two board variants, inferred). 1.2.6 doesn't read it | code |
| B4 | No power-on key combination for update mode is known; the loader is entered from the running application with `03 30` | code; reported |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U4 | Entering | SysEx `03 30` (accepted with **any** Behringer model bytes). The application sets a flag, makes two calls through function pointers in RAM, waits 100 ms and resets the processor (AIRCR). How the loader knows to stay in update mode is not in the application | code |
| U5 | In update mode | all LEDs lit; the USB PID changes to 0x1227; each block is acknowledged | reported |
| U6 | Downgrades | owners report sending older `.syx` files with general SysEx tools, and recovering units left in the loader by sending 1.2.4 | reported |
| U7 | Custom firmware | the format above is complete except the second header field; the loader can't be read to see what it checks. Not attempted | code; inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the second header field is (a checksum over the image, probably) |
| Q2 | How the loader decides to stay in update mode after `03 30`'s reset, and what it does with the filler bits |


# Behringer TD-3: file and filesystem formats

What the TD-3 stores for the user, read from firmware 1.3.7. It has no removable media: patterns, settings and
the pitch-CV calibration live in an on-board serial EEPROM. The firmware image and its update format are in
[boot-and-firmware.md](boot-and-firmware.md); how patterns travel over SysEx is in
[midi-undocumented.md](midi-undocumented.md). Below is the stored data.

## Storage

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | 64 KB on-chip program flash | the firmware (not user data) | the update file (boot-and-firmware.md) |
| M2 | I2C serial EEPROM (bus address 0xA0) | the 64 patterns, the seven tracks, the Poly Chain set-up, the settings block and two copies of the pitch-CV calibration | the running firmware; patterns also over SysEx (midi-undocumented.md) |

## Formats

The EEPROM map (addresses are byte offsets within the EEPROM):

| ID | EEPROM address | Contents | Tag |
|---|---|---|---|
| E1 | 0x0000–0x0FFF | 64 patterns, 64 bytes apart: address = (group × 16 + A/B × 8 + pattern) × 0x40; 56 bytes used | code |
| E2 | 0x3080 | settings block (12 bytes), first byte 0xA5 | code |
| E3 | 0x3081 / 0x3082 | in-channel / out-channel | code; measured |
| E4 | 0x3083–0x308B | transpose, bend, priority, (unused), multi-trigger, trigger polarity, accent threshold, trigger rate, clock source | code |
| E5 | 0x3100 | calibration: a marker byte 0x6A and five 16-bit PWM values for 1–5 V | code |
| E6 | 0x3180 | a second copy of the calibration in the same form, loaded by `0D 20` (probably the factory's, inferred) | code |
| E7 | 0x1000–0x16FF | the seven tracks, 0x100 bytes each | code |
| E8 | 0x3000 | Poly Chain set-up, 0x24 bytes | code |

### A pattern

56 bytes of the 64 are used. Read from the code; all 64 patterns of the unit examined decode with it, every field in range
[measured]. Over SysEx (`78`) a byte at offset n is the nibble pair at 0x0A + 2 × n.

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L1 | 0x00 | flag, 1 after the pattern has been cleared on the panel | code |
| L2 | 0x01–0x10 | 16 pitches, one per **note**, 0x0C–0x30; 0x18 = the lower C of the middle octave; bit 7 = the top C key; an invalid value loads as 0x18; MIDI note = pitch + 12 | code; measured |
| L3 | 0x11–0x20 | 16 accents, 0 or 1, per note | code; measured |
| L4 | 0x21–0x30 | 16 slides, 0 or 1, per note | code; measured |
| L5 | 0x31 | triplet, 0 or 1 | code; measured |
| L6 | 0x32 | number of steps, 1–16 (anything else loads as 16) | code; measured |
| L7 | 0x33 | unused | code; measured |
| L8 | 0x34–0x35 | 16-bit mask, low byte first, bit 0 = step 1: **1 = a new note starts, 0 = the note before is tied** | code; measured |
| L9 | 0x36–0x37 | the same form: **1 = rest**, which wins over L8 | code; measured |

So the note list and the timing are separate, as on the panel: each step whose L8 bit is set, and that isn't a rest, takes the
next entry of L2 to L4. A cleared pattern has the flag set, every pitch 0x18, 16 steps and all rests.

### A track

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L10 | 0x00–0xF9 | 250 steps, one byte each: bits 0–2 the pattern, bit 3 section B, bits 4–7 the transpose, 0–12 (1.2.6 doesn't keep 12). The group isn't stored; it follows from the track: 1–2 I, 3–4 II, 5–6 III, 7 IV | code |
| L11 | 0xFA | the last step, counted from 0 | code |
| L12 | 0xFB | the D.S. repeat step, counted from 0 | code |
| L13 | 0xFC | loaded; use not seen | code |


# Behringer TD-3: menu map

The TD-3 has no screen. The **MODE switch** picks one of four modes (TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN
WRITE), START/STOP runs or stops it, and PATTERN WRITE has two entry modes of its own, **PITCH MODE** and **TIME MODE**.
Small settings pages open with two buttons at once. The traps are in PATTERN WRITE, where a short press can wipe a
pattern's timing (M33, M40); in ACCENT and SLIDE as the A and B buttons (H10); and in MODE, which isn't read while a pattern plays (M12).

From Behringer's Quick Start Guide (V5.0) and the panel code of firmware **1.3.7**; the same code in **1.2.6** was
compared, and differences are named. The guide covers the everyday path; RAND, COPY, PASTE, CH, D.S. and the step
number are printed on the panel but not explained in it. `documented (label)` marks those. **Almost nothing here has
been checked by hand on a unit**; what has is tagged `measured`. The sound and distortion controls are left out: the
processor doesn't read them. The format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

No button, switch or knob can be worked over MIDI. Where a setting has a message of its own, see Remote navigation.
Buttons with several printed names are called by the one in the first column.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE, clockwise. Not read while a pattern plays in the two PATTERN modes | none | documented; code |
| C2 | TRACK/PATTERN GROUP | seven positions: track 1–7, or group I (1, 2), II (3, 4), III (5, 6), IV (7) | none | documented |
| C3 | START/STOP | runs and stops. Does nothing in PITCH MODE and TIME MODE | Start, Stop and Continue, if the clock comes from that port (M17–M19) | documented; code |
| C4 | FUNCTION | pressed: back to normal mode. Held: the second function of another button; in the TRACK modes the step number (BAR) | none | documented; code |
| C5 | PITCH MODE | PATTERN WRITE, stopped: note entry. Elsewhere, held: transpose | none | documented; code |
| C6 | TIME MODE | PATTERN WRITE, stopped: entry of notes, ties and rests | none | documented; code |
| C7 | 1–8 | PATTERN 1–8, SELECTOR 1–8, or the notes C D E F G A B C | none. No message selects a pattern; `77` and `78` read and write them | documented |
| C8 | DEL, INS, CH, COPY, PASTE | the black keys C#, D#, F#, G#, A#; the printed functions work with FUNCTION held | none | documented (DEL, INS); documented (label); code |
| C9 | DOWN | TRANSPOSE DOWN in PITCH MODE, NOTE in TIME MODE, STEP with FUNCTION, digit 9 | none | documented; code (the digit) |
| C10 | UP | TRANSPOSE UP in PITCH MODE, TIE in TIME MODE, triplet with FUNCTION, digit 0 | none | documented; code (the digit) |
| C11 | ACCENT | accent in PITCH MODE, REST in TIME MODE, pattern section A, 100 in a number | none | documented; code (the number) |
| C12 | SLIDE | slide in PITCH MODE, pattern section B, 200 in a number | none | documented; code (the number) |
| C13 | CLEAR | D.C., BAR RESET: erases, starts tapped timing, returns a track to step 1, or marks its last step | none | documented |
| C14 | BACK | one note back in PITCH MODE; marks a track's repeat point (the segno sign) | none | documented (PITCH MODE); code |
| C15 | WRITE/NEXT | TAP, D.S.: next note or step, writes a track step, taps timing, jumps to the repeat point | none | documented; code (D.S.) |
| C16 | TEMPO | speed, with the clock source at INT. No effect on the state | none; a MIDI clock replaces it | documented; code |

**Press times** [code]: CLEAR, START/STOP, BACK and WRITE/NEXT act about 75 ms after the press, and only if still held,
because each is half of a pair (RAND, SYNC). "Together" means within those 75 ms.

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    off --> service_tuning_tone: FUNCTION and 6 held
    off --> service_panel_test: FUNCTION and COPY held
    stopped_pattern_play --> stopped_pattern_write: MODE
    stopped_pattern_write --> stopped_track_play: MODE
    stopped_track_play --> stopped_track_write: MODE
    stopped --> running: START/STOP
    running --> stopped: START/STOP
    stopped_pattern_write --> write_pitch: PITCH MODE
    stopped_pattern_write --> write_time: TIME MODE
    write_pitch --> write_time: TIME MODE
    write_time --> stopped_pattern_write: last step, or FUNCTION
    running_pattern_write --> running_tap_write: CLEAR
    stopped --> settings_sync: BACK and WRITE/NEXT
    stopped --> settings_channel_out: FUNCTION and CH
    settings_channel_out --> settings_channel_in: SLIDE
```

Held buttons (`held.*`) and the `service.*` states that only a message can open are in the tables.

## States

The NORMAL MODE LED is lit except in `write.*`, `held.transpose`, `settings.*` and the service tests. "Flashing" follows the beat. With the clock source
on MIDI or USB and no clock arriving, the LEDs that would flash stay lit instead [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | the selected pattern's LED flashes; ACCENT (A) or SLIDE (B) lit; START/STOP dark. After power-on: pattern 1 | (home) | group, pattern 1–8, A or B, a run of patterns | documented; code (pattern 1) |
| S2 | `stopped.pattern-write` | the same; only MODE tells them apart | MODE=PATTERN WRITE | which pattern is written; step count; triplet; copy, paste, clear, random | documented; code |
| S3 | `stopped.track-play` | the pattern of the track's current step flashes, with its A or B | MODE=TRACK PLAY | track; step to start from | documented; code |
| S4 | `stopped.track-write` | the same; but a step typed with FUNCTION shows the old pattern until START or CLEAR | MODE=TRACK WRITE | track; step; delete and insert a step. **Patterns can't be chosen while stopped** | documented; code |
| S5 | `running.pattern-play` | START/STOP lit; the playing pattern's LED flashes, the rest of a run is lit. No step lights | START/STOP | the next pattern or run; transpose (held) | documented; code |
| S6 | `running.pattern-write` | the same | MODE=PATTERN WRITE, START/STOP | as `running.pattern-play`, without the transpose; step count, triplet, paste, random | documented; code |
| S7 | `running.track-play` | START/STOP lit; the step's pattern flashes and changes as the track goes on | MODE=TRACK PLAY, START/STOP | the next track; jump to the repeat point | documented; code |
| S8 | `running.track-write` | the same, but **the track stays on one step** and repeats it | MODE=TRACK WRITE, START/STOP | pattern and transpose for this step; the last step; the repeat point | documented; code |
| S9 | `running.tap-write` | START/STOP lit and a metronome in place of the pattern, the first beat an octave lower than the others | MODE=PATTERN WRITE, START/STOP, CLEAR | the timing, by tapping WRITE/NEXT; held = the note is sustained | documented; code |
| S10 | `write.pitch` | PITCH MODE lit, NORMAL MODE dark; the key LED of a note while it sounds; DOWN or UP lit for an octave down or up. Stepping through: ACCENT and SLIDE show that note's | MODE=PATTERN WRITE, PITCH MODE | up to 16 notes with octave; accent and slide | documented; code |
| S11 | `write.time` | TIME MODE lit, NORMAL MODE dark; no sound. DOWN, UP or ACCENT shows the step as note, tie or rest | MODE=PATTERN WRITE, TIME MODE | note, tie or rest for each step | documented; code |
| S12 | `held.transpose` | PITCH MODE lit, NORMAL MODE dark, and the key LED of the transpose now set (the lower C = none) | hold PITCH MODE | transpose, 0–12 semitones up (1.2.6 doesn't keep 12 in a track, H12); gone again at STOP | documented; code |
| S13 | `held.step-number` | the track's step as a number: tens lit, units blinking; 9 = DOWN, 0 = UP, 100 = ACCENT, 200 = SLIDE | MODE=TRACK PLAY, hold FUNCTION | the step, 1–250, by digits | documented (choosing one of 1–8); code |
| S14 | `held.function` | PATTERN WRITE with FUNCTION held: PITCH MODE lit; in a triplet pattern TIME MODE and UP too; while a step count is being entered only DOWN, and UP in a triplet pattern | MODE=PATTERN WRITE, hold FUNCTION | step count, triplet, copy, paste | code; documented (what it sets) |
| S15 | `settings.sync` | 1–8 all lit; the clock source (1–4) and clock rate (5–8) flash. Closes after 3 s | BACK+WRITE/NEXT | 1 INT, 2 MIDI (DIN), 3 USB, 4 TRIG; 5 1PPs, 6 2PPQ, 7 24PPQ, 8 48PPQ | documented; code |
| S16 | `settings.channel-out` | CH and ACCENT lit, and the MIDI **out** channel as a number, shown as in `held.step-number`. Closes after 3 s, or 5 s from the last digit | FUNCTION+CH | out-channel 1–16 | code; documented (label) |
| S17 | `settings.channel-in` | the same with SLIDE lit: the MIDI **in** channel | FUNCTION+CH, SLIDE | in-channel 1–16; 17 = omni | code |
| S18 | `service.tuning-tone` | no sweep of lights; POWER green, 6 and ACCENT lit; a repeating A | power-on: FUNCTION+6 | DOWN or UP: an octave lower or higher; 6: back; ACCENT: repeat on or off; SLIDE: a steady note | code |
| S19 | `service.panel-test` | no sweep of lights; every LED lit | power-on: FUNCTION+COPY | each button's LED goes dark once it has been pressed; POWER blinks off when TEMPO has been to both ends, and when all positions of MODE, or of TRACK/PATTERN GROUP, have been seen | code |
| S20 | `service.remote-test` | all dark but POWER, which steps through its three colours; after a button press, only that button's LED. CLEAR, BACK and WRITE/NEXT turn POWER green, red and amber | remote: test mode on | nothing; buttons only report over USB | code; measured 15 Dec 2026 (the reports); reported ([303patterns.com](https://303patterns.com/td3-midi.html), POWER) |
| S21 | `service.calibration` | nothing changes, but no button works and notes are ignored | remote: calibration on | the five CV points, by message only | code; measured 15 Dec 2026 (entered and left) |
| S22 | `service.poly-chain` | POWER red, green while a note plays (amber = normal) | remote: Poly Chain master | nothing on the panel; set up by messages. Back to normal by itself after about 10 s if the set-up isn't finished; a finished chain comes back after power-off | documented; code (kept after power-off) |
| S23 | `service.firmware-loader` | all LEDs lit | remote: firmware loader | nothing | reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.pattern-play` | with MODE there; at another position, that mode stopped. First a sweep of lights, about 4 s, in which buttons are ignored | none | documented; code |
| M2 | `off` | power-on: FUNCTION+6 | `service.tuning-tone` | both held before switching on; leave by switching off | none | code |
| M3 | `off` | power-on: FUNCTION+COPY | `service.panel-test` | both held before switching on; leave by switching off | none | code |
| M4 | `stopped.*`, `write.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | leaves PITCH MODE and TIME MODE and keeps the edits, but see H8 | none | documented; code (from `write.*`) |
| M5 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | | none | documented |
| M6 | `stopped.*`, `write.*` | MODE=TRACK PLAY | `stopped.track-play` | keeps the track step it was on. From `write.*`: press FUNCTION first (H8) | none | documented; code |
| M7 | `stopped.*`, `write.*` | MODE=TRACK WRITE | `stopped.track-write` | keeps the track step it was on. From `write.*`: press FUNCTION first (H8) | none | documented; code |
| M8 | `running.track-play` | MODE=TRACK WRITE | `running.track-write` | at once, without stopping: the track stays on the step it has reached, and WRITE/NEXT now writes. Turning MODE clears the transpose | none | code |
| M9 | `running.track-write` | MODE=TRACK PLAY | `running.track-play` | at once; the track goes on from that step | none | code |
| M10 | `running.track-play`, `running.track-write` | MODE=PATTERN PLAY | `running.pattern-play` | at once; after that MODE isn't read until STOP | none | code |
| M11 | `running.pattern-play`, `running.pattern-write`, `running.tap-write` | START/STOP after turning MODE | `stopped.*` | the mode that MODE points to now | none | code |
| M12 | `running.pattern-play`, `running.pattern-write`, `running.tap-write` | MODE=any other | same | **not read until STOP**, and then it takes effect | none | code |
| M13 | `stopped.*` | START/STOP | `running.=` | a pattern starts at its first step, a track at the step it was left on. Clock source MIDI, USB or TRIG: the LED lights, but nothing plays until a clock arrives | none | documented; code |
| M14 | `write.*` | START/STOP | same | ignored; press FUNCTION first. MIDI Start is ignored too | none | documented (the step before); code |
| M15 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | START/STOP | `stopped.=` | if MODE hasn't moved. Clears the transpose | none | documented; code |
| M16 | `running.tap-write` | START/STOP | `stopped.pattern-write` | stores the timing as it is, with rests where nothing was tapped | none | code |
| M17 | `stopped.*` | remote: start | `running.=` | clock source MIDI: on DIN only; USB: on USB only; INT and TRIG: ignored. It starts on the first `F8`, and needs them all the time | `FA F8` | code; measured 15 Dec 2026 (DIN); documented (the messages) |
| M18 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | remote: stop | `stopped.=` | the same ports. In `running.tap-write`, 1.3.7 stores the timing as M16 does | `FC` | code; measured 15 Dec 2026 (DIN) |
| M19 | `stopped.*` | remote: continue | `running.=` | the same ports; goes on from where `FC` stopped it. After START/STOP it begins at the first step | `FB` | code |
| M20 | `stopped.pattern-play`, `stopped.pattern-write` | 1–8 | same | selects the pattern. Not in the TRACK modes | none | documented; code |
| M21 | `stopped.pattern-play`, `stopped.pattern-write` | ACCENT or SLIDE | same | section A or B, for a whole run of patterns. **Press 1–8 again before editing (H10)** | none | documented; code |
| M22 | `running.pattern-play`, `running.pattern-write`, `running.track-write` | 1–8, ACCENT or SLIDE | same | takes over when the playing pattern or run ends. Ignored in `running.track-play` | none | documented; code |
| M23 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.pattern-write`, `running.track-write` | hold 1–8, press another | same | a run: both patterns and all between, in order, repeating. `running.track-write`: one WRITE/NEXT then writes a step for each | none | documented; code (TRACK WRITE) |
| M24 | `stopped.*`, `running.*` | TRACK/PATTERN GROUP | same | playing a pattern: the new group from the next pattern on, and the transpose is cleared; `running.track-play`: the new track when this one has ended; `running.track-write`: ignored until STOP; `running.tap-write`: another group stores the timing and stops. In `write.*` the pattern being edited is swapped at once and unsaved edits are lost. **The step number stays when the track changes** | none | documented (stopped); code |
| M25 | `stopped.pattern-write`, `write.time` | PITCH MODE | `write.pitch` | stopped only. Starts at the first note | none | documented; code |
| M26 | `write.pitch` | PITCH MODE | same | back to the first note; drops an octave lock | none | documented; code |
| M27 | `stopped.pattern-write`, `write.pitch` | TIME MODE | `write.time` | stopped only. Starts at step 1 | none | documented; code |
| M28 | `write.time` | TIME MODE | same | back to step 1 | none | documented; code |
| M29 | `write.*` | FUNCTION | `stopped.pattern-write` | on release. **The edits are stored up to half a second later** (H8). Not while a note key is held, nor if it was used for M36 | none | documented; code |
| M30 | `stopped.pattern-play`, `running.pattern-play`, `running.track-write` | hold PITCH MODE | `held.transpose` | release to return. `running.pattern-write`: nothing | none | documented; code |
| M31 | `stopped.track-play`, `running.track-play` | hold PITCH MODE | `held.transpose` | only shows the transpose stored in the step; 1.3.7 only | none | code |
| M32 | `held.transpose` | NOTE KEY | same | any of the 13 keys; from the next start of the pattern | none | documented |
| M33 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+DOWN | same | the number of steps = the number of presses, up to 16 (15 in triplets), when FUNCTION is let go. **Turns every step into a rest** (H2) | none | documented; code (the rests, the limits, playing) |
| M34 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+UP | same | triplets, 12 steps. No button turns it off again; clearing the pattern does | none | documented; code (12 steps, not off) |
| M35 | `write.pitch` | NOTE KEY | same | stores the note without accent or slide and moves on; holding DOWN or UP shifts it an octave. After WRITE/NEXT or another note it is **inserted**: the later notes move up one, their accents and slides don't. Straight after BACK it replaces. The first note after PITCH MODE can do either. Past the step count it only sounds | a note on the in-channel does the same, see N5 | documented; code (inserting) |
| M36 | `write.pitch` | FUNCTION+DOWN | same | locks the lower octave, FUNCTION+UP the higher one, until DOWN, UP or PITCH MODE is pressed | none | code |
| M37 | `write.pitch` | WRITE/NEXT | same | sounds the next note; stops at the step count, so it also passes unused entries. While held: ACCENT and SLIDE switch on or off, DOWN and UP move the note an octave | none | documented (accent, slide); code |
| M38 | `write.pitch` | BACK | same | one note back, **once only** after each WRITE/NEXT or note | none | documented; code (once) |
| M39 | `stopped.pattern-write` | hold 1–8, press CLEAR | same | **erases** that pattern at once (H1); also CLEAR held, then 1–8 | none | documented; code |
| M40 | `running.pattern-write` | CLEAR | `running.tap-write` | **wipes the timing** (H3). 1.2.6: clock source INT only. 1.3.7: any but TRIG at 1PPs or 2PPQ. Not with FUNCTION or 1–8 held | none | documented; code |
| M41 | `running.tap-write` | WRITE/NEXT | same | a note at this step; held: sustained. All other buttons but START/STOP are ignored. When the pattern comes round after the first tap, it stores the timing and goes on as `running.pattern-write` by itself | none | documented; code (the end) |
| M42 | `write.time` | DOWN, UP or ACCENT | same | note, tie or rest, then the next step (UP on step 1 gives a note); after the last step `stopped.pattern-write`. No effect once WRITE/NEXT has been used: press TIME MODE again | none | documented; code |
| M43 | `write.time` | WRITE/NEXT | same | shows the next step, changes nothing; after the last step `stopped.pattern-write`. No effect once a step has been entered | none | documented; code |
| M44 | `stopped.pattern-write`, `running.pattern-write` | hold FUNCTION | `held.function` | release to return | none | code |
| M45 | `stopped.*`, `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | FUNCTION+COPY | same | copies the current pattern to a buffer that is lost at power-off | none | documented (label); code |
| M46 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+PASTE | same | **overwrites** the selected pattern at once (H4). Nothing happens without a COPY before it | none | documented (label); code |
| M47 | `stopped.pattern-write`, `running.pattern-write` | CLEAR+START/STOP | same | RAND: **overwrites** the selected pattern with a random one (H4). The four groups use four different recipes | none | documented (label); code |
| M48 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+CLEAR+START/STOP | same | shuffles the order of the pattern's notes, stored at once; timing, accents and slides stay (H4) | none | code |
| M49 | `stopped.pattern-play` | WRITE/NEXT | same | a tuning note for about 6 s: the transpose key, an octave up. With `held.transpose` at 6 it is A, 220 Hz | none | documented; code (6 s) |
| M50 | `stopped.track-play`, `stopped.track-write` | CLEAR | same | back to step 1. 1.2.6 in TRACK WRITE: neither the LEDs nor the selected pattern follow until START | none | documented; code |
| M51 | `stopped.track-play`, `stopped.track-write`, `running.track-play`, `running.track-write` | hold FUNCTION | `held.step-number` | release to return | none | documented (stopped); code |
| M52 | `held.step-number` | 1–8, DOWN, UP, ACCENT or SLIDE | same | types the step, each digit on release with FUNCTION still held. While playing it moves the track there: play goes on at the step after it. DOWN = 9, UP = 0; ACCENT first = 100, SLIDE first = 200. A 0 straight after ACCENT ends at 250; type 105 as ACCENT, 5 | none | documented (1–8); code |
| M53 | `held.step-number` | CLEAR | same | stopped, while held: the number of the track's last step | none | code |
| M54 | `held.step-number` | BACK | same | stopped, while held: the step marked for D.S. | none | code |
| M55 | `stopped.track-write` | FUNCTION+DEL | same | **deletes** the current step (H5). Deleting the last one doesn't shorten the track: old data moves in | none | documented; code |
| M56 | `stopped.track-write` | FUNCTION+INS | same | inserts a step here: pattern 1A, no transpose. Replace it with M57 | none | documented; code (1A) |
| M57 | `running.track-write` | WRITE/NEXT | same | writes the pattern and transpose over the current step (12 is lost on 1.2.6) and moves to the next (H5) | none | documented; code |
| M58 | `stopped.track-write` | WRITE/NEXT | same | writes the **selected** pattern and the transpose now set, and moves on. That isn't always what the step holds (H11) | none | code |
| M59 | `running.track-write` | CLEAR | same | the next WRITE/NEXT becomes the last step, now or after a stop. Nothing shows it, and it can't be taken back | none | documented; code |
| M60 | `running.track-write` | BACK | same | marks the current step as the repeat point (segno), stored at once | none | documented (label); code |
| M61 | `running.track-play` | WRITE/NEXT | same | D.S.: after this pattern the track jumps to the repeat point, if that lies before the last step | none | documented (label); code |
| M62 | `stopped.*` | BACK+WRITE/NEXT | `settings.sync` | in any MODE | none | documented; code |
| M63 | `settings.sync` | 1–8 | same | stored at once; restarts the 3 s | `1B` and `1A`, see N3 | documented; code |
| M64 | `settings.*` | wait | back | 3 s; 5 s after a channel digit. Most other buttons close it too, **and also do their own job** | none | documented (sync); code |
| M65 | `stopped.*` | FUNCTION+CH | `settings.channel-out` | in any MODE; then let go of FUNCTION, or the digits also go to the track step in the TRACK modes, and in PATTERN WRITE to the step count and triplet (H2) | none | documented (label); code |
| M66 | `settings.channel-out` | SLIDE | `settings.channel-in` | | none | code |
| M67 | `settings.channel-in` | ACCENT | `settings.channel-out` | | none | code |
| M68 | `settings.channel-out`, `settings.channel-in` | 1–8, DOWN or UP | same | channel 1–8, DOWN = 9; 10–16: press 1, then UP (0) or 1–6; omni, in-channel only: 1, then 7. Stored at once | `0E`, see N3 | code |
| M69 | `settings.channel-out`, `settings.channel-in` | FUNCTION+CH | back | START/STOP closes it too, and starts | none | code |
| M70 | `stopped.*`, `running.*`, `write.*` | remote: test mode on | `service.remote-test` | stops the sequencer (H7). While running: over USB only | `F0 00 20 32 00 01 0A 50 01 F7` | code; measured 15 Dec 2026 |
| M71 | `service.remote-test` | remote: test mode off | `stopped.*` | | `F0 00 20 32 00 01 0A 50 00 F7` | code; measured 15 Dec 2026 |
| M72 | `stopped.*`, `running.*` | remote: calibration on | `service.calibration` | stops the sequencer (H7). While running: over USB only | `F0 00 20 32 00 01 0A 03 10 F7` | code; measured 15 Dec 2026 |
| M73 | `service.calibration` | remote: normal mode | `stopped.*` | no button leaves it, and only USB works: in calibration DIN is ignored | `F0 00 20 32 00 01 0A 03 00 F7` | code; measured 15 Dec 2026 |
| M74 | `stopped.*` | remote: Poly Chain master | `service.poly-chain` | only the first step of the set-up, which lapses after about 10 s; see T18 in [midi-undocumented.md](midi-undocumented.md) | `F0 00 20 32 00 01 0A 03 20 F7` | code |
| M75 | `service.poly-chain` | remote: normal mode | `stopped.*` | | `F0 00 20 32 00 01 0A 03 00 F7` | code |
| M76 | `stopped.*` | remote: firmware loader | `service.firmware-loader` | H6 | `F0 00 20 32 00 01 0A 03 30 F7` | code; reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | set the group, press 1–8, then ACCENT (A) or SLIDE (B), START/STOP | documented |
| T2 | Write a new pattern | `stopped.pattern-write` | choose A or B, **then 1–8**, hold that button and press CLEAR; **step count first** (FUNCTION+DOWN once per step); PITCH MODE, play the notes; TIME MODE, enter note, tie or rest for every step; it returns by itself | documented; code (the order matters) |
| T3 | Change one note | `write.pitch` | WRITE/NEXT up to and including the wrong note, BACK, press the right one | documented |
| T4 | Add or remove accent or slide | `write.pitch` | WRITE/NEXT to the note and keep it held; ACCENT or SLIDE | documented |
| T5 | Change the timing | `write.time` | enter every step from the first; there is no skipping over one | documented; code |
| T6 | Tap the timing | `running.pattern-write` | CLEAR, then tap WRITE/NEXT with the metronome | documented |
| T7 | Turn triplets off | `stopped.pattern-write` | clear the pattern and write it again, or write it over SysEx with the triplet flag at 0 | code |
| T8 | Copy a pattern | `stopped.pattern-write` | choose the source, FUNCTION+COPY; choose the target, FUNCTION+PASTE | code |
| T9 | Write a track | `stopped.track-write` | pick the track, CLEAR, START/STOP; for each step choose a pattern (hold PITCH MODE and a key to transpose) and press WRITE/NEXT; at the last pattern CLEAR, then WRITE/NEXT; START/STOP | documented |
| T10 | Play a track from its start | `stopped.track-play` | pick the track, CLEAR, START/STOP | documented |
| T11 | Delete or insert a track step | `stopped.track-write` | hold FUNCTION, type the step, press DEL or INS | documented |
| T12 | Set the clock source | `settings.sync` | 1–4; 5–8 for the rate of SYNC IN pulses | documented |
| T13 | Set the MIDI channels | `settings.channel-out` | let go of FUNCTION, type the out-channel; SLIDE, type the in-channel | code |
| T14 | Tune | `stopped.pattern-play` | hold PITCH MODE and press 6, then WRITE/NEXT; turn TUNE to 220 Hz | documented |

## Take care

Patterns and tracks are written to permanent memory, mostly at once; there is no undo. Tracks can't be backed up.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M39 | erases the pattern with no question: 16 rests, triplets off. **In PITCH MODE and TIME MODE, CLEAR held with any of 1–8 does the same to the pattern being edited** | documented; code |
| H2 | M33 | setting the step count makes every step a rest, so the pattern is silent until its timing is entered again. The guide sets the count first but doesn't say why. The same happens on the channel page in PATTERN WRITE if FUNCTION is still held: DOWN for digit 9 sets **one step, all rests**; UP for 0 sets triplets | code |
| H3 | M40 | one press of CLEAR while playing in PATTERN WRITE empties the timing, and START/STOP stores what has been tapped. Only switching off before the pattern has come round after a tap keeps the old timing. The guide advises playing in PATTERN PLAY for this reason | code; documented (the advice) |
| H4 | M46, M47, M48 | the selected pattern is overwritten at once, also while playing. RAND is CLEAR and START/STOP pressed together in PATTERN WRITE | code |
| H5 | M55, M57 | the track is changed at once. After M59, the next WRITE/NEXT, even in a later run, cuts the track there | documented; code |
| H6 | `service.firmware-loader` | the unit restarts in its update mode. It accepts this under **any** Behringer model number; see [boot-and-firmware.md](boot-and-firmware.md) | code; reported |
| H7 | `service.remote-test`, `service.calibration` | after a session using both, the sequencer wouldn't start from its button or from MIDI until the unit was switched off and on | measured 15 Dec 2026 |
| H8 | Edits not stored yet | changes made in PITCH MODE and TIME MODE, and the step count, are stored up to half a second after normal mode is back. Switching off, another group, or another of 1–8 before that loses them. ACCENT or SLIDE before that stores them **over the other section**, and turning MODE to a TRACK mode **over the pattern of the track's step** | code |
| H9 | SysEx 58, 7D, 0D 40 and 70 | overwrite all 64 patterns with random ones; reset the settings; save the CV calibration; put the pitch CV at full scale and ignore MIDI until power-off (the last is inferred). No question asked; see [midi-undocumented.md](midi-undocumented.md) | code |
| H10 | ACCENT or SLIDE to choose A or B, then an edit | **edits the wrong pattern.** The button changes where edits are stored but doesn't load that pattern: with 1A chosen, SLIDE and then PITCH MODE, TIME MODE, a step count, triplets or a shuffle works on 1A's data and **stores it over 1B**. The same after a visit to a TRACK mode. Press 1–8 again first. Erasing and PASTE are safe | code |
| H11 | M58 | overwrites the step with the selected pattern and transpose. Right after turning MODE or after STOP the transpose is none, and after typing a step, DEL or INS the pattern is the old step's. To step through without changes use FUNCTION and the digits | code |
| H12 | Tracks on firmware 1.2.6 | a transpose of 12 (the top C) isn't kept in a track step; on loading, such a step becomes pattern 1A. 1.3.7 keeps it | code |

Harmless, but confusing: the two power-on states ignore START/STOP and MIDI, and end only at power-off. A track that is
started past its last step plays on through old steps up to 250 [code].

## Remote navigation

**Not between modes.** No message turns MODE, presses a button, or selects a pattern or a track [code]. A script can
start and stop whatever is selected, change the settings and rewrite the patterns. In normal use it can't read the
LEDs, the switches or the selected pattern. The messages are explained in
[midi-undocumented.md](midi-undocumented.md).

| ID | What | How | Tag |
|---|---|---|---|
| N1 | Where is it? | operation mode (normal, calibration, Poly Chain): `F0 00 20 32 00 01 0A 02 F7`, answered on USB. Reads normal while a Poly Chain is being set up. Not MODE, the pattern, the track, or PITCH and TIME MODE | code; measured 15 Dec 2026 |
| N2 | Is it running? | clock source INT or TRIG: the unit sends `FA` and `F8` while it runs, All Notes Off and `FC` when it stops. MIDI or USB: neither, only the notes of its pattern | code; measured 15 Dec 2026 (DIN: notes, no `FC`) |
| N3 | Settings without the panel | read all: `F0 00 20 32 00 01 0A 75 F7`. Write: clock source `1B <0–3>`, rate `1A <0–3>`, channels `0E 00 <out 0–15> <in 0–16>`. On DIN, SysEx is dropped while the sequencer runs, in TIME MODE and in calibration. **A new source or rate stops the sequencer.** The unit also sends the settings on USB, unasked, after each change made in `settings.*` | code; measured 15 Dec 2026 (`75`, `1B`) |
| N4 | Patterns without the panel | `77` reads and `78` writes any of the 64, on USB only. If it is the selected one, the change is heard at once (stopped) or at its next start (playing). Triplets can be turned off this way | code; measured 15 Dec 2026 (read, write and read back) |
| N5 | Notes in PITCH MODE | with a person at `write.pitch`, notes on the in-channel, DIN or USB, are stored like key presses: 24–60; 61–72 become the top C; others are ignored (after the transpose setting). Velocity above the accent threshold stores an accent; overlapping notes store a slide. Keys pressed in PITCH MODE are sent as notes | code |
| N6 | Notes otherwise | played, 24–72, when the sequencer is stopped; ignored while it runs and in TIME MODE, where 1.2.6 ignores controllers too | code; measured 15 Dec 2026 (played when stopped) |
| N7 | Reading MODE and the track switch | only in `service.remote-test`, which stops the sequencer and has the risk in H7. On entry it sends `A2` with MODE (14 bits, low 7 first): below 1184 PATTERN WRITE, below 1952 PATTERN PLAY, below 2816 TRACK PLAY, else TRACK WRITE; and `A1` with TRACK/PATTERN GROUP, running backwards from 7 (about 515) to 1 (about 3584) | code; measured 15 Dec 2026 (the values) |

**When lost, by hand:** press START/STOP until its LED is dark, press FUNCTION (the NORMAL MODE LED lights), then turn
MODE. If START/STOP does nothing, look at the PITCH MODE and TIME MODE LEDs. If no button works, it is in test or
calibration mode: send M71 and M73, or switch it off and on.

### Traps for a script

Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `service.remote-test`, `service.calibration` | the message out works, but the sequencer can stay dead afterwards (H7); in calibration DIN is ignored | **yes** | M71 or M73 over USB, then power off and on | code; measured 15 Dec 2026 |
| X2 | `service.firmware-loader` | the unit waits for an update | **yes** | unknown; power off and on is untried | reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |
| X3 | `service.tuning-tone`, `service.panel-test` | endless loops that read no MIDI | no: buttons held at power-on | switch off | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Most rows tagged `code` have not been tried on a unit. The ones most worth a try: the A and B buttons (H10, on a pattern that doesn't matter), the channel page (M65–M68), D.S. (M60, M61), the note that is inserted (M35), the step count that silences a pattern (M33) |
| Q2 | Whether a power-on combination reaches the firmware loader. The program has only M2 and M3; the loader runs before it and can't be read |
| Q3 | No factory reset from the panel was found. At switch-on the program restores the default settings only if its settings memory is blank, and then fills all 64 patterns with **random** ones |
| Q4 | Turning MODE from a playing track to PATTERN WRITE passes PATTERN PLAY on the way, and may stop there (M10) |
| Q5 | Which of test mode and calibration mode left the sequencer dead (H7) |
| Q6 | The code has a second board variant, on which the colours of POWER would differ |


# Behringer TD-3: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | TD-3 Quick Start Guide | V5.0, 2024 | Behringer's TD-3 product pages (e.g. the TD-3-RD page) | the documented MIDI table, controls, sync settings |
| D2 | TD-3 firmware 1.2.6 release note | March 2020 | [Music Tribe's bucket](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.2.6/BEHRINGER+TD-3+FW+release+note.pdf) | the 1.2.6 change (a MIDI same-pitch slide fix) |
| D3 | "TD-3 mods" guide | v1.999, 2020 | [maffez.com](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf) | the processor part number, the PWM pitch CV |

## Firmware builds read

Both are the maker's own files, from Music Tribe's public download bucket. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.3.7 (12 Mar 2021) `.syx` | 94,076 bytes | `07a742e39c2e9eff93e33d122dc9ac732ecbd29ffc02d51dc416e9b3d5212ef3` | [the maker's file](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.3.7/INNO%20SOFT1%20CN1_Firmware_P0DTD%28TD-3%29%20MCU%20V1.3.7_2021-03-10_Rev.1.syx) |
| B2 | 1.3.7 decoded application (45,764 bytes at 0x08002800) | 45,764 bytes | `c9c90f7131f3490afc15ff18f021a07d7d27579d5434507fd10930f0e687c1cf` | decoded from B1 as described in [boot-and-firmware.md](boot-and-firmware.md) |
| B3 | 1.2.6 (12 Mar 2020) `.syx` | 93,438 bytes | `73b15180bcb16a81e2b561fde0d26bf20a869d494894bc86631914bbcd2275d9` | [the maker's file](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.2.6/BEHRINGER%20TD-3%20V1.2.6.syx) |
| B4 | 1.2.6 decoded application | 45,452 bytes | `45232a41c0cc3647a8caece837441874988548c3267d71ab00f0634a40973cd1` | decoded from B3 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2, its built-in ARM (Cortex) processor module | disassembly and decompilation of the decoded applications |
| T2 | A short Python decoder (the packing in [boot-and-firmware.md](boot-and-firmware.md)) | the `.syx` to the flat image |
| T3 | python-rtmidi on macOS, the unit on USB and through a USB MIDI interface on DIN | the measurements |

## Prior art

| ID | Project | What it has |
|---|---|---|
| P1 | [303patterns.com, "TD-3 MIDI"](https://303patterns.com/td3-midi.html) | the first public write-up of the TD-3's SysEx: identity, version, settings, pattern format, test mode, the loader command. Marked by its author as possibly incomplete |
| P2 | [utajum/SynthHUB](https://github.com/utajum/SynthHUB) | a Music Tribe SysEx codec recovered from SynthTribe for many models, including the TD-3's settings table, the Poly Chain messages and the firmware listing |
| P3 | [subatomicglue/behringer-td3-editor](https://github.com/subatomicglue/behringer-td3-editor) | a pattern editor; the protocol in `app/td3.js` |
| P4 | [philoop1/td3-Live-Editor](https://github.com/philoop1/td3-Live-Editor) | a live pattern editor with tests built from real dumps; notes on per-note pattern lists and the sent velocities |
| P5 | [echolevel/Acid-Injector](https://github.com/echolevel/Acid-Injector) | writes TD-3 `.syx` and SynthTribe `.seq` pattern files |
| P6 | [beholder-d/td3-pattern](https://github.com/beholder-d/td3-pattern), [james-see/synthtribe2midi](https://github.com/james-see/synthtribe2midi) | pattern converters |
| P7 | [rv0.be, "TD-3 bugs and thoughts"](https://rv0.be/articles/td3-bugs-thoughts/) | firmware-version behaviour, the 1.2.6 slide fix |
