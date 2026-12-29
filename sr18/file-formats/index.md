# SR18: file and filesystem formats

The SR18 keeps all user data in one filesystem on its serial flash — no card, no disk. The whole-memory MIDI
dump that reads and restores it (the `04`/`05`/`06` messages and their 7-bit packing) is the transport and lives in
[boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#the-whole-memory-backup-and-restore); the application firmware image is
there too. Below is the data once it is off the wire.

## Storage

All rows: code (the firmware's storage drivers), unless a row says otherwise.

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | serial flash (1 MB on the unit read; [hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md)) | the filesystem: the setup, user patterns, songs, drum kits and bass programs | the whole-memory MIDI dump / restore (panel-started) |
| M2 | parallel flash | the factory patterns, kits and samples | not in any dump; read-only to the user |
| M3 | application flash | the firmware (not user data) | the SysEx update (boot-and-firmware.md) |

The filesystem is the whole serial flash in 64-byte blocks; files are allocated across blocks, not stored at fixed
addresses, so a file is found by its type and number, never by block.

## Formats

### Inside a flash block: a header, then part of a file

The filesystem is the whole serial flash in 64-byte blocks (mount at 0x2128). Each block is a 4-byte little-endian
header, then up to 60 bytes of one file. The header's fields are as the filesystem code reads and asserts them
(0x1970, which asserts `block->Hdr.Type == filenode->Type` and the like):

| ID | Bits | Field | Tag |
|---|---|---|---|
| H1 | 0–3 | `Type`: **1 setup, 2 pattern, 3 song, 4 drum kit, 5 bass program**; 0 is never opened in V1.02; 6 or more is invalid; `0xF` is a free block | code; measured 15 Dec 2026 (all five types seen in a dump) |
| H2 | 4–10 | `Id`: the item's number, 0–99 | code |
| H3 | 11–22 | `Sequence`: the block's place in its file, from 0 | code |
| H4 | 23–28 | `NBytes`: data bytes in this block, 60 when full | code |
| H5 | 29–30 | must be 0 | code |
| H6 | 31 | carried, never used: nothing tests or sets it, the allocator (0x1848) and block writer (0x13F4) keep it, and a freed block is written all ones. So it is the erased flash's 1; every block seen has it set, and a restore may carry either value | code; measured 15 Dec 2026 |

| ID | Fact | Tag |
|---|---|---|
| F1 | **A file is its blocks in `Sequence` order**, `NBytes` of each. All 16 files in our captures reassemble with no gap | code; measured 15 Dec 2026 |
| F2 | **Every file ends in a checksum byte**: the complement of the sum of the bytes before it, so a whole file sums to 0xFF. Checked on all 16 files, of five types | code; measured 15 Dec 2026 |
| F3 | **The mount's rules** (block check 0x2050, file check 0x1D22): a block is valid if `Type` < 6, `Id` < 100, `NBytes` ≤ 60, `Sequence` is below the filesystem's block count and bits 29–30 are zero; a file is valid if its blocks run `Sequence` 0, 1, 2… with every block but the last full and its bytes sum to 0xFF. **A block or file that fails is freed, silently** (0x1DD0), and a counter is bumped | code |
| F4 | **Blocks are allocated, not fixed.** A factory-reset unit kept its setup in blocks 700–702; the same unit before the reset held a pattern there and the setup in 753–755. Find a file by `Type` and `Id`, never by block number | measured 15 Dec 2026 |

All rows: code (the file writers and readers named in each row), unless a row says otherwise.

| ID | Type | File | Written / read by | Size (bytes) |
|---|---|---|---|---|
| FT1 | 1 | the **setup** (`Id` 0) | `setupfile.c`: write 0xF8B8, read 0xFA2E | 129 |
| FT2 | 2 | a **user pattern**, 00–99 | `pattfile.c`: write 0x83B2, read 0x7F7C | 59 + 6 per note + 4 per bend |
| FT3 | 3 | a **song**, 00–99 | `songfile.c`: write 0x11042, read 0x112B0 | 28 + 3 per step + 4 per tempo change |
| FT4 | 4 | a user Drum Set's **drum kit**: 24 pads, 12 drums then 12 perc | `programfile.c`: write 0xACF4, read 0xAF6A | 353 |
| FT5 | 5 | a user Drum Set's **bass program**: 1 pad | the same code | 33 |

The firmware's word for a kit or a bass sound is a *program*; a pattern names one of each. **The layouts below were
checked against a unit's whole dump** (a setup, 2 patterns, a song, 7 drum kits and a bass program): every file is
rebuilt byte for byte from its decoded fields, checksums included, and every pattern event lies inside its
pattern's length, in time order, with a non-zero velocity [code; checked 15 Dec 2026 dump]. That proves the layouts
account for every byte; the field *names* carry the tags given per row.

### What the dump contains

| ID | Fact | Tag |
|---|---|---|
| D1 | The dump reflects **saved** state only. A setting changed but not saved does not appear | measured 15 Dec 2026 |
| D2 | A unit with nothing saved sends the header and the end with **no `05` packets at all** | measured 15 Dec 2026 |
| D3 | The saved System and Record Setup is **one 129-byte file** (`Type` 1, `Id` 0) across three blocks: 128 bytes of settings and the checksum | code; measured 15 Dec 2026 |
| D4 | **Not in any file**: the factory patterns, kits and samples (on the parallel flash) | code |

### The saved setup, byte by byte

The firmware writes the setup with one function (0xF8B8) that zeroes 128 bytes and copies each setting into place
from the RAM struct `Setup`, and reads it back with one (0xFA2E) that refuses a file whose first byte isn't 1.
**Every byte not listed is a written zero.** "Factory" is what the firmware's defaults routine (0xF4EE) writes, and
every value equals a factory-reset unit's dump. "pN" is the System Setup page in the manual, whose order the
firmware's parameter list follows; "Rec pN" a Record Setup page.

| ID | Byte | Setting | Values | Factory | Tag |
|---|---|---|---|---|---|
| T1 | `0x00` | format | must be 1 | 1 | code |
| T2 | `0x01` | CLOCK IN (p5) | 0 off, 1 on | 0 | code |
| T3 | `0x02` | CLOCK OUT (p6) | 0 off, 1 on | 0 | code |
| T4 | `0x03` | MIDITHRU (p7) | 0 off, 1 on | 0 | code |
| T5 | `0x04` | program change receive (p8) | 0 off, 1 on | 0 | code |
| T6 | `0x09` / `0x1D` / `0x31` | Drums / Perc / Bass **MIDI channel** (p1) | 0 = omni (receives all, sends on 1), 1–16 | 10 / 10 / 1 | code; measured 15 Dec 2026 |
| T7 | `0x0A` / `0x1E` / `0x32` | **note receive** (p2) | 0 off, 1 on (V1, velocity as sent), 2 on (V2: v above 50 becomes 50 + (v − 50) × 77/38, capped at 127) | 1 / 1 / 1 | code |
| T8 | `0x0B` / `0x1F` / `0x33` | **note transmit** (p3) | 0 off, 1 on | 0 / 0 / 0 | code; measured 15 Dec 2026 (nothing sent after a reset) |
| T9 | `0x0C` / `0x20` / `0x34` | **note map mode** (p10) | 0 normal, *n* = multi-drum-set group (*n* − 1)×10 to +9; not for Bass | 0 | code |
| T10 | `0x11`–`0x1C` / `0x25`–`0x30` / `0x39`–`0x44` | **pad → MIDI note**, 12 pads (p4); pads 1–6 are the bottom row | MIDI note | the manual's tables; Bass all 0 (stored, not used) | code; measured 15 Dec 2026 (pad rows) |
| T11 | `0x49` | record quantize (Rec p1) | 0 off (one tick); 1 = 1/4, 2 = 1/4 triplet, 3 = 1/8, 4 = 1/8T, 5 = 1/16, 6 = 1/16T, 7 = 1/32, 8 = 1/32T (96, 64, 48, 32, 24, 16, 12, 8 ticks at 96 per quarter) | 5 (1/16) | code |
| T12 | `0x4A` | swing (Rec p3) | 0 off (50%), 1 54%, 2 58%, 3 62% | 0 | code |
| T13 | `0x4B` | click (Rec p4) | 0 off; 1–6 as T11's scale (1/4 … 1/16T) | 1 (1/4) | code |
| T14 | `0x4C` | click volume (Rec p5) | 0–99 | 70 | code |
| T15 | `0x4D` | pad velocity (Rec p6) | 0 SOFT, 1 MEDIUM, 2 LOUD (three strike curves), 3–10 FIXED1–FIXED8 (velocity 16 × *n*, FIXED8 = 127) | 1 MEDIUM (2 LOUD on an XR20) | code |
| T16 | `0x4E` | gate (Rec p2: step-entered note length) | 0–99 (%) | 80 | code |
| T17 | `0x53` | backlight (p13) | 0 off, 1–9, 10 full | 10 | code |
| T18 | `0x54` | LEDs (p12) | 0 off, 1 on | 1 | code; inferred (page) |
| T19 | `0x55` | low-battery warning (p15) | 0–99; per cent by the manual, but the page's text has the form `@ #.#V`, which would make 70 read 7.0 V | 70 | code; measured 15 Dec 2026 (factory value; not written by the defaults routine); inferred (volts) |
| T20 | `0x56` | tempo mode (p9) | 0 per pattern, 1 global | 0 | code; inferred (value order) |
| T21 | `0x57` | drum-set mode (p11) | 0 manual, 1 per pattern | 1 | code; inferred (value order) |
| T22 | `0x68`–`0x7F` | **Pattern Play pad assignments** | 12 × (pattern number, flags): flags bit 0 = preset pattern (else user), bit 1 = part B (else A) | pad *k* → preset pattern *k*, part A | code |
| T23 | `0x80` | file checksum | complement of the sum of `0x00`–`0x7F` | — | code; measured 15 Dec 2026 |

Every pad velocity is one of 16, 32 … 112, 127: the pads' eight loudness levels [code]. **Not saved**: the selected
layer and pad, the selected drum set for each layer, and the three layer mutes [code]. So a restored setup sets the
System and Record Setup pages and the Pattern Play pads, and nothing else.

**The map is proven against the unit**: editing the Perc channel from 10 to 9 in a captured dump, recomputing the
file checksum and the packet checksums, reproduces — **byte for byte, all five messages** — the dump the unit itself
sent after the same change was saved at its panel [measured 15 Dec 2026].

### Pattern file (type 2)

A 34-byte header [code]:

| ID | Bytes | Field | Tag |
|---|---|---|---|
| A1 | 0 | format, 1 (the reader rejects anything else) | code |
| A2 | 1 / 2 / 3 | beats per bar / beat unit (4, 8 or 16) / length in bars. Length in ticks = beats × 384 × bars ÷ unit, at most 12,288 | code; inferred (the names of the first and third) |
| A3 | 4–5 | tempo, BPM | code |
| A4 | 6–9, 23–33 | zero | code |
| A5 | 10–17 | name, 8 characters | code |
| A6 | 18–19 / 20–21 | the **drum kit** / **bass program** it uses: bit 15 = preset, bits 0–14 = number | code |
| A7 | 22 | transpose, signed, −12…+12 | code |

Then **12 tracks**: drums, perc, bass, each as A, A fill, B, B fill. Each track is a u16 event count, then its events
in time order, each opening with a u16 whose bits 2–15 are the **time in ticks, 96 per quarter note** and bits 0–1
a tag [code]. Then the file checksum.

| ID | Tag | Event | Bytes | Tag (provenance) |
|---|---|---|---|---|
| E1 | 1 | **note**: tag word, pad, velocity (> 0), u16 length in ticks. On drums and perc "pad" is the pad index 0–11; on the bass it is a **MIDI note**: playback adds the pattern's transpose (−12…+12) and drops a result outside 0–127, and the note picks the zone and the pitch. The bass pads play notes 52–63 (bottom row 53 55 57 59 60 62, top row 52 54 56 58 61 63), an octave up or down by the octave setting | 6 | code |
| E2 | 2 | **bass pitch bend**: tag word, s16 = the MIDI pitch-wheel value − 8192 (−8192…+8191), stored as received; legal only on the bass track. The voice adds value × 200 / 8192 cents, so the bend range is a fixed ±2 semitones; a pattern start resets it | 4 | code (not yet heard) |
| E3 | 0 | a note without its length; read, never written by V1.02 | 4 | code |

The length grows every tick while a recorded pad is held [code]. Step-entered notes in a dump have lengths of 19–21
ticks, the factory gate of 80 % of a 24-tick 1/16 [measured 15 Dec 2026 dump].

### Song file (type 3)

A 23-byte header: format 1 (byte 0), name (1–8), **tempo** in BPM (9; 120 for a new song, clamped 30–300 on read —
saved as one byte, so a song tempo above 255 would not survive a save [code, untested]), zero (10–22). Then a u16
step count and **3 bytes per step**, a pattern reference:

| ID | Bits | Field | Tag |
|---|---|---|---|
| G1 | u16 bits 0–13 | **fill start**, in ticks from the step's start; 0 = no fill. Clamped to 1 … the pattern's length and compared with the play position | code; inferred (that the fill plays from there to the step's end) |
| G2 | u16 bit 14 | part **B** (else A) | code |
| G3 | u16 bit 15 | **preset** pattern (else user): the number is clamped to 0–124 when set, 0–99 when not | code |
| G4 | byte 2 | pattern number | code |

Then a u16 tempo-change count and 4 bytes each: the step index, the beat within the step, and a u16 whose bits 0–8
are the tempo in BPM (30–300) [code]. Then the file checksum.

### Factory (ROM) patterns and songs

The 182 preset patterns and the demo song are not files on the serial flash — they live in the parallel-flash sound
ROM, in its `PATT TBL` and `SONG TBL` directories ([sound-rom.md](https://wiki.jamtronix.com/sr18/sound-rom/index.md)). Their on-ROM layout has a compact
fixed header instead of the filesystem's block header, but the **event encoding is identical** (E1–E3 above), so a
preset pattern reads out as the same 12 tracks of notes.

A preset pattern is a 48-byte (0x30) header, then the tracks:

| ID | Bytes | Field | Tag |
|---|---|---|---|
| R1 | 0–0x0F | format string `LD32 PATT V0.04` | code (ROM read 19 Dec 2026) |
| R2 | 0x10–0x17 | time signature / length in bars (same meaning as A2) | code; inferred |
| R3 | 0x18–0x1B | u32 total length: this header + the 12 track headers + every event | code (ROM read 19 Dec 2026) |
| R4 | 0x1C–0x23 | name, 8 characters (`Rock 1`, `Blues 1`, `Funk 1`, …) | code (ROM read 19 Dec 2026) |

Then **12 tracks** — drums, perc, bass, each as A, A fill, B, B fill — each a 4-byte header whose bytes 2–3 are a
u16 event count, then that many **6-byte events in the same encoding as a backup pattern's notes** (E1): a u16
time/tag word (bits 2–15 the time in ticks, 96 per quarter note), then the pad (0–11 on drums and perc, a MIDI note
on the bass), the velocity and a u16 length. All 182 preset patterns decode with R3's length accounting for every
byte [code, ROM read 19 Dec 2026].

`SONG TBL` holds a single preset song, `SR18DEMO`: a flag byte, the 8-character name, then a list of
pattern-reference steps with tempo, in the spirit of the backup song (type 3) above [code]. The exact step-record
layout is not yet pinned.

### Drum kit and bass program files (types 4 and 5)

A 16-byte header [code]: byte 0 format, 3 (1 and 2 are also read; in format 1 the tune and assign mode were stored
doubled); 1, zero; 2, the pad count (bits 0–5: 24 for a kit, 1 for a bass program); 3, bytes per pad (14 for a kit,
16 for a bass program); 4, the **EQ/compressor preset** (0 off, *n* = the *n*-th); 5, the **reverb type** (0 off);
6 and 7, the **layer volumes** of the Drum Set's VOLUME page, 0–99: in a kit, 6 is the drums and 7 the perc; in a
bass program, 6 is the bass and 7 is unused [code, from the factory presets' values]. The voice applies it as a
gain ahead of the pad's pan and reverb send: 99 is 0 dB, 93 −3.8 dB, 78 −9.2 dB, 50 −19.8 dB, 10 −41.5 dB, and
0 is silent [code: the curve read from its table]. Format 1 and 2 files take 99 for both. 8–15, the name. Then the pad records (drums are pads 1–12, perc 13–24) and the file
checksum. Each field is the byte its `PROGRAM_*` property writes in the pad's voice record
([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md), S3), packed as follows [code]:

All rows: code (the kit writer and the PROGRAM_* properties), unless a row says otherwise.

| ID | Byte | Field (property) | Values |
|---|---|---|---|
| K1 | 0–7 | **sound, by name** (`PROGRAM_SOUND`) | 8 characters |
| K2 | 8 | level (`MIXLVL`) bits 0–6; **output** (`MIXDEST`) bit 7 | 0–99; 0 Main, 1 Aux |
| K3 | 9 | **pan** (`MIXPAN`) bits 0–6; **EQ/comp on** (`MIXEQ`) bit 7 | 0–100, 50 centre; the panel's seven positions are 0, 17, 33, 50, 67, 83, 100 |
| K4 | 10–11 | u16: reverb send (`MIXFXLVL`) bits 0–6; **assign mode** (`ASNMODE`) bits 7–10; **tune** (`TUNE`) bits 11–15 | 0–99; 0 single, 1 multi, 2–9 group 1–8; signed semitones −12…+12 |
| K5 | 12 | filter (`FILTFREQ`) | 0–99 |
| K6 | 13 | decay (`AMPLDCY`) | 0–99 |
| K7 | 14, 15 | attack, release (`AMPLATK`, `AMPLREL`) — **bass program only** | 0–99 |

The value names (single/multi/group, the pan positions) are the panel's own value tables [code].

**How a pad sounds** (drum and perc pads):

- **One-shot unless DECAY is 0** [code]. With DECAY 1-99 the voice starts straight in its release stage, falling at
  the DECAY rate (99: no fall, the sample plays as it is), and a note-off acts only on voices that haven't reached
  that stage (the note-off path `0x1BE22` → `0xFFA0B65A`), so the whole sample plays however long the pad or note is
  held. With **DECAY 0** the voice starts held flat and a note-off releases it at a fixed fast rate: the pad is
  **gated** and sounds only while held. So a recorded note's length matters to a drum or perc pad only at DECAY 0.
  Programs with the full attack/decay/release envelope (K7) take a third path, chosen by a flag in the program: the
  bass [inferred].
- **DECAY in milliseconds** [measured 20 Dec 2026; set live with the `07` batch, a closed-hat sample whose own ring
  is about 80 ms, time to −20 dB above 7 kHz, ±5 ms]:

  | ID | DECAY | 99 | 80 | 60-40 | 30 | 20 | 10 | 0 |
  |---|---|---|---|---|---|---|---|---|
  | DC1 | ms | 80 | 70 | 64-66 | 61 | 44 | 19 | as long as the note is held (50 in this test) |

- **Assign group** (K4, 2-9 = group 1-8): two pads in the same group cut each other. An open hat in group 1 was cut
  by the next closed hat in group 1 after 106-108 ms, against its own ring of about 280 ms [measured 20 Dec 2026].
