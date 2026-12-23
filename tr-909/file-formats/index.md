# Roland TR-909: file and filesystem formats

The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md); how a bank travels over MIDI is in
[midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md#sysex-the-bank-dump) and [midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md). This
file is the data itself. Addresses are hexadecimal, for v4.0 unless marked v1.

Everything below comes from the data-model read, which was given a second, adversarial read for this write-up; no
layout was checked against a real unit's memory.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery SRAM, 8 KB (2 × AA) | two 4,096-byte banks: Bank I at `2000`, Bank II at `3000`, the same layout | the panel; the SysEx bank dump; tape | documented (SN p.8); code |
| S2 | M-64C cartridge, 8 KB RAM, lithium cell, protect switch | two banks: cartridge Bank I at `6000`, Bank II at `7000`, each a byte-for-byte image of a RAM bank; **played in place** | the panel (SAVE/LOAD); the SysEx dump when playing from it | documented (SN p.13; M-16C/M-64C sheet); code |
| S3 | cassette tape | one RAM bank per file | SAVE / VERIFY / LOAD | documented (OM p.19–23); code |
| S4 | SysEx | one bank as 16 blocks | [midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md#sysex-the-bank-dump) | documented (SN p.16); code |

## Formats

### Bank layout (battery RAM and cartridge)

A bank is 4,096 bytes. **`FF33` (`bank_page`) is the high address byte of every pattern and track access**: 20 for
Bank I, 30 for Bank II, plus 40 for the cartridge, plus 04 × group, plus 02 for the EXT INST rows
(`0A14`–`0A1A`, `0BBD`, `04D3`, `0C3F`) [code]. That is why the 909 can play a cartridge in place.
Offsets are within the bank; g = group 0–2, p = pattern 0–15, s = step 0–15, t = track 0–3.

| ID | Offset | Contents | Where | Tag |
|---|---|---|---|---|
| M1 | 000 + 400g + 10p + s | BD bits 1:0, SD 3:2, LT 5:4, MT 7:6. Per voice: the high bit is a normal hit, the low bit an accented hit, both set = flam | `1216`–`122C`, `09B1`–`09C2` | code |
| M2 | 100 + 400g + 10p + s | HT bits 1:0 (same coding, with flam); RS bit 2; HC bit 3; hi-hat bits 5:4 (20 closed, 10 closed accent, 30 open); crash bit 6; ride bit 7. Only BD–HT can flam | `025E`–`02A1`, `0989` | code |
| M3 | 200 / 300 + 400g + 10p + s | EXT INST 1–8 (MIDI notes 36–43) / 9–16 (notes 44–51), one bit each | `0B19`, `0B28` | code |
| M4 | C00 + 100g + 10p + s | bit 0 TOTAL ACCENT, bit 1 EXT INST accent | `0962`–`097C`, `076B`–`0773` | code |
| M5 | C00–F7F | **896 track measures, one byte each, sharing bytes with M4**: bits 7:4 pattern, bits 3:2 group, bits 1:0 the step's accent bits, which every track write and block move keeps. A stored group value of 3 is normalised to internal group 0 (`0DF9`: isolate the group field, and if it is 3 force it to 0) | `0DCF`–`0DDE`, `0DF9`, `0F25`, `0F00`–`0F09` | code |
| M6 | F80 + 8p + 2g | pattern header, 2 bytes. Byte 0: bit 7 chained to the next pattern, bits 5:4 scale (0 16th, 1 32nd, 2 8th triplet, 3 16th triplet), bits 3:0 last step − 1. Byte 1: bits 6:4 flam f (key 9 + f), bits 2:0 shuffle s (key 1 + s). CLEAR writes `0F 40` | `006C`–`007C`, `09E8`–`0A07`, `0CF0`–`0CF5`, `0D15` | code |
| M7 | F86 + 10t | track t's end: the 16-bit little-endian bank offset of its last measure (high nibble stored as 0) | `0DB9`–`0DCE`, `0DA4` | code |
| M8 | F8E + 10t | track t's tempo memory (v, 1–254; see [hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md#sync), T2) | `04B4`–`04BB`, `03F7`–`0414` | code |
| M9 | FE6/FE7, FF6/FF7, FEF | **Bank I only, global**: the current measure (absolute, e.g. 2C00); the second edit pointer; the interrupted-track-edit flag (5A / A5) | `101D`/`1026`, `05DC`, `10A1` | code |
| M10 | FFE/FFF | cleared at every reset in both banks and on tape entry; never read for any decision (only copied wholesale by a bank LOAD, a SysEx block-F or a tape save). Why they are cleared: see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md#open-questions) Q3 | `02F2`–`02FB`, `1B84` | code |
| M11 | other spares | no fixed-address access found: F8F, F9F, …, FC6–FDF, FEE, and FE6–FF7 in Bank II | a search of the image's fixed-address accesses | code |

- M7–M9 live in the two spare bytes of each 8-byte header record (F80 + 8p + 6/7) [code].
- **Tracks** are contiguous from C00. Track t + 1 starts after track t's end, and an empty track's end is its
  start − 1 (`0F2E`–`0F48`). Every track end is clamped at power-on and whenever track play is entered
  (`102F`–`1054`) [code].
- The boot path (`02CD`–`03D0`) checks **no checksum or signature** of the bank; the rest of the image was not
  searched for one [code].
- The owner's manual agrees in substance: 48 patterns per bank, 896 measures per bank, one tempo per track and EXT
  INST per pattern (OM p.12–17, p.32, p.37) [documented]. The byte layout is undocumented.
- [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md)
  has a bank-layout write-up too [reported]; the layout above was read again from the code.

In a SysEx dump, block n carries bank bytes n × 100 to n × 100 + FF, so blocks 0–3 hold the first pattern
group's steps, 4–7 the second's, 8–B the third's, and C–F the accents, track measures and pattern headers
[inferred from the dump code and the layout above].

### M-64C cartridge

| ID | Fact | Tag |
|---|---|---|
| C1 | 8 KB of RAM: cartridge Bank I at `6000`, Bank II at `7000`, each a byte-identical bank image (`11A5`–`11AA`) | code; documented (SN p.13, M-64C sheet) |
| C2 | present when AN1 reads below 40h (`034A`, `04CE`, `116A`); the service notes list AN1 as unused (see [hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md#ports-and-analog-inputs), P12) | code |
| C3 | **play from cartridge**: ENTER in track mode with a cartridge present sets `FF33` bit 6, and everything is then read at `6000`/`7000`. Pulling the cartridge drops back to RAM (`04CE`–`04E3`). Entering it, or changing its track or bank, also clamps its track ends **in place** (`102F`), so out-of-range ends on the cartridge are rewritten unless it is protected. OM p.33 says tracks play from the cartridge | code; documented |
| C4 | SAVE / LOAD: in track play with the cartridge **not** playing (ENTER LED off). Hold SHIFT for the whole sequence: COPY (step 11), SAVE (14) or LOAD (16), then BANK I (FWD) or BANK II (AVAILABLE MEAS) for the cartridge's bank, then ENTER, which does nothing until a bank is chosen. The RAM bank used is the current one (`0FD6` → `10A6` → `1140`, `115E`–`1185`). OM p.33 says to press ENTER first; SN p.7 and the code disagree with that | code; documented (OM p.33, SN p.7) |
| C5 | **SAVE copies the RAM bank, then compares all 4,096 bytes; a mismatch shows 000 for 0.6 s. LOAD does not compare.** Both are refused with no cartridge, or while playing from it (`11AB`–`11D5`, `1140`–`1146`) | code |
| C6 | SysEx dumps the cartridge when playing from it; tape never does; a SysEx load is refused while playing from it | code |
| C7 | the test-cartridge boot hook needs a ROM cartridge, not an M-64C (see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md#test-cartridge-hook-as-a-boot-path)) | code; inferred |
| C8 | the TR-707 takes the same M-64C (707 owner's manual), but its bank has a different layout, so a cartridge written by one model is not usable on the other | documented; inferred |
| C9 | the factory `.syx` shipped with the [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian) decodes to **exactly** the Bank I that v1.0's factory loader writes, except one byte: FE7, the runtime current-measure pointer. So the file is a Bank I dump from a v1-family unit after a factory reload. Two independent decodes agree byte for byte | inferred (computed: our decode of the file compared with a rebuild of v1.0's loader output) |

### Tape format

From the code (`1B7A`–`1DF2`, identical in v1.0 and v4.0) [code].

| ID | Item | Fact | Tag |
|---|---|---|---|
| F1 | Cells | LSB first. A 1 is one 500 µs cell, a 0 one 125 µs cell. PB7 flips every cell; PB6 equals PB7 in a 0 cell and is its inverse in a 1 cell, so the 2-bit DAC swings full scale on short cells and between the middle levels on long ones. The CPU waits out each cell in the image's only `HLT` (`1D7F`) | code; the purpose (pre-emphasis) inferred |
| F2 | Byte frame | `1 0` then 8 data bits (the stop bit of the previous byte first) | code |
| F3 | File | a 6.0 s pilot of 1s; one 0; the file number (BCD: tens/units in `FF7D`, hundreds in `FF7E`), framed; ten 1s; then 16 blocks of 256 bank bytes, each followed by a checksum (the two's complement of the byte sum) and ten 1s; finally 1.0 s of 1s. **Always a RAM bank, never the cartridge** | code |
| F4 | Reader | pilot = 30 half periods in a row between 440 and 570 µs. A half period over 300 µs is a 1. Framing and each block checksum are checked; any error restarts the pilot search | code |
| F5 | File numbers | LOAD with no number takes the first file. With a number, or for VERIFY, a different file shows its number for 0.6 s and is skipped. VERIFY defaults to the last number saved or loaded | code |
| F6 | Other | step key 1 aborts. Because the key rows share the SCALE LED port, step key 9 also aborts while the pilot LEDs are lit, and SHIFT while the data LEDs are lit (`1DDA`–`1DF2`). An aborted LOAD leaves the bank partly replaced. Entering a tape operation clears `2FEF`, `2FF6`/`2FF7` and `2FFE`/`2FFF` | code |
| F7 | Against the documents | SN p.6: a 2-bit code on PB6/PB7, a 300 µs threshold, 3.2 kbaud on its figure; OM p.19–23: about 6 s of pilot and 13 s of data, key 1 cancels. The code agrees. The data lasts 6.7–18.9 s depending on content | documented; code; the duration range computed (inferred) |

### Notes

A rebuild of v1.0's factory bank from the loader writes gives 333 non-zero bytes for a single 4 KB Bank I;
[lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md)
counts 342 over the whole 8 KB RAM after a real power-on. The nine extra are the current-measure pointer the loader
never writes (one byte) and Bank II's four empty-track end pointers (two bytes each) — a difference in what each
count covers, not in the pattern/track data.
