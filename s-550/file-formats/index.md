# Roland S-550 and S-330: file and filesystem formats

What user data the device stores and how. The disk layout below is the one
[Gary Murakami published in 1992 (rs12.h)](https://github.com/giulioz/s550util/blob/master/rs12.h) and
[Peter Heitzer's s550util](https://github.com/giulioz/s550util) reads; nothing here was checked on a disk by us.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal RAM | everything while switched on; lost at power-off | — | documented |
| M2 | 3.5" floppy, 720 KB (double-sided, double-density) | the system program and one memory's sounds and settings | the Disk mode | documented |
| M3 | SCSI hard disk (S-550 with HD5-IF) | many disks' worth, up to 80 MB a drive | the HD5-IF system | documented |
| M4 | CD-ROM (S-550, CD-5) | Roland's S-550 library | the CD-5 system | documented |

## Formats

### Floppy: one image, fixed offsets

The disk is 80 tracks × 2 sides × 9 sectors × 512 bytes, MFM (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp)). There is no directory: every
block sits at a fixed offset.

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| D1 | `0x00000` | `0xFC00` | the system program; bytes 4–7 name the model: `S-50`, `S550` or `S330` (the first four are zero) | reported ([s550util](https://github.com/giulioz/s550util)) |
| D2 | `0x0FC00` | 16 × 256 | patch parameters | reported |
| D3 | `0x10C00` | 256 | function parameters (disk label at `0x10C33`) | reported |
| D4 | `0x10D00` | 256 | MIDI parameters | reported |
| D5 | `0x10E00` | 32 × 128 | tone parameters | reported |
| D6 | `0x11E00` | 32 × 16 | tone list (names) | reported |
| D7 | `0x12000` | 18 × 18,432 | wave bank A, in segments of 12,288 samples | reported |
| D8 | after A | 18 × 18,432 | wave bank B | reported |

A disk holds one bank pair (the S-330's whole memory, or one block of the S-550's two); the S-550 loads a second disk
into Block II (documented). The layout matches the SysEx address map's blocks ([midi-documented.md](https://wiki.jamtronix.com/s-550/midi-documented/index.md)) (inferred).

### Tone record (first fields)

| ID | Offset | Field | Tag |
|---|---|---|---|
| T1 | 0 | name, 8 characters | reported ([s550util](https://github.com/giulioz/s550util)) |
| T2 | 8 | output assign | reported |
| T3 | 9 | source tone, 0–31 | reported |
| T4 | 10 | original (0) or sub-tone (1) | reported |
| T5 | 11 | rate: 0 = 30 kHz, 1 = 15 kHz | reported |
| T6 | 12 | original key, 11–120 | reported |
| T7 | 13 | wave bank, 0 = A, 1 = B | reported |
| T8 | 14, 15 | first segment (0–17), number of segments (0–18) | reported |
| T9 | 16–24 | start, end and loop points, 3 bytes each, high byte first | reported |
| T10 | 25 | loop mode: forward, alternating, one-shot, reverse | reported |

The rest (LFO, TVF, TVA and their envelopes) is listed field by field in [rs12.h](https://github.com/giulioz/s550util/blob/master/rs12.h).

### Wave data

12-bit samples, two in three bytes: sample *n* starts at byte *n* + *n*/2; an even sample is the whole first byte
then the top nibble of the next, an odd one the low nibble of the first byte then the whole next byte (reported:
[s550util](https://github.com/giulioz/s550util)).

### S-50 disks

The S-550 reads S-50 disks with Convert Load and converts them with Convert Disk, and the CD-5 system converts the other
way, to S-50 version 2.0 (documented). The S-50 patch record differs in size and keeps 128 keys
(reported: [s550util](https://github.com/giulioz/s550util)).

### CD-ROM

Roland's S-550 CD-ROMs use their own layout, opening with the text `* ROLAND S-550 *`, unrelated to the S-770's
([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc), which notes it but does not read it) (reported).
The S-770 and S-760 read S-550 libraries (documented: [S-770 manual](https://cdn.roland.com/assets/media/pdf/S-770_OM.pdf); see [S-700](https://wiki.jamtronix.com/s-700/file-formats/index.md)).

### Tools

| ID | Tool | Reads | Writes | Tag |
|---|---|---|---|---|
| W1 | [s550util](https://github.com/giulioz/s550util) | S-50, S-550, S-330 images: list, extract tones to WAV | — | reported |
| W2 | [gordonjcp/s50tools](https://github.com/gordonjcp/s50tools) | — | a mono sample into a tone and bank of an S-series disk or image | reported |
| W3 | [dobbymoodge/roland-sampler-tools](https://github.com/dobbymoodge/roland-sampler-tools) | Gary Murakami's 1992 package: disk label, contents and a full dump in text, samples to 8-bit raw | — | reported |
| W4 | [laurenrad/RLook](https://github.com/laurenrad/RLook) | 12-bit Roland images, on RISC OS | — | reported |
| W5 | [Chentempe/S-330-Archiver](https://github.com/Chentempe/S-330-Archiver) | S-330 floppies on a Mac, to WAV, with a recovery mode | images | reported |
| W6 | [NutsoSix/sector9](https://github.com/NutsoSix/sector9) | 12-bit Roland disks, played as a plugin | — | reported |
| W7 | [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp) | `.out` and `.w30` floppy images in the emulator | yes | reported |
| W8 | Roland's [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/), [OmniFlop](http://www.shlock.co.uk/Utils/OmniFlop/OmniFlop.htm) | floppy to `.out` and back | yes | documented; reported |
| W9 | [llamamusic.com's disk image reader](https://llamamusic.com/s50s550/s50s550_updates_archive.html) | names and system versions, from floppy, hard-disk and CD images | — | reported |
