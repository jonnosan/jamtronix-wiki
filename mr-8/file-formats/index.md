# Fostex MR-8: file and filesystem formats

What user data the MR-8 stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md).

## Storage

| ID | Medium | How it is reached | Tag |
|---|---|---|---|
| S1 | CompactFlash card, FAT16 | all recording is onto the card; it is the only user-data store | reported |
| S2 | USB (menu item `USB`) | mounts the card on a computer as a disk, `FOSTEX MR-8`; every take is already a WAV file, so no export is needed. It is not a MIDI or control interface | measured 24 Dec 2026 (the disk); code (no control interface) |

## Card layout

From one unit's card, firmware v1.21. One folder per song, named after the song.

| ID | In a song folder | What it is | Tag |
|---|---|---|---|
| L1 | `mr80001.wav`, `mr80002.wav`, … | the recorded takes, numbered in order: 16-bit, 44.1 kHz, mono | measured 24 Dec 2026 |
| L2 | `<song>.adl` | the edit list, as tagged plain text: project and sequence settings, track list, locate marks (`MEMLIST`), tempo map and an event list that cuts the takes onto the tracks | measured 24 Dec 2026 |
| L3 | `<song>.bak` | a second file beside the edit list, most likely its backup | measured 24 Dec 2026 (the file); inferred (its role) |
| L4 | `2mix/` | a folder, empty on the card read; most likely for stereo mixes | measured 24 Dec 2026 (the folder); inferred (its role) |

## Formats

The audio the MR-8 writes is standard **WAV** (16-bit PCM; 44.1 kHz in normal mode, 22.05 kHz in the long-record
mode). Other file names the firmware builds, read from the image:

| ID | Name pattern | What it is | Tag |
|---|---|---|---|
| F1 | `#0004_tr01.wav` … | song export | code |
| F2 | `t01_0001.wav` … | stereo bounce | code |
| F3 | `t0L_0001.wav` / `t0R_0001.wav` | the left/right of a stereo bounce | code |
| F4 | `mr80000.wav` | the pattern of the take names (L1); where the `0000` name itself is used was not traced | code |

Where mixer and effect settings are kept was not looked for. `test.wav` and `test.mot` also appear as names in the
image; what uses them was not traced.
