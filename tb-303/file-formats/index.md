# Roland TB-303: file and filesystem formats

The TB-303 has no MIDI, no removable media and no data port, so its stored data never travels anywhere: its
"file format" is the layout of its **battery-backed pattern/track memory**, as the program reads and writes it.
The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md). "emulated (MAME 0.289)" is explained in the
[README](https://wiki.jamtronix.com/tb-303/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: **three** µPD444C 1024×4 static CMOS SRAMs = **3072 nibbles**, battery-backed | the patterns and the track/pattern-group chains | the panel only; at the factory, the hidden service loader ([midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md) L1–L6) | documented; reported (MAME); code |
| S2 | tape, cartridge, MIDI, any data port | **none** | — | code (no such routine); reported (MAME) |

The SRAMs sit on the CPU's ports, not on a bus: an address is a chip number (port E bits 2,3 → the 4556) plus
A9–A0, and each cell is one nibble ([hardware.md](https://wiki.jamtronix.com/tb-303/hardware/index.md)). The reset does not clear this memory, so patterns
persist across power-off.

## Formats

Read from the code (`sub_010`, `sub_00C`, `$400`, `sub_676`, `sub_689`, `$473`–`$4A0`); the address
decode agrees with the Service Notes' diagram. There is no filesystem: the pointers address a flat 3072-nibble space.

### The address

The 3072 nibbles form a 12-bit space:

```
address = chip<<10 | PE.b1<<9 | PE.b0<<8 | PF<<4 | PD
```

with chip = 0 for IC5, 1 for IC3, 2 for IC4 (port E bits 2–3 hold 1, 2, 3; 0 selects none), i.e. PD = A0–A3, PF = A4–A7, port E bits 0/1 = A8/A9, and port E bits 2/3 → the 4556 → one of IC5/IC3/IC4. The
address is **never held in latches** between accesses: the ROM re-drives D/F/E from internal-RAM pointers before
every access. (code; documented)

| ID | Item | Detail | Tag |
|---|---|---|---|
| A1 | PLAY pointer | RAM `$2C` = step (A0–3), `$2D` = pattern (A4–6) with bit 3 = section B (A8), `$25` = group (port E): the running read cursor | code |
| A2 | Track-bar pointer | RAM `$14` = bar & 15 (A0–3), `$15` = track (A4–6), `$13` = bar >> 4 (port E) | code |
| A3 | Read | `sub_010`: output the address (`OP 0`), then input the nibble on port C (`IP`) | code |
| A4 | Write | `sub_00C` (output the data to port C) + `$400` (the /WE pulse on port I bit 0, then clear the port E chip-select) | code |

### Where things are

| ID | What | Address | Tag |
|---|---|---|---|
| A5 | Pattern step (IC3: groups I–II, IC4: III–IV) | `0x400 + group × 0x200 + section B × 0x100 + pattern × 16 + step`, all counted from 0; the flags at + `0x80` | code |
| A6 | Track bar (IC5) | bar >> 4 in A8–A9, track in A4–A6, bar & 15 in A0–A3: bits 0–2 the pattern, bit 3 section B; the transpose, 0–12, at + `0x80` | code |
| A7 | Last bar, repeat point (IC5) | low nibble at `0x370 + track`, `0x378 + track`; high nibble at + `0x80`; bars counted from 0 | code |
| A8 | Pitch work area (IC5) | 48 notes, filled downwards: `0x27F`–`0x270`, `0x17F`–`0x170`, `0x07F`–`0x070`; flags at + `0x80` | code |

### The step

| ID | Item | Detail | Tag |
|---|---|---|---|
| T1 | Two planes | a step is **two nibbles at one low address**, in two planes selected by **port F bit 3 (A7)**. `sub_676` reads the A7 = 1 nibble into W and the A7 = 0 nibble into ACC | code |
| T2 | Rest marker | a value of **15 (`F`)** marks a **rest / empty step** | code |
| T3 | The two planes | the **A7 = 0** plane is the note, 0–12 = C to C' (15 = rest; 13 and 14 are markers, L3); the **A7 = 1** plane is the flags: bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE | code |
| T4 | Note vs rest | the step reader signals note-vs-rest to its caller by a **return-and-skip**: `RTS` skips the caller's rest branch when a real note is present | code |
| T5 | Stored contents | the Service Notes name a step's contents as **Pitch, Value** (gate/time), **Accent** and **Slide**, which matches the two planes | documented; code |

### Step advance and length

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Advance | `sub_689`: increment RAM `$2C` (the step), carry into RAM `$2D` (the block/pattern) | code |
| L2 | Shadow swap | a shadow-pointer swap (RAM `$2C`–`$2F` ↔ `$3C`–`$3F`) saves the read cursor around edits | code |
| L3 | Markers | **14** in the step after the last one ends a pattern shorter than 16 steps. **13** in step 16 marks a pattern in triplets (8 clocks a step instead of 6) and ends one of 15 steps | code |
| L4 | Timing phase | RAM `$36` counts clocks 0–5 and `$35` sixteenths 0–7, for the metronome and the flashing LEDs; a pattern's length is its marker (L3), a track's is its last-bar mark (A7) | code |

### Key internal-RAM cells

The internal-RAM cells that back the store are listed in [hardware.md](https://wiki.jamtronix.com/tb-303/hardware/index.md) (N1–N14): the key/switch snapshot, the
pitch, note and flag cells, the LED rows, the STATUS reading (`$1B`), the scan-slot counter (`$1C`), the bar number's digits,
and the pattern and track pointers.
