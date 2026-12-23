# Roland TR-808: file and filesystem formats

The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md). The TR-808 has no MIDI and no data port,
so its stored data never travels anywhere: this file is the layout of the battery RAM, as the program reads and
writes it. "inferred (emulator run)" is explained in the [README](https://wiki.jamtronix.com/tr-808/index.md); OM / SN page references are to the
owner's manual and the service notes ([sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: 4 × 1K × 4 static CMOS (4,096 nibbles), kept by three 1.5 V cells | the 32 patterns (16 rhythms × A/B), their step counts and pre-scale, the 12 rhythm tracks | the panel only; at the factory, the hidden RAM loader ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) L1–L8) | documented (SN p.4, p.13, p.16); code |
| S2 | tape, cartridge, data port | **none** | — | documented (OM, SN: no such circuit); code (no such routine) |

The RAM chips sit on the CPU's ports, not on a bus: an address is a chip number (PE2–PE3) plus A9–A0 (PE0–PE1,
PF, PD), and each cell is one nibble ([hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md)).

## Formats

Read from the code (sub_69B, sub_590, sub_5C8, `0x0D5`–`0x0EC`) and checked by running every write path on the
model (inferred (emulator run)). No filesystem: fixed addresses.

### Battery RAM layout

| ID | Chip (IC) | Address | Holds | Tag |
|---|---|---|---|---|
| R1 | 0 (IC8) | A3–A0 rhythm 0–15, A7–A4 step 0–15, A8 part (0 = 1st, 1 = 2nd), A9 variation (0 = A, 1 = B) | bit 0 CH, bit 1 OH, bit 2 CY, bit 3 CB | code; inferred (emulator run) |
| R2 | 1 (IC10) | as R1 | bit 0 CP, bit 1 RS, bit 2 HT, bit 3 MT | code; inferred (emulator run) |
| R3 | 2 (IC7) | as R1 | bit 0 LT, bit 1 SD, bit 2 BD, bit 3 AC | code; inferred (emulator run) |
| R4 | 3 (IC9) | A3–A0 = 0, A7–A4 = rhythm, A9–A8 = 0 / 1 / 2 | 1st-part step count, 2nd-part step count (1–15, 0 = 16), pre-scale cell (bits 0–2 = clocks per step, 0 = 8; bit 3 = no 2nd part) | code; inferred (emulator run) |
| R5 | 3 | A3–A0 = 1, A7–A4 = track column, A8 = 0 / 1 | track length: a 6-bit index of the last measure (the low nibble plus 2 bits of the high one); high-nibble bit 3 = the composition continues in the next track | code; inferred (emulator run) |
| R6 | 3 | A3–A0 = 4–15 (track 1–12), A9–A4 = measure 0–63 | one nibble per measure: the rhythm number only (no variation) | code; inferred (emulator run) |
| R7 | 3 | A3–A0 = 2, 3, and parts of 0 / 1 | unused with the stock MODE switch (the unreachable MODE code 2 uses A3–A0 = 0, A9–A8 = 3; [midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) M3) | code |

Which IC is which chip number is inferred from SN p.4, Fig. 4.

So a step is **12 bits over three chips**, one bit per instrument row plus accent. Rhythms 0–11 are BASIC RHYTHM
1–12 and 12–15 are INTRO/FILL IN 1–4 (code). SN p.4 Fig. 4 shows the same split by instrument (documented). A and
B share the step counts and the pre-scale; the two parts have their own counts (documented OM p.18, p.20; the code
agrees). Pre-scale cell values 0, 4, 6, 3 (from PRE SCALE 1–4) mean 8, 4, 6, 3 tempo clocks per step
([hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md) K2). The 48 cells of R4 are copied into the CPU at reset
([boot-and-firmware.md](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md)).

### How each write path changes it

| ID | Write | Effect on the layout | Tag |
|---|---|---|---|
| X1 | Step write (`0x3E4`–`0x3F7`) | toggles bit (code & 3) of chip (code >> 2), where code is the INSTRUMENT knob's code ([hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md) K3), at (playing rhythm `$17`, step key, part from MODE, variation `$0E` bit 1): read, exclusive-or, write. One per step ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) P1) | code; inferred (emulator run); user view documented (OM p.15) |
| X2 | TAP write (sub_700) | only **sets** bits, never clears; quantised to clocks 1, 3 and 5 of a step ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) W1) | code; inferred (emulator run) |
| X3 | Step count and pre-scale (write modes, running, CLEAR held; checked at clocks 3 and 5, `0x415`–`0x41B` → `0x448`) | CLEAR alone rewrites the pre-scale cell (bit 3 kept); CLEAR + a step writes that count into the 1st or 2nd cell and rewrites the pre-scale; in 2ND PART it clears bit 3, which creates the 2nd part (`0x448`–`0x49B`) | code; inferred (emulator run); documented (OM p.17–19) |
| X4 | PATTERN CLEAR (`0x374`–`0x3C4`, sub_6DB) | zeroes both parts × 16 steps × chips 0–2 for A, B or both (AB; I/F VARIATION for keys 13–16); sets the 1st count to 0 (16 steps); **keeps the pre-scale bits and sets bit 3 (no 2nd part)**; leaves the 2nd-count cell; repeats while CLEAR is held (`0x3BB`–`0x3C2`, `0x3AF`). On the model a stored pre-scale cell 0 became 8, 3 → B, 4 → C, 6 → E. So a clear gives pre-scale 1 only for a cell never set | code; inferred (emulator run); matches OM p.20 (after a clear, 1st part 16 steps, 2nd part 0) |
| X5 | Track record (COMPOSE + CLEAR; `0x280`–`0x2B7`, `0x300`–`0x321`, sub_5B0, sub_52E) | records from measure 1 into column 15 − TRACK code; each measure end writes the playing rhythm number and advances. At 64 measures the high length cell gets 8 (continues) and recording moves to the next column; after track 12 it wraps to track 1 (`0x5C2`–`0x5C4`) | code; inferred (emulator run at 8 / 64 / 65 / 70 / 130 measures); wrap not run; documented (OM p.21–22) |
| X6 | Track stop | STOP writes the length (8 measures → low 7, high 0) and also the rhythm of the partial measure STOP fell in, which is kept (`0x303`–`0x307` → `0x323`, sub_5A0), with or without CLEAR | code |
| X7 | Track edit (COMPOSE without CLEAR) | a one-measure replacement | code; inferred (emulator run) |
| X8 | I/F entries in a track | entries 12–15 make sub_57D set the fill request and play that I/F rhythm with I/F VARIATION; no variation is stored for any entry (`0x57A`–`0x58F`) | code; documented (OM p.21) |
| X9 | Auto fill while composing | recorded into the track like a played rhythm ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) B7) | code; inferred (emulator run) |
