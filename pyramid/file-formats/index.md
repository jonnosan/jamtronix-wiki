# Squarp Pyramid: file and filesystem formats

## Storage

An SD card (FAT32), in folders that a computer can read and write. The unit's own flash holds only the SETTINGS and the
track defaults, not projects. [documented; code]

| ID | Path | Contents | Tag |
|---|---|---|---|
| S1 | `PYRA_<name>/core.pyr` | the project: settings, tracks, effects, sequences, chain. Text | documented (its role); code and measured 29 Nov–5 Dec 2026 (its format) |
| S2 | `PYRA_<name>/trackNN.mid` | a track's notes, CCs and program changes, 01 to 64, only for tracks that have any | documented; measured 5 Dec 2026 |
| S3 | `PYRA_<name>/FX_trackNN.pyr` | effect automation, text | documented (its role); code (its format) |
| S4 | `PYRA_<name>/CC_trackNN.mid` | CC automation from older versions: 4.03 reads it if it is there and never writes it | documented (the v3.2 guide); code |
| S5 | `BACKUP/PYRA_<name>/` | the copy made when a project is saved over. The LOAD list doesn't show it | documented |
| S6 | `autoload.pyr` | the name of the project to load at start-up, a full stop and a line feed. Written on saving only if AUTOLOAD is set to the last project | code |
| S7 | `<name>.txt` in the card's root | instrument definitions: names for a channel's CCs and notes | documented |
| S8 | `PyraOs.bin` | a firmware update ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md)) | documented |

Tracks 01–16 are bank A, 17–32 B, 33–48 C and 49–64 D. [documented]

## Formats

### `core.pyr`

ASCII text, one `KEY:VALUE` per line, line feeds only. It starts with `PYRAMID CORE FILE` and `VERSION:43`, where `43` is
PyraOS 4.03 (the save routine writes its own version number, 4 and 3). Then, in this order: [code `0x0807E178`; measured 29 Nov–5 Dec 2026]

All rows: code (the save routine at 0x0807E178); measured 29 Nov–5 Dec 2026 (saved projects), unless a row says otherwise.

| ID | Section | Lines | What |
|---|---|---|---|
| C1 | `---- CORE DATA ----` | 81, always | project state, then a copy of the SETTINGS menu |
| C2 | `---- TRACK01 ----` to `TRACK64` | varies | one section per track |
| C3 | `----- ASSIGN PER PROJECT -----` | varies | what the encoders and other controls are assigned to |
| C4 | `----- ASSIGN PER TRACK -----` | varies | the same, per track: 14 places for each of 64 tracks |
| C5 | `---- CUSTOM CHORDS ----` | one per chord note in use | `CUST>` lines |
| C6 | `---- CREATED SEQ ----` | 4 | which sequences exist |
| C7 | `----- SEQ01 -----` to `SEQ32` | 4 each | mutes |
| C8 | `---- SEQ CHAIN ----` | 2 per step | the chain |

**A key that isn't there means its default**: 4.03 writes most track keys only when they differ from it. In the ten or so projects at hand that
4.03 saved, CORE DATA held exactly the 81 keys below. [code]

#### CORE DATA

In the order written: [code]

`Mode`, `Seq_Mode`, `Track`, `Sequence`, `BPM`, `SWING`, `SCALE`, `SCALE_KEY`, `QUANTIZE`, `CHANCE`, `PROBA`, `Octave`,
`Base_Tonality`, `Tonality`, `Complexity`, `Maj_Min`, `Pyramid_Channel_In`, `Ignore_CC`, `Ignore_RT`, `Ignore_SYNC`,
`Ignore_Pitch`, `Ignore_Aftertouch`, `Ignore_PC`, `Assign_Note_In`, `Note_Transpose`, `Omni_Mode`, `Midi_Loop_Mode`,
`Midi_A_mode`, `Midi_B_mode`, `Anti_echo`, `Send_SYNC_A`, `Send_SYNC_B`, `Send_SYNC_USB`, `Send_RT_A`, `Send_RT_B`,
`Send_RT_USB`, `Pyramid_Channel_Out`, `Clock_Stop`, `Din_Sync_Type`, `Din_Sync_Stop`, `Mode_Analog_In`, `CV_In_Type`,
`Note_CV_In`, `CV_Out_Type`, `Note_CV_Out`, `CV_enveloppe_type`, `Gate_out_level`, `CV_in_tuning`, `CV_out_tuning`,
`Mode_Pedal_1`, `Mode_Pedal_2`, `Doubletap`, `Countdown`, `Metronome`, `Metro_note`, `Step_edit`, `CC_Autorec`, `Play_Pad`,
`Default_Track_Run`, `Settings_Zoom`, `Settings_Length`, `Settings_TSL`, `Settings_TSR`, `Settings_Perform`,
`Settings_Assign`, `Touchpad_Smartpads`, `Touchpad`, `Touchpad_Relatch`, `USB`, `Inst_Mute`, `Inst_Pattern`, `Step_Learn`,
`Live_Looper`, `Filter_Sysex`, `Startup_Play`, `Default_Polyrhy`, `Ignore_USB_SYNC`, `Seq_Autoset_Pattern`,
`CV_Active_Track`, `Assign_Track`, `Analog_Sync`.

Values that have been worked out:

| ID | Key | Value | Tag |
|---|---|---|---|
| D1 | `BPM` | tempo × 10 | measured 5 Dec 2026 |
| D2 | `Track`, `Sequence` | the selected track and sequence, from 1 | measured 5 Dec 2026 (`Track`); inferred |
| D3 | `Mode` | the open mode; 0 is LIVE. Loading the project opens that mode | code |
| D4 | `Midi_A_mode` | 0 out, 1 thru, 2 out + thru, 3 off, 4 to 8 TURBO x2, x4, x5, x6.7, x8 | code |
| D5 | `Filter_Sysex` | TRANSMIT SYSEX: 0 off, 1 MIDI A, 2 MIDI B, 3 both | code |
| D6 | `Pyramid_Channel_In` | the PYRAMiDi channel, from 0; 16 is off | code |
| D7 | `Omni_Mode` | 0 the current track, 1–4 a bank (channel n plays its track n), 5–20 only channel 1–16 | code |
| D8 | `Ignore_…` | 1 means that kind of message is filtered; `RT` is Start/Stop and `SYNC` is clock | code |

#### Tracks

Each key starts `TR>nn_`, nn = 01 to 64.

| ID | Key | Value | Written | Tag |
|---|---|---|---|---|
| K1 | `Pattern` | 1 if patterns (PTRN) are on | always | measured 5 Dec 2026 |
| K2 | `Zoom` | zoom × 100 | always | code; inferred (the unit) |
| K3 | `Live_Mode`, `Step_Mode` | the page chosen in LIVE and STEP mode; `Step_Mode:4` is CC MESSAGES | if not 0 | code; inferred |
| K4 | `Channel` | MIDI channel from 0 | if below 17 | code; measured 5 Dec 2026 |
| K5 | `Track_ID` | a track number | if it isn't nn | code |
| K6 | `Name` | the track's name | if it has one | measured 5 Dec 2026 |
| K7 | `Midi_Output` | 1 = MIDI A, 2 = MIDI B, 3 = USB. 13 has been seen, on a track with two outputs; the other values aren't worked out | if below 14 | measured 5 Dec 2026 (A, B) and 25 Dec 2026 (USB); code (when written) |
| K8 | `Step_CC`, `Step_Velocity` | the item and velocity last used in STEP mode | if not 1, not 100 | code |
| K9 | `Euclid_Enable`, `Euclid_Gate` | Euclid mode | if not 0, not 5 | code |
| K10 | `Scale`, `NR_Gate`, `Chord`, `Hold` | LIVE mode settings | if not 0, 5, 1, 0 | code (`Hold`: inferred) |
| K11 | `DefaultPC`, `DefaultMSB`, `DefaultLSB` | the track's program and bank, as MIDI value + 1 | if set | measured 7 Dec 2026 (PC, LSB) |
| K12 | `Transpose` | the track's transpose setting | if not 0 | code |
| K13 | `PATIDss` | the pattern, from 1, that sequence ss plays. Without it the track keeps the pattern it is on | if set | measured 5 Dec 2026 |
| K14 | `PATtrigpp` to `PATloo2pp` | one block per pattern, below | always | code |
| K15 | `Pattern_ID` | the current pattern, from 0 | if PTRN is on | measured 5 Dec 2026 |
| K16 | `FXn`, `FXn_P01` to `P05` | effect slot n (1 to 5): its type and parameters. `P06` too, for effect type 4 only | if the slot is used | code |
| K17 | `HOLD`, `LEARN` | lists of notes, each note × 256 + velocity | if there are any | code; inferred |

The pattern block, for pattern pp (01 to 32):

| ID | Key | Value | Tag |
|---|---|---|---|
| P1 | `PATtrigpp` | run mode: 0 free, 1 relatch; 2 is probably trig | measured 5 Dec 2026 (0, 1); inferred |
| P2 | `PATonofpp` | not known; it isn't the PTRN switch | measured 5 Dec 2026 |
| P3 | `PATlengpp` | length in beats (4 = one bar of 4/4) | measured 5 Dec 2026 |
| P4 | `PATsiglpp`, `PATsigrpp` | time signature, upper and lower number | inferred |
| P5 | `PATnotepp`, `PATfillpp`, `PATsteppp`, `PATpattpp`, `PATrotapp` | Euclid note, fills, steps, pattern, rotation | inferred |
| P6 | `PATloo1pp`, `PATloo2pp` | loop points | inferred |

#### Sequences and chain

| ID | Line | Meaning | Tag |
|---|---|---|---|
| Q1 | `Seq_Created` | one bit per sequence that exists; bit 0 is SE01 | measured 5 Dec 2026 |
| Q2 | `SEQ>ss_Mute_BankA` to `BankD` | 16 bits per bank; bit 0 is the bank's first track, and 1 means **muted** | measured 30 Nov and 5 Dec 2026 |
| Q3 | `uCHAIN>ss_Bar:uu`, then `CHAIN>ss_Bar:bb` | one pair per step of the chain, in playing order: sequence ss for bb bars. `uu` was always 00 and is probably the part of a bar | measured 5 Dec 2026; inferred (`uu`) |

#### Assignments and chords

| ID | Line | Meaning | Tag |
|---|---|---|---|
| G1 | `Assign>iii_TYPE` | 1 an effect parameter, 2 a CC; 200 in saved files where nothing is assigned | code (1, 2); inferred (200) |
| G2 | `…_CC_NUMBER`, `_CC_VALUE`, `_CC_OUT`, `_CC_CHANNEL` | follow type 2. `CC_OUT` uses the same numbers as `Midi_Output` | code; inferred |
| G3 | `…_FX_TRACK`, `_FX_POSITION`, `_FX_PARAM` | follow type 1: track from 1, slot and parameter from 0 | code |
| G4 | `AssignTR>iii_tt_…` | the same lines per track; tt is the track from 0 | code |
| G5 | `CUST>cc>n>aaa:bbb` | custom chords, up to 8 notes each. The last two numbers aren't decoded | code |
| G6 | `iii` in G1 to G4 | 0 to 4 are encoders 1 to 5, 5 and 6 the touchpad's X and Y | code; measured 25 Dec 2026 (encoders) |
| G7 | order of a CC assignment's lines | `CC_CHANNEL` (from 1; 255 = the track's) must come last: 4.03's loader makes the assignment when it reads it | code |

### Instrument definitions (`<name>.txt`)

How 4.03 reads them (`0x08026750`):

| ID | Point | Tag |
|---|---|---|
| N1 | At most 16 files and 16 instruments are taken; a line is cut after 29 characters; a key is known by its first three letters | code |
| N2 | The first instrument that matches a track's output and channel is used, never a second; `CHANNEL:0` entries come after the others | code |
| N3 | CC names keep 8 characters and note names 4. **A shorter name keeps the line end as part of it**, so pad names with spaces to the full width | code; measured 25 Dec 2026 |
| N4 | `OUT:USB` is accepted (the first letter decides) | code; measured 25 Dec 2026 |

### `trackNN.mid`

| ID | Point | Tag |
|---|---|---|
| T1 | A standard MIDI file, type 1, 96 ticks per quarter note, one track chunk per pattern | measured 5 Dec 2026 |
| T2 | Each chunk is named `PYRAMID TRnn Ppp <track name>`. The unit pads the name with leftover bytes; a file with a clean name loads | measured 5 Dec 2026 |
| T3 | Events are on channel 1; the track's own channel is used when playing | measured 30 Nov and 5 Dec 2026 |
| T4 | Program changes, bank selects and CCs in the file play, and those at tick 0 are sent again at every Start | measured 5 Dec 2026 |
| T5 | A bank select at tick 0 overrides the bank set on the screen | measured 7 Dec 2026 |
| T6 | Files made on a computer load. The unit writes them its own way when it saves, keeping notes, program changes and CCs | measured 5 Dec 2026 |

### `FX_trackNN.pyr`

Text: `PYRAMID FX FILE`, `TYPE FX_AUTO_02`, then for each pattern `PATTERN:pp` (from 0), and for each automated parameter `FX:n`
(the slot) and `PARAM:p`, followed by its points, one per line, as `position>value`. [code `0x080801A0`; no such file has been seen. That the
first number is the position is inferred]

### Older versions

All rows: measured (the files of one owner's card), unless a row says otherwise.

| ID | `VERSION` | Shape |
|---|---|---|
| O1 | none | only the tracks in use; Euclid, length and time signature per track, not per pattern; often a `CTRL` section, and a `TYPE CORE_SET_01` line where VERSION would be |
| O2 | `2@0` | 64 tracks with pattern blocks, `CTRL` instead of ASSIGN. Probably PyraOS 2.0 (inferred: the display font uses `@` for a decimal point) |
| O3 | `29922` | 64 tracks, ASSIGN sections, pattern blocks; what the number means isn't known |
| O4 | `42` (4.02) | as 4.03 |

Measured, from the files of one owner's card.

### Writing a project on a computer

What worked on the unit: start from a `core.pyr` that the unit saved, change the values of lines that are there, add keys only in the
places the save routine would write them, and put a `trackNN.mid` beside it for each track used. Such projects
loaded with the right lengths, tempo, outputs, patterns and sequences. [measured 5 Dec 2026]

Replace a project folder whole instead of copying into it: any `trackNN.mid` left behind in the folder loads as a track
too. [inferred]
