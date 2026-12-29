# Roland TR-707: file and filesystem formats

What user data the TR-707 stores and how. The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md);
the handshake that carries a dump over MIDI is in [midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md) and
[midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md). Addresses are for MAME's dump (see [README.md](https://wiki.jamtronix.com/tr-707/index.md)).

Everything here is read from the code. The decoders written for this read have been run only on the ROM's own
factory demo data and on their own encoders: **no dump, tape or cartridge from a real unit has been decoded yet.**

## Storage

| ID | Medium | What it holds | How it is reached | Tag |
|---|---|---|---|---|
| F1 | Battery RAM, 4 KB at `$2000-$2FFF` | 64 patterns, 4 tracks, the MIDI settings, work RAM | directly by the CPU | documented; code |
| F2 | M-64C RAM cartridge | two banks, each the same 3,840-byte layout as `$2000-$2EFF` | one bank at a time through the window `$3000-$3EFF`; **played and edited in place** | code |
| F3 | SysEx bulk dump | `$2000-$2EFF`, 15 blocks of 256 bytes | MIDI (below) | documented; code |
| F4 | Tape | `$2000-$2EFF` with a file number | tape save / load / verify (below) | documented; code |
| F5 | Voice ROMs | the factory sounds; not writable | the voice board's address counters, not the CPU | documented; code |

What travels, by SysEx, tape or cartridge copy, is exactly `$2000-$2EFF` in address order. The tempo (an analogue
knob), the sync mode, transmit-notes mode and table A/B are not stored anywhere. (code)

## Formats

### Battery RAM

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `$2000-$27FF` | pattern step bytes in two planes. Pattern p = group × 16 + n (group A-D = 0-3); plane 0 at `$2000 + $200·group + $10·n + step`, plane 1 at plane 0 + `$100` | code |
| R2 | `$2800-$29FF` | step nibbles at `$2800 + $10·(p mod 32) + step`; groups A and B in the low nibble, C and D in the high nibble | code |
| R3 | `$2A00-$2DE5` | 998 track bars, one byte each = that bar's pattern (for a chain, its first pattern); the four tracks follow one another | code |
| R4 | `$2DE6-$2DED` | four big-endian cumulative bar counts (the ends of tracks I-IV) | code |
| R5 | `$2E00-$2E01` | validity word `$707A` (the 727 uses the same word) | code (`$C0EC`, `$D91F`) |
| R6 | `$2E40-$2E7F` | attribute A, one byte per pattern: bits 0-3 last step − 1; bits 4-5 scale; bit 6 "the next pattern is chained to this one"; bit 7 is **masked off on read, so it has no field meaning** | code |
| R7 | `$2E80-$2EBF` | attribute B, one byte per pattern: bits 0-1 flam interval, bit 3 flam on; bits 4-5 shuffle amount, bit 7 shuffle on; bits 2 and 6 never set | code |
| R8 | `$2DEE-$2DFF`, `$2E02-$2E3F`, `$2EC0-$2EFF` | never referenced by the code, but carried in every dump, tape save and cartridge copy | code (operand census); inferred (indexed accesses cannot all be enumerated) |
| R9 | `$2F00` / `$2F01` | MIDI channel − 1 (factory 9, i.e. channel 10) / OMNI | code (`$D243`, `$EA27`) |
| R10 | `$2F10-$2F4F` | receive note map, notes 35-98: main-key index 0-15; `$10` or above = none | code |
| R11 | `$2F50-$2FFF` | work RAM, cleared at every reset: MIDI-out velocity and note slots, the receive ring `$2F60` (read pointer `$2F82`, write pointer `$2F83`), the transmit ring `$2F90`, the priority bytes `$2FB0` / `$2FB1`, the stack | code (`$C01C`) |

R9-R10 lie outside every dump, tape save and cartridge bank. (code)

### Step encoding

Bit i of plane 0 OR plane 1 fires trigger line i; plane 1 alone selects the second sound of the pair through the
voice-select latch. Line names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); the
rest code.

All rows: code; the line names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)), unless a row says otherwise.

| ID | Bit | Line | Plane 0 only | Plane 1 only | Both planes |
|---|---|---|---|---|---|
| E1 | 0 | BD | BD1 | BD2 | not written by the panel |
| E2 | 1 | SD | SD1 | SD2 | flam (plays SD2, or SD1 after SHIFT + INSTRUMENT, a toggle lost at power-off) |
| E3 | 2-4 | LT / MT / HT | the tom | never written | flam |
| E4 | 5 | HH | closed | open | — |
| E5 | 6 | RS / CB | rim shot (also the trigger out) | cowbell | — |
| E6 | 7 | HCP / TAMB | hand clap | tambourine | — |

The step nibble: bits 0-1 accent (0 none, 1 weak, 2 strong; 3 never occurs), bit 2 crash, bit 3 ride. Main keys
map to step bits through the table at `$FEC9`. How a flam is stored (both planes) and the per-pattern flam enable
(attribute B bit 3, set by every flam write) are undocumented; the flam itself is documented (owner's manual p.20).
(code)

### Pattern attributes

| ID | Field | Values | Tag |
|---|---|---|---|
| A1 | Scale | 0: 6 clocks per step (16ths), 1: 3 (32nds), 2: 8 (8th triplets), 3: 4 (16th triplets), at 24 clocks per quarter note (table `$FE99`) | code; note values inferred |
| A2 | Shuffle | scales 0-1 only, as documented. Delays the odd steps by 1 / 2 / 3 / 4 clocks on scale 0 (58, 67, 75, 83 %), or 1 / 1 / 2 / 2 on scale 1, so settings 2 and 3, and 4 and 5, are the same there. **Timing only**: the manual describes the bounce as a change in volume, and no accent change was found (`$E882-$E8B7`, tables `$FF46` / `$FF4A`) | code |
| A3 | Flam | second hit = the same voices at accent + 3, after 8 / 11 / 15 / 20 trigger-phase passes: **19.6, 28, 39.2, 53.2 ms** ((N − 1) × 2.8 ms), whatever the tempo (`$DD82-$DD97`, table `$FF3E`). [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) gives N × 2.8 ms for the 727 (reported); only a timing on a unit will settle it | code |
| A4 | Chains | attribute A bit 6 links patterns within a group; a track bar stores the chain's first pattern | code |
| A5 | Tap-write quantise | per scale, thresholds 4 / 2 / 5 / 3 clocks: each hit goes to the nearer step (`$C995`, table `$FEFC`) | code |

### SysEx bulk dump

| ID | Item | Format | Tag |
|---|---|---|---|
| X1 | Message | `F0 41 52 02 <40+b> <512 bytes> <cs> F7` | code (`$E639-$E6BD`) |
| X2 | Block | b = 0-14 is RAM `$2000 + $100·b`; the byte after the opcode is the format byte and must be `02` | code |
| X3 | Data | each RAM byte as two bytes, **low nibble first** | code |
| X4 | Checksum | (− sum of the 512 data bytes) AND `$7F` | code |
| X5 | Whole dump | 15 blocks, 3,840 bytes of RAM, `$2000-$2EFF`; no MIDI settings | code |

How the handshake and the receiver behave (blocks in any order, written before the checksum is tested, no
timeouts) is in [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md#sysex-how-the-bulk-dump-really-behaves).

### Tape

No Roland document gives the format; all of it is from the code. Frequencies follow from E = 1 MHz.

| ID | Item | Format | Tag |
|---|---|---|---|
| T1 | Tones | FSK on P25 from output compare 2: **1,196 Hz** (half-period 418 µs, "long") and **2,392 Hz** (209 µs, "short") | code; frequencies inferred |
| T2 | Pilot | 32,768 short half-cycles (6.85 s) | code (`$F258-$F2E2`) |
| T3 | Byte framing | start bit 0 (4 long halves), 8 data bits LSB first (0 = 4 long halves, 1 = 8 short halves), stop bit 1; 1,672 µs per bit, about 598 bit/s | code |
| T4 | Header | the two 7-segment codes of the file number | code |
| T5 | Body | 15 × (256 bytes from `$2000` + a checksum byte, (− sum) AND `$FF`): 3,857 bytes, about 71 s | code |
| T6 | Source | always internal RAM, whatever bank is selected | code |
| T7 | Load / verify | waits for 64 pilot cycles, matches the file number (showing P while passing others), verify compares instead of writing, main key 1 aborts, `Err` on error. Serial interrupts are off while it runs (the documented "MIDI ignored in tape mode"); it works only from internal sync (`$F08B-$F190`). A load **stores each block before testing its checksum**, and after a failure goes on listening for the next file (`$F162-$F18D`) | code |
| T8 | Load decode timing | the file-load decoder is a polled busy-wait (distinct from the interrupt-driven tape-sync decoder): at E = 1 MHz its edge-poll loop is 11 µs, and a bit is called short-vs-long by whether the sum of two half-periods falls under a 48-loop (~528 µs) threshold — between a short pair (418 µs) and a long pair (836 µs). It resyncs the level every 28 µs. Byte-identical across the three builds | code; cycle counts from the CPU datasheet (reported) |

The same tones serve tape sync: stopped, a 1,196 Hz pilot; running (internal or DIN), 2,392 Hz for the half-cycle
after each tick. The decoder counts two short periods as a tick and two long as clock high; an edge serviced more
than 100 µs late is not classified (`$ED2B-$ED47`, `$E78C-$E799`, `$E7A2-$E80D`). (code)

### M-64C cartridge

| ID | Item | Behaviour | Tag |
|---|---|---|---|
| M1 | Sensing and protect | present only by P54 (low = inserted). No verify, no checksum. The write-protect switch is **on the cartridge** (SW1, gating the write-enable line) with **no sense line back to the host**, which is why the firmware reads no protect state | code; protect switch documented (M-64C owner's manual schematic) |
| M2 | Banks | bank code `$A9` = 0 internal (bank 1), 4 = bank 2 (red LED), 8 = bank 3 (green LED); the host drives CPU address line A10 for bank 2 and A11 for bank 3 on a trigger write. Each bank holds the 3,840-byte layout of `$2000-$2EFF` at `$3000-$3EFF` and is **played and edited in place** (every accessor subtracts `$F000`) | code; LED colours documented (owner's manual p.35) |
| M6 | Cartridge hardware | the M-64C is **8 KB = four 2K×8 static RAMs selected by a 3-to-8 decoder**: on the cartridge A0–A10 address within a chip and **A11/A12 are the bank/chip selects**, so cartridge A10 is an ordinary address line, not a bank line. The host's two bank bits (A10, A11) therefore map onto the cartridge's single bank line (A12) through the main board — a mapping the M-64C schematic does not show | documented (M-64C owner's manual schematic); the host→cartridge mapping inferred |
| M3 | Copy | SHIFT + COPY + key 1/2/3 + ENTER in Track Play: the destination is the selected bank, the source is the key's bank; `$F00` bytes; no validity check after loading into internal RAM (`$CF6F-$D03E`) | code |
| M4 | Pulling the cartridge | while a cartridge bank is selected: stops, returns to bank 1 (`$EB6A`) | code |
| M5 | Selecting a bad bank | the memory check runs on a bank change; bad track ends there reset the **internal** MIDI settings ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#the-memory-check)) | code |

A TR-909 uses the same M-64C, but its bank layout (4,096 bytes) differs, so a cartridge written by one model is not
usable on the other (inferred; see [the comparison](https://wiki.jamtronix.com/tr-707/compare-tr-707-808-909/index.md)).

### Voice ROMs

The format only; no sample data is in this repo. Read from the four TR-707 voice ROMs (32 KB each); the layout
agrees with the map on the [HKA Design TR-707 expansion page](https://hkadesign.org.uk/tr707expansion.html) and
the voice-ROM tool in [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765)
(reported).

| ID | Item | Format | Tag |
|---|---|---|---|
| V1 | Encoding | 8-bit unsigned PCM, centred on `$80`, mono, no header, no compression | code |
| V2 | Slots | eight 8 KB slots: slot n at n × `$2000`, slots 0-3 in IC34, 4-7 in IC35 | code |
| V3 | Interleave | slots 0, 1, 6, 7 hold two sounds each on even and odd bytes (4,096 samples each); slots 2-5 hold one sound (8,192 samples) | code |
| V4 | Rates | the toms at 12.5 kHz, everything else at 25 kHz; the voice board updates each voice every 40 µs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); documented (service notes p.7) |
| V5 | Byte order | the dumps are already in playing order (no swap of two address lines gives a better-ordered stream) | code |
| V6 | Cymbals | IC19 crash, IC22 ride: one sound each over the whole 32 KB at 25 kHz. The ROMs hold 8-bit data of which the board plays only D7-D2 (a 6-bit DAC); the low bits look like real data, not filler | code; 6-bit DAC reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); low bits inferred |

All rows: code, unless a row says otherwise.

| ID | Slot | ROM | Sound(s) | Rate | Length played |
|---|---|---|---|---|---|
| S1 | 0 | IC34 `$0000` | BD1 (even bytes) / BD2 (odd) | 25 kHz | 91 ms each |
| S2 | 1 | IC34 `$2000` | SD1 / SD2 | 25 kHz | 138 / 143 ms |
| S3 | 2 | IC34 `$4000` | low tom | 12.5 kHz | about 652 ms |
| S4 | 3 | IC34 `$6000` | mid tom | 12.5 kHz | about 652 ms |
| S5 | 4 | IC35 `$0000` | high tom | 12.5 kHz | about 652 ms |
| S6 | 5 | IC35 `$2000` | hi-hat, one sample for closed and open | 25 kHz | 328 ms |
| S7 | 6 | IC35 `$4000` | rim shot / cowbell | 25 kHz | 68 / 159 ms |
| S8 | 7 | IC35 `$6000` | hand clap / tambourine | 25 kHz | 160 / 161 ms |
| S9 | — | IC19 | crash | 25 kHz | 1,255 ms |
| S10 | — | IC22 | ride | 25 kHz | 1,281 ms |

Lengths are each sound's length as found in the ROM data (code). **BD1 and BD2 are one recording with a
different attack** (correlation 0.993; they differ in samples 78-233). The hi-hat is still sounding at the end of
its 8 KB slot, so an open hat ends with the sample; whether the analogue envelope has closed by then is open. The
closed/open difference is the hat's envelope, not the data. (code; the separate hat amplifier documented, service notes p.8)

The TR-727's four voice ROMs were not available; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) marks them as not dumped.
