# Eventide Eclipse: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Eventide, Eclipse User Manual, part 141045 | manual and software release 4.0.2, 8 May 2018 (pages marked 4.0.1) | [Eventide's download page](https://www.eventideaudio.com/downloads/eclipse-user-manual/) ([PDF](https://s3.amazonaws.com/com.eventide.downloads/Product+Manuals/EclipseUserManual.pdf)) | panels, I/O, MIDI, dumps, power-on keys, updates, specifications |
| D2 | Eventide, Release Notes for Eclipse V4.01 (with 3.5 and 3.51) | 21 Oct 2009 | [Eventide's download page](https://www.eventideaudio.com/downloads/eclipse-v4-release-notes/) | the latest version, what an install erases, FAT32, fixes |
| D3 | Eventide, Release Notes for Eclipse V3.51 (with 3.5) | 29 Sep 2008 | [Eventide's download page](https://www.eventideaudio.com/downloads/eclipse-version-3-51-release-notes/) | E-Control remote functions, remote bypass |
| D4 | Eventide, Eclipse Algorithm Manual, part 141050 | release 4.01, 15 Sep 2009 | [Eventide's download page](https://www.eventideaudio.com/downloads/eclipse-algorithms-manual/) | the algorithms (not used in detail) |
| D5 | Eventide, Eclipse V4 product page | current | [eventideaudio.com](https://www.eventideaudio.com/rackmount/eclipsev4/) | delay memory, algorithm count, the V4 name |
| D6 | Eclipse main and front-panel schematics, DSP56300 family manual | — | the owner's [Internet Archive item](https://archive.org/details/eventide-eclipse-full-data) | the DSP56307, the FPGA part, the codec, the flash (main schematic) |
| D7 | Hugh Robjohns, review of the Eclipse, Sound On Sound | September 2001 | [soundonsound.com](https://www.soundonsound.com/reviews/eventide-eclipse) | release year |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

V4.01's system program was read. Eventide publishes its builds:

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | software V4.01 | zip 1,195,828 bytes | `48671091e791c543c085dfc175cb37ba00db3d50cbb5d3e47a0e206abf61d07e` | Eventide: [Mac and Windows](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-mac-win/), [Windows](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-win/); the [archive item](https://archive.org/details/eventide-eclipse-full-data), `eclipse-software-v4.01.zip` (SHA-1 `38adc43580ebb4583d8d829c2aa331654acaa83f`) |
| B2 | software V3.51 | zip 949,554 bytes (archive item) | not yet taken | Eventide: [Mac and Windows](https://www.eventideaudio.com/downloads/eclipse-software-v3-51-mac-win/), [Windows](https://www.eventideaudio.com/downloads/eclipse-software-v3-51-win/); the archive item, `eclipse-software-v3.51.zip` (SHA-1 `1b9af25bcb3ded965b8be48ec3d2e60ca3261fd8`) |
| B3 | bootloader 1.21 | zip 158,665 bytes (archive item) | not yet taken | Eventide: [Windows](https://www.eventideaudio.com/downloads/eclipse-bootloader-win/), [Mac](https://www.eventideaudio.com/downloads/eclipse-bootloader-mac/); the archive item, `eclipse-bootloader-1.21.zip` (SHA-1 `f1ab22a6657bac01fa3a58f0fa1dd65c519a1185`) |
| B4 | V4.01 `system.exe`, the one read | 838,689 bytes | `4237fc7dd3d7c8a1e4c5739ac8c630e79114eae842d4b5efc0f5ddafd9812502` | in B1 |
| B5 | B4 with each word's bytes reversed, as loaded | 838,689 bytes | `e7b0f1262f408db6eeaac8cdd5d3c1ff4d9f7cac0e2d29166d6149c069045bf8` | made here |
| B6 | V4.01 `romprog.dat`, the kit's flash map | 172 bytes | `6bd7e239d030f7f6500e3d9faf11f30867cdcca16d5c6a2e8fc71737222b22b2` | in B1 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `DSP56300:LE:24:default` | the system program |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Eventide Eclipse manuals and binaries (Internet Archive)](https://archive.org/details/eventide-eclipse-full-data) | an owner's upload: software, bootloader, schematics, manuals, a DSP56300 manual |
| A2 | [Sound On Sound, Sep 2001: Eventide Eclipse](https://www.soundonsound.com/reviews/eventide-eclipse) | review: architecture, I/O, MIDI maps, card, RS-232 |
| A3 | [Eventide forum: H8000FW 5.6.1](https://www.eventideaudio.com/?p=189237) | users on the H8000 and the Eclipse's lack of formant-corrected shifting |
| A4 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Eventide entry (29 Dec 2026) |
| A5 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Eventide heading (29 Dec 2026) |
