# SR18: the factory sound ROM

The factory sounds live in the upper banks of the same banked parallel NOR as the boot loader and app
([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), D1–D2): **32 MB in 32 × 1 MB banks**, mapped into the Blackfin
async bank at `0x20000000` in a 1 MB window, with the visible bank chosen by a latch at `0x20100000`. All of the
layout below was read with the unofficial monitor's **peek** ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) and
cross-checked against the firmware's own loader (`tables/tbl.c`). It is our own reverse engineering — not a service
manual, and **no sample data or image is published here**; the tools below read your own unit.

## Downloading a bank

The NOR is memory-mapped, so a bank is read with plain peek once it is selected. The bank latch takes the bank
number shifted left 8 (`bank << 8`); a byte write of `[0x00, bank]` to `0x20100000` selects it, and the window at
`0x20000000` then reads that bank. This is wrapped, bank-aware and non-destructive (the latch is restored to bank
0 afterwards), in the SR-18 driver of **[jtx-remote](https://github.com/jonnosan/jtx-remote)**:

All rows: code ([jtx-remote](https://github.com/jonnosan/jtx-remote)'s SR-18 driver), unless a row says otherwise.

| ID | Call | What |
|---|---|---|
| R1 | `SR18.select_bank(n)` | make bank `n` (0–31) visible |
| R2 | `SR18.read_flash(off, len)` | read `len` bytes from absolute NOR offset `off`, crossing banks as needed |
| R3 | `SR18.read_bank(n)` | download one whole 1 MB bank |
| R4 | `jtx-remote sr18 catalogue` / `get-sample ID` / `get-sound NAME` | list the samples, sounds and kits from the live ROM (or a dump), and export a sample — or a sound's samples — as a WAV |

`read_bank(0)` is the boot loader + app; the sound ROM is banks 1–31 plus the directory at bank-0 offset
`0x80000`. Reading is slow — the monitor returns peek data as nibble pairs over MIDI (31250 baud), ~1.4 KB/s, so a
full 32 MB is several hours. [Provenance: code (the firmware's flash-address helper writes `bank<<8` to the latch);
measured 18 Dec 2026 (the byte-write bank switch and a full bank-by-bank read verified on a unit).]

## The resource directory (TOC)

At flash `0x80000` is a directory of named chunks:

All rows: code (the firmware's TOC reader), unless a row says otherwise.

| ID | Field | Detail |
|---|---|---|
| C1 | `u32 count` | number of entries (11 on the V1.02 ROM) |
| C2 | entries | `count` × **16 bytes: `u32 offset` · `u32 length` · `char name[8]`** |
| C3 | offset | **self-relative**: a chunk's flash address = *(the entry's own offset field address)* + `offset` |

The firmware locates each table by the TOC field's address, not by the name string. The three tables it builds,
each stored as a `u32 count` followed by `count` 16-byte records, with the item counts read from a dump:

All rows: code; the counts measured 18 Dec 2026 (a ROM dump), unless a row says otherwise.

| ID | Name | Records | Count (max) |
|---|---|---|---|
| C4 | `SAMP TBL` | the raw **samples** | **498** (≤ 1000) |
| C5 | `MSAMPTBL` | the **multisamples** (the named, playable "sounds") | **634** (≤ 1500) |
| C6 | `PATT TBL` | the preset **patterns** | **182** (≤ 200) |

The other TOC entries are the programs/kits (`AUX`/`BAS`/`DRM PGMS`), FX presets (`COMP`/`EQ`/`REV SYX`), `SONG TBL`
and `VERSION`. [Provenance: code; counts measured 18 Dec 2026.]

## Sample records and the inline PCM

A `SAMP TBL` record is 16 bytes — `u32 offset` · `u32 length` · `char name[8]` — and the sample names are
**8-character hexadecimal IDs** (e.g. `107be6f3`), kept in ascending sorted order so the firmware finds one by
**binary search** on the name (a sort assert, `tbl.c:1318`, guards the ordering). A multisample's key zones refer
to samples by this ID.

At the sample's data is a **12-byte header**, with the 16-bit PCM following inline:

All rows: code (the sample loader), unless a row says otherwise.

| ID | Field | Detail |
|---|---|---|
| S1 | `NSamples` | frame count (`u32`) |
| S2 | `SampleRate` | Hz, asserted ≤ 86,805 |
| S3 | `NBytesPerSample` | asserted **== 2** (16-bit) |
| S4 | `NChannels` | 1 or 2 |
| S5 | `LoopIndex` | `0xFFFFFFFF` = no loop, else ≤ `NSamples` |

Of the 498 factory samples, 402 are mono and 96 stereo; most (340) are at 22,050 Hz, with others at 32,000 and
44,100 Hz, and 57 loop [code; ROM read 19 Dec 2026]. **Own samples:** a mono sample at 11,025 Hz plays at its own
pitch, but one written with `NChannels` 2 and interleaved PCM played at half pitch with both channels mixed into both
outputs [measured 24 Dec 2026]. Something else marks the factory stereo samples, not yet found, so use mono.

[Provenance: code (`tbl.c` ~1268). The exact byte order within the 12 bytes is read from the loader; the
`NBytesPerSample == 2` assert is independently corroborated by a bricked-unit report quoting
`tbl.c:1282 p->NBytesPerSample == 2`
([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0)).]

## Multisamples and programs

All rows: code (the table loader), unless a row says otherwise.

| ID | Structure | Detail |
|---|---|---|
| X1 | **Multisample** (`MSAMPTBL`) | a 16-byte index record `{offset, length=0x124, name[8]}` → a 292-byte keymap descriptor of up to **16 key/velocity zones**, each 18 bytes: an 8-byte sample-ID key + level/key-range/tune params. The named sounds (`Kick`, `AmbKik`, `CloseKk1`, `DeepKik`, …) are here |
| X2 | descriptor address | `MSAMPTBL_base + 4 + record.offset + index*16` (an index-scaled term; without it only 71/634 align, with it all 634 do) |
| X3 | **Program** (`AUX/BAS/DRM PGMS`) | a 504-byte body: header (`MonoPoly`, `MidiPgmNumber`, `PercSynth`, `NPads`≤24) then 20-byte pads; a pad holds an 8-byte sound (multisample) name at offset +2 plus mix/amp/filter params (the same fields the `PROGRAM_*` control-batch SysEx sets, [midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) |

So the whole sound set is enumerable from a dump: **634 named sounds built from 498 raw samples, in 182 patterns**,
and which program (kit) and multisample use each sample can be followed by name. [Provenance: code; measured
18 Dec 2026.]

### Inside a keymap zone

Each of the 16 zones is 18 bytes: the 8-byte sample-ID, then nine parameter bytes. Read from the dump (a
velocity-layered drum and a key-split, detuned bass sound) and the voice code:

All rows: code (the voice code; values from the ROM dump), unless a row says otherwise.

| ID | Byte | Field |
|---|---|---|
| Z1 | 0–7 | sample-ID (8 ASCII hex; all-zero = empty zone) |
| Z2 | 9 | level, 0–99 (default 99) |
| Z3 | 10 / 11 | velocity low / high |
| Z4 | 12 / 13 | key low / high |
| Z5 | 14–15 | fine tune, signed 16-bit little-endian (a bass "chorus" sound used +8 / −8 on one sample for a detuned unison) |
| Z6 | 16 | **root** key |
| Z7 | 17 | **velocity to tune**, 0–100 (nonzero, 2–20, on 98 of the 1,191 zones in use) |

Byte 8 is not read (the sample-ID's terminator; always 0). The loader (`tables/tbl.c`) builds a 16-byte runtime
record per zone from these and finds the sample by a binary search on its ID [code (the zone values from
the dump)]. Fine tune is limited to ±3600, cents by its use [inferred].

After the 16 zones (288 bytes) come four bytes for the whole sound [code (values from the dump)]:

All rows: code (values from the ROM dump), unless a row says otherwise.

| ID | Byte | Field |
|---|---|---|
| D1 | 288 | **velocity to sample start**, 0–100: velocity moves where the sample starts. 0 on most sounds; 2-25 on 90 drum sounds |
| D2 | 289 | **velocity to filter**, 0–100. Nonzero only on drum sounds, mostly kicks (60 or 99) |
| D3 | 290 | **the melodic flag**: 1 on exactly the 49 bass sounds, 0 on the 585 others |
| D4 | 291 | not read; 0 on every sound |

**The melodic flag (D3) decides how the sound behaves** [code]:

- **Pitch:** with 1 a voice's pitch is `cents = (playedKey − root) × 100`, so the zone's root plays the sample as it
  is and other keys transpose it; with 0 the voice never computes that, and every key plays the sample at its own
  pitch.
- **Envelope:** with 1 the pad's attack, decay and release apply as a full envelope; with 0 it is the drum
  envelope, one-shot unless DECAY is 0 ([file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md)).
- **Where it can be picked:** the firmware sorts the sound table by the flag and the Drum Set page offers the
  flag-0 sounds on the drum and perc layers and the flag-1 sounds on the bass. Programs name their sounds, so the
  order never breaks a kit.

In use: 38 new samples, each the one full-range zone of a drum sound (flag 0), all played at their own pitch from
whatever pad or key played them, and as one-shots [measured 19 Dec 2026]. So there are two ways to make a sample
play unpitched: a flag-0 sound with one full-range zone, or a flag-1 sound with `root = key` in each zone.

## Writing a sample

The NOR is an AMD/Spansion-command-set parallel flash of **256 uniform 128 KB erase sectors** (32 MB) — the erase
granularity read directly from the chip by a **CFI query** over the monitor (a CFI/autoselect command poked into
the flash window, then read back; non-destructive). A sector is erased with the 6-cycle unlock-and-erase
(`AA→0x555, 55→0x2AA, 80→0x555, AA→0x555, 55→0x2AA, 30→sector`) and written in **32-byte (16-word) write-buffer
pages** (`AA→0x555, 55→0x2AA, 25→page, (n−1)→page, <words>, 29→page`), with status polled by DQ6 toggle — the
sequences read from the boot loader's own flash driver. [Provenance: code (the sequences); measured 19 Dec 2026
(CFI geometry).]

The application cannot write the flash (its flash driver only reads, and a running image can't reliably erase the
NOR it may read for samples), so the write runs from a **small flash routine poked into RAM and invoked by the
monitor's `call`**, with interrupts masked around each erase/program so no audio/MIDI interrupt reads the busy NOR.

Because the erase unit is 128 KB and samples are packed tightly, a write is a **read-modify-write of the whole
128 KB sector**: read the sector, splice in the new sample's bytes, erase, reprogram every page, then read back and
verify. A **full dump is kept as the reference and restore net** — any mis-write is repaired by rewriting the
sector from the dump. The method is **proven on a unit**: a 128 KB sector was erased, reprogrammed over MIDI from
the dump and verified byte-for-byte, and a custom sample read back exactly as written [measured 19 Dec 2026].
Keeping a replacement **no larger than the sample it overwrites** leaves every other sample's offset — and the
binary-search name order — unchanged, so no reference has to move.

The fast way to do that read-modify-write is **on the unit**: copy the sector to RAM, check a hash of the copy,
poke only the bytes that change, check a hash of the result, then erase and program the sector in one call and
check its hash. That needs no full read-back over MIDI (about 110 s a sector) and took 73 s for a heavily changed
sector, against about 8.5 minutes page by page; a whole bank of 106 samples and 88 keymaps (57 sectors) went in
81 minutes [measured 19 Dec 2026]. The routine and the hash are in
[firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#operating-a-unit-remotely).

**Samples are shared between sounds.** A factory sample is used by every sound (multisample) that lists it, so
overwriting it changes all of them: a 61-sample bank changed what 88 factory sounds play. A later bank that uses
one of those sounds plays the earlier bank's sample unless that sector is first put back from the dump
[measured 19 Dec 2026].

**A written sample does not play until the sample cache reloads.** The firmware caches the active kit's samples in
RAM (`tables/cache.c`), so a sound-ROM write is invisible to playback until the cache is refilled — by
**reselecting the kit or power-cycling**. Verified: a full-scale tone written to a current-kit sample, confirmed on
the NOR by readback, was silent on every pad until a reload; the cached original kept playing [measured 19 Dec 2026].
So a custom-sample install is: write the sample(s), then reload (kit/pattern reselect, or a power cycle).

**Send no notes while writing.** Playing a sample moves the bank latch, so a writer that leaves the latch to the host
can have an erase land on the same offset in another bank, and bank 0 holds the boot loader [code; shown in a
simulator, not on a unit].
