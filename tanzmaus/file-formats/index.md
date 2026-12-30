# MFB Tanzmaus: file and filesystem formats

What user data the unit keeps and how it moves. The messages are in [midi-undocumented.md](https://wiki.jamtronix.com/tanzmaus/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory, kept at power-off | 64 patterns (four banks of 16; bank 1 by Yapacc for MFB), the setup functions | the panel | documented |
| M2 | Sample memory: two SPI DataFlash chips | SP1's and SP2's 16 samples each | MFB's sample tool, or [linuxbender/tanzmaus-app](https://github.com/linuxbender/tanzmaus-app) | documented (the samples); chips and tools reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md)) |
| M3 | SysEx bank dump | the 16 patterns of the current bank | Shift + step 9 to send; received when stopped in Play mode | documented |

## Formats

### Bank dump

All rows: reported ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| B1 | Messages | 14 a pattern: 13 of 317 bytes and one of 84; 16 patterns a bank |
| B2 | Header | `F0 00 21 0B 00 03 00 00`, a sequence byte 0–13, the pattern number on the first message only |
| B3 | Packing | groups of eight 7-bit bytes carry seven 8-bit bytes; after unpacking, every byte is bit-mirrored |
| B4 | Pattern | 3,490 bytes unpacked (`0000`–`0DA1`) |
| B5 | `0000`–`01BF` | steps: 16 × 2 bytes for part A and 16 × 2 for part B, for BD, SD, RS, CP, TT, SP1, SP2 |
| B6 | `01C0`–`01C7` | last-step values, bit-mirrored |
| B7 | `01C8`–`01D4` | mutes of the nine instrument tracks and four of the LFO tracks (`80` or `00`); SP2's LFO mute at `0D98` |
| B8 | `01D5`–`02B4` | flams |
| B9 | `02B6`–`0A75` | knob settings per step, for BD, SD, SP1, SP2, CP, TT |
| B10 | `0A76`–`0D95` | LFO data for BD, CP, TT, SP1, SP2: amount (16-bit little-endian), speed, wave per step |
| B11 | `0D97` | the scale (`60` 16ths, `30` 8ths) |
| B12 | `0D9A` | shuffle, bit-mirrored |
| B13 | `0D96`, `0D9E`–`0D9F` | one unknown byte; two bytes that may be a checksum |
| B14 | Accent | four levels coded `0FFF`, `0BE8`, `0800`, `05DC`; `0000` none |

### Sample slots

All rows: reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| S1 | Slots | 16 per instrument (SP1, SP2); 1–4 hold 22,000 samples (0.5 s), 5–12 44,000 (1 s), 13–16 88,000 (2 s) |
| S2 | Sample format | 12-bit unsigned, mono; played at 44.1 kHz; longer files are cut |
| S3 | Pages | 264 samples a page; each slot starts at a fixed page address, by instrument and slot |
| S4 | Factory samples | 48 kHz files, so the official tool, which doesn't resample, plays them about 1.5 semitones sharp |
