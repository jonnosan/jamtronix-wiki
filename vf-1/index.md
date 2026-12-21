# BOSS VF-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | BOSS (Roland Corporation) |
| I2 | Model(s) covered | the **VF-1** 24-bit multiple effects processor (half-rack, 1999), all its system versions: 1.00, 1.10, 1.12 and 1.13 [documented; reported] |
| I3 | Firmware studied | **none read.** The 1.13 update (Standard MIDI Files `vf1-01` … `vf1-16`, of which 15 exist) was parsed for its container format only; no code was disassembled [code]. Addresses in this folder are SysEx addresses, not CPU addresses |
| I4 | Units examined | none. Nothing here has been sent to a unit; every fact comes from BOSS and Roland documents, owners' reports, or our reading of the update files |
| I5 | Findings as of | 18 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the MIDI Implementation v1.10 and the owner's manual: the whole Roland address map (utility, user patches, edit buffer, the two request triggers), every algorithm's block layout, the PC map, bulk dump and load. Where the documents disagree with themselves, said so | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | **not yet studied (no firmware read).** What is known beyond the documents comes from the update files (the update is itself SysEx under the VF-1's model ID) and from owners' reports (the dump format changed in 1.12) | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | specifications only. No chip identified: the documents name only a custom DSP, with no part number. No memory map | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | versions and what each changed; the update procedure and both power-on key combinations (from Roland's readmes); the update file format (from the files); reported failures and their causes | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the patch and utility records as they appear in dumps; where the unit stores them is not known | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete at the level of pages, from the owner's manual; nothing watched on a unit. A script can't navigate it: no button press and no display read are known | [menu-map.md](menu-map.md) |

## Main findings

1. **The system update is SysEx under the VF-1's own model ID.** Each update file is 513 Roland DT1 messages
   (`F0 41 00 00 23 12`), with a **four-byte** address (the documented map uses three). 512 of them carry 64 KiB as
   nibbles into one fixed window, `10 00 00 00` … `10 07 7E 00`; the last one, to `10 08 00 00`, carries the piece
   number and a 16-bit value that is **the two's complement of the 16-bit sum of the file's 64 KiB** [code]. Whether
   the loader checks it is not known [inferred].
2. **Two power-on key combinations** are documented, both in Roland's update readmes and not in the owner's manual:
   WRITE + PARAMETER ◄ opens `Flash Update`, and EFFECTS/ENTER shows the version for about five seconds
   [documented]. No test or diagnostic mode is described anywhere [documented (absence)].
3. **There is no update file 15.** Every set seen has files 01 to 14 and 16; Roland US's readme counts 15 files,
   owners updated successfully without one, and the last file's piece number wraps to `0` [documented; reported;
   code]. So one 64 KiB piece of the flash is probably not part of the update [inferred].
4. **Everything is in one Roland address map**: user patches at `00 00 00` and `04 00 00` (101 slots each), utility
   at `08 00 00`, the edit buffer at `10 00 00`, a write-only live area at `20 00 00`, and two trigger addresses (sound
   change `60 00 00`, write to memory `70 00 00`). Values travel as 4-bit nibbles. Data requests and bulk writes
   to user patches work only on the MIDI BULK LOAD page [documented].
5. **From 1.12 a patch dump sends the common area twice** (585 bytes a patch instead of 410), so dumps from 1.00,
   1.10 and 1.12+ differ in size [reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/))].
6. **The documents have errors that matter to a programmer**: the Bank Select value for User B is printed as `03`
   (the Preset B value; `05` by the pattern) and the two NUMBER U/D tables use different patch numberings
   [documented; inferred].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# BOSS VF-1: documented MIDI implementation

What BOSS document for the VF-1, restated in our own words and tables. The MIDI Implementation is version 1.10
(it already has Speaker Modeling and the 101st patch of each bank); nothing later was published. Where the
documents contradict themselves, or a figure looks like a misprint, the row says so and is tagged inferred. Nothing
here has been tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | [VF-1 MIDI Implementation](https://static.roland.com/assets/media/pdf/VF-1_MI.pdf), version 1.10, 17 Apr 2000 (56 pp) | everything SysEx: the address map, every parameter table, the lookup tables, the usage rules |
| D2 | [VF-1 Owner's Manual](https://static.roland.com/assets/media/pdf/VF-1_OM.pdf) (its MIDI implementation chart is version 1.00, 31 Aug 1999), with the Speaker Modeling leaflet bound at the back | channel, omni, device ID, the PC map, bulk dump and load, the chart, the FC-200 defaults |

Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | MIDI IN and MIDI OUT; no THRU, and OUT does not echo IN | documented; reported ([owners' group thread 25](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/25/)) |
| C2 | Channel | one receive channel, 1–16 (default 1), and an omni switch (default on). Omni on is mode 1, off is mode 3; both are kept through power-off | documented |
| C3 | Transmitted | **SysEx only**: bulk dumps and replies to data requests. No program change, control change or clock is sent | documented |
| C4 | SysEx header | `F0 41 dev 00 23 cmd … F7`: Roland (`41`), device ID, the two-byte model ID **`00 23`**, command | documented |
| C5 | Device ID | `00`–`1F` on the wire; DEV. ID 1–32 on the panel (default 1). Panel value = wire value + 1, so the default is `00` | documented; inferred (the offset), as owners use `00` ([owners' group thread 367](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/367/)) |
| C6 | Omni and SysEx | omni on does not widen SysEx: a message must carry the unit's device ID | documented |
| C7 | Commands | **RQ1** `11` (request: address, size; received only, the VF-1 never sends one) and **DT1** `12` (data set: address, data). No handshake commands | documented |
| C8 | Address and size | three bytes each, seven bits per byte (`aa bb cc`), so address arithmetic carries at `80` | documented |
| C9 | Data | **every value is sent as 4-bit nibbles, high nibble first.** A parameter of size 2 is one byte in two nibbles; size 4 is a 16-bit value in four nibbles. Addresses count nibbles | documented |
| C10 | Checksum | the Roland sum: add the address and data bytes, take the remainder by 128, and subtract it from 128 (a remainder of 0 gives 0) | documented |
| C11 | Example | GLOBAL BPM to 180 (`B4`): address `08 00 00` + offset `00 01 2C` = `08 01 2C`; data `00 00 0B 04`; checksum `3C`: `F0 41 00 00 23 12 08 01 2C 00 00 0B 04 3C F7` | documented |
| C12 | Packets | one parameter per individual message, and a parameter of size 2 or more is never split between messages. Roland's general rules: at most 256 data bytes in one DT1, and more than 20 ms between DT1 messages | documented |
| C13 | Parameters marked `$` | an offset whose meaning depends on the block's FX SELECT (one offset, several parameters) | documented |
| C14 | dummy parameters | accepted and ignored | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change `Cn pp` | selects a patch through the **PC MAP**: 128 entries, each a bank (PA, PB, UA, UB) and a patch 1–101. The factory map sends program 1–100 to UA1–UA100 and 101–128 to UB1–UB28. Works only in Play mode (see [menu-map.md](menu-map.md)) | D1, D2 | documented |
| M2 | Bank select CC 0 | value `00` or `01`: use the PC MAP; `02` Preset A; `03` Preset B; `04` User A; User B is printed as `03` too (see W1); any other value: the PC MAP | D1 | documented; inferred (W1) |
| M3 | CC 32 | received and ignored | D1 | documented |
| M4 | CC 1–31 and 64–95 | **no fixed meaning.** They exist only as sources for a patch's four Assigns (M7) | D1, D2 | documented |
| M5 | MIDI clock `F8` | the tempo for tempo-synced parameters when a patch's BPM (or GLOBAL BPM) is set to MIDI | D1, D2 | documented |
| M6 | Not recognised | notes, velocity, aftertouch, pitch bend, Start, Stop, Continue, Song Position, Active Sensing, Reset, mode messages; no Universal SysEx (identity request) is listed | D2 (chart) | documented |

### Assigns: controllers as sources

Each patch has four Assigns (layout in P5–P11 below). The source decides which controller moves the target.

| ID | Item | Value | Tag |
|---|---|---|---|
| M7 | SOURCE TYPE | `00` the expression pedal jack, `01` CONTROL 1, `02` CONTROL 2, `03`–`21` MIDI CC 1–31, `22`–`41` MIDI CC 64–95 | documented |
| M8 | SOURCE MODE | `00` NORMAL, `01` TOGGLE. From 1.12 the panel offers a third mode, NRM(TAP), a tap tempo; its value is not documented (see [midi-undocumented.md](midi-undocumented.md)) | documented; reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)) |
| M9 | SOURCE MIN, MAX | the controller range used, 0–126 and 1–127 | documented |
| M10 | TARGET TYPE | per algorithm (table A below, last column). In every algorithm `00` is Tuner On/Off, `01` Effects On/Off, `02` Master Level, `03` Foot Level; `04` is Master BPM where the algorithm has tempo-synced parameters; the effect parameters follow | documented |
| M11 | TARGET MIN, MAX | in the target's own range | documented |
| M12 | FC-200 defaults | its expression pedal sends CC 7, its CTL pedal CC 80, and its own switch and pedal jacks CC 1, 10, 11, 16, 17, 18 and 64; all usable as sources | documented |

So a script can switch the tuner, the effects or any patch parameter by controller, but only through an Assign
already set in the patch [inferred].

### SysEx address map

| ID | Base | Block | Access | Tag |
|---|---|---|---|---|
| B1 | `00 00 00` | User patches A001–A101: A001 at `00 00 00`, A002 at `00 04 00`, …, A101 at `03 10 00` | bulk | documented |
| B2 | `04 00 00` | User patches B001–B101, the same way; B101 at `07 10 00` | bulk | documented |
| B3 | `08 00 00` | UTILITY (system, global, tuner, MIDI, PC MAP) | individual | documented |
| B4 | `10 00 00` | TEMPORARY AREA: the edit buffer, laid out like a user patch | bulk | documented |
| B5 | `20 00 00` | INDIVIDUAL TEMPORARY AREA, **write only**; its layout is not given (presumably the offsets of B4) | individual | documented; inferred (layout) |
| B6 | `60 00 00` | SOUND CHANGE REQUEST (SCR): one byte, data `00` | individual | documented |
| B7 | `70 00 00` | PATCH WRITE REQUEST (PWR): one byte, data `00` | bulk | documented |
| B8 | Patch stride | `00 04 00` (512 nibble addresses) per user patch: patch n of a bank (n from 0) at the bank base + n × `00 04 00` in 7-bit arithmetic | inferred (from B1, B2) |

### Usage rules

| ID | Rule | Tag |
|---|---|---|
| U1 | Bulk data is taken only while the unit shows UTILITY > MIDI > MIDI BULK LOAD. Individual parameters are taken at any time | documented |
| U2 | An RQ1 is answered only on the MIDI BULK LOAD page; elsewhere nothing comes back | documented |
| U3 | After writing the edit buffer (B4) in bulk, send the SCR (B6) to make the new settings sound | documented |
| U4 | After writing user patches or the PC MAP, send the PWR (B7) to store them in memory. Without it they are not kept | documented |
| U5 | One parameter per individual message; never split a parameter of size 2 or more (C12) | documented |
| U6 | Writing the edit buffer is accepted on any screen; writing user patches and requesting data need the BULK LOAD page | reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| U7 | The address space is flat and shared by all algorithms: a parameter written for one algorithm while the edit buffer holds another changes whatever the other algorithm keeps at that offset | reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)); documented (C13) |

### UTILITY area (base `08 00 00`)

Size is in nibbles: 4 = a 16-bit value, 2 = one byte.

| ID | Offset | Size | Data | Parameter | Values | Tag |
|---|---|---|---|---|---|---|
| T1 | `00 00` | 4 | `00`–`0A` | TUNER PITCH | 435–445 Hz | documented |
| T2 | `00 04` | 4 | `00`–`64` | TUNER LEVEL | MUTE, 1–100 | documented |
| T3 | `00 08` | 4 | `00`–`0F` | SYSTEM CONTRAST | 1–16 | documented |
| T4 | `00 0C` | 4 | `00`–`01` | SYSTEM EFFECTS OFF MD | `00` MUTE, `01` DIRECT | documented |
| T5 | `00 10` | 4 | `0000`–`018F` | SYSTEM NUMBER U/D MIN | a patch index across the four banks (see W2) | documented; inferred (W2) |
| T6 | `00 14` | 4 | `0000`–`018F` | SYSTEM NUMBER U/D MAX | as T5 | documented; inferred (W2) |
| T7 | `00 18`, `00 1C` | 4 | `00`–`04` | SYSTEM CONTROL1, CONTROL2 | `00` EFFECTS ON/OFF, `01` TUNER, `02` NUMBER DOWN, `03` NUMBER UP, `04` ASSIGNABLE | documented |
| T8 | `00 20` | 4 | `00`–`01` | SYSTEM ASSIGN HOLD | OFF, ON | documented |
| T9 | `00 24`–`01 1A` | 2 each | `00`–`30` | USER SCALE 1–5, twelve notes each (C to B; scale k, note j at `00 24` + 24 × (k − 1) + 2 × j) | the harmonist's output for each input note, −2 to +2 octaves | documented |
| T10 | `01 1C` | 4 | `00`–`64` | GLOBAL OUT LEVEL | 0–200 % in steps of 2 | documented |
| T11 | `01 20` | 4 | `00`–`28` | GLOBAL NS THRESHOLD | −20 to +20 dB | documented |
| T12 | `01 24` | 4 | `00`–`64` | GLOBAL REVERB LEVEL | 0–200 % in steps of 2 | documented |
| T13 | `01 28` | 4 | `00`–`04` | GLOBAL OUTPUT SELECT | guitar amp (combo), guitar amp (stack), power amp (combo), power amp (stack), line | documented |
| T14 | `01 2C` | 4 | `28`–`FB` | GLOBAL BPM | 40–250; `FB` = MIDI | documented |
| T15 | `01 30` | 4 | `00`–`01` | GLOBAL DIRECT MIX | Off, Patch | documented |
| T16 | `01 34` | 4 | `00`–`0F` | MIDI CH | 1–16 | documented |
| T17 | `01 38` | 4 | `00`–`01` | MIDI OMNI MODE | Off, On | documented |
| T18 | `01 3C` + 8k | 4 | `00`–`03` | PC MAP entry k+1 (k = 0–127): bank | PA, PB, UA, UB | documented |
| T19 | `01 40` + 8k | 4 | `00`–`64` | PC MAP entry k+1: patch | 1–101. The last entry is at `09 34` / `09 38` | documented |
| T20 | none | | | DEV. ID | has no address: it can be set only at the panel | documented (absence) |

Offsets add in 7-bit arithmetic, so T9's notes run on across `00 7E` to `01 00`.

### Patch common area (offsets from `10 00 00` or a user-patch base)

| ID | Offset | Size | Data | Parameter | Values | Tag |
|---|---|---|---|---|---|---|
| P1 | `00 00` | 4 | `00`–`24` | ALGORITHM TYPE | table A. **Can't be changed from the panel**: a patch keeps its algorithm | documented |
| P2 | `00 04` | 4 | `00`–`0D` | CATEGORY | `00` E.GUITAR, `01` A.GUITAR, `02` BASS, `03` KEYBOARD, `04` VOCAL, `05` GROOVE, `06` REVERB, `07` RSS, `08` STUDIO, `09` MASTER, `0A`–`0C` OTHERS1–3, `0D` ALL | documented |
| P3 | `00 08`–`00 20` | 2 each | `20`–`7D` | PATCH NAME, 13 characters | ASCII space to `}` | documented |
| P4 | `00 22` | 2 | `00` | terminator | must be 0 | documented |
| P5 | `00 24` + 20h × (n − 1) | 4 | per target | ASSIGN n TARGET MIN (n = 1–4; Assign 3 starts at `00 64`, Assign 4 at `01 04`) | | documented |
| P6 | + `04` | 4 | per target | ASSIGN n TARGET MAX | | documented |
| P7 | + `08` | 4 | per algorithm | ASSIGN n TARGET TYPE | M10 | documented |
| P8 | + `0C` | 4 | `00`–`41` | ASSIGN n SOURCE TYPE | M7 | documented |
| P9 | + `10` | 4 | `00`–`01` | ASSIGN n SOURCE MODE | M8 | documented |
| P10 | + `14`, + `18` | 4 | `00`–`7F` | ASSIGN n SOURCE MIN, MAX | M9 | documented |
| P11 | + `1C` | 4 | `00`–`01` | ASSIGN n ON/OFF | | documented |
| P12 | `01 24` up | 2 each | | the algorithm's parameters | table A | documented |

### Algorithms and their parameter blocks

Every algorithm parameter has size 2. Each block starts with its Effect On/Off; MASTER holds Master Level, Master
BPM (`28`–`FA` = 40–250, `FB` = MIDI, `FC` = GLOBAL) where the algorithm has tempo-synced parameters, and Foot Level.
The spans are our summary of the MI's per-algorithm tables (the first offset of each block to its last parameter);
"End" is the first offset after the last documented parameter. `$` marks a block with FX SELECT-dependent rows.
"OM" is the number the owner's manual and the panel give the algorithm.

| ID | Code | OM | Algorithm | Blocks | End | Top target code | Tag |
|---|---|---|---|---|---|---|---|
| A1 | `00` | 1 | GUITAR MULTI 1 | COMP `01 24`–`2F` $; WAH `01 30`–`43` $; PREAMP `01 44`–`5F`; EQ `01 60`–`73`; NS `01 74`–`7B`; MOD `01 7C`–`02 2B` $ (13 MOD types share it); DELAY `02 2C`–`3B`; CHORUS `02 3C`–`4B`; REVERB `02 4C`–`5B`; MASTER `02 5C`–`63` | `02 64` | `9E` | documented |
| A2 | `01` | 2 | GUITAR MULTI 2 | COMP `01 24`–`2F` $; WAH `01 30`–`43` $; PREAMP `01 44`–`5F`; EQ `01 60`–`73`; NS `01 74`–`7B`; SFX `01 7C`–`02 17` $; DELAY `02 18`–`27`; CHORUS `02 28`–`37`; REVERB `02 38`–`47`; MASTER `02 48`–`4F` | `02 50` | `5F` | documented |
| A3 | `02` | 3 | BASS MULTI | DEFRET `01 24`–`33` $; OCT `01 34`–`3B`; PREAMP `01 3C`–`57`; DIST `01 58`–`67`; EQ/T.WAH `01 68`–`7F` $; NS `02 00`–`07`; DELAY `02 08`–`17`; MOD `02 18`–`2B` $; REVERB `02 2C`–`3B`; MASTER `02 3C`–`43` | `02 44` | `54` | documented |
| A4 | `03` | 4 | ACOUSTIC MULTI | COMP `01 24`–`2F` $; PREAMP `01 30`–`47`; ACOUSTIC `01 48`–`4F`; AFB `01 50`–`57`; NS `01 58`–`5F`; CHORUS `01 60`–`73`; REVERB `01 74`–`02 03`; MASTER `02 04`–`0B` | `02 0C` | `32` | documented |
| A5 | `04` | 5 | KEYBOARD MULTI | RING `01 24`–`2B`; EQ `01 2C`–`3F`; NS `01 40`–`47`; PS `01 48`–`53`; MOD `01 54`–`63` $; DELAY `01 64`–`6F`; CHORUS `01 70`–`02 03`; TREMOLO `02 04`–`0F`; REVERB `02 10`–`1F`; MASTER `02 20`–`27` | `02 28` | `3E` | documented |
| A6 | `05` | 6 | ROTARY MULTI | EQ `01 24`–`37`; ODV `01 38`–`3F`; ROTARY `01 40`–`6B`; NS `01 6C`–`73`; REVERB `01 74`–`02 03`; MASTER `02 04`–`0B` | `02 0C` | `2D` | documented |
| A7 | `06` | 7 | VOCAL MULTI | COMP `01 24`–`33` $; DES `01 34`–`39`; EQ `01 3C`–`4F`; EN `01 50`–`5B`; NS `01 5C`–`63`; MOD `01 64`–`77` $; DELAY `01 78`–`02 07`; CHORUS `02 08`–`1B`; REVERB `02 1C`–`2B`; MASTER `02 2C`–`33` | `02 34` | `4F` | documented |
| A8 | `07` | 8 | VOCODER | VC `01 24`–`4B`; CHORUS `01 4C`–`5F`; REVERB `01 60`–`6F`; MASTER `01 70`–`77` | `01 78` | `27` | documented |
| A9 | `08` | 9 | VOICE TRANSFORMER | VT `01 24`–`33`; CHORUS `01 34`–`47`; REVERB `01 48`–`57`; MASTER `01 58`–`5F` | `01 60` | `1A` | documented |
| A10 | `09` | 10 | ISOLATOR | ISO `01 24`–`33`; MOD `01 34`–`47` $; DELAY `01 48`–`63`; MASTER `01 64`–`6B` | `01 6C` | `2F` | documented |
| A11 | `0A` | 11 | LOFI PROCESSOR | EQ `01 24`–`37`; BOX `01 38`–`4F` $; NS `01 50`–`57`; MASTER `01 58`–`5F` | `01 60` | `23` | documented |
| A12 | `0B` | 12 | REVERB 1 | EQ `01 24`–`37`; REVERB `01 38`–`5B`; DELAY `01 5C`–`7F` $; MASTER `02 00`–`07` | `02 08` | `2B` | documented |
| A13 | `0C` | 13 | REVERB 2 | EQ `01 24`–`37`; REVERB `01 38`–`5B`; CHORUS `01 5C`–`6F`; MASTER `01 70`–`77` | `01 78` | `25` | documented |
| A14 | `0D` | 14 | GATE REVERB | EQ `01 24`–`37`; REVERB `01 38`–`5B`; GATE `01 5C`–`63`; MASTER `01 64`–`6B` | `01 6C` | `1F` | documented |
| A15 | `0E` | 15 | 2CH RSS | EQ `01 24`–`37`; RSS `01 38`–`43`; MASTER `01 44`–`4B` | `01 4C` | `12` | documented |
| A16 | `0F` | 16 | DELAY RSS | EQ `01 24`–`37`; DELAY `01 38`–`5B`; MASTER `01 5C`–`63` | `01 64` | `1C` | documented |
| A17 | `10` | 17 | CHORUS RSS | EQ `01 24`–`37`; CE `01 38`–`4B`; MASTER `01 4C`–`53` | `01 54` | `18` | documented |
| A18 | `11` | 18 | REVERB RSS | EQ `01 24`–`37`; REVERB `01 38`–`5B`; MASTER `01 5C`–`63` | `01 64` | `1B` | documented |
| A19 | `12` | 19 | RSS PANNER | EQ `01 24`–`37`; FLANGER `01 38`–`47`; PANNER `01 48`–`4F`; MASTER `01 50`–`57` | `01 58` | `19` | documented |
| A20 | `13` | 20 | DELAY | EQ `01 24`–`37`; DELAY `01 38`–`5B` $; MASTER `01 5C`–`63` | `01 64` | `1D` | documented |
| A21 | `14` | 21 | MULTI TAP DELAY | EQ `01 24`–`37`; DLY `01 38`–`02 6B` (20 taps); MASTER `02 6C`–`73` | `02 74` | `67` | documented |
| A22 | `15` | 22 | TAPE ECHO 201 | ECHO `01 24`–`3F`; MASTER `01 40`–`47` | `01 48` | `11` | documented |
| A23 | `16` | 23 | MIC SIMULATOR | MCV L `01 24`–`2B`; BCT L `01 2C`–`2F`; DST L `01 30`–`37`; LIMIT L `01 38`–`43`; MCV R `01 44`–`4B`; BCT R `01 4C`–`4F`; DST R `01 50`–`57`; LIMIT R `01 58`–`63`; MASTER `01 64`–`6F` | `01 70` | `22` | documented |
| A24 | `17` | 24 | SPACE CHORUS | CHORUS `01 24`–`2F`; EQ `01 30`–`43`; MASTER `01 44`–`4B` | `01 4C` | `12` | documented |
| A25 | `18` | 25 | STEREO FLANGER DELAY | DELAY `01 24`–`3F`; FL `01 40`–`4F`; EQ `01 50`–`63`; MASTER `01 64`–`6B` | `01 6C` | `21` | documented |
| A26 | `19` | 26 | STEREO PHASER DELAY | DELAY `01 24`–`3F`; PH `01 40`–`4F`; EQ `01 50`–`63`; MASTER `01 64`–`6B` | `01 6C` | `21` | documented |
| A27 | `1A` | 27 | STEREO CHORUS DELAY | DELAY `01 24`–`3F`; CE `01 40`–`51`; EQ `01 54`–`67`; MASTER `01 68`–`6F` | `01 70` | `22` | documented |
| A28 | `1B` | 28 | STEREO PITCH SHIFTER DELAY | PS `01 24`–`47`; EQ `01 48`–`5B`; MASTER `01 5C`–`63` | `01 64` | `1E` | documented |
| A29 | `1C` | 29 | STEREO MULTI | COMP `01 24`–`37` $; NS `01 38`–`3F`; ENH `01 40`–`4D`; EQ `01 50`–`63`; DELAY `01 64`–`7F`; MASTER `02 00`–`07` | `02 08` | `30` | documented |
| A30 | `1D` | 30 | 10BAND GRAPHIC EQ | COMP `01 24`–`37` $; NS `01 38`–`3F`; ENH `01 40`–`4D`; GEQ `01 50`–`6B`; DELAY `01 6C`–`02 07`; MASTER `02 08`–`0F` | `02 10` | `33` | documented |
| A31 | `1E` | 31 | HUM CANCELER | HUM `01 24`–`33`; NS `01 34`–`3B`; MASTER `01 3C`–`43` | `01 44` | `0D` | documented |
| A32 | `1F` | 32 | VOCAL CANCELER | VCL `01 24`–`2B`; NS `01 2C`–`33`; EQ `01 34`–`47`; MASTER `01 48`–`4F` | `01 50` | `14` | documented |
| A33 | `20` | 33 | REVERB + REVERB | EQ L `01 24`–`37`; EQ R `01 38`–`4B`; REV L `01 4C`–`6F`; REV R `01 70`–`02 03`; MASTER `02 04`–`0B` | `02 0C` | `2C` | documented |
| A34 | `21` | 34 | CHORUS + REVERB | EQ L `01 24`–`37`; EQ R `01 38`–`4B`; REV `01 4C`–`5F`; CE `01 60`–`71`; MASTER `01 74`–`7B` | `01 7C` | `28` | documented |
| A35 | `22` | 35 | DELAY + REVERB | EQ L `01 24`–`37`; EQ R `01 38`–`4B`; DLY `01 4C`–`6F` $; REV `01 70`–`02 03`; MASTER `02 04`–`0B` | `02 0C` | `2F` | documented |
| A36 | `23` | 36 | DELAY + CHORUS | EQ L `01 24`–`37`; EQ R `01 38`–`4B`; DLY `01 4C`–`6F` $; CE `01 70`–`02 01`; MASTER `02 04`–`0B` | `02 0C` | `2F` | documented |
| A37 | `24` | 101 | SPEAKER MODELING | SP MODEL `01 24`–`2B`; BCF `01 2C`–`2F`; LMT `01 30`–`37`; HMT `01 38`–`3F`; LIMIT `01 40`–`49`; MASTER `01 4A`–`4F` | `01 50` | `13` | documented |

A span written `01 74`–`7B` keeps the first byte; one written `01 7C`–`02 2B` crosses into the next. The highest
documented offset of any algorithm is `02 73` (MULTI TAP DELAY); a patch in a dump runs to `03 03` (see
[file-formats.md](file-formats.md)).

### Lookup tables

The MI ends with 38 lookup tables. Their contents are value lists; the ones a programmer needs most:

| ID | Table | Content | Tag |
|---|---|---|---|
| L1 | BPM note values (tables 1–8) | tempo-synced settings are coded above each parameter's numeric range, one code per note value; each parameter has its own table | documented |
| L2 | PREAMP TYPE | `00` JC-120, `01` CLEAN TWIN, `02` CRUNCH, `03` MATCH DRIVE, `04` VO DRIVE, `05` BLUES, `06` BG LEAD, `07`–`09` MS1959 (I, II, I+II), `0A` SLDN LEAD, `0B` METAL 5150, `0C` METAL DRIVE, `0D` AC.GUITAR, `0E` OD-1, `0F` OD-2 TURBO, `10` DISTORTION, `11` FUZZ | documented |
| L3 | MOD types | `00` harmonist, `01` flanger, `02` phaser, `03` sub-EQ, `04` dual chorus, `05` short delay, `06` humanizer, `07` vibrato, `08` guitar synth, `09` ring mod, `0A` slicer; some algorithms add chorus and pitch shifter | documented |
| L4 | SFX types | `00` acoustic simulator, `01` bass simulator, `02` slow gear, `03` feedbacker, `04` pickup simulator, `05` tremolo/pan | documented |
| L5 | Harmonist | key, interval, and USER SCALE 1–5 (T9) | documented |
| L6 | Speaker models | SUPER FLAT, PWD.BLACK, PWD.E-BAS, PWD.MACK, SMALL CUBE, WHITE CONE, WHITE C+TIS, SMALL RADIO, SMALL TV, BOOM BOX, BOOM LO-Bst | documented |
| L7 | ASCII_NAME | `20`–`7D` | documented |
| L8 | TARGET_TYPE | one list per algorithm (M10); the top code of each is in table A | documented |

### Bulk dump and bulk load

| ID | Step | Detail | Tag |
|---|---|---|---|
| K1 | Send | UTILITY, choose MIDI, ENTER, PARAMETER to MIDI BULK DUMP, turn to the type, ENTER. Types: **ALL** (utility and every user patch), **UTILITY**, **PATCH** (all user patches), **TEMP** (the edit buffer). The panel is ignored while it sends | documented |
| K2 | Receive | the same way to MIDI BULK LOAD, then send the data. The panel is ignored while it receives. Only SysEx with the unit's device ID is taken, so a dump goes back to a unit with the same DEV. ID it was made with | documented |
| K3 | What a dump holds | DT1 messages to the addresses of B1–B7, with the SCR and PWR triggers; the sizes differ by version (see [file-formats.md](file-formats.md)) | documented; reported |
| K4 | Copy to another VF-1 | OUT to IN, both on the same DEV. ID | documented |

## Where the unit differs from the documents

No unit was measured. These rows are the documents' own contradictions and owners' reports.

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | Bank select for User B | printed as `03`, which is already Preset B. The pattern gives `05`, and owners read the list as values 2–5 ([owners' group thread 337](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/337/)); not checked on a unit | documented; inferred |
| W2 | NUMBER U/D MIN and MAX | the MIN table numbers 101 patches a bank for PA and PB but only 100 for UA and UB, and its last value (`0191`) is outside the stated range (`018F`); the MAX table uses 100 a bank throughout (PA `0000`–`0063` … UB `012C`–`018F`). The range fits the 400 patches of 1.00. The coding in 1.10 and later is not settled | documented; inferred |
| W3 | ALGORITHM TYPE range | printed `00`–`23`, but the list goes on to `24` (SPEAKER MODELING) | documented; inferred (a range left from 1.00) |
| W4 | CATEGORY range | printed `00`–`0C`, but the list has `0D` (ALL), which the panel doesn't let a patch take | documented; inferred |
| W5 | PC MAP entry 1, patch | printed range `00`–`61`; every other entry has `00`–`64` | documented; inferred (misprint) |
| W6 | Table numbers | 37 and 38 are each used twice: for the vocoder's high-pass list and the SCR, and for TARGET_TYPE and the PWR | documented |
| W7 | Number of algorithms | the owner's manual has 36, the MI 37 (with Speaker Modeling); BOSS's one-page TurboStart says 40 | documented; inferred (the 40 is a round figure) |
| W8 | SOURCE MODE | only NORMAL and TOGGLE are documented; units on 1.12 and 1.13 offer NRM(TAP) | documented; reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)) |
| W9 | Dump format | from 1.12 a patch carries its common area twice; the MI (1.10) doesn't say how a dump is split | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| W10 | Live edits by DT1 | an owner changed parameters live by writing `10 01 28` (the edit buffer), without an SCR; the MI implies the live area is `20 00 00` | reported ([owners' group thread 367](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/367/)); inferred |
| W11 | Identity request | none is documented; whether the unit answers one is not known | documented (absence) |


# BOSS VF-1: undocumented MIDI

**Not yet studied (no firmware read).** The VF-1's program has not been disassembled, so nothing here says what the
firmware accepts beyond the MIDI Implementation. What is known beyond the documents comes from two places: the 1.13
update files, which are themselves SysEx under the VF-1's model ID [code], and owners' reports [reported]. Nothing
here has been sent to a unit.

## Summary

- **The update is a SysEx stream the documents don't describe**: DT1 messages to `F0 41 00 00 23 12` with a
  four-byte address in a window at `10 00 00 00`, taken only in the power-on `Flash Update` mode [code; documented
  (the mode)]. Full format in [boot-and-firmware.md](boot-and-firmware.md).
- **Dumps changed after the MI was written**: from 1.12 each patch carries its common area twice, and 1.10 already
  has 202 user patches [reported; inferred].
- **NRM(TAP)**, the tap-tempo source mode added in 1.12, has no documented value [reported].
- No remote front panel, display read, identity reply or test mode is known from any document or report. That is
  an absence of evidence, not a finding: the firmware has not been read [documented (absence)].

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `F0 41 00 00 23 12 10 aa bb 00 <256 nibbles> sum F7` | update data: 128 bytes of program, as nibbles high first, to a four-byte address. 512 of them in each file, `aa bb` running from `00 00` to `07 7E` with `bb` going up by 2 each time (in 7-bit arithmetic, one step = 256 nibble addresses). Device ID `00`, i.e. panel DEV. ID 1; whether the loader checks it is not known | code; inferred (device ID) |
| N2 | `F0 41 00 00 23 12 10 08 00 00 <20 nibbles> sum F7` | closes each update file: five 16-bit values in nibbles, `0000`, `FFFF`, `001p` (p = the piece number, below), `0000`, and a check value that makes the 16-bit sum of the file's 64 KiB plus itself zero | code |
| N3 | piece numbers in N2 | `0011` to `001E` for files 01 to 14, `0010` for file 16; no file 15 exists (see [boot-and-firmware.md](boot-and-firmware.md)) | code; inferred (no 15) |
| N4 | ASSIGN SOURCE MODE NRM(TAP) | a third source mode, offered from 1.12: a footswitch tapped four times sets the target (for example Master BPM) from the interval. Its stored value is probably `02`, after NORMAL `00` and TOGGLE `01` | reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)); inferred (the value) |
| N5 | PATCH dump, 1.12 and later | each patch is three DT1 messages, 585 bytes: the common area (`00 00`–`01 23`), then the common area again with the start of the parameters (`00 00`–`01 73`), then the rest (`01 74`–`03 03`). A dump of all 202 user patches is 118,170 bytes, plus the edit buffer and two SCR messages | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/), [Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| N6 | PATCH dump, 1.10 and 1.00 | 410 bytes a patch (no repeat). A unit on 1.10 sent 83,256 bytes (202 patches); another sent 82,436 bytes, which fits 200 patches, i.e. 1.00 | reported ([owners' group thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/), [thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)); inferred (1.00) |
| N7 | Patch bytes past the documented ones | a dumped patch runs to `03 03` (388 nibble addresses), past the highest documented parameter (`02 73`). What the rest holds is not known | inferred (from a shared patch file and the MI) |
| N8 | RQ1 for one patch | answered with 410 bytes on 1.12 (messages two and three of N5), only on the BULK LOAD page | reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |

## How it was found

N1–N3: by parsing the fifteen 1.13 update files (Standard MIDI Files, format 0) with a small SysEx reader: every one
of the 7,695 messages passes the Roland checksum, and the check value in N2 was recomputed for every file [code].
N4–N8: from owners' posts in the BOSS VF-1 owners' group (2001–2019, archived at
[synth-diy.org](https://synth-diy.org/yg-archives2/group/BOSSVF1/)), from
[Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf),
and from one patch file shared there, whose four messages we parsed [reported; inferred].

A firmware read would look for the SysEx handler of model `00 23`: which commands besides `11` and `12` it takes,
what the write-only area at `20 00 00` maps to, whether it answers an identity request, the loader behind
`Flash Update`, and any key or display path reachable over MIDI.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware take any SysEx beyond RQ1 and DT1 (a remote panel, a display read, an identity reply)? Not studied. |
| Q2 | Does the loader check the device ID, the piece number and the check value of N2, and what does it do on a mismatch? |
| Q3 | What is NRM(TAP)'s stored value? |
| Q4 | What do the patch bytes past `02 73` hold? |
| Q5 | Does writing to `10 xx xx` without an SCR change the sound at once on every version (W10 in [midi-documented.md](midi-documented.md))? |


# BOSS VF-1: hardware

No schematic, service manual or board photograph was available, and no chip has been identified. The specifications
below are BOSS's; the rest is what follows from them and from owners' reports.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Type | 24-bit multiple effects processor with COSM modelling; half-rack (a rack adaptor was an option); made in Japan | documented |
| H2 | Processing | a custom DSP, high-speed in BOSS's words; no part number given anywhere. BOSS's marketing gives 30-bit internal processing | documented |
| H3 | Program | system software in rewritable flash, updated over MIDI (see [boot-and-firmware.md](boot-and-firmware.md)); an update carries 15 pieces of 64 KiB, so the flash holds at least 960 KiB, probably 1 MiB | documented (MIDI update); code (the pieces); inferred (the size) |
| H4 | A/D | 24-bit, 64 times oversampling, delta-sigma | documented |
| H5 | D/A | 24-bit, 128 times oversampling, delta-sigma | documented |
| H6 | Sample rate | 44.1 kHz | documented |
| H7 | Memory | 404 patches since 1.10: 202 user (UA, UB) and 202 preset (PA, PB), 101 a bank; 400 (100 a bank) in 1.00 | documented |
| H8 | Algorithms | 36 in 1.00; Speaker Modeling added as the 37th | documented |
| H9 | Inputs | front GUITAR (Hi-Z), 1 MΩ, −20 dBm; rear INPUT L (MONO) and R, 20 kΩ, −20 or +4 dBm. A plug in the front jack cuts off the rear L input; R stays live | documented; reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |
| H10 | Outputs | OUTPUT L (MONO) and R, 1 kΩ, −20 or +4 dBm; one rear LEVEL switch sets the input and output level together | documented |
| H11 | Digital output | coaxial (RCA), S/PDIF to EIAJ CP-1201, 75 Ω; output only, no digital input | documented |
| H12 | Dynamic range | 97 dB or more (IHF-A) | documented |
| H13 | Display | backlit graphic LCD with a level meter; no LEDs | documented |
| H14 | Controls | six buttons, one push-turn encoder (NUMBER/VALUE with EFFECTS/ENTER), and a concentric input-level knob whose push is the power switch (see [menu-map.md](menu-map.md)) | documented |
| H15 | MIDI | IN and OUT (no THRU) | documented |
| H16 | Pedal jacks | EXP PEDAL/CTL 1,2: an expression pedal, or one or two footswitches (two with a split cable) | documented |
| H17 | Power | 14 V AC adaptor (BRC-120 / 230 / 240), 800 mA; the same adaptor as the GT-6 and GR-33. After switch-on a protection circuit keeps the output muted for a few seconds | documented; reported ([owners' group thread 977](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/977/)) |
| H18 | Size, weight | 218 × 248 × 44 mm (W × D × H), 1.4 kg | documented |
| H19 | Backup battery | inside, keeping memory; its type is quoted from a BOSS FAQ as CR3232, probably a slip for CR2032 | reported ([owners' group thread 1013](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1013/)); inferred |
| H20 | Construction | one large board with the jacks mounted on it | reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |

## Chips

**None identified.** No CPU, DSP, flash, RAM or converter part number appears in any BOSS document, review, owners'
post or listing found. Service documentation is listed by third-party sites but was not obtained, and BOSS does not
supply it to the public [reported].

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | not identified | the custom DSP | not known | documented (that it exists) |
| C2 | not identified | flash memory with the system software | not known | inferred (from the MIDI update) |

## Memory map

**Not known.** The firmware has not been read and no schematic was available. The only addresses known are SysEx
addresses: the user-data map in [midi-documented.md](midi-documented.md) and the update window `10 00 00 00` …
`10 07 7E 00` in [boot-and-firmware.md](boot-and-firmware.md). Neither says where anything sits on the CPU's bus.

Owners' reports bear on the hardware: Roland service treated a failed update (a flash checksum error that no longer
let the unit start its update mode) as a main-board replacement [reported ([owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/))].

## Sources

The owner's manual's specifications and the Speaker Modeling leaflet; BOSS's product page; owners' reports. Details in
[sources.md](sources.md).


# BOSS VF-1: boot and firmware

The system software has not been disassembled. This page covers the versions, the two power-on key combinations, the
update procedure as Roland describe it, the update files' format as we read it from the 1.13 files, and what owners
report about failed updates.

## Firmware images

### Versions

No release notes were ever published; Roland's readmes describe only the procedure [reported
([owners' group thread 293](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/293/))].

| ID | Version | What it changed | Distributed | Tag |
|---|---|---|---|---|
| V1 | 1.00 | as shipped in 1999: 36 algorithms, 4 banks of 100 patches | in the unit | documented |
| V2 | 1.10 | the SPEAKER MODELING algorithm, and a 101st patch in each bank (PA101, PB101, UA101, UB101): 404 patches. The MIDI Implementation v1.10 (April 2000) describes it | Roland US, as Standard MIDI Files | documented; reported ([owners' group thread 18](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/18/)) |
| V3 | 1.12 | the NRM(TAP) source mode for Assigns (tap tempo); patch dumps carry the common area twice; owners saw fewer freezes than on 1.10 | Roland US (2001, for Windows and Mac), Roland UK by e-mail on request | reported ([thread 18](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/18/), [thread 3](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/3/), [thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| V4 | 1.13 | per Roland US, relayed by an owner: no jump in volume when switching to a VOCAL MULTI patch | Roland Germany only | reported ([owners' group thread 1037](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1037/), [thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)) |

BOSS's support page for the VF-1 lists no updates today [documented (absence), checked 18 Dec 2026]. No archived copy
of the makers' download pages was found.

### The update files (1.13)

Read from the fifteen files of an archived copy of Roland Germany's 1.13 package; sizes and hashes in
[sources.md](sources.md). The 1.10 and 1.12 sets were not read.

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Files | Standard MIDI Files `vf1-01.mid` … `vf1-14.mid` and `vf1-16.mid`, each 138,828 bytes | code |
| F2 | SMF | format 0, one track, 96 ticks a quarter note, 120 BPM, 4/4; no channel messages, only SysEx and three meta events | code |
| F3 | Messages | 513 SysEx in every file, all Roland DT1 under the VF-1's model ID: `F0 41 00 00 23 12`, device `00`. All 7,695 pass the Roland checksum | code |
| F4 | Address | **four bytes**, where the documented map uses three; the alignment of the data and of the last message only works with four | code |
| F5 | Data messages | 512 a file, 268 bytes each: 256 nibbles (high first) = 128 bytes of program. Addresses `10 00 00 00` to `10 07 7E 00`, rising by 256 nibble addresses (`10 00 02 00`, `10 00 04 00`, …) | code |
| F6 | Size | 64 KiB a file, 960 KiB in the fifteen | code |
| F7 | Same window | **every file writes the same addresses.** So the address is a window into a receive buffer, not a flash address; where a piece goes must come from its order or from the piece number in F8 | code; inferred |
| F8 | Last message | to `10 08 00 00` (just past the window), 20 nibbles: five 16-bit values `0000`, `FFFF`, `001p`, `0000`, `cccc` | code |
| F9 | Piece number | the third value: `0011` … `001E` for files 01 … 14 and `0010` for file 16. The low digit is the file number, with 16 wrapping to 0 | code |
| F10 | Check value | the fifth value is the two's complement of the 16-bit sum of the file's 65,536 bytes, so the bytes plus the value add up to zero; true for all fifteen files. The first two values may be a start and end offset within the piece | code; inferred (meaning of `0000`, `FFFF`) |
| F11 | Timing | a message every 22 ticks (about 115 ms); a message takes about 86 ms at MIDI speed, so about 29 ms of silence follows each. The last message comes at about 59 s; the file then ends about 20 s later. That pause probably lets the unit write its flash | code; inferred (the purpose) |

**There is no file 15.** The archived 1.13 copy has files 01–14 and 16. Roland US's readme for the earlier sets
counts **15** files while naming the range 01 to 16, owners found the same gap in the 1.12 set and updated
successfully ([owners' group thread 77](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/77/)), and the piece
number of file 16 is `0` [documented; reported; code]. Roland Germany's own readme counts 16 files
[documented]. So one 64 KiB piece of the flash, number 15, is probably never sent by an update: it may hold the
loader, user data, or nothing [inferred]. For the same reason the fifteen pieces can't be put together into a flash
image without knowing where each goes; the firmware read that would settle it has not been done.

## Boot sequence

| ID | At power-on | What happens | Tag |
|---|---|---|---|
| K1 | nothing held | the output stays muted for a few seconds (a protection circuit), then Play mode with the last patch used | documented |
| K2 | **WRITE + PARAMETER ◄** | `Flash Update`: the unit waits for update files on MIDI IN | documented (both readmes) |
| K3 | **EFFECTS/ENTER** (push the knob) | the version, `VF-1 Ver x.xx`, for about five seconds; then normal start | documented (both readmes); inferred (then normal start) |
| K4 | CATEGORY | recalled by an owner as a cure for a blank screen; unconfirmed, and it didn't help the one who asked | reported ([owners' group thread 1007](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1007/)) |
| K5 | unnamed combinations | Roland support gave one owner button combinations by telephone; they are not recorded | reported ([owners' group thread 126](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/126/)) |

Neither K2 nor K3 is in the owner's manual; both are in Roland's update readmes. No test or diagnostic mode is
described in any document or post found [documented (absence)]. Factory reset is a menu function (UTILITY, FACT
RESET), not a power-on combination [documented].

## Firmware update

### Procedure

| ID | Step | Tag |
|---|---|---|
| P1 | Back up anything to keep with a bulk dump first. Roland Germany's readme says the update initialises the unit; an owner reported that updates left the user patches alone ([owners' group thread 1037](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1037/)). Assume they are lost | documented; reported |
| P2 | A sequencer's MIDI OUT to the VF-1's MIDI IN | documented |
| P3 | Switch on holding WRITE and PARAMETER ◄; the screen shows `Flash Update` | documented |
| P4 | Play the files in number order, one after another | documented |
| P5 | While they arrive the screen shows a digit for each piece (`1` … `E`) and some longer numbers; the MIDI indicator flickers | documented (Roland Germany's readme); reported ([owners' group thread 502](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/502/)) |
| P6 | After the last file: `NOW initializing! TURN OFF, After 40 seconds.` Wait at least 40 seconds, switch off, and on again | documented |
| P7 | Don't switch off while the update runs | documented |
| P8 | Check the version with EFFECTS/ENTER held at power-on (K3) | documented |

An owner updating to 1.12 saw `checksum: 8042` after the fourteenth file, with no error, and the unit worked
[reported ([owners' group thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/))]. That fits the
longer numbers of P5 and a check value per piece (F10) [inferred].

### Failures and recovery

All reported by owners.

| ID | Report | Reported cause or fix | Tag |
|---|---|---|---|
| R1 | 1.12: a checksum error on file 3, then a blank start-up screen | playing the files again with Roland's own SMF player, instead of a sequencer, worked | reported ([thread 125](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/125/), [thread 126](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/126/)) |
| R2 | 1.00 straight to 1.13: a checksum error and a blank screen; afterwards `Flash Update` could no longer be started | Roland US service: a checksum error means a new main board | reported ([thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)) |
| R3 | 1.13 failed for another owner; 1.12 then worked. A third recalled that 1.00 must go to 1.12 before 1.13 (unconfirmed) | | reported ([thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)) |
| R4 | `MIDI FORMAT ERR!` and `Flash Chksum Err` with a FireWire MIDI interface | an uneven data rate overrunning the VF-1's buffer; a slow, old sender worked | reported ([thread 1699](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1699/)) |
| R5 | format and checksum errors from Roland's player on a 64-bit Windows with a USB cable | a SysEx sender playing one file at a time worked | reported ([thread 1121](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1121/)) |
| R6 | a blank unit after a computer crash during editing | re-sending the update files | reported ([thread 221](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/221/)) |

So `Flash Update` survives some failed updates (R1, R6) but not all (R2): the loader, or something it depends on,
may lie in a part an update can damage [inferred]. The reported fixes all slow the sender down or keep the files'
timing (F11) [inferred].

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the loader place each piece by its number (F9) or by its order, and what does it do with a piece out of order? |
| Q2 | What is in flash piece 15, which no update sends? |
| Q3 | Does the loader check the value of F10 for each piece, and is that the `checksum` number on screen? |
| Q4 | Is there a test or diagnostic mode behind other power-on keys (K4, K5)? |
| Q5 | Where are the user patches kept (flash or battery-backed RAM), and does an update clear them (P1)? |


# BOSS VF-1: file and filesystem formats

What user data the VF-1 keeps, as far as it can be seen from outside. The firmware image format is in
[boot-and-firmware.md](boot-and-firmware.md); how a dump travels over MIDI is in
[midi-documented.md](midi-documented.md). This file is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | internal memory, kept through power-off (flash or battery-backed RAM; not known which) | 202 user patches, the UTILITY settings with the PC MAP | SysEx bulk dump and load only; no card, disk or USB | documented; inferred (the medium) |
| S2 | internal, read-only | 202 preset patches (PA, PB) | not readable over MIDI: the address map has no preset area | documented (absence) |
| S3 | the edit buffer | the patch being played or edited | SysEx at `10 00 00` (bulk) and `20 00 00` (write only) | documented |

There is no file on any medium: a stored item exists outside the unit only as the SysEx of a dump, usually kept as a
`.syx` file or a Standard MIDI File by whoever made it. Writing to memory shows `Keep Power ON !` on screen
[documented].

## Formats

All values travel as nibbles: a parameter of size 2 is one byte, size 4 a 16-bit value, high nibble first
([midi-documented.md](midi-documented.md) C9). Offsets below count nibble addresses in 7-bit arithmetic.

### Patch

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | slot | 512 nibble addresses per user patch (`00 04 00`); UA n at `00 00 00` + (n − 1) × `00 04 00`, UB n the same from `04 00 00` | documented; inferred (the stride) |
| R2 | `00 00`–`01 23` | the common area: algorithm, category, a 13-character name with a zero terminator, four Assigns (full table: [midi-documented.md](midi-documented.md), P1–P11) | documented |
| R3 | `01 24`–`02 73` at most | the algorithm's parameters; the layout depends on the algorithm (table A in [midi-documented.md](midi-documented.md)) | documented |
| R4 | to `03 03` | a dumped patch is 388 nibble addresses long, past the last documented parameter; the rest is not decoded | inferred (from a shared patch file and the MI) |

### A patch as SysEx

| ID | Form | Messages | Size | Tag |
|---|---|---|---|---|
| X1 | TEMP dump, 1.12 and later | DT1 `10 00 00` with 164 nibbles (the common area); DT1 `10 00 00` with 244 (common area and the first parameters); DT1 `10 01 74` with 144 (the rest, to `03 03`); the SCR (`60 00 00`, data `00 00`) | 598 bytes | inferred (from a patch file shared in the [owners' group](https://synth-diy.org/yg-archives2/group/BOSSVF1/files), checksums verified); reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| X2 | one patch in a PATCH dump, 1.12 and later | the first three messages of X1, to the patch's own slot | 585 bytes | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| X3 | one patch, 1.10 and earlier | the common area once: messages two and three of X1 | 410 bytes | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| X4 | PATCH dump | all user patches, the edit buffer and two SCRs: 118,781 bytes on 1.12+ (202 × 585 + 585 + 26), 83,256 on 1.10 (202 × 410 + 410 + 26), 82,436 on 1.00 (200 patches) | as stated | reported ([thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/), [thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/)); inferred (1.00) |

The repeat of the common area in X1 and X2 probably sets the algorithm before the parameters that depend on it
arrive [inferred]. A dump from one version may not load as expected into another; no report covers that [inferred].

### UTILITY

| ID | Range | Contents | Tag |
|---|---|---|---|
| U1 | `08 00 00`–`08 01 3B` | tuner, system, user scales, global and MIDI settings | documented |
| U2 | `08 01 3C`–`08 09 3B` | the PC MAP: 128 entries of bank and patch, 8 nibble addresses each | documented |
| U3 | — | the DEV. ID is not in the map, so a UTILITY dump doesn't carry it | documented (absence) |

Field tables: [midi-documented.md](midi-documented.md), T1–T19. Stored user patches and the PC MAP need the PWR
trigger (`70 00 00`) after a bulk write, or they are not kept [documented].


# BOSS VF-1: menu map

Every page group of the front panel, for system versions 1.10 to 1.13 (1.00 lacks the 101st patches and Speaker
Modeling, and 1.12 adds NRM(TAP) to the Assign pages). The rows come from the owner's manual and Roland's update
readmes; **nothing was watched on a unit and no firmware was read.** The map is complete at the level of pages: the
patch-edit row is mapped by kind of page (each Assign, category, name, algorithm display, effect pages, master),
because the manual shows the split of every effect's parameters across screens only by example.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route vf-1 STATE` prints a
route.

## Panel

Six buttons, one knob that turns and pushes, and the input knob whose push is the power switch. Status is on the
LCD; there are no LEDs.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (push the INPUT knob) | on and off | none | documented |
| C2 | INPUT L, INPUT R (the concentric knob, turned) | analogue input levels; not stored | none | documented |
| C3 | UTILITY | opens the row of utility icons from Play mode; from inside a utility function, back to Play mode | none | documented |
| C4 | WRITE | opens the copy / write screen; pressed there, writes. On the PC MAP page, stores the map | none | documented |
| C5 | EXIT | back one level; a cancel | none | documented |
| C6 | CATEGORY | opens Category Search. Held while turning NUMBER/VALUE: fast. Held with WRITE on an effect page: Effect Copy | none | documented |
| C7 | PARAMETER ◄, PARAMETER ► | the next or previous field and page. **SKIP**: hold the one for the way you want and press the other, to jump to the first parameter of the next or previous effect | none | documented |
| C8 | NUMBER/VALUE (turned) | in Play mode the patch (order PA → PB → UA → UB → PA); elsewhere the value or choice under the cursor | a program change, in Play mode only (M8) | documented |
| C9 | EFFECTS/ENTER (the knob, pushed) | in Play mode EFFECTS on or off; elsewhere ENTER; on the algorithm display and effect pages it switches the chosen effect on or off | a CC, through an Assign with target Effects On/Off (M10) | documented |
| C10 | CTL 1, CTL 2 (footswitches on the pedal jack) | what SYSTEM page 3 says: EFFECTS ON/OFF, TUNER, NUMBER DOWN, NUMBER UP or ASSIGNABLE | the same functions by CC through an Assign, where one exists | documented; inferred (remote) |
| C11 | EXP PEDAL | a source for the Assigns (foot volume in many presets) | a CC through an Assign | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: POWER
    off --> version: EFFECTS ENTER held
    off --> flash: WRITE and PARAMETER left held
    version --> play: after 5 s
    flash --> off: switch off after 40 s
    play --> category: CATEGORY
    category --> play_category: ENTER on a patch
    play_category --> play: EXIT
    play --> edit: PARAMETER right
    edit --> play: EXIT from the algorithm display
    edit --> effect_copy: CATEGORY and WRITE
    play --> write: WRITE
    edit --> write: WRITE
    write --> play: WRITE or EXIT
    play --> utility: UTILITY
    utility --> tuner: ENTER
    utility --> system: ENTER
    utility --> global: ENTER
    utility --> reset: ENTER
    utility --> midi: ENTER
    midi --> dumping: ENTER on BULK DUMP
    midi --> receiving: data on BULK LOAD
    reset --> play: ENTER twice
```

## States

The display has a level meter at the left and, at the top, a MIDI indicator and the fields `EFFECTS:` and
`CATEGORY:`. "Set here" gives ranges; on any value page, holding CATEGORY while turning goes faster.

### Play, power-on and update

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank and number (PA, PB, UA, UB; underlined when edited and not stored), the patch name, the algorithm name, the category icon, `EFFECTS: On` or `OFF`, `CATEGORY: OFF` | (home) | the patch (turn); EFFECTS on or off (push). Patch changes from the panel, the footswitches and MIDI work only here | documented |
| S2 | `play-category` | as `play`, with `CATEGORY: On` and the category's icon | CATEGORY, EFFECTS/ENTER, EFFECTS/ENTER | turning steps only through that category's patches | documented |
| S3 | `version` | `VF-1 Ver x.xx` | power-on: EFFECTS/ENTER | nothing; about five seconds | documented |
| S4 | `flash.update` | `Flash Update` | power-on: WRITE+PARAMETER ◄ | nothing: it waits for the update files on MIDI IN | documented |
| S5 | `flash.receiving` | a digit for each piece (`1` … `E`) and longer numbers; the MIDI indicator flickers | power-on: WRITE+PARAMETER ◄, send the first update file | nothing | documented (Roland Germany's readme); reported |
| S6 | `flash.done` | `NOW initializing! TURN OFF, After 40 seconds.` | power-on: WRITE+PARAMETER ◄, send the first update file, send the other update files | nothing: wait 40 s and switch off | documented |

### Category Search

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S7 | `category.list` | eighteen categories on three screens of six, a marker at the right edge | CATEGORY | the category: E.GUITAR, A.GUITAR, BASS, KEYBOARD, VOCAL, GROOVE, REVERB, RSS, STUDIO, MASTER, OTHERS1–3, ALL, PRESET-A, PRESET-B, USER-A, USER-B; PARAMETER changes the screen | documented |
| S8 | `category.patches` | the patches of that category, with `SELECT: PUSH(ENT)` | CATEGORY, EFFECTS/ENTER | the patch | documented |

### Patch edit row

The pages form one row, left to right: Assign 1–4, category, name, algorithm display, the effect pages, master.
PARAMETER ◄ and ► step through the fields of a page and then on to the next page; EXIT from any page returns to the
algorithm display, and EXIT there to Play mode with the edits kept. Every change is to the edit buffer until it is
written.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S9 | `edit.assign-1` | Assign 1 on four screens: on/off and TARGET; TARGET MIN and MAX; SOURCE TYPE and MODE; SOURCE MIN and MAX | PARAMETER ►, PARAMETER ◄ to page | target (per algorithm), its range, source (EXP pedal, CONTROL 1/2, MIDI CC 1–31 and 64–95), mode (NORMAL, TOGGLE; NRM(TAP) from 1.12), source range. A push on any field switches the Assign on or off | documented; reported (NRM(TAP)) |
| S10 | `edit.assign-2` | Assign 2, the same four screens | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S11 | `edit.assign-3` | Assign 3 | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S12 | `edit.assign-4` | Assign 4 | PARAMETER ►, PARAMETER ◄ to page | as S9 | documented |
| S13 | `edit.category` | the patch's category | PARAMETER ►, PARAMETER ◄ x2 | E.GUITAR … OTHERS3 (not ALL, the bank groups or the presets) | documented |
| S14 | `edit.name` | the name, 13 characters, with a cursor | PARAMETER ►, PARAMETER ◄ | PARAMETER moves the cursor, turning changes the character, a push changes its kind (capitals, small letters, digits and signs, space) | documented |
| S15 | `edit.algorithm` | the algorithm's blocks in signal order, ending in MASTER; the chosen block highlighted; off blocks marked | PARAMETER ► | which block (turn); that block on or off (push; some blocks can't be switched) | documented |
| S16 | `edit.effect` | the pages of each block in turn. The first page of a block has its on/off and, where the block has them, SELECT (its type) and a list of ready settings past ON; MOD, SFX and PREAMP/speaker-simulator blocks of GUITAR MULTI 1, 2 and BASS MULTI have a POSITION page | PARAMETER ►, PARAMETER ► | the parameters; a push switches the block on or off; POSITION moves the block in the chain (never after MASTER); a new SELECT resets that block's parameters | documented |
| S17 | `edit.master` | MASTER LEVEL 0–100, MASTER BPM (40–250, MIDI, GLOBAL) where the algorithm has tempo-synced parameters, FOOT LEVEL; the meter shows the final output | PARAMETER ►, PARAMETER ► to page | those | documented |
| S18 | `effect-copy` | the source patch for the effect on this page (patches with the same algorithm only) | PARAMETER ►, PARAMETER ►, CATEGORY+WRITE | the source patch | documented |
| S19 | `write` | `WRITE TO EXECUTE`, the destination number and its name | WRITE | the destination: user banks only (UA, UB); the current patch by default when editing | documented |

### Utility

UTILITY opens a row of five icons; turning chooses one, a push opens it. Inside, PARAMETER moves the cursor across the
fields and on to the next page; EXIT returns to the icon row, UTILITY to Play mode.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S20 | `utility` | five icons: TUNER, SYSTEM, GLOBAL, FACT RESET, MIDI | UTILITY | which icon | documented |
| S21 | `tuner` | the note name and a ±50-cent guide; PITCH and LEVEL | UTILITY, EFFECTS/ENTER | PITCH 435–445 Hz, LEVEL MUTE or 1–100 (output while tuning) | documented |
| S22 | `system.page-1` | CONTRAST, ASSIGN HOLD, EFFECTS OFF MD | UTILITY, EFFECTS/ENTER | 1–16; OFF, ON; DIRECT or MUTE (what EFFECTS off does) | documented |
| S23 | `system.page-2` | NUMBER U/D MIN, MAX | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | the range of patches the footswitches step through (they wrap at the ends) | documented |
| S24 | `system.page-3` | CONTROL1, CONTROL2 | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | EFFECTS ON/OFF, TUNER, NUMBER DOWN, NUMBER UP, ASSIGNABLE | documented |
| S25 | `system.page-4` | USER SCALE: USER#, KEY, INPUT, OUTPUT | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | five user scales for the harmonist | documented |
| S26 | `global.page-1` | OUT LEVEL, OUTPUT SELECT | UTILITY, EFFECTS/ENTER | 0–200 %; guitar amp (combo, stack), power amp (combo, stack), line | documented |
| S27 | `global.page-2` | NS THRESHOLD, GLOBAL BPM | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | −20 to +20 dB; 40–250 or MIDI | documented |
| S28 | `global.page-3` | REVERB LEVEL, DIRECT MIX | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | 0–200 %; OFF, PATCH | documented |
| S29 | `reset.select` | `SELECT TYPE`, `[ENTER] TO EXECUTE` | UTILITY, EFFECTS/ENTER | ALL, UTILITY or PATCH (the user banks) | documented |
| S30 | `reset.confirm` | `Are you sure?` | UTILITY, EFFECTS/ENTER, EFFECTS/ENTER | nothing: ENTER resets, EXIT stops | documented |
| S31 | `midi.channel` | CH, OMNI MODE, DEV. ID | UTILITY, EFFECTS/ENTER | 1–16 (default 1); OFF, ON (default ON); 1–32 (default 1) | documented |
| S32 | `midi.pc-map` | `PC#n:` and a bank and patch, three rows at a time | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | for each incoming program 1–128, the patch; **kept only if WRITE is pressed here** | documented |
| S33 | `midi.bulk-dump` | `SELECT TYPE` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | ALL, UTILITY, PATCH, TEMP | documented |
| S34 | `midi.bulk-load` | `NOW WAITING...` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page | nothing. Bulk data and data requests are taken only here | documented |
| S35 | `dumping` | `Bulk Dump...`, then `Complete!` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page, EFFECTS/ENTER | nothing; the panel is ignored | documented |
| S36 | `receiving` | `NOW RECEIVING...`, then `Complete !` | UTILITY, EFFECTS/ENTER, PARAMETER ► to page, a bulk dump arrives | nothing; the panel is ignored | documented |

### Messages

| ID | Text | When | Tag |
|---|---|---|---|
| E1 | `Keep Power ON !` | while writing to memory | documented |
| E2 | `Complete !` | after a write, copy, reset, dump or load | documented |
| E3 | `MIDI FORMAT ERR!` | a malformed SysEx | documented |
| E4 | `CHECK SUM ERROR!` | a SysEx with a wrong checksum | documented |
| E5 | `MIDI RXBUF ERR!` | the receive buffer overran | documented |
| E6 | `MIDI RX ERROR!` | a receive error, or the cable pulled | documented |
| E7 | `Flash Chksum Err` | seen in failed updates | reported ([owners' group thread 1699](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1699/)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `play` | the last patch used; muted for a few seconds | none | documented |
| M2 | `off` | power-on: EFFECTS/ENTER | `version` | | none | documented |
| M3 | `version` | wait | `play` | after about five seconds | none | documented; inferred (then Play mode) |
| M4 | `off` | power-on: WRITE+PARAMETER ◄ | `flash.update` | | none | documented |
| M5 | `flash.update` | send the first update file | `flash.receiving` | | the update's DT1 messages, `F0 41 00 00 23 12 10 …` | documented; code (the messages) |
| M6 | `flash.receiving` | send the other update files | `flash.done` | all of them, in number order | the same | documented |
| M7 | `flash.done` | wait 40 s then POWER | `off` | | none | documented |
| M8 | `play` | NUMBER/VALUE | same | the next or previous patch; edits are dropped | a program change on the unit's channel, through the PC MAP: `Cn pp` | documented |
| M9 | `play-category` | NUMBER/VALUE | same | the next or previous patch of the category | a program change, as M8 | documented; inferred (remote) |
| M10 | `play`, `play-category` | EFFECTS/ENTER | same | EFFECTS on or off | a CC, through an Assign with target Effects On/Off: `Bn cc vv` | documented |
| M11 | `play`, `play-category` | CATEGORY | `category.list` | | none | documented |
| M12 | `category.list` | EFFECTS/ENTER | `category.patches` | | none | documented |
| M13 | `category.list` | EXIT | `play` | | none | documented |
| M14 | `category.patches` | EXIT | `category.list` | | none | documented |
| M15 | `category.patches` | EFFECTS/ENTER | `play-category` | a category other than ALL; the chosen patch is loaded | none | documented |
| M16 | `category.patches` | EFFECTS/ENTER | `play` | ALL; the chosen patch is loaded | none | documented |
| M17 | `play-category` | EXIT | `play` | | none | documented |
| M18 | `play`, `play-category` | PARAMETER ► | `edit.algorithm` | | none | documented |
| M19 | `edit.*` | PARAMETER ► | next | on a page with several fields the cursor crosses them first; from the algorithm display, to the highlighted block's first page | none | documented |
| M20 | `edit.*` | PARAMETER ◄ | prev | as M19 | none | documented |
| M21 | `edit.assign-1`, `edit.assign-2`, `edit.assign-3`, `edit.assign-4`, `edit.category`, `edit.name`, `edit.effect`, `edit.master` | EXIT | `edit.algorithm` | | none | documented |
| M22 | `edit.algorithm` | EXIT | `play` | the edits are kept in the edit buffer; the number shows underlined | none | documented |
| M23 | `edit.algorithm` | NUMBER/VALUE | same | highlights another block | none | documented |
| M24 | `edit.algorithm`, `edit.effect` | EFFECTS/ENTER | same | the block on or off | none | documented |
| M25 | `edit.effect` | PARAMETER ►+PARAMETER ◄ | same | SKIP: the first parameter of the next block | none | documented |
| M26 | `edit.effect` | PARAMETER ◄+PARAMETER ► | same | SKIP: the first parameter of the previous block | none | documented |
| M27 | `edit.effect` | CATEGORY+WRITE | `effect-copy` | | none | documented |
| M28 | `effect-copy` | WRITE | `edit.effect` | copies the chosen patch's settings of this effect into the edit buffer, and returns to the page | none | documented |
| M29 | `effect-copy` | EXIT | `edit.effect` | cancels | none | inferred |
| M30 | `play`, `play-category` | WRITE | `write` | the patch is not edited: copying it | none | documented |
| M31 | `edit.*` | WRITE | `write` | writing the edits | none | documented |
| M32 | `write` | WRITE | `play` | writes to the destination | none | documented |
| M33 | `write` | EXIT | `play` | cancels; edits stay in the edit buffer | none | documented; inferred (edits stay) |
| M34 | `play`, `play-category` | UTILITY | `utility` | | none | documented |
| M35 | `utility` | UTILITY | `play` | | none | documented |
| M36 | `utility` | EXIT | `play` | | none | documented |
| M37 | `utility` | NUMBER/VALUE | same | chooses an icon | none | documented |
| M38 | `utility` | EFFECTS/ENTER | `tuner` | TUNER chosen | none | documented |
| M39 | `utility` | EFFECTS/ENTER | `system.page-1` | SYSTEM chosen | none | documented |
| M40 | `utility` | EFFECTS/ENTER | `global.page-1` | GLOBAL chosen | none | documented |
| M41 | `utility` | EFFECTS/ENTER | `reset.select` | FACT RESET chosen | none | documented |
| M42 | `utility` | EFFECTS/ENTER | `midi.channel` | MIDI chosen | none | documented |
| M43 | `system.*`, `global.*`, `midi.*` | PARAMETER ► | next | the cursor crosses the page's fields first | none | documented |
| M44 | `system.*`, `global.*`, `midi.*` | PARAMETER ◄ | prev | as M43 | none | documented |
| M45 | `tuner`, `system.*`, `global.*`, `reset.select`, `midi.*` | EXIT | `utility` | | none | documented |
| M46 | `tuner`, `system.*`, `global.*`, `reset.select`, `midi.*` | UTILITY | `play` | | none | documented |
| M47 | `reset.select` | EFFECTS/ENTER | `reset.confirm` | | none | documented |
| M48 | `reset.confirm` | EFFECTS/ENTER | `play` | resets what was chosen, then `Complete !` | none | documented |
| M49 | `reset.confirm` | EXIT | `reset.select` | stops without resetting | none | documented; inferred (where it returns) |
| M50 | `midi.pc-map` | WRITE | same | stores the map | none | documented |
| M51 | `midi.bulk-dump` | EFFECTS/ENTER | `dumping` | sends the chosen type | none | documented |
| M52 | `dumping` | wait | `midi.bulk-dump` | when it has sent everything | none | documented |
| M53 | `midi.bulk-load` | a bulk dump arrives | `receiving` | SysEx with the unit's device ID | `F0 41 dd 00 23 12 aa bb cc … sum F7` | documented |
| M54 | `receiving` | wait | `midi.bulk-load` | when the data stops | none | documented |
| M55 | `play`, `play-category` | CTL 1 | `tuner` | CONTROL1 set to TUNER (CTL 2 likewise) | a CC, through an Assign with target Tuner On/Off | documented; inferred (that this page shows) |
| M56 | `tuner` | CTL 1 | `play` | as M55 | as M55 | documented; inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Choose a patch | `play` | turn; or a program change, or the footswitches set to NUMBER UP / DOWN | documented |
| T2 | Choose within one kind of patch | `category.list` | turn to the category, push, turn to the patch, push | documented |
| T3 | Bypass or mute | `play` | push the knob; SYSTEM page 1 decides which (EFFECTS OFF MD) | documented |
| T4 | Tune | `tuner` | play one string; LEVEL sets what you hear meanwhile | documented |
| T5 | Switch one effect on or off | `edit.algorithm` | turn to the block, push | documented |
| T6 | Edit a parameter | `edit.effect` | PARAMETER to it, turn | documented |
| T7 | Use a ready setting of an effect | `edit.effect` | on the block's first page, turn past ON | documented |
| T8 | Move a block in the chain | `edit.effect` | GUITAR MULTI 1, 2 or BASS MULTI only: PARAMETER ► to POSITION, turn | documented |
| T9 | Name a patch | `edit.name` | then store it (T12) | documented |
| T10 | Give a patch a category | `edit.category` | then store it | documented |
| T11 | Control a parameter from a pedal or a MIDI CC | `edit.assign-1` | switch it on, choose the target and its range, the source and its range | documented |
| T12 | Store the edits | `write` | turn to a user patch (or keep the current one), WRITE | documented |
| T13 | Copy a patch | `write` | from Play mode with the patch unedited: turn to a user patch, WRITE | documented |
| T14 | Copy one effect's settings from another patch | `effect-copy` | turn to the source (same algorithm only), WRITE | documented |
| T15 | Drop the edits | `play` | choose another patch | documented |
| T16 | Use another algorithm | `write` | not possible on a patch: copy one that uses that algorithm (the preset list in the manual says which) and edit the copy | documented |
| T17 | Set the MIDI channel, omni or device ID | `midi.channel` | turn | documented |
| T18 | Choose which patch each program change loads | `midi.pc-map` | PARAMETER to PC#, turn; PARAMETER to the patch, turn; WRITE | documented |
| T19 | Back up everything | `midi.bulk-dump` | ALL, push; record the SysEx | documented |
| T20 | Restore a backup | `midi.bulk-load` | send it with the same DEV. ID it was made with | documented |
| T21 | Let an editor read or write patches | `midi.bulk-load` | stay here: requests are answered and user patches are taken only on this page | documented |
| T22 | Footswitch functions | `system.page-3` | CONTROL1, CONTROL2 | documented |
| T23 | Match the output to an amp or a line input | `global.page-1` | OUTPUT SELECT | documented |
| T24 | Back to factory settings | `reset.select` | ALL, UTILITY or PATCH, push, push | documented |
| T25 | Read the system version | `version` | switch on holding the knob in | documented |
| T26 | Update the system | `flash.update` | send the update files in order (see [boot-and-firmware.md](boot-and-firmware.md)) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M32 | the destination user patch is overwritten at once; nothing asks. Don't switch off while `Keep Power ON !` shows | documented |
| H2 | M48 | ALL: every setting and user patch back to the factory; UTILITY: the settings only; PATCH: the user banks. There is a question first (`reset.confirm`), and no undo | documented |
| H3 | `midi.bulk-load` | anything that arrives with the unit's device ID is taken: the edit buffer is replaced at once, and user patches and the PC MAP once a write request (PWR) follows; a dump usually carries one. Nothing asks | documented; inferred (a dump carries the PWR) |
| H4 | `receiving` | as H3; the panel is ignored until the data stops | documented |
| H5 | `flash.*` | the update rewrites the system. Switched off midway or fed a bad file, the unit may not start again, and owners report that it can then need a new main board ([owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)). Roland Germany's readme says the update initialises the unit | documented; reported |
| H6 | M8, M9 | a new patch drops unstored edits without a question; a program change or a footswitch does the same | documented |
| H7 | M50 | replaces the stored PC MAP | documented |

## Remote navigation

**No.** No message is documented that presses a button or reads the display, and the firmware has not been read to
look for one [documented (absence)]. What MIDI can do without a hand on the panel:

| ID | What | Message | Tag |
|---|---|---|---|
| N1 | Press a button | **none known** | documented (absence) |
| N2 | Read the display or the page | **none known** | documented (absence) |
| N3 | Load a patch | a program change, through the PC MAP or after a bank select; only in Play mode | documented |
| N4 | Switch the tuner or the effects, or move a parameter | a CC, only through an Assign of the current patch set up for it | documented |
| N5 | Set any parameter | a DT1 to the UTILITY area or the edit buffer, on any page; the edit buffer needs an SCR after a bulk write | documented |
| N6 | Is it on the BULK LOAD page? | send an RQ1 (for example 4 nibbles of `08 00 00`): an answer means yes, since requests are answered only there | documented; inferred (as a test) |

Lost, a hand gets back: EXIT once or twice, or UTILITY from a utility page, returns to Play mode, the only state in
which patch changes work [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing on this page has been watched on a unit: screens, order and wording all come from the manual. |
| Q2 | How each effect's parameters are split across screens; the manual shows examples only. |
| Q3 | Which icon is chosen when UTILITY opens the row, and does the row wrap? |
| Q4 | Do UTILITY, CATEGORY and WRITE work from the edit pages and from `play-category` as from `play`? Only the documented starts are mapped. |
| Q5 | The manual's Assign steps say to press PARAMETER ◄ in Play mode; its overview starts the row at the algorithm display. Does PARAMETER ◄ in Play mode do anything? |
| Q6 | Is Assign 1 at the left end of the row, as assumed here? |
| Q7 | Does the tuner switched by a footswitch or a CC show the same page as the one from UTILITY? |
| Q8 | Where does EXIT on `reset.confirm` return to? |


# BOSS VF-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | VF-1 Owner's Manual (image scan, 146 pp; the Speaker Modeling leaflet and the preset list at the back) | its MIDI chart is version 1.00, 31 Aug 1999 | Roland's file: https://static.roland.com/assets/media/pdf/VF-1_OM.pdf (listed on [BOSS's VF-1 support page](https://www.boss.info/us/support/by_product/vf-1/owners_manuals/)) | the panel, every page and menu, the MIDI chart, channel, omni, device ID, PC map, bulk dump and load, factory reset, specifications |
| D2 | VF-1 MIDI Implementation (56 pp) | version 1.10, 17 Apr 2000 | Roland's file: https://static.roland.com/assets/media/pdf/VF-1_MI.pdf | the SysEx conventions, the address map and every parameter and lookup table |
| D3 | VF-1 TurboStart (one page, Roland Corporation U.S.) | PDF of Dec 1999 | Roland's file: https://static.roland.com/assets/media/pdf/vf1ts_turbo.pdf | the quick reference; the algorithm count it gives |
| D4 | Roland Corporation U.S. readme for the SMF update | (c) 2000; a (c) 2001 copy has the same text | the owners' group archive: https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/1_Updates/5_Readme.txt | the update procedure, `Flash Update` and the version check at power-on, the file count |
| D5 | Roland Germany readme for the 1.13 update (German), in the 1.13 package | undated | not online; read beside the files of the archived package (B1–B15) | the update procedure, the file count, the screen during the update, that the update initialises the unit |
| D6 | [BOSS VF-1 product page](https://www.boss.info/us/products/vf-1/) | current | boss.info | specifications, processing word length |
| D7 | [BOSS VF-1 updates and drivers page](https://www.boss.info/us/support/by_product/vf-1/updates_drivers/) | checked 18 Dec 2026 | boss.info | that no update is offered today |
| D8 | [Sound On Sound review of the VF-1](https://www.soundonsound.com/reviews/boss-vf1) | Dec 2000 | soundonsound.com | the panel and display in use |
| D9 | [Ryan's VF-1 Editor Manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf) (27 pp) | v0.10.3, Sep 2011 | the owners' group archive | dump sizes and when the unit takes requests and writes |
| D10 | [BOSS VF-1 owners' group](https://synth-diy.org/yg-archives2/group/BOSSVF1/) (a Yahoo group, 2001–2019, archived by synth-diy.org) | archive index of 28 Apr 2026 | synth-diy.org | every *reported* fact, each linked to its thread where it is used |

## Firmware builds read

The fifteen files of the **1.13** update, from an archived copy of Roland Germany's 1.13 package, shared in a firmware
archive. Roland issued them, but no Roland download page for them survives, so no link is given; the hashes are
here so you can check a copy you obtain yourself. Only their container format was read (no disassembly). There is no
`vf1-15.mid` (see [boot-and-firmware.md](boot-and-firmware.md)). The 1.10 and 1.12 sets were not read.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.13, `vf1-01.mid` | 138,828 bytes | `7b915faca2dbf92110735490fbb31aa2c4e2086239f8a078d6a4f896fe3da5d4` | as above |
| B2 | 1.13, `vf1-02.mid` | 138,828 bytes | `3f1a5f40d59c08a05fda7551ff85606424ce4e52ef56bb1afedd2c9cd29fb225` | as above |
| B3 | 1.13, `vf1-03.mid` | 138,828 bytes | `8ce646e74d38d1fdd28e1ef21f1f6ca98142bec5d3ee356a836b01b7ec16577e` | as above |
| B4 | 1.13, `vf1-04.mid` | 138,828 bytes | `a53ef5c7d5b3a8bd61f4c322284e5b917284382e8273d8488fd1aa38d69ad71c` | as above |
| B5 | 1.13, `vf1-05.mid` | 138,828 bytes | `f3880e78563577b7287595967e3fd7fbe6def5c98aab77221e715f8100f04afb` | as above |
| B6 | 1.13, `vf1-06.mid` | 138,828 bytes | `69f7a416ed83e52dc7450480d0fc98801f61835a0c3aeaa16be2d7ac610b6c09` | as above |
| B7 | 1.13, `vf1-07.mid` | 138,828 bytes | `71df8b526e7ba1f057367debd0634044469ef339ef4fded78abd121cb2cc49cd` | as above |
| B8 | 1.13, `vf1-08.mid` | 138,828 bytes | `a762d79886fdbac4245121124937febff86fe4d136456e282792ad45af9f951c` | as above |
| B9 | 1.13, `vf1-09.mid` | 138,828 bytes | `f2b3a9725932d0c431106c0422e0f5d65caec7fd5ab02e5bf6862f7690221e66` | as above |
| B10 | 1.13, `vf1-10.mid` | 138,828 bytes | `bee5a85afd1bd2324a6345b03163e80704dc16e8a86a341cc11643d820986b03` | as above |
| B11 | 1.13, `vf1-11.mid` | 138,828 bytes | `9e7b49331284471a7b6b44ca9de0d817996c2f163723ee818fc965294fa44eda` | as above |
| B12 | 1.13, `vf1-12.mid` | 138,828 bytes | `74579d9e44ef299ba4d3099c2901ae6516f91a228556eef148d1549f6de020bd` | as above |
| B13 | 1.13, `vf1-13.mid` | 138,828 bytes | `1b846bf0a33766285733ea03c9b46141e22f03374b341fa177e0ce0c0d19633b` | as above |
| B14 | 1.13, `vf1-14.mid` | 138,828 bytes | `6c8b3944dee23bdca1ab28494a649f56b8d2e6eb8a5017353cb4418b33b783c9` | as above |
| B15 | 1.13, `vf1-16.mid` | 138,828 bytes | `4ffaf81fe02c48a41a3aeed9b1684de72f8a5b5d597dfbfb6a653a2c6f9241f1` | as above |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small Standard MIDI File and SysEx reader (Python, standard library) | splitting the update files into messages, checking every checksum, decoding the nibbles and recomputing the check values; parsing a shared patch file |
| T2 | `pdftotext` and tesseract OCR | text of the MIDI Implementation and of the scanned owner's manual (checked against the page images where it mattered) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| R1 | [Ryan's VF-1 Editor](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf) (Windows, 2010–2011, versions 0.8–0.11; the link is its manual) | live editing of every algorithm by SysEx, patch requests, a 202-patch librarian; written for system 1.12. No source code published |
| R2 | [Emagic SoundDiver adaptations for the VF-1](https://synth-diy.org/yg-archives2/group/BOSSVF1/files) (versions 1.2 and 1.5, by owners' group members) | editor and librarian profiles for SoundDiver; 1.5 adds KEYBOARD MULTI |
| R3 | [Cakewalk instrument definition for the VF-1](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/16_VF1_Cakewalk.zip) (2002) | patch names by program change, for the factory PC MAP |
| R4 | [VF1Edit and a Japanese VF-1 editor](https://synth-diy.org/yg-archives2/group/BOSSVF1/files) (2001 and later) | basic patch editors, Windows only |

No public source code for the VF-1 was found: a search of GitHub repositories and code for the VF-1's name and SysEx
found nothing (18 Dec 2026). No earlier write-up of the update file format or of the power-on keys beyond Roland's
own readme was found.
