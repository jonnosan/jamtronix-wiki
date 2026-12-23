# Studio Bridge: file and filesystem formats

The unit records to an SD card as ordinary WAV files, one per track, next to a small song file of its own. This page
gives both, as read from songs a V1.00 unit recorded. The firmware image is in
[boot-and-firmware.md](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md); the USB control channel is in
[midi-undocumented.md](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | SD card | `MTR/` (songs), `MUSIC/` (files for import and SD PLAY, mix exports), `UTILITY/` (firmware updates), and `tascam_m.sys` at the root | the recorder; a computer over USB in storage mode, where the card is an ordinary USB drive | documented; measured 3 Dec 2026 |
| M2 | flash in the unit | a 512-byte parameter block: `TASCAM_M`, the serial number at 0x28, a byte-sum checksum at 0x1FC | the control channel reads the serial (`38`) and can set it (`3A`, never send); no other setter was found | code; measured 14 Dec 2026 (the read) |

There is no song index: the unit lists the folders it finds in `MTR/` [measured 3 Dec 2026].

## Formats

### `tascam_m.sys`

2,360 bytes, starting with `TASCAM_M`. The name of the song last loaded is at 0x83C [measured 3 Dec 2026]. The rest is
not decoded.

### A song: `MTR/<NAME>/`

The folder's name is the song's name; the unit's own are `YYMMDD_NNNN`.

| ID | File | Contents | Tag |
|---|---|---|---|
| S1 | `song.sys` | 2,048 bytes, below | measured 3 Dec 2026 |
| S2 | `01_<NAME>_TR01.wav` to `…_TR24.wav` | one mono file per track, always all 24. An unused track is a header without samples (5,548 bytes). Tracks may differ in length | measured 3 Dec 2026 |
| S3 | `tempTr1_A.wav` to `tempTr24_A.wav` | empty | measured 3 Dec 2026 |

The song's length is stored nowhere; it follows from the WAVs. A folder built on a computer to this layout and copied into
`MTR/` was loaded and played [measured 3 Dec 2026].

#### `song.sys` (little-endian)

| ID | Offset | Value | Meaning | Tag |
|---|---|---|---|---|
| Y1 | 0x00 | `TASCAM_M`, then `04 00 02 00` | header | code |
| Y2 | 0x20 | 0 or 1 | song protect | code |
| Y3 | 0x36 | `03 01` in every song seen | probably 48 kHz, 24-bit | inferred |
| Y4 | 0x5C | 4 bytes | creation date, then time, in FAT form | code |
| Y5 | 0xD0–0x25B | 99 × 32-bit | marks, as sample positions in order; `FFFFFFFF` = unused | code |
| Y6 | 0x25C | 32-bit | tempo in BPM | code |
| Y7 | 0x260–0x28E | the same in every song seen | perhaps the metronome settings | inferred |
| Y8 | 0x2E0 | 1 in songs recorded on the unit, 0 where tracks were only imported | not known; 0 loads | measured 3 Dec 2026 |

#### Track WAVs

Plain PCM, mono, with a 5,548-byte header; the songs read were 48 kHz, 24-bit.

| ID | Chunk | Size | Contents | Tag |
|---|---|---|---|---|
| W1 | `bext` | 1,116 | broadcast-WAV block, version 1: originator `TASCAM Studio Bridge`, date and time | code |
| W2 | `cue ` | 2,380 | 99 cue points. A set mark has its number and position; an unused one has id `FF000000` + n and zeros | code |
| W3 | `LIST` | 1,984 | `adtl` with 99 labels: `MARK_01` and so on for set marks | code |
| W4 | `fmt ` | 16 | PCM, format tag 1 | code |
| W5 | `data` | | the samples | code |

Marks are copied into the cue points of tracks recorded after they were set. **TRACK IMPORT wants a plain header too**: a
24-bit file with the extensible format tag gives a file error [measured 3 Dec 2026].

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether marks are read from `song.sys`, from the WAVs, or both |
| Q2 | Files at 44.1 kHz or 16-bit, and what Y3, Y7 and Y8 hold then |
