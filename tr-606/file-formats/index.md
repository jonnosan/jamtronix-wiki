# Roland TR-606: file and filesystem formats

The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md). The TR-606 has no MIDI and no data port, so
its stored data never travels anywhere: this file is the model of the battery RAM as the program reads and writes
it. The address lines and the slot→voice map are **documented** by the TR-606 Service Notes; what the cells hold was read
from the code and seen again when running the program in a model of the board.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: 2 × µPD444C 1K × 4 static CMOS (IC7, IC8; 2,048 nibbles), battery-backed | the 32 patterns with their scale and last step, and the 8 tracks with their D.C. bar, D.S. bar and pattern group | the panel only; at the factory, the hidden RAM loader ([midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md) L1–L7) | documented; code |
| S2 | tape, cartridge, data port | **none** | — | documented; code (no such routine) |

The SRAMs sit on the CPU's ports, not on a bus: an address is a chip-enable (PE bits 2–3) plus A9–A0, and each
cell is one nibble ([hardware.md](https://wiki.jamtronix.com/tr-606/hardware/index.md)). A pattern cell is addressed from `$22` (pattern) and `$21` (step); a
track cell from `$1A` (block), `$1B` and `$1C` (bar), driven out by `sub_624`. A read is `sub_004`, a write is `sub_00C` +
`sub_00E` (code).

## Formats

Read from the code (`sub_624`, `sub_004`, `sub_00C`/`sub_00E`, the step-write toggle `$3D1`–`$3E5`, `sub_59F`).
No filesystem: fixed addresses.

### Address fields of a pattern

| ID | Field | Address lines | Cell / port | Meaning | Tag |
|---|---|---|---|---|---|
| R1 | pattern 1–16 | A0–A3 | `$22` (→ port D) | the pattern playing or chosen | documented; code |
| R2 | step 1–16 | A4–A7 | `$21` (→ port F) | the step | documented; code |
| R3 | pattern group I / II | A8 | PE bit 0 | — | documented; code |
| R4 | instrument half, IC7 | A9 | PE bit 2 | 0 = AC BD SD LT, 1 = HT CY OH CH | documented; code |
| R5 | chip select | — | PE bits 2, 3 | both high = IC8 (tracks, settings), otherwise IC7 (patterns). IC8's A9 is PE bit 1, forced to 0 for port F = 14 and 15 | documented; code |

### A step

One step is **2 nibbles (8 bits) = 7 voices + accent**, in the two halves of one SRAM (IC7). The step-write toggle
(`$3D1`–`$3E5`) builds a one-hot mask from the instrument-code cell `$06` bits 0–1 (00 → 8, 01 → 4, 10 → 2, 11 → 1),
exclusive-ors it into the stored nibble, and picks the half from bit 2 of the same code (code). The slot→voice map is
documented by the service notes: **port E bits 0–3 = CH, OH, CY, HT** and **port F bits 0–3 = LT, SD, BD, AC** (accent)
(documented; code). Port D carries no instrument data.

IC7 holds 16 steps × 16 patterns × 2 groups × 2 halves = 1,024 nibbles, the 32 patterns. IC8 holds 12 blocks × 64 bars = 768
nibbles of tracks, and the settings (code).

### Tracks and settings (IC8)

| ID | Port F | Indexed by | Holds | Tag |
|---|---|---|---|---|
| G1 | 0–11 | 12 blocks of 64 bars | the tracks: one nibble a bar, the pattern number | code |
| G2 | 12 | track | the D.C. bar (PE bit 1 = 0) and the D.S. bar (PE bit 1 = 1), low nibble then high, stored as bar − 1 | code |
| G3 | 13 | track | bit 0 = the track's pattern group | code |
| G4 | 14 | pattern and group | the scale, as clocks a step minus 1: 5, 2, 7, 3 for SCALE 1–4 | code |
| G5 | 15 | pattern and group | the last step, minus 1 | code |

Track *n* starts at block *n* − 1 and runs on into the next blocks, 256 bars at most. The wrap at block 12 (`$6D4`) is never
reached from a track. Deleting and inserting bars uses a block shift loop (`$29F`) (code).
