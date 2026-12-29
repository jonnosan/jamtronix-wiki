# E6400: file and filesystem formats

Where the E6400 keeps user data, and the byte layout of each stored item. Everything is read from EOS 4.62 (Classic)
unless the tag says otherwise; firmware addresses are 4.62 CPU addresses. **code** here also covers our own reading
of real bank files: E-mu's downloadable banks `GRUNGEFX`, `RFX` and `Vocoder&` (saved by Ultras) and two banks shared
by owners, read on 9 and 16 Dec 2026. **reported** means another project's finding, linked
where it is cited (all are listed in [sources.md](https://wiki.jamtronix.com/e6400/sources/index.md)). No file written to these layouts has been loaded on a unit for this page yet.

The OS-update floppy image is in [boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md) (M1–M5, U8); the remote-disk and
preset-dump commands that move data over MIDI or SCSI are in [midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Format | Tag |
|---|---|---|---|---|
| M1 | 2 MB flash SIMM | boot block (0x000000), the OS (0x010000), and **Resident Flash** (0x140000–0x1FFFFF): user presets and sequences, untouched by OS updates | Resident Flash's record layout is not decoded | code |
| M2 | SCSI hard disks, removable disks, CD-ROMs, SD-card images in SCSI emulators | banks in folders | the **EMU3** filesystem (below); no FAT on the Classic | code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [emu3fs](https://github.com/dagargo/emu3fs)) |
| M3 | 1.44 MB floppy, EOS format | **one bank**, spread over as many disks as it needs | no filesystem: a 76-byte header on block 0, then the bank file as a raw stream | code |
| M4 | 1.44 MB floppy, DOS (FAT12) | banks, EIIIX exports, MIDI files, WAV/AIFF | a PC filesystem, 8.3 names | code |
| M5 | MIDI and SCSI | the same objects, moved by SysEx, Sample Dump or SMDI. The remote-disk listing shows the hierarchy drive → folder → bank → items, each item with a type letter (D/F/B/P/S), a three-digit number and a 16-character name | [midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md), [midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) (L1–L14) | code |

**Byte order.** A bank file is big-endian throughout except the sample chunk (`E3S1`), whose header is always
little-endian and whose **PCM data is little-endian on SCSI disks and big-endian on floppies**, EOS or DOS [code;
untested on a unit]. The bank code writes samples straight from sound memory (0xD8990 reads the window at
`0x40000000 + address`), so the drive's transfer loop sets the byte order:

All rows: code; untested on a unit, unless a row says otherwise.

| ID | Path | Read | Write | Result |
|---|---|---|---|---|
| W1 | SCSI disk block transfer (0xA0BF8) | 0x9FA90 builds each word as `b1<<8 \| b0` | 0x9FD34 sends the low byte first | **little-endian** on disk |
| W2 | Floppy sector transfer (0xBEFE2, which picks the sound-memory loops when address bit 30 is set) | 0xBE954 builds `b0<<8 \| b1` | 0xBEA56 sends the high byte first; part-sectors use a plain copy (0x10E17C) | **big-endian** on floppy |

So a bank file copied unchanged between a disk and a floppy loads and plays noise. To convert, swap the bytes of each
`E3S1`'s data, from the start offset of its first channel to the chunk end [code]. A floppy tool ([E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool)) and E-mu's own
advice (W10: some banks on DOS floppies are byte-swapped and load when renamed `.b4e`) agree [reported; documented].
The other SCSI loops, which don't swap (0x9F75E, 0x9F932, 0xA02C4, 0xA06C2; called from 0xB0914 and 0xB0AAC), are
probably SMDI's, which is big-endian [inferred].

## Formats

### Bank file (`.E4B`): the container

| ID | Item | Layout | Tag |
|---|---|---|---|
| B1 | File | `FORM`, u32 size, form type[4], then chunks; no padding between chunks | code |
| B2 | Chunk | tag[4], u32 size, **u16 index**, body. The size counts the index, so the next chunk is at +8+size. `TOC1` has no index | code (0xDF974) |
| B3 | FORM size | file length − 12 in EOS-saved banks; length − 10 in the `RPIW` files; two of E-mu's downloads declare more than their length (their tables of contents still check out) | code |
| B4 | Chunk order on save (0xE07F0) | `TOC1` (when it fits), `E4Ma`, presets (`E4P1`, or `E3P1` kept as it came), samples (`E3S1`), sequences 0–49 (`E4s1`) | code |
| B5 | Load | if a `TOC1` is read, **the loader trusts it** and stops walking the chunks: only listed chunks load (0xDFBB8). Otherwise it walks every chunk (0xDF974) | code |

**Form types**

| ID | Form | Meaning | 4.62 | Tag |
|---|---|---|---|---|
| G1 | `E4B0` | an EOS 4 bank | reads, writes | code |
| G2 | `E4Br` | a bank that refers to ROM or SIMM content: written when any preset uses a sample or linked preset numbered 1000 or more, or a channel uses such a preset (0x11E43C, 0x11E38C). DOS extension `E4R` | reads, writes | code |
| G3 | `ExB0` | an EIIIX bank (`E3P1` presets + `E3S1` samples), written by "save as EIIIx" (0xD5DB4) | reads, writes | code |
| G4 | `E3B0`, `EiB0`, `E2B0` | EIII, ESi and EII banks | reads only (converted on load) | code |

**Chunk tags**

| ID | Tag | What it is | 4.62 | Tag |
|---|---|---|---|---|
| C1 | `TOC1` | table of contents (below) | reads, writes | code |
| C2 | `E4Ma` | the multimap: MIDI channel → preset, volume, pan, submix (below) | reads, writes | code |
| C3 | `E4P1` | an EOS 4 preset; index = preset number 0–999 (below) | reads, writes | code |
| C4 | `E3S1` | a sample; index = sample number (below) | reads, writes | code |
| C5 | `E4s1` | a sequence; index = sequence number (below) | reads, writes | code |
| C6 | `E3P1` | an EIII/EIIIX preset kept as it is; bank save writes it back after converting (0xD80AC) | reads, writes | code |
| C7 | `EiP0` | an ESi preset | reads, doesn't write | code |
| C8 | `EMSt`, `EMS0` | master setup / multisetup (below) | **neither reads nor writes** | code |
| C9 | `RFs0`, `RFp0`, `RPIW` | RFX-32 effects card (an Ultra option): setup; effect preset (wraps a `RIFX`/`FXPR` form); whole-file program (wraps `RIFX`/`FXPG`) | names only; bank load skips them | code |

### `TOC1`: table of contents

No u16 index after the chunk size; then 32-byte entries, one per chunk, in file order. Written by 0xE15A2: `E4Ma`
first, then presets, samples, sequences. The master setup is never listed.

| ID | Entry offset | Field | Tag |
|---|---|---|---|
| T1 | +0x00 | tag[4] | code |
| T2 | +0x04 | u32 body length, **not** counting the chunk's u16 index (= chunk size − 2) | code (498 entries in 5 banks, all right) |
| T3 | +0x08 | u32 file offset of the chunk header (its data is at offset + 10) | code |
| T4 | +0x0C | u16 index | code |
| T5 | +0x0E | name, 16 characters, then a NUL at +0x1E. `E4Ma`'s entry holds "Multimap" | code |
| T6 | +0x1F | **never written**: whatever was left in the buffer (some readers take it for a MIDI program number) | code |

4.62 rejects a table whose length + 8 is more than 0x9D08 bytes, or which has 1,257 or more entries, and then walks
the chunks instead; the writer leaves the table out when it would be that big [code]. **A bank written by another
tool must either list every chunk in its `TOC1` or have no `TOC1`.**

### `E4Ma`: the multimap

Reader 0xE1FF4, writer 0xE2074. 0x100 bytes: 32 channels (A1–16, B1–16) × 8 bytes [code].

| ID | Offset | Field | Tag |
|---|---|---|---|
| A1 | +0 | s16 preset (−1 = none) | code |
| A2 | +2 | volume, signed (EOS keeps it × 32 internally) | code |
| A3 | +3 | pan, signed (× 32 internally) | code |
| A4 | +4 | submix (below) | code |
| A5 | +5–7 | always 0; ignored | code |

**Submix** in Multi mode (0xFC2FE): any negative value = the voice's own routing, so −2 (seen in an Ultra-saved
bank) acts as −1 on 4.62; 0 = Main; 1–3 = Sub 1–3 when that output is enabled, otherwise Main; 4–7 are kept only
with an output-expansion flag set, otherwise Main [code].

### `E4P1`: preset

Offsets are from the start of the body, after the chunk's u16 index (projects that count from the index give these
+ 2). The table at 0xECE38 maps every SysEx parameter ID to a descriptor (class, min, max, offset, bit offset, width,
getter, setter), which is how most fields here were named [code].

**Preset header** (0x52 bytes; new-preset init 0xE5886):

| ID | Offset | Field | Tag |
|---|---|---|---|
| P1 | +0x00 | name, 16 bytes | code |
| P2 | +0x10 | u16 offset of the first element (0x52) | code |
| P3 | +0x12 | u16 element count | code |
| P4 | +0x18 / +0x19 | transpose / volume (dB, signed) | code |
| P5 | +0x1A–0x31 | **never read by 4.62**, only carried through load and save (no reader among the functions that take a preset pointer). New presets get +0x1A = 0x78, +0x27 = 4, +0x29 = 1, the rest 0; the EIII import zeroes +0x1A..+0x2D. Seen: +0x27/+0x29 = 5/0 on a two-voice preset, +0x31 = 0/1/2, +0x1E = 0x0B once | code |
| P6 | +0x32 / +0x34 | **validity stamp for the 4.x fields** (P7, P8): valid when +0x32 holds 0x5223 and the u16 at +0x34 is under 1000 (126 in every preset seen); the value is not otherwise used (compared only at 0xFAA76, 0xFAB4A, 0x114654, 0x114804). On preset select a bad stamp is reset to 126, the FX to 0 and the controllers to 0xFF | code |
| P7 | +0x36–0x39 | initial values of controllers A–D (0xFF = off) | code |
| P8 | +0x3A–0x49 | FX A and B | code |
| P9 | after the last element | 2 zero bytes | reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

**Elements** (voices and links) follow, chained: each starts with a u16 size, the distance to the next. A new voice
or link is 0x132 bytes; a voice is **0x11C + 22 × zones** bytes, with at least one zone slot. At most 255 elements
per preset (0xE5B40); new link 0xE73E8, copy 0xE7498. A new preset is 0x184 bytes: the header plus one voice [code].

| ID | Element offset | Field | Tag |
|---|---|---|---|
| L1 | +0x00 | u16 size | code |
| L2 | +0x02 | number of zones (voices) | code |
| L3 | +0x0C–0x0F | key low, low fade, high fade, high | code |
| L4 | +0x10–0x13 | velocity low, low fade, high fade, high | code |
| L5 | +0x14–0x17 | real-time range | code |
| L6 | +0x18 | kind: 0 = voice, 1 = link | code |
| L7 | +0x19 | a link's MIDI channel; non-zero = an external link | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| L8 | +0x1C | u16 linked preset; for an external link, 7-bit program + 4-bit bank | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| L9 | +0x20 / +0x21 / +0x22 | transpose / coarse tune / fine tune | code |
| L10 | +0x34 / +0x35 | volume / pan | code |
| L11 | +0xBC–0x11B | **24 patch cords** × 4 bytes: source, destination, amount, unused (below) | code |
| L12 | +0x11C | zones, 22 bytes each (voices) | code |

Selecting a preset sends MIDI for its external links: [midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md), X8.

**Voice parameters** between +0x19 and +0xBB (filter, envelopes, LFOs) are reached through the SysEx parameter
descriptors [code]. Another project's map of them [reported, [sampler_doc](https://github.com/FireNX70/sampler_doc); tested on an E4 with EOS 4.10a]:

All rows: reported ([sampler_doc](https://github.com/FireNX70/sampler_doc), tested on an E4 with EOS 4.10a), unless a row says otherwise.

| ID | Offset | Field |
|---|---|---|
| V1 | +0x1A | u16 delay |
| V2 | +0x2D | a link's MIDI filter bits |
| V3 | +0x38 | filter type |
| V4 | +0x6C / +0x7A / +0x88 | the three envelopes |
| V5 | +0x96 / +0x9E | LFO 1 / 2 |
| V6 | +0xA5 / +0xA7 | lag 1 / 2 |

A single-zone voice keeps fine tune, volume and pan in the voice; a multi-zone voice keeps them in each zone
[reported, [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss); on an E4XT]. Each zone-capable parameter has both a voice and a zone descriptor (0xF455C) [code].

**Cords:** all 24 slots are live [code]. New-voice init (0xE559C) clears the 0x60 bytes and fills slots 0–7 with the
default routing (`0c401e00 10300800 60300000 11aa1000 0c380000 50380000 08380000 16087f00`, also seen in E-mu's own
banks); the engine's cord setup (0xFC87C) loops over all 24; the EIII import fills up to slot 23. The voice pages
include "Cords 18 to 23" (0x45F63), so all 24 should be editable on the panel [inferred]. **The SysEx parameters
reach only slots 0–17.**

**Zones** (22 bytes; new-zone init 0xE51D2, 0xE52CA):

| ID | Zone offset | Field | Tag |
|---|---|---|---|
| Z1 | +0–3 | key low, low fade, high fade, high | code |
| Z2 | +4–7 | velocity low, low fade, high fade, high | code |
| Z3 | +8 | s16 sample number | code |
| Z4 | +10 | s16 fine tune | code |
| Z5 | +12 | original key | code |
| Z6 | +13 | volume | code |
| Z7 | +14 | pan | code |
| Z8 | +15 | **stereo side**, read at note-on (0xFC1B8): for a stereo sample 0 plays both sides, 1 the left only, 2 the right only. Only the EIII import sets it (from EIII zone byte 0x2F bits 0–1); Expand Voice copies +15..+17 | code; inferred (which value is which side, from the sample's channel bits) |
| Z9 | +16–21 | bytes +16, +17, s16 +18, s16 +20, all 0 on init. The EIII import sets +16 from bit 2 of the same EIII byte. 4.62 never reads them | code |

### `E3S1`: sample

Written by 0xD8990: a 0x5C-byte header (0xD8A8C), then the left data, then the right. Offsets are from the body,
after the chunk's u16 index. **The header is little-endian** (every 32-bit field and the rate), unlike the rest of
the bank [code].

| ID | Offset | Field | Tag |
|---|---|---|---|
| S1 | 0x00 | name, 16 characters, space-padded, no NULs | code |
| S2 | 0x14 / 0x18 | start, left / right | code |
| S3 | 0x1C / 0x20 | end, left / right | code |
| S4 | 0x24 / 0x28 | loop start, left / right | code |
| S5 | 0x2C / 0x30 | loop end, left / right | code |
| S6 | 0x34 | sample rate in Hz (informational) | code; reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| S7 | 0x38 | s16 pitch offset in 1/64 semitones (= 768 × log2(rate / 44,100)); this is what sets the pitch | code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| S8 | 0x3A | flags: bits 5–6 = channels (01 mono/left, 11 stereo); bit 0 + bit 4 = loop on; bit 3 = loop in release | code (channels, loop); reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss), [emu3bm](https://github.com/dagargo/emu3bm): bit 3); code (bit 3 set in E-mu's own samples) |
| S9 | 0x5C | sample data, 16-bit PCM: little-endian on disk, **big-endian on floppy** (see Storage) | code |

Start, end and loop positions are **byte offsets from the start of the header**, so mono data starts at 0x5C [code].
Load checks (0x1217D6): the name has no NULs; loop start ≥ start + 4 bytes; loop end ≤ end − 4 bytes; the
two stereo halves are the same length [code]. For an unlooped sample, loop end = length − 1; 0 freezes the panel
[reported, [EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor)].

### `E4s1`: sequence

| ID | Item | Layout | Tag |
|---|---|---|---|
| N1 | Chunk | `E4s1`, u32 size = 2 + 16 + SMF length, u16 sequence number, name[16], then a Standard MIDI File | code (save 0xE07F0; load takes SMF length = size − 18) |
| N2 | Numbers | bank load reads sequences 0–49 | code |
| N3 | The SMF | written by 0x87476; read by 0x871FA (format 0 or 1, at most 49 tracks, the file's PPQ kept, SMPTE timing refused) | code |
| N4 | Not stored | the sequencer's loop region | code |

### `EMSt` / `EMS0`: master setup

**EOS 4.62 neither reads nor writes it.** Bank load skips it and bank save never writes it; `EMSt` appears nowhere
in the image, and `EMS0` only as "MultiSetup" in a table of object types used for names and checks [code]. The
Multisetup is an Ultra feature (EOS 4.6 and later) [documented, W11]. Layout as seen in four Ultra-saved banks, all
with 1,364-byte bodies [code]:

All rows: code (four Ultra-saved banks), unless a row says otherwise.

| ID | Body offset | Field |
|---|---|---|
| E1 | 0 | name[16] |
| E2 | 16 | 4 bytes, `00 00 02 00` in all seen |
| E3 | 20 | **32 records of 32 bytes**, one per MIDI channel: +0..+3 equal that channel's `E4Ma` preset, volume and pan, +7 its submix (32 of 32 channels in all four banks); +0x1C = 0x7F everywhere; the rest unknown |
| E4 | 1044 | 320 bytes, unknown |

Another project's structure puts the records 2 bytes later [reported, [OpenSoundbankConverter](https://github.com/Strikelesss/OpenSoundbankConverter)].

### Exports

None of the exports has a `TOC1` or an `E4Ma` [code].

| ID | Export | File | Tag |
|---|---|---|---|
| X1 | Preset (0xE0E56) | `FORM E4B0`, one `E4P1` (or `E3P1`; index = preset number, 0 if 1000+), then one `E3S1` per distinct sample used. A preset that uses ROM content gets directory type `E4Br` and **no samples** (its FORM still says `E4B0`) | code |
| X2 | Sequence (0xE13DA) | `FORM E4B0` + one `E4s1` | code |
| X3 | Sample (0xE1230) | `FORM E4B0` + one `E3S1` | code |
| X4 | WAV / AIFF | DOS floppies only (below) | code |
| X5 | Multisetup | **no such export in 4.62** | code |

### EMU3 disk filesystem (SCSI disks, CD-ROMs)

E-mu's own filesystem, of the same family as the EIII/ESi one. 512-byte blocks; every multi-byte field
little-endian [code (format, 0x26F4E); reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [emu3fs](https://github.com/dagargo/emu3fs))].

| ID | Where | Layout | Tag |
|---|---|---|---|
| D1 | Block 0 (superblock) | `EMU3`, then u32 fields: total blocks; root directory start and size; directory-content start and size; cluster table start and size; data start; cluster count. 0x28: cluster size = 2^(15 + n) bytes; 0x29 = 1; 0x2A–0x49: 32 bytes from a drive-parameter table chosen by the SCSI vendor name (0x9EAA6: generic, MINSCRIB, RODIME, CONNER, SEAGATE, CDC, SyQuest, QUME), its first word replaced by 8; 0x1FE: checksum = sum of the 255 little-endian words before it | code |
| D2 | Block 1 | u32 next free directory-content block | code |
| D3 | Cluster table | u16 per cluster, chaining each file's clusters; 0x7FFF = last, 0 = free. Entry 0 and entries past the last cluster = 0x8000 | code |
| D4 | Root directory | the folders: 32-byte entries of name[16], a byte, an id byte (0x40 or 0x80), 7 block numbers of directory content. A new disk has one folder, "Default Folder" | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc): 0x40 = last folder, 0x80 = normal; EOS doesn't keep "last" up to date) |
| D5 | Directory content | the files: 32-byte entries of name[16], a byte, **the bank number**, start cluster, cluster count, block count, u16 bytes in the last block, type (0x81 normal, 0x80 system, 0x83 after a deleted file, 0 deleted), then 5 property bytes: `00 'E' '4' 'B' '0'` for an EOS 4 bank, `00 'E' 'x' 'B' '0'` for an EIIIX export. Unused bytes are 0x42 | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| D6 | Limits and special entries | 100 files per folder, 100 folders; bank numbers 0x6B/0x6D = EIIIX/EIII "Main Code" (type 0x80), 0x6E/0x6F "Backup Bank" | reported ([EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor), [sampler_doc](https://github.com/FireNX70/sampler_doc), [samplerdisc](https://github.com/bmxcode/samplerdisc)) |

**How 4.62 sizes a new hard disk** (0x26F4E), with C = the last block number [code]:
- folders = C/2048/10 + 15, rounded down to a multiple of 16 and kept within 16–112; root blocks = folders/16;
- cluster size code n starts at 1 and grows while (64 KB × 2^(n−1) / 512) × 1792 < C, so there are at most about
  1,800 clusters;
- clusters = C / blocks per cluster, one fewer if the remainder can't hold the root + 9 blocks;
- directory-content blocks = folders + (clusters − folders)/16 + 1; cluster-table blocks = clusters/256 + 1, from
  block 2; then the root, the directory content and the data, in that order.

For 1, 2 and 4 GB disks this gives exactly the geometry of disks EOS 4.7 formats (root 6+7, directory content
13+169, data from 182, 1023 clusters of 1/2/4 MB), so the two versions format alike [code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu))].

A CD image is a raw EMU3 image; EOS reads no ISO 9660. CD images with 1 MB clusters failed part-way through a load
where 512 KB clusters worked, and the last-block counts must round up and never be 0 [reported, [mpc2emu](https://github.com/lentferj/mpc2emu), on an E4XT].
No authoritative maximum disk size is known for 4.62.

### EOS bank floppies

Not a filesystem: a bank goes onto floppies as a raw stream (writer 0xBFBE6; 0xC0042, 0xC01FE). **Block 0 of each
disk is a 76-byte header**; blocks 1–2879 carry the next 1,474,048 bytes of the bank file, so one bank spans as many
disks as it needs ("Insert Disk n of m") [code]. The sample data is big-endian (see Storage).

| ID | Offset | Field (big-endian) | Read on load | Tag |
|---|---|---|---|---|
| H1 | 0x00 | "Emulator 4 Fdisk" | **checked** (first disk only) | code |
| H2 | 0x10 | bank name[16] | shown, not checked | code |
| H3 | 0x20 | destination bank number, from the drive context (0x126A32) | never | code |
| H4 | 0x24 | version = 1 | **checked** (first disk only) | code |
| H5 | 0x28 | disk number, from 1 | **checked**: 1 on the first disk, the expected number on later ones | code |
| H6 | 0x2C | disk count = (2880 + blocks − 2) / 2879 | only for the "Insert Disk n of m" prompt | code |
| H7 | 0x30 | size of the bank file in bytes | bounds the read | code |
| H8 | 0x34 | type: `E4B0` (or `E4Br`) | returned to bank queries | code; reported ([E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool)) |
| H9 | 0x38–0x4B | 0, blocks (= size/512 rounded up), 0, 0, blocks again | never | code |

The rest of the header sector holds stale buffer bytes; the reader copies only the 76 bytes. A wrong first disk
prompts once, then fails; a wrong later disk re-prompts until it is right or EXIT is pressed [code].

**Track format** (FORMAT at 0xBF4D0; transfers at 0xBEFE2) [code]:

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| K1 | Geometry | 80 cylinders × 2 heads × 18 sectors of 512 bytes (N = 2), sectors numbered 1–18, no interleave or skew; 500 kbit/s MFM |
| K2 | Format gap | **0x54** (a PC's 1.44 MB format uses 0x6C; 0x54 is the PC's 1.2 MB 5.25" value) |
| K3 | Fill byte | **0x55** |
| K4 | Read/write | gap 0x1B (as a PC), DTL 0xFF, up to 3 tries; a transfer counts as good only when every byte moved |
| K5 | Media table (0xBE77A) | type 2 = 18 sectors (the default); types 0/1/3 = 9/10/20 sectors, 1 and 3 tried only by the Ensoniq importer (0x1D4BE) |
| K6 | Controller setup | SPECIFY `03 88 11` (no DMA); CONFIGURE `13 00 58 00` |

A newly formatted EOS floppy holds nothing but 0x55, with no header, and browses as "Empty Bank". A bank save offers
to format only when writing the header fails with a CRC or missing-mark error (0xBE84A → 0xC04EA). EOS never formats
a DOS floppy [code]. The non-PC format gap is why a Gotek with stock firmware reads EOS floppy images slowly; the HxC
firmware has an "E-mu ESI/EOS" interface mode for them [reported, [HxC](https://hxc2001.com/)]. PC-formatted floppies work for OS updates and
DOS imports.

### DOS floppies

| ID | Item | Value | Tag |
|---|---|---|---|
| O1 | Recognised by | byte 0 of sector 0 = 0xE9 or 0xEB (0xBD592); an ERTFS-based FAT driver on the same sector routine | code |
| O2 | Extensions (0xBDB7C) | `MID`, `E4B`, `E4R`, `E3X`, `WAV`, `AIF` | code |
| O3 | Banks, EIIIX exports | save to any drive, a DOS floppy included. **Sample data big-endian**, as on EOS floppies, so a disk-saved `.E4B` copied onto a DOS floppy loads byte-swapped | code; inferred |
| O4 | WAV, AIFF export | **to a DOS floppy only** | code |
| O5 | Names | 8.3, upper case; a clash becomes `~!`…`~~`; one disk only (no spanning) | code |
| O6 | `.MID` | a Standard MIDI File, merged into the first empty sequence | documented (W2) |

FAT hard disks (`T.BBB-NAME.EXT` names, folders F000–F999) are EOS 4.7, Ultra only [documented, W13].

## Open questions

| ID | Question |
|---|---|
| Q1 | What preset header bytes +0x1A..+0x31 mean (4.62 carries them but never reads them; the 0x78 at +0x1A may be a tempo) |
| Q2 | What zone bytes +16..+21 are for (no reader in 4.62) |
| Q3 | The master-setup record bytes other than preset, volume, pan, submix and +0x1C, and its 320-byte tail |
| Q4 | Resident Flash's record layout |
| Q5 | The floppy byte order, the track format and the bank-floppy header are read from the code only; no floppy written to this layout has been loaded on a unit |
| Q6 | The largest SCSI disk 4.62 accepts |
