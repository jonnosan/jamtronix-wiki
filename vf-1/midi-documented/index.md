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

Details in [sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md).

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
| M1 | Program change `Cn pp` | selects a patch through the **PC MAP**: 128 entries, each a bank (PA, PB, UA, UB) and a patch 1–101. The factory map sends program 1–100 to UA1–UA100 and 101–128 to UB1–UB28. Works only in Play mode (see [menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md)) | D1, D2 | documented |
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
| M8 | SOURCE MODE | `00` NORMAL, `01` TOGGLE. From 1.12 the panel offers a third mode, NRM(TAP), a tap tempo; its value is not documented (see [midi-undocumented.md](https://wiki.jamtronix.com/vf-1/midi-undocumented/index.md)) | documented; reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)) |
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
| B8 | Patch stride | `00 04 00` (512 nibble addresses) per user patch: patch n of a bank (n from 0) at the bank base + n × `00 04 00` in 7-bit arithmetic | — | inferred (from B1, B2) |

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
[file-formats.md](https://wiki.jamtronix.com/vf-1/file-formats/index.md)).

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
| K3 | What a dump holds | DT1 messages to the addresses of B1–B7, with the SCR and PWR triggers; the sizes differ by version (see [file-formats.md](https://wiki.jamtronix.com/vf-1/file-formats/index.md)) | documented; reported |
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
