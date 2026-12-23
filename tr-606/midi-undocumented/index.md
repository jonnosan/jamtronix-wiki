# Roland TR-606: undocumented MIDI

**There is no MIDI surface on a stock TR-606**: no MIDI circuit, no serial routine in the program, and no other
data port (documented; code). What this file records instead is what the µPD650C-128 program does through its real
external lines (the DIN-sync / status lines and one port line) that no Roland document describes, and the
firmware-level behaviour that the code explains and the manual does not.

Nothing here was tried on a real TR-606. The firmware is read from the image; MAME's TR-606 driver is a port-less
skeleton, so it confirms only CPU/instruction execution, and the program was run in a µCOM-43 model of the board wired
from the service notes' schematic (see the [README](https://wiki.jamtronix.com/tr-606/index.md)). The port map, STATUS inputs and voice-slot map are **documented** by
the TR-606 Service Notes; the rest is **code** or **inferred**, never measured.

## Summary

- **No MIDI, no SysEx, no remote panel.** The only externally drivable inputs are the sync/status lines (START/STOP,
  the tempo clock and the TAP input) and, at reset only, port line PB0. (code)
- **A hidden factory RAM loader**: with PB0 held high at reset, the CPU fills the pattern RAM from the status lines,
  one nibble per PB0 strobe, then rejoins normal flow at `$133`. It needs a fixture; no panel key can raise PB0
  with the status gate open. The TR-808 program has the same loader (and halts instead of rejoining). (code;
  inferred)
- **An unreached 49-byte tail** shared byte for byte with the TR-808 image, coherent code that looks like a chip
  test. (code; purpose inferred)
- **Triggers are quantised to the ~1.8 ms interrupt** — a real 606/808 difference. (code)
- **The MODE switch is read as a 2-bit code** in `$04`: PATTERN PLAY 0, PATTERN WRITE 1, TRACK PLAY 2, TRACK WRITE 3.
  (documented: the main-board schematic's diodes; code)
- **The battery-RAM data model** the manual never states: one step is 2 nibbles (7 voices + accent) in two halves of one
  SRAM; the second SRAM holds the tracks and settings. The slot→voice map is documented by the service notes (PE b0–3 = CH,
  OH, CY, HT; PF b0–3 = LT, SD, BD, AC). (documented; code)

### Standing goals

| ID | Goal | Present? | Detail | Tag |
|---|---|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**; **absent** as a panel or power-on test mode | the factory RAM loader (L1–L6) and the unreached test-like tail (K1–K4). Before the main loop only PB0 is read; there is no RAM test or diagnostic LED pattern | code; inferred |
| G2 | Remote panel: read the screen | **absent** | the 606 has no screen and nothing sends LED or memory state out | code |
| G3 | Remote panel: inject a key | **absent** as such | the only drivable inputs are the sync/status lines and the write-only loader (a fixture on PB0) | code |
| G4 | Anything else undocumented | **present** | the tables under Messages | code; inferred |

## Messages

No MIDI messages: the TR-606 has no MIDI. The undocumented "messages" are signals on the sync/status lines and the
behaviour behind the panel.

### The factory RAM loader (status lines + PB0)

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Entry | at reset, with all scan columns high (PH = 15), the program tests PB0 (`$0F7`), which is wired to DIN SYNC **pin 2**, the socket's ground pin, tied to ground on the board through only 22 Ω. If it is high, `$0F9` does `JMP $7C0`; the interrupt is **never enabled** and the loader runs instead of the sequencer | code; documented (the wiring) |
| L2 | Setup | `$7C0` sets flag F1 (loader mode) and clears the address cells `$05` / `$03` / `$04` | code |
| L3 | Address out | at `$102` it drives the address on ports F, D and E (`$104` / `$107` / `$10A`) | code |
| L4 | Strobe | it handshakes on port B bit 0, DIN pin 2 (`$10C`–`$110`) | code |
| L5 | Data | it reads the data nibble off **port A** (the status lines, no column driven: DIN pins 1, 4, 5 and 3 are bits 0–3) and writes it via port C, stepping the address in the order **PF → PD → PE** | code |
| L6 | End | after 4,096 nibbles it clears F1 and **rejoins normal flow at `$133`** (the TR-808 instead halts in a one-instruction loop). **Write-only, no read-back**; a panel key cannot raise PB0 with the status gate open, so it needs an external fixture | code |
| L7 | What it was for | loading the factory patterns at Roland, by direct analogy to the TR-808's identical loader | inferred |
| L8 | Two more fixture paths | while stopped, the program tests two lines of the SCALE switch's column that no panel switch drives (`$133`–`$13F`). Port A bit 2 steps through the whole RAM **writing the same nibble to every cell**, stepped by PB0; bit 3 does the same walk without writing. What they were for is not known | code |

### The unreached tail

| ID | Item | Detail | Tag |
|---|---|---|---|
| K1 | Where | `$7CF`–`$7FF`, 49 bytes, past the 2,000 bytes NEC rates the part for. The last executable instruction is `$7CD` `JMP $102`; nothing jumps past it | code |
| K2 | Shared | **byte-identical** to the same range of the TR-808 image, and all but the first byte of the TB-303's | code (byte comparison of the images) |
| K3 | What it is | coherent code: port I/O and a call chain, sitting past the rated ROM size with no entry point | code |
| K4 | Purpose | most likely **NEC's mask-ROM chip-test block baked into the µPD650C silicon**, not Roland code. See the µPD650C family comparison, [../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md), and the TR-808's treatment at [../tr-808/midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) | inferred |

### Triggers quantised to the interrupt

| ID | Item | Detail | Tag |
|---|---|---|---|
| Q1 | Request | the step engine requests a hit with `SFB 2` (`$320` / `$376`) and busy-waits on `FBF 2` | code |
| Q2 | Emit | the next ~1.8 ms interrupt raises the common trigger on port I bit 2 and drops it later in the same interrupt (`$0D2`–`$0D8`, after a 2-unit width timer) | code |
| Q3 | Effect | every drum hit is aligned to the scan grid. **Unlike the TR-808**, which pulses its common trigger from the main loop, the 606 raises it inside the interrupt — a real 606/808 difference | code |

### The mode code and the chain display

| ID | Item | Detail | Tag |
|---|---|---|---|
| M1 | Chain display | `sub_728` turns the chosen pattern (`$12`, 0–15) and the number of further patterns in its chain (`$13`, 0–3) into the LED row in `$08`: the first pattern and the rest of its chain within a block of four | code |
| M2 | Mode code | `$04` bit 0 = a WRITE position, bit 1 = a TRACK position: PATTERN PLAY 0, PATTERN WRITE 1, TRACK PLAY 2, TRACK WRITE 3. Every path tests it as it goes, so turning MODE while running acts at once ([menu-map.md](https://wiki.jamtronix.com/tr-606/menu-map/index.md)) | documented; code |

### Panel and key handling

| ID | Behaviour | Detail | Tag |
|---|---|---|---|
| P1 | Scan | the interrupt scans four columns round-robin by the slot counter `$17`. Each column drives one port-H bit low, puts an LED-row nibble (`$0C`–`$0F`) on port G, reads the 4 step keys on port B into `$00`–`$03` (gated by the per-column one-shot arm `$19`), and reads a switch/encoder nibble on port A into `$04`–`$07` | code |
| P2 | Most-tested cell | RAM `$04` is the MODE switch; run/stop is `$0B` bit 0 | documented; code |
| P3 | The other switches | `$05` SCALE, `$06` TRACK/INSTRUMENT (a number, 0–7), `$07` CLEAR/RESET (bit 0), FUNCTION (bit 1), PATTERN GROUP (bit 2) | documented; code |
| P4 | Step LEDs | the 16 step LEDs are the four nibbles `$0C`–`$0F`, one row per scan column, held until the next interrupt | code |

### The data model

| ID | Item | Detail | Tag |
|---|---|---|---|
| B1 | A step | **one step = 2 nibbles (8 bits) = 7 voices + accent**, in the two halves of one µPD444C SRAM (IC7) | documented; code |
| B2 | Step-write toggle | the toggle (`$3D1`–`$3E5`) builds a one-hot mask from the instrument-code cell `$06` bits 0–1 (00 → 8, 01 → 4, 10 → 2, 11 → 1), exclusive-ors it into the stored nibble, and picks the half of IC7 from bit 2 of the same code | code |
| B3 | Slot → voice | **documented** by the service notes' INSTRUMENT-DATA labelling: port E bits 0–3 = CH, OH, CY, HT; port F bits 0–3 = LT, SD, BD, AC (accent), matching the one-hot write | documented; code |
| B4 | Capacity | IC7: 16 steps × 16 patterns × 2 groups × 2 halves = 1,024 nibbles, the 32 patterns. IC8: 12 blocks of 64 bars, 768 nibbles of tracks, the rest for settings | documented (the address lines); code |
| B5 | Settings | in IC8 at port F = 12–15: the D.C. and D.S. bars and the group of each track; the scale and last step of each pattern ([file-formats.md](https://wiki.jamtronix.com/tr-606/file-formats/index.md) G2–G5) | code |
| B6 | Tracks | one nibble a bar, the pattern number, with a block shift loop (`$29F`) for deleting and inserting; the track is cell `$2A`, loaded from the TRACK/INSTRUMENT switch `$06` | code |

The byte-level view is in [file-formats.md](https://wiki.jamtronix.com/tr-606/file-formats/index.md).

## How it was found

- The 2,048-byte image was disassembled with a small µCOM-43 disassembler ported from
  [MAME's µCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4), the same tool
  used for the TR-808 read.
- The flow was followed from reset (`$000`), the interrupt (`$03C`) and its `JPA` slots. Every port access was
  listed, which is how the set of inputs (the status lines, PB0 at reset, the panel matrix) and outputs was
  established.
- Because MAME's TR-606 driver is a port-less skeleton (no I/O map, no INPUT_PORTS), it was used only to confirm
  CPU/instruction execution. The image was run in a µCOM-43 model of the board, wired from the service notes' schematic, for
  the loader, the panel and the memory map. The port→pin assignments are documented by
  the TR-606 Service Notes and match how the ROM drives each port.
- The TR-808 image was read beside it to separate what is the 606's own from what the two share (the loader, the
  tail, the strobe conventions).

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| O4 | Is the `$7CF`–`$7FF` tail NEC's chip-test block (K4)? | compare the TB-303's `d650c-133` and the related µPD553 images; see [../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md) |
| O5 | Was the factory loader really the way Roland loaded the patterns, and what were the two paths in L8 for? | a Roland document or the fixture |
