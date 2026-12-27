# Roland SP-404 family: file and filesystem formats

What user data each model stores and how. The firmware files are in [boot-and-firmware.md](https://wiki.jamtronix.com/sp-404/boot-and-firmware/index.md); the
MKII's USB file channel is in [midi-undocumented.md](https://wiki.jamtronix.com/sp-404/midi-undocumented/index.md#mkii-serial-link-file-channel-f0-41-7a-03-op).
Nothing here was checked by us on a card or a unit.

## Storage

| ID | Model | Medium | What it holds | How it is reached | Tag |
|---|---|---|---|---|---|
| M1 | MKII | 16 GB internal eMMC | 16 projects, each 10 banks × 16 samples and 16 patterns, with pad settings, chains and pictures | the panel; over USB by the serial file channel; never as a USB drive | documented; the USB route reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| M2 | MKII | SD, SDHC, SDXC (FAT32; exFAT since 5.50) | imports, exports, backups (up to 64 sets), firmware files, and projects that can be played straight from the card (since 4.04) | a card reader; the serial file channel | documented |
| M3 | SX and A | SD or SDHC up to 32 GB, formatted by the unit | every sample and pattern: the unit keeps only settings inside | a card reader | documented |
| M4 | SP-404 | internal flash (2 banks) and CompactFlash, 32 MB to 1 GB (8 more banks) | samples and patterns | a card reader | documented |

## Formats

### MKII: folders

| ID | Path | Holds | Tag |
|---|---|---|---|
| G1 | `ROLAND/SP-404MKII/PROJECT_nn/` (nn = 01–16), internal | one project | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| G2 | `…/PADCONF.BIN` | pad and project settings ([below](#padconfbin-mkii)) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| G3 | `…/SMPL/BANKb-pp.SMP` (b = 1–10 for A–J, pp = 01–16) | one sample each ([below](#smp-sample-mkii)) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md), [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| G4 | `…/PTN/PTNnnnnn.BIN` (00001–00160, bank A pad 1 first) | one pattern each ([below](#patterns-mkii-sx-and-a)) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| G5 | `…/PTN/PATTERNCHAIN_nn.CHN` (00–15) | pattern chains, as XML | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| G6 | `…/PICTURE/startup_1.bmp`, `startup_2.bmp`, `screen_saver_n.bmp` | opening images and screen-saver frames: BMP, 128 × 64, 1-, 4-, 8- or 24-bit, shown in one colour. Roland numbers screen-saver files 1–16; [TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md) found four in a project, 1,086 bytes each | documented; the folder reported |
| G7 | card `IMPORT/` | WAV, AIFF or MP3 to import onto pads (the App adds FLAC and M4A), and project folders to import | documented |
| G8 | card `EXPORT/` (`SAMPLE`, `PROJECT`; multipad stems) | exported samples as WAV, exported projects as `PROJECT_nn` folders; a project in `EXPORT/PROJECT/PROJECT_01`–`16` can be loaded straight from the card | documented |
| G9 | card backup folder (`BKUP`) | backup sets 01–64 | documented; the name reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| G10 | card root | `SP404MKII_APP0.bin`, `SP404MKII_APP1.bin` for an update | documented |
| G11 | card `IMPORT/` holding an SX card's `SP-404SX` folder | an SX or A project, converted on import (since 4.04) | documented |

### `SMP` sample (MKII)

| ID | Offset | Size | Field | Tag |
|---|---|---|---|---|
| S1 | `0x00` | 4 | `RFWV` | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S2 | `0x04` | 4 | file size − 8 (big-endian); [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md) calls it the frame count | reported |
| S3 | `0x08` | 4 | sample rate, 48000 | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S4 | `0x0C` | 4 | channels: 2, or 1 for a mono import | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S5 | `0x10` | 4 | bits per sample, 16 | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S6 | `0x14` | 12 | zero | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S7 | `0x20` | 16 | MD5 of bytes `0x04`–`0x13`; the unit's "Hash Check Error" presumably refers to it | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S8 | `0x30` | 464 | filler; Roland's app writes C-library `rand()` output | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| S9 | `0x200` | rest | 16-bit signed PCM, **big-endian**, interleaved | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |

### `PADCONF.BIN` (MKII)

52,000 bytes in version 3 (31,488 in version 2, from older firmware); big-endian 32-bit words.

| ID | Offset | Size | Field | Tag |
|---|---|---|---|---|
| C1 | `0x0000` | 4 | `RFPD` | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C2 | `0x0004` | 4 | offset of the pad records, `0xA0` | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C3 | `0x0008` | 4 | version, `03` (or `02`) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C4 | `0x0010` | 112 | project settings (28 words) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C5 | `0x0080` | 32 | project name (version 3 only) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C6 | `0x00A0` | 160 × 172 | pad records A1 to J16, 43 fields each (start, end, loop top, level, pan, gate, loop, tempo, stretch, pitch, envelope, bus, mute group, pad link and so on) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C7 | `0x6C20` | 160 × 24 | pad names | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| C8 | `0x7B20` | 160 × 128 | per pad: 16 chop points, then 16 reserved words (version 3 only) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |

The file is a saved snapshot and can lag what the unit holds live (reported, same source).

### Patterns (MKII, SX and A)

A pattern file is a run of 8-byte events followed by a 16-byte footer that holds the bar count, the same shape on both
generations; timing is 480 ticks a quarter note on the MKII and 96 on the SX.

| ID | Byte | Field | Tag |
|---|---|---|---|
| T1 | 0 | ticks since the previous event | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T2 | 1 | pad, as a note-like number | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T3 | 2 | bank selector (on the SX, A–E or F–J) | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T4 | 3 | pitch mode | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T5 | 4 | velocity | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T6 | 5 | not known | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T7 | 6–7 | note length in ticks; little-endian on the MKII, big-endian on the SX | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |
| T8 | footer | 16 bytes; the bar count sits at different offsets on the SX and the MKII | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-pattern.ts)) |

[iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md) reads the MKII event differently (pad as pad number + 47,
velocity + 64, a 16-bit offset and a 16-bit gate); the two readings have not been reconciled (reported). Tempo is not
stored in an SX pattern ([MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads), reported). Pattern formats for the SX are
also described by [bobgonzalez/spEdit404](https://github.com/bobgonzalez/spEdit404) and [TylerOderkirk/ptn2midi](https://github.com/TylerOderkirk/ptn2midi).

### SX and A: folders

| ID | Path | Holds | Tag |
|---|---|---|---|
| X1 | `ROLAND/SP-404SX/SMPL/A0000001.WAV` … `J0000012.WAV` | the 120 samples, WAV or AIFF, 16-bit 44.1 kHz; letter = bank, number = pad | documented |
| X2 | `ROLAND/SP-404SX/SMPL/PAD_INFO.BIN` | the pad table ([below](#pad_infobin-sx-and-a)) | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| X3 | `ROLAND/SP-404SX/PTN/PTNnnnnn.BIN` | the 120 patterns; in each bank pad 12 comes first (A12 is `PTN00000.BIN`, A1 `PTN00001.BIN`, F1 `PTN00061.BIN`) | reported ([MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads)) |
| X4 | `ROLAND/IMPORT/` | WAV or AIFF files to import; deleted from the card once imported | documented |
| X5 | `FCTRY/` at the root | the factory data, used by the factory reset | documented |
| X6 | `sp404sx_up.bin` at the root | an update | documented |
| X7 | card MBR | the unit's own format writes a mark the updater looks for; other files and folders it creates must not be changed | documented; the mark reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/sd.md)) |
| X8 | `ROLAND/SP-404SX/SMPL/VARISPD.BIN`, `CHROMA.BIN`, `MUTEGRP.BIN`, `CHOP.BIN`, `PAN.BIN` | settings added by [EXTRAfirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware) (not stock) | reported |

Roland's SP-404SX Wave Converter (Windows and macOS, on the [SP-404A support page](https://www.roland.com/global/support/by_product/sp-404a/updates_drivers/)) writes WAV or AIFF files to these
pads from a computer (documented).

### `PAD_INFO.BIN` (SX and A)

120 records of 32 bytes, bank A pad 1 first; big-endian.

| ID | Offset | Size | Field | Tag |
|---|---|---|---|---|
| R1 | `0x00` | 4 | original sample start, a byte offset in the file (512 for a well-made WAV, the start of the data) | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R2 | `0x04` | 4 | original sample end | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R3 | `0x08`, `0x0C` | 4 each | user start and end | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R4 | `0x10` | 1 | volume, 0–127 | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R5 | `0x11`–`0x14` | 1 each | lo-fi, loop, gate, reverse flags | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R6 | `0x15` | 1 | 0 AIFF, 1 WAV | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R7 | `0x16` | 1 | channels, 1 or 2 | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R8 | `0x17` | 1 | tempo mode: 0 off, 1 pattern, 2 user | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |
| R9 | `0x18`, `0x1C` | 4 each | original and user tempo, in tenths of a BPM | reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools/blob/master/src/audio/sp404-padinfo.ts)) |

### SP-404

| ID | Item | Value | Tag |
|---|---|---|---|
| Y1 | Sample format | Roland's own, at 44.1 kHz in STANDARD or LO-FI quality; WAV and AIFF can be imported and exported | documented |
| Y2 | Card | the unit formats it; a `ROLAND` folder holds the factory data (`FCTRY`) when one is copied there; `DCOAPL.BIN` at the root updates the system | documented |
| Y3 | Backups | up to 12 sets of the whole unit on one card | documented |
| Y4 | Sample, pattern and pad-table layouts | not decoded; no public tool for SP-404 (CompactFlash) data was found | — |
