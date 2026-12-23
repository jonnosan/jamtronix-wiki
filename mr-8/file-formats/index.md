# Fostex MR-8: file and filesystem formats

What user data the MR-8 stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md).

## Storage

| ID | Medium | How it is reached | Tag |
|---|---|---|---|
| S1 | CompactFlash card, FAT16 | all recording is onto the card; it is the only user-data store | reported |
| S2 | USB | exposes the card's WAV files to a computer (mastered stereo files and, depending on mode, track files); it is not a MIDI or control interface | reported |

## Formats

The audio the MR-8 writes is standard **WAV** (16-bit PCM; 44.1 kHz in normal mode, 22.05 kHz in the long-record
mode). The file names the firmware builds, read from the image (code):

| ID | Name pattern | What it is | Tag |
|---|---|---|---|
| F1 | `#0004_tr01.wav` … | a track exported from a song | code |
| F2 | `t01_0001.wav` … | a bounce of tracks 1–4 or 1–6 | code |
| F3 | `t0L_0001.wav` / `t0R_0001.wav` | the left/right of a stereo bounce | code |
| F4 | `mr80000.wav` | the mastered stereo output | code |

The on-card song/project structure (how takes, locate points, mixer and effect settings are laid out on the card)
was **not decoded** — it was not needed for the MIDI and firmware questions, and no unit's card was examined.
`test.wav` and `test.mot` also appear as names in the image, associated with the unreachable factory test code
(see [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md)).
