# Roland TR-606 Drumatix

The TR-606 (1981) has no MIDI. It is here as the smaller sibling of the TR-808, built on the same NEC µCOM-43
microcontroller, read so the two programs can be compared. Its only external control surface is the 5-pin DIN SYNC
socket, two trigger outputs and a pedal start, and that is where its one undocumented "port" is: a hidden factory
loader that fills the pattern memory through the status lines, the same mechanism as the TR-808.

This is the original Roland TR-606, **not** the modern Cyclone Analogic TT-606 clone, which is a separate device
with its own firmware and its own write-up at [../tt606/](../tt606/).

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (1981) |
| I2 | Model(s) covered | the stock TR-606 Drumatix (CPU NEC **µPD650C-128**). uPD650C-socket replacement firmwares are listed for comparison only |
| I3 | Firmware studied | the **µPD650C-128** mask program (2,048-byte image; the part is rated 2,000 bytes). Addresses in this folder are byte addresses in that image (`$000`–`$7FF`); `sub_xxx` is the routine at `$xxx`, `$nn` a cell of the CPU's internal 4-bit RAM. Roland's TR-808 program (µPD650C-085) was read alongside for comparison ([../tr-808/](../tr-808/)) |
| I4 | Units examined | **none**: no unit is owned and nothing was sent to or measured on any device. The program was run in a model of the board (see below) |
| I5 | Findings as of | 17 Dec 2026 |

No unit is owned and nothing was sent to or measured on any device. The **TR-606 Service Notes** (Roland,
January 1982) document the µPD650C port map, the switch codes, the STATUS / SYNC inputs and the INSTRUMENT-DATA
(voice-slot) layout. The firmware behaviour is read from the ROM image; MAME's TR-606 driver is a port-less skeleton
(`MACHINE_NOT_WORKING | NO_SOUND`, no INPUT_PORTS, no I/O map), confirming only CPU/instruction execution. The image was also
run in a µCOM-43 model of the board wired from the service notes' schematic, which is how the panel, the memory map and the
hidden loader were followed; such facts are tagged **code**. Every fact here is tagged **documented**, **code**, **inferred**
or **reported**.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TR-606 has no MIDI.** The DIN SYNC socket, trigger outputs and pedal start restated instead, with where the program differs from the documents | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented: a **factory RAM loader on the sync/status lines**, an unreached chip-test-like tail, **triggers quantised to the ~1.8 ms interrupt**, and the battery-RAM data model the manual never states | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the port map **documented** by the TR-606 Service Notes (the CPU has no address bus), the interrupt, the internal RAM, the two external SRAMs | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | complete from the image: reset sequence, the loader's entry, no power-on keys, no update path (mask ROM) | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the battery-RAM map: patterns, tracks, the D.C. and D.S. bars, scale, last step and group | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: every mode, button and held view, from the manual and the program; nothing seen on a unit | [menu-map.md](menu-map.md) |

## Main findings

1. **No MIDI, no CV/gate, no cassette interface.** The program reads a handful of external lines — a tempo clock,
   START/STOP, and one more line — from the DIN SYNC socket; its only outputs are the LEDs, the voice triggers and
   a common analog trigger. There is no serial routine, no tape save/load routine and no CPU-generated DIN-sync-out
   routine in the ROM. (documented; code)
2. **A hidden factory RAM loader, the same mechanism as the TR-808.** At reset, if port line PB0 is held high (by a
   fixture on DIN SYNC pin 2; no panel key can do it), the CPU never enables its interrupt and instead
   writes the pattern RAM one nibble per PB0 strobe from the status lines, then rejoins normal flow at `$133` (the
   808 halts in a one-instruction loop instead). Write-only. Two more memory walks, reached only by lines no panel switch drives, sit beside it. (code; that Roland loaded the
   factory patterns this way is inferred by direct analogy to the 808)
3. **An unreached 49-byte tail** at `$7CF`–`$7FF`, byte-identical to the TR-808 image (and all but the first byte
   of the TB-303's), that reads like a chip test; nothing jumps to it. (code; purpose inferred)
4. **Triggers are quantised to the ~1.8 ms interrupt.** The step engine requests a hit (`SFB 2`) and busy-waits
   until the next interrupt emits the common-trigger pulse (port I bit 2), so every drum hit lands on the scan
   grid — unlike the 808, which pulses its common trigger from the main loop. A real 606/808 difference. (code)
5. **No user-reachable test/service/calibration mode, no power-on key combination, no remote-panel path.** Before
   the main loop the program reads only PB0. (code)
6. **The port map and switch codes are documented by the TR-606 Service Notes**, and match how the ROM drives each port.
   MODE is a 2-bit code: PATTERN PLAY 0, PATTERN WRITE 1, TRACK PLAY 2, TRACK WRITE 3. (documented; code)
7. **The battery-RAM map**: one step is 2 nibbles (7 voices plus a shared accent) in two halves of one µPD444C; the other
   holds 12 blocks of 64 track bars and the settings. Port E bits 0–3 = CH, OH, CY, HT and port F bits 0–3 = LT, SD, BD, AC
   (accent). (documented; code)
8. **Turning MODE while running acts at once**, unlike on the TR-808. Deleting or inserting a bar past a track's last bar shifts
   the following tracks too. See [menu-map.md](menu-map.md). (code)

## Standing goals

| ID | Goal | TR-606 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the factory RAM loader (a fixture on PB0, DIN pin 2, at reset) and two memory walks beside it. **Absent** as a panel or power-on test mode; the unreached tail is NEC's, not reachable (code; inferred) |
| G2 | Remote panel: read the screen | **absent**: no MIDI/serial, no screen, and nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent**: the only externally drivable inputs are the sync/status lines and the write-only loader (a fixture on PB0) (code) |
| G4 | Anything else undocumented | yes: triggers quantised to the ~1.8 ms interrupt; port-A bit 1 is the TAP input and bit 2 (DIN pin 5) is wired but ignored by the sequencer (the 606 has no RESET line, unlike the 808); no tape or CPU DIN-sync-out routine in the ROM. See [midi-undocumented.md](midi-undocumented.md) (documented; code) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Compared with the TR-808 and the TB-303

The TR-606, TR-808 and TB-303 all run NEC µPD650C mask code (`-128`, `-085` and `-133`): a 2 KB program inside a
4-bit µCOM-43 CPU with no address bus, the RAM hung off the ports, a slot-dispatched panel/sync interrupt, the same
RAM strobe conventions, the same PB0 factory loader and the same unreached tail. The sibling analysis is
[../tr-808/](../tr-808/); the row-by-row firmware lineage across the three is
[../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md). The modern reinterpretation of
this instrument, the Cyclone Analogic TT-606, is at [../tt606/](../tt606/).

Where the 606 differs from the 808: it has 7 analogue voices instead of 16 sounds, no hand-clap/cowbell trigger
set, and it **raises its common trigger inside the interrupt** rather than from the main loop, tying every hit to
the ~1.8 ms grid.


# Roland TR-606: documented MIDI implementation

**None: the TR-606 has no MIDI.** It predates MIDI (1981); the stock unit has no MIDI circuit and its program has
no serial routine (documented: no MIDI in the owner's manual's specifications; code). This file restates instead
what Roland documents for the 606's external control — the **DIN SYNC** socket, the trigger outputs and the pedal
start — then where the program differs from those documents.

Facts are paraphrased, not quoted. See [sources.md](sources.md).

## Sources

- TR-606 Owner's Manual (Roland; the Basic and Advanced courses): patterns, songs, the voices and accent, and the
  rear master/slave SYNC switch.
- The TR-606 Service Notes document the rear SYNC jack pinout and the STATUS inputs; the DIN-pin assignments below
  are taken from them.

## Conventions

None: the TR-606 has no MIDI, so there are no header bytes, IDs or checksums. The conventions of its sync interface
instead:

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Connector | one DIN **SYNC** socket (rear switch: master OUTPUT / slave INPUT), documented as **pin 1 RUN/STOP, pin 2 GND, pin 3 TEMPO CLOCK, pin 4 TAP**. The switch turns pins 1 and 3 round; pin 4 is not switched, so TAP works, and the panel's TAP comes out, in both positions. In slave the 606's start/stop and tempo follow the socket | documented |
| C2 | Clock rate | 24 pulses per quarter note | code (6, 3, 8 or 4 clocks a step for 4, 8, 3 or 6 steps a beat); agrees with the service notes' clock periods at both ends of the TEMPO range |
| C3 | Tempo source | an analogue oscillator set by the TEMPO knob. The knob is **not read by the CPU**; the ROM only counts clock edges on one port-A line and applies a software prescale | code |
| C4 | Pedal | a start/stop pedal jack | documented |
| C5 | Trigger outs | two +15 V trigger outputs and the CSQ/trigger connections, all analogue | documented |

## Messages

None: the TR-606 has no MIDI. The signals on the DIN SYNC socket and the trigger jacks take their place.

### DIN SYNC / status lines

The sync/transport signals reach the CPU on port A while no panel column is driven (the status gate open). The
CPU's use of each bit is read from the code; the physical SYNC pin behind each bit is **documented** by the service
notes.

| ID | PA bit | Signal | 606 SYNC pin (documented) | Tag |
|---|---|---|---|---|
| D1 | 0 | START/STOP, read as a level | pin 1 (RUN/STOP) | documented; code |
| D2 | 3 | TEMPO CLOCK, counted as rising edges (24 to a quarter note) | pin 3 (TEMPO CLOCK) | documented; code |
| D3 | 2 | wired, but not used by the sequencer: the 606 has no RESET line (unlike the 808's RESET & START) | pin 5 (not named in the socket's pin list) | documented; code |
| D4 | 1 | an edge sets flag F1 — the **TAP** input (panel SW24; the 606 does have a TAP button) | pin 4 (TAP), in either position of the SYNC switch | documented; code |

### Trigger outputs

| ID | Output | Follows | Tag |
|---|---|---|---|
| T1 | the two +15 V trigger outputs | the programmed rows; the common analog voice trigger is raised on port I bit 2 inside the interrupt | documented; code |
| T2 | the CSQ / trigger connections | analogue, hardware-derived | documented; inferred |

## Where the unit differs from the documents

What the program does with the documented signals, read from the code; nothing here was checked on a real unit.

| ID | Item | What the program does | Tag |
|---|---|---|---|
| X1 | START/STOP | read as a **level** (RAM `$0B` bit 0, tested at `$28C`, `$32C`, `$751`, `$7A6`); START needs no edge | code |
| X2 | RESET & START (the 808's DIN pin 4) | the 606 has **no RESET line**: port-A bit 2 is wired to pin 5 but the sequencer ignores it, so the 808's reset-and-start has no counterpart | documented; code |
| X3 | TEMPO | the TEMPO knob is not read by the CPU; the ROM only counts edges on port-A bit 3 (→ flag F0) and applies a software prescale. The internal oscillator and DIN-sync-in both arrive on this one line | code |
| X4 | DIN-sync OUT | there is **no CPU-generated DIN-sync-out routine** in the ROM; the sync-out clock/run is inferred to be hardware-derived from the same oscillator and START/STOP latch as the 808 | code; inferred |
| X5 | Cassette / tape | there is **no cassette-tape save/load routine** in the ROM | code |
| X6 | Common trigger timing | the common analog voice trigger is raised **inside the ~1.8 ms interrupt** (not from the main loop as on the 808), so every hit is aligned to the scan grid | code |


# Roland TR-606: undocumented MIDI

**There is no MIDI surface on a stock TR-606**: no MIDI circuit, no serial routine in the program, and no other
data port (documented; code). What this file records instead is what the µPD650C-128 program does through its real
external lines (the DIN-sync / status lines and one port line) that no Roland document describes, and the
firmware-level behaviour that the code explains and the manual does not.

Nothing here was tried on a real TR-606. The firmware is read from the image; MAME's TR-606 driver is a port-less
skeleton, so it confirms only CPU/instruction execution, and the program was run in a µCOM-43 model of the board wired
from the service notes' schematic (see the [README](README.md)). The port map, STATUS inputs and voice-slot map are **documented** by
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
| K4 | Purpose | most likely **NEC's mask-ROM chip-test block baked into the µPD650C silicon**, not Roland code. See the µPD650C family comparison, [../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md), and the TR-808's treatment at [../tr-808/midi-undocumented.md](../tr-808/midi-undocumented.md) | inferred |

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
| M2 | Mode code | `$04` bit 0 = a WRITE position, bit 1 = a TRACK position: PATTERN PLAY 0, PATTERN WRITE 1, TRACK PLAY 2, TRACK WRITE 3. Every path tests it as it goes, so turning MODE while running acts at once ([menu-map.md](menu-map.md)) | documented; code |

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
| B5 | Settings | in IC8 at port F = 12–15: the D.C. and D.S. bars and the group of each track; the scale and last step of each pattern ([file-formats.md](file-formats.md) G2–G5) | code |
| B6 | Tracks | one nibble a bar, the pattern number, with a block shift loop (`$29F`) for deleting and inserting; the track is cell `$2A`, loaded from the TRACK/INSTRUMENT switch `$06` | code |

The byte-level view is in [file-formats.md](file-formats.md).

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
| O4 | Is the `$7CF`–`$7FF` tail NEC's chip-test block (K4)? | compare the TB-303's `d650c-133` and the related µPD553 images; see [../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md) |
| O5 | Was the factory loader really the way Roland loaded the patterns, and what were the two paths in L8 for? | a Roland document or the fixture |


# Roland TR-606: hardware

The CPU identity, clock and SRAMs are **documented** by the [TR-606 Service Notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) and **reported** by
[MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp); the instrument count and capacity are **documented** in the owner's manual; the
port map and the bit uses are **documented** by the service notes' µPD650C functional description and main-board
schematic, and match how the ROM drives each port. See [sources.md](sources.md).

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NEC **µPD650C-128**: a 4-bit µCOM-43 family microcontroller, CMOS, with 2 KB internal mask ROM, 96 × 4 internal RAM and nine I/O ports A–I; no address bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); documented |
| H2 | Program memory | mask ROM inside the CPU, rated 2,000 × 8 bits; the image is 2,048 bytes | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H3 | CPU RAM | 96 × 4 bits, inside the CPU | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H4 | CPU clock | an LC oscillator (TI S74230); the service notes give the **CPU clock rate as 2.2 µs** per clock (MAME runs the core at 454,545 Hz, ~2.2 µs) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H5 | Scan / tempo tick | an **external interrupt** drives the whole panel scan, sync read and trigger service; the service notes give its period as **1.8 ms** (MAME's `irq_clock` is 1,800 µs). The TEMPO CLOCK is **~8 ms at maximum tempo** | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H6 | Pattern / song memory | 2 × NEC **µPD444C** 1K × 4 static CMOS SRAM = **2,048 nibbles**, battery-backed; a flashing RUN LED warns of a low memory battery | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); documented |
| H7 | Sound engine | all analogue: 7 voices — **BD, SD, Low Tom, High Tom, Cymbal, Open HH, Closed HH** — plus a shared **Accent**; up to 8 simultaneous triggers (7 + accent). No PCM | documented |
| H8 | Capacity | **32 patterns** (two groups of 16) and **8 tracks** of 64 bars; a track can run on into the following tracks' memory, up to 256 bars. Held in the battery-backed RAM. No built-in backup or restore | documented |
| H9 | I/O | DIN SYNC in/out (a rear master/slave switch), two +15 V trigger outputs, the CSQ/trigger connections and a pedal start. **No MIDI, no CV/gate, no cassette interface** | documented; code (no such routine) |

## Chips

The CPU has **no address bus**: everything, the SRAM included, hangs off its ports, so the "ports" column stands
in for an address/data bus.

| ID | Ref | Part | Role | Ports | Tag |
|---|---|---|---|---|---|
| C1 | IC4 | NEC µPD650C-128 | the CPU: panel scan, pattern and song memory, instrument data, the common trigger | — | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C2 | IC7, IC8 | 2 × µPD444C, 1K × 4 static CMOS | pattern and song memory, battery-backed (2,048 nibbles) | data PC; address PD, PF, PE0–1; select PE2–3 | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C3 | — | LC oscillator (TI S74230) | the CPU clock | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C4 | — | external interrupt oscillator | the 1.8 ms scan/tempo tick on the CPU's interrupt input | INT | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |

## Memory map

The ports are the whole memory and I/O map. **The port assignments in this section are documented** by the TR-606
Service Notes (the µPD650C functional description lists each port's function and the main-board schematic shows IC4
driving IC7/IC8), and they match how the ROM drives each port. The service notes' port functions: PA/PB = inputs
from the STEP / RHYTHM-SELECT switches (PA also the STATUS group when the gate is open); PC = RAM data in/out;
PD = memory addresses; PE and PF = memory addresses **and** INSTRUMENT DATA, PE2–3 also the chip select; PG = the
step-LED drive; PH = scan outputs / the STATUS gate; PI = Memory /WE, Memory /CE and the Trigger Pulse (INSTRUMENT)
output.

### Ports

| ID | Port | Dir | Use | Tag |
|---|---|---|---|---|
| P1 | H | out | panel scan columns, one of four driven low; **all high = the status gate opens** and the sync lines appear on port A | documented (service notes); code |
| P2 | A | in | with PH all high: the four STATUS / sync lines; with a column driven: that column's switch/encoder nibble → RAM `$04`–`$07` | documented (service notes); code |
| P3 | B | in | the step / pattern key returns of the driven column → RAM `$00`–`$03`; **bit 0 at reset = the factory-loader request**, and bit 0 also carries the loader's strobe | documented (service notes); code (`$0F7`, loader) |
| P4 | C | I/O | external SRAM data nibble | documented (service notes); code |
| P5 | D | out | RAM A0–A3 (the pattern number) | documented (service notes); code |
| P6 | E | out | RAM A8, A9 (bits 0, 1) and the chip select (bits 2, 3), time-shared with INSTRUMENT DATA (CH, OH, CY, HT) | documented (service notes); code |
| P7 | F | out | RAM A4–A7 (the step number), time-shared with INSTRUMENT DATA (voice slots LT, SD, BD, AC) | documented (service notes); code |
| P8 | G | out | the 16 step LEDs, four rows sourced from RAM `$0C`–`$0F`, held until the next interrupt | documented (service notes); code |
| P9 | I | out | Memory /WE (bit 0), Memory /CE (bit 1), **the Trigger Pulse / common analog voice trigger (bit 2)** | documented (service notes); code (the interrupt) |

### Status lines on port A

With no column driven (PH all high, the status gate open), port A carries the STATUS / sync lines. The service
notes document the rear SYNC jack as **pin 1 RUN/STOP, pin 2 GND, pin 3 TEMPO CLOCK, pin 4 TAP**, and the STATUS
group on port A as bit 0 = START/STOP, bit 3 = TEMPO CLOCK, bit 1 = TAP. There is **no RESET line** on the 606
(unlike the 808). Port-A bit 2 is wired to DIN pin 5, but the sequencer ignores it. The CPU's use of each bit matches the code.

| ID | PA bit | Use | Tag |
|---|---|---|---|
| A1 | 0 | **START/STOP** (SYNC pin 1 RUN/STOP), read as a level (stored in RAM `$0B` bit 0, tested at `$28C`, `$32C`, `$751`, `$7A6`); no edge needed | documented; code |
| A2 | 1 | **TAP** (SYNC pin 4; panel SW24 — the 606 does have a TAP button); an edge sets flag F1 | documented; code |
| A3 | 2 | wired to DIN SYNC **pin 5** through Q7; the sequencer never tests it, so a signal there does nothing. The factory loader reads it as data bit 2 | documented; code |
| A4 | 3 | the **TEMPO CLOCK** (SYNC pin 3): each rising edge sets flag F0 and advances the step counter. Both the internal tempo oscillator and DIN-sync-in reach the CPU on this one line | documented; code |

### External SRAM (the two µPD444C, 2,048 nibbles)

Addressed by chip-enable (PE bits 2–3) plus A9–A0, one nibble per cell. A pattern cell is addressed from `$22` (pattern,
port D) and `$21` (step, port F); a track cell from `$1A` (port F), `$1B` (port D) and `$1C` (port E, its top two bits
forced high), driven out by `sub_624`. A read is `sub_004` (strobe PI1, read PC); a write is `sub_00C` + `sub_00E` (data to
PC, pulse PI0 / PI1). What the cells hold is in [file-formats.md](file-formats.md) (documented; code).

### CPU internal RAM (96 × 4)

Read from the code, and seen in use when running the program in a model of the board.

| ID | Cells | Use | Tag |
|---|---|---|---|
| N1 | `$00`–`$03` | the scanned key columns | code |
| N2 | `$04`–`$07` | the scanned switches: `$04` MODE (bit 0 = a WRITE position, bit 1 = a TRACK position), `$05` SCALE, `$06` TRACK/INSTRUMENT, `$07` CLEAR/RESET (bit 0), FUNCTION (bit 1), PATTERN GROUP (bit 2) | documented; code |
| N3 | `$08` | LED mask of the chosen pattern or chain | code |
| N4 | `$09` | the resting value of port E: bit 0 = pattern group, bits 2–3 = chip select (init 12) | code |
| N5 | `$0A` | edge-flag byte | code |
| N6 | `$0B` | the STATUS-line snapshot (bit 0 = START/STOP level: the unit is running) | code |
| N7 | `$0C`–`$0F` | the four LED rows | code |
| N8 | `$12`, `$13` | the chosen pattern, and how many more are chained after it | code |
| N9 | `$17` | the interrupt scan-slot counter (init 6) | code |
| N10 | `$19` | the per-column key-capture arm (a one-shot request latch) | code |
| N11 | `$1A`, `$1B`, `$1C` | the address of the current bar in track memory | code |
| N12 | `$20`, `$21`, `$22` | clocks within the step, counted against the scale value `$10`; the step, against the last step `$11`; the pattern playing | code |
| N13 | `$2A` | the track, 0–7, loaded from the TRACK/INSTRUMENT switch (`$06`) | code |
| N14 | F0–F2 | F0 tempo-clock level, F1 second-line edge / loader-mode flag, F2 the pending-trigger request | code |

Timer constants (`STM`): `$80` = 1 (reset), `$81` = 2 (trigger width), `$88` = 9 (step interval), `$A8` = 41 (a
delay loop) (code).

### Interrupt (the whole panel / sync / trigger service)

Every ~1.8 ms (`$03C`), the CPU: saves context (`XHR` / `XLS` / `XAZ`); if flag F2 is set, raises the common
trigger on PI2 and starts a width timer (`STM $81` = 2 units); opens the status gate (PH = 15) and reads port A;
edge-detects the tempo clock (PA bit 3 → F0) and a second line (PA bit 1 → F1) against the status snapshot `$0B`;
then dispatches with `JPA` on the scan-slot counter `$17`, running **one of four scan columns** (slot sequence
6 → 14 → 12 → 13, a full panel every ~7.2 ms): it drives one column low on port H, puts an LED-row nibble on port
G, reads the step keys on port B into `$00`–`$03` (gated by the per-column arm `$19`), and reads a switch/encoder
nibble on port A into `$04`–`$07`. It ends the trigger pulse later in the same interrupt (`$0D2`–`$0D8`: wait the
timer, drop PI2, clear F2) and returns `EI; RT` (code).

So the status lines are read every ~1.8 ms and each column every ~7.2 ms; the column stays driven after the return
until the next interrupt (code; inferred).

### Instrument triggering

The step engine requests a hit with `SFB 2` (`$320` / `$376`) and busy-waits on `FBF 2` until the next interrupt
emits the common-trigger pulse on PI2, so **the trigger is raised inside the ~1.8 ms interrupt**. This differs from
the TR-808, which pulses its common trigger from the main loop; it ties every 606 hit to the scan grid (code; see
[midi-undocumented.md](midi-undocumented.md)).

## Sources

[MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) for the CPU,
clock, SRAM identity and the ROM hashes; the TR-606 Service Notes for the port map, the STATUS / SYNC inputs, the
clock/interrupt timings and the INSTRUMENT-DATA layout; the owner's manual for the voices, accent, capacity and the
sync switch. No 606 unit was examined. See [sources.md](sources.md).

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Does a real unit behave as the program does in the board model? | a unit |


# Roland TR-606: boot and firmware

Read from the image; no unit. The image was run in a µCOM-43 model of the board (see the [README](README.md)).

## Firmware images

The program is a **mask ROM inside the CPU** (NEC µPD650C, mask code 128): 2,048 bytes of µCOM-43 code, with no
external program memory and no way to change it short of replacing the chip (code; reported).

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | µPD650C-**128** is the only 606 build known; no document names a second | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| V2 | Image | 2,048 bytes. MAME's 0.289 ROM set lists it as `d650c-128.ic4` (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`), in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp). The copy read here matches those hashes; its SHA-256 is in [sources.md](sources.md) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); hashes computed |
| V3 | Siblings | TR-808 = µPD650C-085 ([../tr-808/](../tr-808/)), TB-303 = µPD650C-133 (not read here). The three programs are compared in [../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md) | code (the 808 image); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |

The image has no header, checksum or version string; it is the µCOM-43 program from address `$000`. Beyond the
2,000 bytes NEC rates the part for sits an unreached 49-byte tail (`$7CF`–`$7FF`) byte-identical to the TR-808
image, see [midi-undocumented.md](midi-undocumented.md). Short `db` gaps (`$645`–`$655`, `$7B3`–`$7B9`, `$5FF`)
are not yet characterised (code).

## Boot sequence

### Reset

From `$000` (code):

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Clear | internal RAM `$0DE`–`$0E4` cleared | code |
| R2 | Defaults | seed RAM `$09` = 12, `$1D` = 1 and the interrupt scan-slot `$17` = 6 (`$0E5`–`$0F2`) | code |
| R3 | Status gate | drive port H = 15 (all columns high, the status gate open) | code |
| R4 | **Factory-loader test** | at `$0F7` the program tests **port B bit 0**. If it is **low** → `EI`; `STM $80` (start the timer); `JMP $211` into the normal foreground loop. If it is **high** → `JMP $7C0` into the factory loader, **with interrupts left disabled** (the `EI` is bypassed) | code |
| R5 | No RAM test | there is no power-on RAM test, LED self-test or key-combination test (see below) | code |

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only port B bit 0, with no panel column
driven, so no key held at power-on is seen; there is no RAM test and no diagnostic LED pattern (code). The 606's
own service procedure is analogue (clock, interrupt and tempo trimming), not a firmware mode.

The three hidden paths can't be reached from the panel and are all in [midi-undocumented.md](midi-undocumented.md):

- the **factory RAM loader** (a fixture holding port B bit 0 high at reset; `$0F7` → `$0F9` `JMP $7C0`), which
  writes the pattern RAM one-way and then rejoins normal flow at `$133`. Port B bit 0 is wired to DIN SYNC pin 2;
- **two memory walks** entered from the SCALE switch's column by lines no switch drives, one of which overwrites all memory;
- the **unreached 49-byte tail** (`$7CF`–`$7FF`), which nothing jumps to.

### Compared with the TR-808

Roland's TR-808 program (µPD650C-085) was read beside this one ([../tr-808/](../tr-808/)). The two share the
slot-dispatched panel/sync interrupt, the RAM strobe conventions, the same PB0 factory loader and the identical
unreached tail. They differ in three ways visible at boot and run time:

| ID | Item | TR-606 | TR-808 | Tag |
|---|---|---|---|---|
| C1 | Loader address order | PF → PD → PE | PF → PE → PD | code |
| C2 | After the loader | clears flag F1 and **rejoins normal flow at `$133`** | **halts** in a one-instruction loop | code |
| C3 | Trigger timing | raised **inside the ~1.8 ms interrupt** (quantised to the scan grid) | pulsed from the main loop | code |

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode
(code; reported). The only loader in the image fills the pattern RAM, not the program. Changing the program means
replacing the CPU.

uPD650C-socket replacement boards, for comparison only (none examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware in the µPD650C socket (a TB-303 project on the shared platform) | reported ([djphazer/OS-303](https://github.com/djphazer/OS-303)) |
| U2 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | an AT90USB1286 board in the µPD650C socket with new firmware; a TR-808 project whose scan-matrix maps and emulator notes apply to the shared platform | reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Is the `$7CF`–`$7FF` tail NEC's test code? | compare other µPD650C images (the TB-303's `d650c-133`) and the related µPD553 for the same bytes; see [../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md) |
| Q2 | Was there ever a second 606 mask code? | a dump from a late unit |
| Q3 | The levels and timing Roland's fixture used. Every line the loader uses is on the DIN SYNC socket (documented: schematic) | the fixture, or a Roland document |


# Roland TR-606: file and filesystem formats

The firmware image is in [boot-and-firmware.md](boot-and-firmware.md). The TR-606 has no MIDI and no data port, so
its stored data never travels anywhere: this file is the model of the battery RAM as the program reads and writes
it. The address lines and the slot→voice map are **documented** by the TR-606 Service Notes; what the cells hold was read
from the code and seen again when running the program in a model of the board.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: 2 × µPD444C 1K × 4 static CMOS (IC7, IC8; 2,048 nibbles), battery-backed | the 32 patterns with their scale and last step, and the 8 tracks with their D.C. bar, D.S. bar and pattern group | the panel only; at the factory, the hidden RAM loader ([midi-undocumented.md](midi-undocumented.md) L1–L7) | documented; code |
| S2 | tape, cartridge, data port | **none** | — | documented; code (no such routine) |

The SRAMs sit on the CPU's ports, not on a bus: an address is a chip-enable (PE bits 2–3) plus A9–A0, and each
cell is one nibble ([hardware.md](hardware.md)). A pattern cell is addressed from `$22` (pattern) and `$21` (step); a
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


# Roland TR-606: menu map

The TR-606 has no screen and no menus. The **MODE knob** picks one of four modes, RUN/STOP runs or stops it, and what
every other button does depends on both. Holding FUNCTION opens a short-lived view; letting go ends it.

Turning MODE while the unit runs changes the mode at once, and the turn itself writes nothing if no button was pressed just
before (H11), unlike on the [TR-808](../tr-808/menu-map.md). What you press afterwards can write, though, and not always where the knobs point (H8).

Covers the original Drumatix of 1981, not the Cyclone [TT-606](../tt606/menu-map.md), from the
[owner's manual](https://static.roland.com/assets/media/pdf/TR-606_OM.pdf), the
[service notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) and the CPU's program. **No unit
was examined.** `code` means read in the program and seen again when running the program in a model of the board. All
modes are covered. The format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

In this page `hold X` is pressing X and keeping it down, `release X` is letting go, and `X+Y` is holding X and pressing
Y: the order matters. SELECTOR 1–16 are the sixteen keys along the bottom. The **D.C. bar** is the last bar of a track;
the **D.S. bar** (marked with the sign 𝄋) is the bar TAP jumps back to.

There is no MIDI. Three signals on the DIN SYNC socket and one pedal jack stand in for controls; see Remote navigation.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | four positions, in this order: TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE | none | documented |
| C2 | TRACK/INSTRUMENT | eight positions: AC, BD, SD, LT, HT, CY, OH, CH in PATTERN WRITE; track 1–8 in the two track modes | none | documented |
| C3 | RUN/STOP | starts and stops. With the SYNC switch at INPUT it does nothing to the sequencer, though by the schematic it still flips the run latch, so the unit may start when the switch goes back to OUTPUT | pedal jack (SYNC at OUTPUT); or DIN SYNC pin 1, a level, high = run (SYNC at INPUT) | documented; inferred (the latch) |
| C4 | SELECTOR 1–16 | choose a pattern, write a step or type a bar number (C13–C15) | none | documented |
| C5 | PATTERN GROUP | group I or II of 16 patterns; in TRACK WRITE, running, sets the D.S. bar (C16) | none | documented |
| C6 | CLEAR/RESET | erases, goes back to bar 1, or sets the D.C. bar (C17) | none | documented |
| C7 | TAP | writes a step, restarts the pattern, moves on a bar, stores a bar or jumps to the D.S. bar (C18) | DIN SYNC pin 4, in either position of the SYNC switch | documented |
| C8 | FUNCTION | held: shows the bar number or the beats; changes what other buttons do (C19–C23) | none | documented |
| C9 | SCALE | steps to a beat: 1 = 4, 2 = 8, 3 = 3, 4 = 6. **Read only while FUNCTION is held** in PATTERN WRITE, running | none | documented; code |
| C10 | TEMPO | 40–300 beats a minute; no effect on the state, not stored | DIN SYNC pin 3, the clock, replaces it (SYNC at INPUT) | documented |
| C11 | SYNC switch (rear) | OUTPUT: runs by itself. INPUT: start, stop and tempo come from the socket | none | documented |
| C12 | POWER/VOLUME, six mix knobs | no effect on the state | none | documented |

### What each button does in each mode

"—" = nothing. PP = PATTERN PLAY, PW = PATTERN WRITE, TP = TRACK PLAY, TW = TRACK WRITE. **Bold** = changes the memory.

| ID | Button | PP, stopped | PW, stopped | TP, stopped | TW, stopped | PP, running | PW, running | TP, running | TW, running | Tag |
|---|---|---|---|---|---|---|---|---|---|---|
| C13 | SELECTOR | choose the pattern | choose the pattern | — | — | choose the next pattern | **step on or off** | — | choose a pattern to try | documented; code (—) |
| C14 | two SELECTOR keys in one block (1–4, 5–8, 9–12, 13–16) | chain | chain | — | — | chain | **only the lower step** | — | chain | documented; code (—, the lower step) |
| C15 | two SELECTOR keys in different blocks | the lower pattern | the lower pattern | — | — | the lower pattern | **only the lower step** | — | the lower pattern | code |
| C16 | PATTERN GROUP | change group | change group | — | **change the whole track's group** | — | — | — | **this bar = D.S. bar** | documented; code (— in PW and TP, running) |
| C17 | CLEAR/RESET | — | with SELECTOR held: **erases the pattern** | to bar 1 | to bar 1 | — | **erases the instrument as it passes** | — | **this bar = D.C. bar** | documented; code (— in PP, stopped) |
| C18 | TAP | — | — | next bar | next bar | restart from step 1 | **write a step** | jump to the D.S. bar | **store the bar**, next bar | documented; code (—) |
| C19 | FUNCTION | — | — | bar number | bar number | — | beats; **stores SCALE** | bar playing | bar playing | documented; code (— in PP) |
| C20 | FUNCTION+SELECTOR | as without | as without | type a bar number | type a bar number; **15 deletes, 16 inserts** | as without | **last step** | — | as without: no number, DEL or INS | documented; code (as without, —) |
| C21 | FUNCTION+CLEAR/RESET | — | — | shows the D.C. bar | shows the D.C. bar | — | **erases and stores SCALE** | — | **sets the D.C. bar**, not shows it | documented (stopped); code |
| C22 | FUNCTION+PATTERN GROUP | changes group | changes group | shows the D.S. bar | shows the D.S. bar | — | **stores SCALE** | — | **sets the D.S. bar**, not shows it | documented (TP and TW, stopped); code |
| C23 | FUNCTION+TAP | — | — | next bar | next bar | restart | **write a step** | jump to the D.S. bar | **store the bar** | code |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    stopped_pattern_play --> stopped_pattern_write: turn MODE
    stopped_pattern_play --> stopped_track_play: turn MODE
    stopped_track_play --> stopped_track_write: turn MODE
    stopped_pattern_play --> running_pattern_play: RUN
    stopped_pattern_write --> running_pattern_write: RUN
    stopped_track_play --> running_track_play: RUN
    stopped_track_write --> running_track_write: RUN
    running_pattern_play --> running_pattern_write: turn MODE
    running_pattern_play --> running_track_play: turn MODE
    running_track_play --> running_track_write: turn MODE
    stopped_track_play --> hold_bar_number: hold FUNCTION
    stopped_track_write --> hold_bar_number: hold FUNCTION
    hold_bar_number --> hold_dc_bar: hold CLEAR
    hold_bar_number --> hold_ds_bar: hold GROUP
    running_pattern_write --> hold_beats: hold FUNCTION (stores SCALE)
    running_track_play --> hold_bar_playing: hold FUNCTION
    running_track_write --> hold_bar_playing: hold FUNCTION
```

All of these go both ways: MODE turns back, RUN/STOP stops, a button is let go. Power-on leads to whichever stopped
state the MODE knob is at.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | knob at PATTERN PLAY, RUN LED out. The chosen pattern flashes; the rest of a chain is lit. After power-on: pattern 1 of group I | (home) | the pattern, a chain, the group; none of it is stored | documented; code (power-on choice) |
| S2 | `stopped.pattern-write` | knob at PATTERN WRITE, RUN LED out. The chosen pattern flashes, the rest of a chain is lit. (The manual says twice that it flashes, and once that it stops flashing here) | MODE=PATTERN WRITE | the pattern or chain to write, the group; erasing a pattern | documented; code (documented and code disagree in one place) |
| S3 | `stopped.track-play` | knob at TRACK PLAY. The pattern **stored in the current bar** flashes; the group LED is the track's | MODE=TRACK PLAY | the track, the bar to start from | documented; code |
| S4 | `stopped.track-write` | knob at TRACK WRITE. Looks like `stopped.track-play` | MODE=TRACK WRITE | the track, the bar, the track's group; deleting and inserting bars | documented; code |
| S5 | `running.pattern-play` | RUN LED on, a light runs along the steps. Patterns of a chain stay lit and the one playing flashes; after a new choice the new pattern lights at once, before it plays | RUN/STOP | the next pattern or chain | documented; code (LEDs) |
| S6 | `running.pattern-write` | the written steps of the chosen instrument, and a running light that turns a written step briefly **dark** | MODE=PATTERN WRITE, RUN/STOP | steps, last step, scale, of the pattern **now playing** (in a chain each has its own) | documented; code (LEDs) |
| S7 | `running.track-play` | the running light, and the pattern of the bar playing | MODE=TRACK PLAY, RUN/STOP | nothing is stored. Another TRACK position takes over after the D.C. bar | documented; code (the track change) |
| S8 | `running.track-write` | the running light and one pattern lit: **one bar repeats**, and nothing moves on until TAP | MODE=TRACK WRITE, RUN/STOP | the patterns of the track, the D.C. bar, the D.S. bar | documented; code |
| S9 | `hold.bar-number` | the number of the current bar (see below) | MODE=TRACK PLAY, hold FUNCTION | the bar to go to; in TRACK WRITE, DEL and INS | documented |
| S10 | `hold.dc-bar` | the number of the D.C. bar | MODE=TRACK PLAY, hold FUNCTION, hold CLEAR/RESET | | documented |
| S11 | `hold.ds-bar` | the number of the D.S. bar | MODE=TRACK PLAY, hold FUNCTION, hold PATTERN GROUP | | documented |
| S12 | `hold.bar-playing` | the number of the bar playing | MODE=TRACK PLAY, RUN/STOP, hold FUNCTION | | documented |
| S13 | `hold.beats` | the first step of each beat lit, with the running light. A new SCALE setting shows from the next bar | MODE=PATTERN WRITE, RUN/STOP, hold FUNCTION | the last step; the scale is stored just by being here | documented; code |

### How to read the LEDs

- **Bar numbers** are lit on the keys by their lower labels: 1–9, `0` (key 10), `100` (11), `200` (12). Hundreds and
  tens are steady, the ones flash [documented; code]. If tens and ones are the same digit, that one LED stays on most of
  the time: bar 11 is key 1, mostly lit [code].
- **The group LED** blinks to the other lamp for a moment when the unit accepts CLEAR/RESET, TAP, DEL or INS, and, while
  TRACK WRITE runs, CLEAR/RESET and PATTERN GROUP [documented (clearing a pattern); code].
- **Stopped, the flashing follows the tempo**, once a beat. With the SYNC switch at INPUT and no clock coming in, the
  LED freezes lit or dark, so the panel can look dead while the buttons still work [code].
- **RUN LED** flashing, or dark while the unit runs: change the batteries [documented].

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.*` | whatever the MODE knob is at. Nothing is written, and no key held at power-on has a special function | none | documented; code |
| M2 | `off` | power-on | `running.*` | only with SYNC at INPUT and pin 1 already high: it starts as soon as clocks come | none | code |
| M3 | `stopped.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | from a track mode, the pattern of the bar you were at is chosen, and the track's group | none | documented; code (what is chosen) |
| M4 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | from a track mode, as in M3 | none | documented; code (what is chosen) |
| M5 | `stopped.*` | MODE=TRACK PLAY | `stopped.track-play` | the bar is kept from the last time in a track mode; a pattern or chain chosen before is forgotten | none | documented; code (what is kept) |
| M6 | `stopped.*` | MODE=TRACK WRITE | `stopped.track-write` | from a pattern mode, as in M5 | none | documented; code (what is kept) |
| M7 | `running.*` | MODE=PATTERN PLAY | `running.pattern-play` | at once; the pattern plays on | none | code |
| M8 | `running.*` | MODE=PATTERN WRITE | `running.pattern-write` | at once; the pattern playing is now the one the keys change. With FUNCTION held during the turn, SCALE is stored at once | none | code |
| M9 | `running.*` | MODE=TRACK PLAY | `running.track-play` | at once; the pattern or whole chain finishes, then a track goes on from the bar **after** the current one, in the group in use until the D.C. bar. **Which track: H8**; the one at the knob takes over after that D.C. bar | none | code |
| M10 | `running.*` | MODE=TRACK WRITE | `running.track-write` | at once; the pattern, or chain, repeats. **Which track it writes: H8** | none | code |
| M11 | `stopped.*` | RUN/STOP | `running.=` | pattern modes: from the start of the pattern or chain. Track modes: from step 1 of the current bar, not of the track | pedal; DIN pin 1 | documented; code (where it starts) |
| M12 | `running.*` | RUN/STOP | `stopped.=` | track modes stay at the bar they stopped in | pedal; DIN pin 1 | documented; code (the bar) |
| M13 | `stopped.pattern-play`, `stopped.pattern-write` | SELECTOR | same | chooses the pattern; two keys of one block together choose a chain | none | documented |
| M14 | `stopped.pattern-play`, `stopped.pattern-write` | PATTERN GROUP | same | changes group; not possible while running | none | documented |
| M15 | `stopped.pattern-write` | SELECTOR+CLEAR/RESET | same | **erases** the pattern or the whole chain at once; scale and last step stay. SELECTOR must go down first: the other way round only chooses | none | documented; code (the order) |
| M16 | `stopped.track-play`, `stopped.track-write` | CLEAR/RESET | same | goes to bar 1 | none | documented |
| M17 | `stopped.track-play`, `stopped.track-write` | TAP | same | goes to the next bar, past the D.C. bar too | DIN pin 4 | documented; code (past the D.C. bar) |
| M18 | `stopped.track-play`, `stopped.track-write` | TRACK/INSTRUMENT | same | the other track, **at the same bar number**: press CLEAR/RESET | none | documented; code (the bar) |
| M19 | `stopped.track-play`, `stopped.track-write` | hold FUNCTION | `hold.bar-number` | | none | documented |
| M20 | `hold.bar-number` | SELECTOR 1–12 | same | types a bar number, hundreds first; each key moves the bar at once (T7) | none | documented; code (at once) |
| M21 | `hold.bar-number` | hold CLEAR/RESET | `hold.dc-bar` | FUNCTION goes down first: CLEAR/RESET first also goes to bar 1 | none | documented; code (the order) |
| M22 | `hold.dc-bar` | release CLEAR/RESET | `hold.bar-number` | the current bar is unchanged | none | code |
| M23 | `hold.bar-number` | hold PATTERN GROUP | `hold.ds-bar` | FUNCTION goes down first: see H4 | none | documented; code (the order) |
| M24 | `hold.ds-bar` | release PATTERN GROUP | `hold.bar-number` | the current bar is unchanged | none | code |
| M25 | `hold.bar-number` | RUN/STOP | `hold.bar-playing` | | pedal; DIN pin 1 | code |
| M26 | `hold.bar-playing` | RUN/STOP | `hold.bar-number` | | pedal; DIN pin 1 | code |
| M27 | `hold.bar-number`, `hold.bar-playing`, `hold.beats` | release FUNCTION | back | | none | documented; code |
| M28 | `stopped.track-write` | FUNCTION+SELECTOR 15 | same | DEL: **deletes** the current bar; later bars up to the D.C. bar move down, and the D.C. bar with them. Not for a track of one bar (H5) | none | documented; code (how far) |
| M29 | `stopped.track-write` | FUNCTION+SELECTOR 16 | same | INS: later bars up to the D.C. bar move up, and the D.C. bar with them; the current bar is then there twice | none | documented; code (how far) |
| M30 | `stopped.track-write` | PATTERN GROUP | same | **stores** the other group for the whole track at once | none | documented; code (at once) |
| M31 | `running.pattern-play` | SELECTOR | same | the new pattern or chain starts at the end of the bar; if a chain is playing, when the whole chain has finished | none | documented; code (the chain) |
| M32 | `running.pattern-play` | TAP | same | starts again at once from step 1; a chain from its first pattern. A pattern waiting to start, starts now | DIN pin 4 | documented; code (the waiting one) |
| M33 | `running.pattern-write` | SELECTOR | same | **writes** the step, or takes it out. Steps past the last step can be written, but stay dark and silent | none | documented; code (past the last step) |
| M34 | `running.pattern-write` | TAP | same | **writes** the chosen instrument at the nearest step | DIN pin 4 | documented; code (nearest) |
| M35 | `running.pattern-write` | CLEAR/RESET | same | **erases** the chosen instrument on each step that passes while it is down | none | documented; code |
| M36 | `running.pattern-write` | hold FUNCTION | `hold.beats` | **stores** the SCALE setting in the pattern playing, on every step while it is down; it acts from the next bar | none | documented; code (every step, the next bar) |
| M37 | `hold.beats` | SELECTOR | same | **sets** the last step, which acts from the next bar. Steps past it are kept, and come back if the pattern is made longer | none | documented; code (the next bar, kept) |
| M38 | `running.track-play` | TAP | same | at the end of the bar, jumps to the D.S. bar and goes on from there. The manual also says "immediately" in one place | DIN pin 4 | documented; code |
| M39 | `running.track-play`, `running.track-write` | hold FUNCTION | `hold.bar-playing` | | none | documented |
| M40 | `running.track-write` | SELECTOR | same | plays the pattern or chain from the next bar on, to try it; after a chain, when the whole chain has finished. **Not stored**: STOP without TAP loses it | none | documented; code (STOP) |
| M41 | `running.track-write` | TAP | same | **stores** the pattern chosen last in the current bar, even if it isn't playing yet, and goes to the next bar. A chain fills as many bars as it has patterns | DIN pin 4 | documented; code (not playing yet) |
| M42 | `running.track-write` | CLEAR/RESET | same | **sets** the D.C. bar to the current bar. Press it before TAP: after TAP it marks the next bar | none | documented |
| M43 | `running.track-write` | PATTERN GROUP | same | **sets** the D.S. bar to the current bar, before TAP too | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | PATTERN GROUP, SELECTOR, RUN/STOP | documented |
| T2 | Play up to four patterns in a row | `stopped.pattern-play` | press the first and last key of the run together, both in one block of four | documented |
| T3 | Write a pattern step by step | `stopped.pattern-write` | SELECTOR, hold it and press CLEAR/RESET, RUN/STOP, set SCALE, hold FUNCTION and press the last step, choose an instrument, press steps. The same key takes a step out | documented |
| T4 | Write a pattern by hand | `running.pattern-write` | choose an instrument, TAP in time; hold CLEAR/RESET to take it out again | documented |
| T5 | Change only the scale or the length | `running.pattern-write` | set SCALE, hold FUNCTION, press the last step if it changes. **Keep FUNCTION down for a whole step more** (H6) | documented; code (how long) |
| T6 | Play a track from the top | `stopped.track-play` | choose the track, CLEAR/RESET, RUN/STOP | documented |
| T7 | Go to a bar by number | `hold.bar-number` | 100 or 200 first, then tens, then ones: bar 115 is keys 11, 1, 5; bar 20 is 2, 10. Let FUNCTION go before typing another number. Over 256 it starts again at 1, though the typed number is shown | documented; code (over 256) |
| T8 | Compose a track | `stopped.track-write` | choose the track, PATTERN GROUP, CLEAR/RESET, RUN/STOP; SELECTOR and TAP for each bar; at the last one SELECTOR, **CLEAR/RESET, then TAP**; RUN/STOP. Then CLEAR/RESET, or it starts past the end (H7) | documented; code (the last reset) |
| T9 | End a track with a chain | `running.track-write` | store the chain without its last pattern (SELECTOR keys, TAP), then that pattern alone with SELECTOR, CLEAR/RESET, TAP. With a chain chosen, CLEAR/RESET puts the D.C. bar on the **first** bar of the chain | code |
| T10 | Change one bar | `stopped.track-write` | FUNCTION and the number, RUN/STOP, SELECTOR, TAP, RUN/STOP | documented |
| T11 | Make a track shorter by its last bar | `stopped.track-write` | go to the bar before the last, RUN/STOP, CLEAR/RESET, RUN/STOP. Don't use DEL for this (H5) | code |
| T12 | Insert or delete a bar | `stopped.track-write` | go to the bar, **let FUNCTION go**, hold it again, press 16 (INS) or 15 (DEL). After an insert, write the new pattern in the bar (T10) | documented |
| T13 | Use more than 64 bars | `stopped.track-write` | write on past bar 64: the next tracks' memory is used, 256 bars at most. Track 8 alone holds 256. The group is that of the track you started in | documented; code (the group) |
| T14 | Follow another unit's clock | `stopped.pattern-play` | SYNC switch to INPUT; the other unit starts, stops and sets the tempo | documented |

## Take care

Patterns and tracks are changed in battery-backed memory **as you press the button**: there is no save step and no undo
[code; documented (the backup)]. PATTERN PLAY is the safe position: no button there writes anything, stopped or running
[code].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M15 | erases all instruments of the pattern, or of every pattern in the chain | documented; code |
| H2 | M33, M34, M35 | change the pattern playing. With a chain, that may not be the one you were looking at a moment ago | documented; code |
| H3 | M41, M42, M43 | overwrite the bar, or move the end or the return point of the track. With FUNCTION held while running, CLEAR/RESET and PATTERN GROUP **set** the D.C. and D.S. bars; they show them only when stopped | documented; code (with FUNCTION) |
| H4 | M30 | every bar of the track now plays the other group. It also happens when PATTERN GROUP goes down **before** FUNCTION to show the D.S. bar, the order one page of the manual gives | documented; code (the order) |
| H5 | M28, M29 | DEL on the D.C. bar or past it, and INS past it, don't stop at the end of the track: 256 bars are moved by one, **through up to three of the tracks that follow**. Neither moves the D.S. bar. The bars before the current one shift too. DEL on bar 1 of a one-bar track makes bar 256 its D.C. bar. INS in a track that fills its 64 bars pushes its last bar into the next track | code |
| H6 | M36, M37 | the SCALE switch is stored even if you only wanted to see the beats: set it first. Turning MODE to PATTERN WRITE with FUNCTION held stores it too. If FUNCTION is let go too soon after the last-step key, the key **writes a step** instead of the length | documented (the storing); code |
| H7 | Starting a track past its D.C. bar | it doesn't go back to bar 1 but plays on through what is in memory, up to bar 256. You are past the end after composing, or after TAP or a bar number too far; CLEAR/RESET cures it | code |
| H8 | Turning MODE to TRACK WRITE while running | TAP, CLEAR/RESET and PATTERN GROUP then write, but **not into the track the knob shows**: into the one the TRACK/INSTRUMENT knob was at when the unit last stopped, in any mode (track 1 if it hasn't stopped since power-on), at the bar last used. TAP stores a whole chain if one is playing, and only pattern numbers: the track keeps its own group. Stop first | code |
| H11 | Pressing CLEAR/RESET, PATTERN GROUP or TAP just before turning MODE to TRACK WRITE while running | a press already let go is still waiting, and then sets the D.C. or D.S. bar or stores the bar. Leave a whole step between the press and the turn | code |
| H9 | Tracks longer than 64 bars | use the memory of the tracks after them: bar 65 of track 1 is bar 1 of track 2 | documented; code |
| H10 | Changing batteries | the memory lasts about a minute without them | documented |

## Remote navigation

**No.** There is no MIDI, the MODE knob and the other buttons can't be worked from outside, and nothing sends the LEDs,
the mode, the pattern or the bar out: **a script can't read the panel** [code]. With the SYNC switch at OUTPUT it can follow
run/stop (DIN pin 1), the clock (pin 3), the TAP button (pin 4) and the low and high tom trigger jacks [documented]. A
controller can only work whatever the MODE knob was left on:

| ID | Signal | What it can do | Tag |
|---|---|---|---|
| N1 | DIN SYNC pin 1, run/stop, SYNC at INPUT | a level: high runs, low stops. Starting and stopping never write anything, in any mode | documented; code |
| N2 | DIN SYNC pin 3, clock, SYNC at INPUT | 24 pulses to a quarter note. Without it a started unit stands still | code; documented (the steps to a beat, the clock period) |
| N3 | DIN SYNC pin 4, TAP, in either position of the switch | the same as the button: moves on a bar or restarts. **It writes** while PATTERN WRITE or TRACK WRITE runs (M34, M41) | documented; code |
| N4 | Pedal jack | the same as RUN/STOP; each press changes over. DIN pin 1 shows which way, with SYNC at OUTPUT | documented |

- **Before connecting a controller**, set MODE by hand to PATTERN PLAY or TRACK PLAY: in those two no signal can change
  the memory [code].
- **Never hold DIN pin 2 high while switching on.** It is the ground pin, and by the schematic and the code a high level there
  starts a factory loader that overwrites all patterns and tracks ([midi-undocumented.md](midi-undocumented.md), L1–L7).
- **When lost at the panel:** let go of everything, set the SYNC switch to OUTPUT, press RUN/STOP if the RUN LED is on,
  and set MODE to PATTERN PLAY.

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. H5, H7 and H8 most need it: they come only from the program and a model of the board |
| Q2 | How safe turning MODE while running (M7–M10) is on a worn switch. By the schematic, between two positions the program can read only one of the two or PATTERN PLAY, and random turns in the model wrote nothing |
| Q3 | Which group lamp is I: the program starts with the one the board layout puts on the left, next to the label I [inferred] |
| Q4 | Whether switching off while a write position runs can damage the memory. Roland changed the power-on reset circuit during production, from serial 091500 |


# Roland TR-606: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-606 Owner's Manual (Basic and Advanced courses) | — | [Roland's own scan](https://static.roland.com/assets/media/pdf/TR-606_OM.pdf) | the panel and its modes, the 7 voices and accent, the capacity, the rear SYNC switch |
| D2 | [TR-606 Service Notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) (Roland) | first edition 6 January 1982 | [archive.org](https://archive.org/details/synthmanual-roland-tr-606-service-notes) | the µPD650C port map (functional description + main-board schematic), the STATUS / SYNC inputs (SYNC jack pins, the TAP button, no RESET line), the CPU clock / interrupt / TEMPO-CLOCK timings, and the INSTRUMENT-DATA (voice-slot) layout |

Facts are paraphrased from these documents, not quoted. The DIN-pin, port and switch assignments in this folder are
**documented** by the TR-606 Service Notes (the µPD650C functional description and the main-board schematic).

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-606 program, NEC µPD650C-**128** mask ROM | 2,048 | `4c1041440e19d7dbf60bd42cbb93a66e6c75da5ca2c6b392ae59f6abfe7d29d0` | the **MAME 0.289 ROM set**, which lists it as `d650c-128.ic4` (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`), described in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp). The copy read here matches that CRC32 and SHA-1 |

Roland never issued this program as a file. **No firmware image, decoded image or dump is included in this
repository**, and no download of the image is linked; the hashes above are so you can check your own copy.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small µCOM-43 disassembler ported from [MAME's µCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the listing, cross-references and port uses — the same tool as the TR-808 read |
| T2 | [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) | confirming CPU/instruction execution and the loader control flow only: it is a port-less skeleton (`MACHINE_NOT_WORKING | NO_SOUND`, no INPUT_PORTS, no I/O map), so it verifies no port assignment |
| T3 | Ghidra | **not usable**: no µCOM-43 processor module exists |

The program was also run in a µCOM-43 model of the board, wired from the service notes' schematic: panel switches, LEDs, both
SRAMs, the status lines. What was seen there is tagged **code**.

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [MAME `roland_tr606.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) | a skeleton driver: the ROM name and hashes, the CPU clock, the ~1.8 ms interrupt period. No I/O map |
| R2 | [MAME µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the µCOM-4 family CPU core and disassembler that T1 is built from |
| R3 | [furrtek/GB303](https://github.com/furrtek/GB303) | TB-303 die-level and firmware reverse engineering on the shared µPD650C platform |
| R4 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware in the µPD650C socket (TB-303); scan-matrix and socket details that apply to the shared platform |
| R5 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | replacement firmware in the µPD650C socket (TR-808), with a µCOM-43 emulator and scan-matrix maps for the shared platform |
| R6 | [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) | a µCOM-43 disassembler and a µPD553 ROM dumper through the TEST pin (and the finding that TEST mode outputs ROM bytes and runs no code) — relevant to the unreached tail |
| R7 | [notebook.zoeblade.com, µPD650](https://notebook.zoeblade.com/UPD650.html) and [TR-606](https://notebook.zoeblade.com/TR-606.html) | the µPD650C mask codes of the TR-606, TR-808 and TB-303; the 606 voices/accent and technical notes |

The row-by-row firmware lineage across the three Roland µPD650C machines is in
[../compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md); the sibling TR-808 analysis is
at [../tr-808/](../tr-808/), and the modern Cyclone TT-606 clone at [../tt606/](../tt606/).
