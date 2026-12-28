# Alesis D4 and DM5: file and filesystem formats

The SysEx frames are in [midi-documented.md](https://wiki.jamtronix.com/d4/midi-documented/index.md); the layouts below are the data after the opcode, as
Alesis's [service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=28) gives them (its pages 28–31 here). Byte numbers
count from the `F0` at 0, so the opcode is byte 7.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 8 KB battery-backed SRAM | 21 drum sets, the edit buffer, the trigger setup, the program table, the MIDI settings | panel; SysEx | documented |
| M2 | none removable | no card, disk or tape; MIDI SysEx is the only backup | — | documented |

The DM5 manual gives the dump sizes as about 500 bytes (edit buffer), 50 (trigger setup), 150 (program table) and
8 KB (System All) (documented).

## Formats

### Drum set (opcodes `01` and `20`–`34`)

| ID | Bytes | Field | Range | Tag |
|---|---|---|---|---|
| R1 | 8–21 | name, 14 ASCII characters | | documented |
| R2 | 22 | root note | 0–67 | documented |
| R3 | 23, 24 | footswitch closing note, held note | 0–60 | documented |
| R4 | 25–36 | trigger 1–12 note | 0–60 | documented |
| R5 | 37–341 | 61 note packets of 5 bytes, notes 0–60 | see below | documented |
| R6 | 342 | checksum | 0–127 | documented |

### Note packet (5 bytes)

| ID | Byte | Bits | Field | Tag |
|---|---|---|---|---|
| P1 | 0 | `0vvv vvvv` | volume 0–99 | documented |
| P2 | 1 | `0ppp obbb` | pan 0–6 (3 = centre); output 0 main, 1 aux; bank: D4 kick, snare, cymbal, tom, percussion, effects; DM5 kick, snare, tom, hat, cymbal, percussion, effects, random | documented |
| P3 | 2 | `0nnn nnnn` | sound number 0–99 within the bank | documented |
| P4 | 3 | `0fff ffff` | fine tune 0–99 cents | documented |
| P5 | 4 | `0xxg gccc` | assign group 0 multi, 1 single, 2 group 1, 3 group 2; coarse tune −4 to +3 | documented |

### Trigger setup (opcode `05`)

| ID | Bytes | Field | Tag |
|---|---|---|---|
| T1 | 8–19 | gain of triggers 1–12, 0–99 | documented |
| T2 | 20–67 | for each trigger in turn: velocity curve 0–7, crosstalk, noise floor, decay (each 0–99) | documented |
| T3 | 68 | checksum | documented |

The 1.01 layout (opcode `02`) held 12 gains then 12 trigger types 0–25 (documented).

### Program table (opcode `03`)

| ID | Bytes | Field | Tag |
|---|---|---|---|
| G1 | 8–135 | the drum set (0–20) for program change 0–127 | documented |
| G2 | 136 | checksum | documented |

### System Info (opcode `00`)

| ID | Byte | Field | Tag |
|---|---|---|---|
| Y1 | 8 | bits: 0 omni off, 1 Thru on, 2 program change on, 3 controllers on, 4 edit buffer changed, 5 footswitch mode (1 = drumset advance), 6 note chase on | documented |
| Y2 | 9 | MIDI channel 0–15 | documented |
| Y3 | 10 | current drum set 0–20 | documented |
