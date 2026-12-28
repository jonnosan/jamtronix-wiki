# Yamaha A3000, A4000 and A5000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | A3000 owner's manual, with MIDI data format and chart | 1997; chart 4 Feb 1997 | [Yamaha](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF) | A3000 MIDI, identity, Test Entry |
| D2 | A5000/A4000 owner's manual, with MIDI data format and chart | 1999; MIDI data 14 Sep 1999 | [Yamaha](https://br.yamaha.com/files/download/other_assets/1/328621/A5000E.PDF) | everything documented on these pages for the A4000/A5000 |
| D3 | Yamaha FAQ: Tiny Wave Editor | — | [Yamaha](https://faq.yamaha.com/usa/s/article/U0001430) | the maker's SCSI sample editor |
| D4 | Readmes in Yamaha's 1.50 and 1.07 OS downloads | 1.50 (Japanese); 1.07 MIDI (English) | the downloads ([R1](#R1), [R5](#R5)) | version changes, the update modes' keys |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | A4000/A5000 OS 1.50, master: `0475mst1.pgm`, the same in both models' downloads | 1,358,815 bytes | `d3f730e49ff1591f4e06e3e9f9aa6a7a1f0e7d1cfab5f742fd1d085d91594957` | Yamaha's 1.50 downloads for the A4000 and A5000, from a public collection of firmware files on the Internet Archive |
| R2 | A5000 OS 1.50, second CPU: `0475slv1.pgm` | 403,666 bytes | `819b3f67537b2eaabf765af8b85f174416e01c743ab2a4ff1bb268dc43bad6ff` | Yamaha's A5000 1.50 download, the same collection |
| R3 | R1 decoded ([file-formats.md](https://wiki.jamtronix.com/a5000/file-formats/index.md#os-update-file)), loaded at `0x040000` | 1,664,000 bytes | `641f5acfc85a06360b659ccbc0f7ea172884c22ded6c85ce4c413b668965138e` | decoded here |
| R4 | R2 decoded, loaded at `0x040000` | 489,472 bytes | `03a80fd24c63a784ebce371d2e567199ffbc6fcb639e02dfa56f227f5a9bf9a6` | decoded here |
| R5 | A4000/A5000 OS 1.07, MIDI update: `main.mid` | 2,523,614 bytes | `05cfcf6368ff5e5809e12356b45880d88987198fdc13e57d3c1374caf1be4039` | Yamaha's 1.07 MIDI update, the same collection |
| R6 | A5000 OS 1.07, MIDI update: `sub.mid` | 721,124 bytes | `e9582987cce4cc1ceb7225324361d25f3ed0fa71ad6a276bd10c91ef6e044f04` | the same |

The two 1.50 downloads: `Yamaha - A4000 - OSv1.5.zip` (998,234 bytes, SHA-256 `29abb41473d64c4ffa08fa128460accdf6a6505edf295ab3a322daf34fa74cc1`) and `Yamaha - A5000 - OSv1.5.zip` (1,293,822 bytes, SHA-256 `d44ca3cd63581a8338c04327059a5165d4e3734680fb95bd53313294fb3d31fd`); each matched the collection's own SHA-1. The 1.07 MIDI files come from `Yamaha - A4000_A5000 - OSv1.07.zip` (SHA-256 `dea07284ed931cb3831572119aaf1170d9d115473cc775d85ee2b077326b1754`). Each holds a readme in Japanese, the source of [W6, W7](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#what-the-a4000a5000-versions-change) and [K3](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#K3). The [A-Series emulator](https://github.com/finny76/A5005-FB) read the same 1.50 build, which it reports as `V1.50A`. The A3000 was not read.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [tphzz/axklib](https://github.com/tphzz/axklib) ([documentation](https://tphzz.github.io/axklib/)) | library, command-line tool and desktop app (axkdeck) for A-series floppies, SFS hard disks and CD-ROMs, plus EX5 and SU700 disks: browse, audition, import, export, author images; tested on A4000 and A5000 |
| L2 | [A-Series emulator, finny76/A5005-FB](https://github.com/finny76/A5005-FB) | emulates the A4000 and A5000 (SH-2 CPUs, SWP30B, LCD, panel, SCSI, AIEB1) running the owner's OS file; plug-in and browser panel, with an editor that uses the documented SysEx |
| L3 | [Tiny Wave Editor](https://faq.yamaha.com/usa/s/article/U0001430) | Yamaha's own editor, moving samples over SCSI |
| L4 | [jonyism/a4000-mouse](https://github.com/jonyism/a4000-mouse) | replaces failed knobs with a PS/2 mouse through an Arduino |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) | what the emulator's author read in the A4000/A5000 firmware: memory map, chips, debug monitor, test-mode tables, SFS disks, the SysEx in use |
| A2 | [axklib format pages](https://tphzz.github.io/axklib/axklib/formats.html) | floppy, SFS, CD-ROM, sample generations, objects |
| A3 | [Sound On Sound: A3000, July 1997](https://www.soundonsound.com/reviews/yamaha-a3000) | review when new |
| A4 | [Sound On Sound: A3000 Version 2, September 1998](https://www.soundonsound.com/reviews/yamaha-a3000-v2) | what Version 2 changed |
| A5 | [Sound On Sound: A4000 and A5000, April 2000](https://www.soundonsound.com/reviews/yamaha-a5000) | review when new |
| A6 | [Wikipedia: Yamaha A3000](https://en.wikipedia.org/wiki/Yamaha_A3000) | history, Version 2 kit |
| A7 | [MusicTech: Vintage Rewind, A3000](https://musictech.com/reviews/vintage-rewind-yamaha-a3000/) | retrospective |
| A8 | [Sweetwater: current A5000 OS](https://www.sweetwater.com/sweetcare/articles/what-current-os-for-a5000/) | the 1.50 version, July 2002 (the page refuses scripts; read through a search summary) |
| A9 | [sneak-thief/A-Series](https://github.com/sneak-thief/A-Series) | the A-Series emulator's own repository, by sneak-thief and douglas-carmichael (reported: [altstrument](https://altstrument.org/devices/yamaha-a4000-a5000/)): the A4000/A5000 OS on emulated SH-2s with models of the SWP30B, LCD, panel, SCSI and AIEB1. [finny76/A5005-FB](https://github.com/finny76/A5005-FB) carries the same README and findings |
| A10 | [A-Series open-firmware feasibility study](https://github.com/sneak-thief/A-Series/blob/main/docs/OPEN_FIRMWARE_FEASIBILITY.md) | the emulator author's study (21 Dec 2026) of open firmware for the A5000: the parts to replace, the MIDI update mode as the way in, the boot block not yet dumped |
| A11 | [Modding Fridays: Unbrick Yamaha A4000 and A5000 Samplers](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers) | recovering a unit whose OS is corrupt: the power-on keys for the update mode, a 1.07 update over MIDI IN-A, then 1.50 from floppy |
| A12 | [altstrument: A4000 / A5000](https://altstrument.org/devices/yamaha-a4000-a5000/) | the custom-firmware directory's entry: no custom firmware known; lists the A-Series emulator |
| A13 | [stephenn/pyakdisk](https://github.com/stephenn/pyakdisk) | Independent (2011, zlib) Python reader for A4000/A5000 sample discs exporting WAVs; a second implementation to cross-check tphzz/axklib's CD-ROM format notes |
| A14 | [michael02022/yamahaAseries2wav](https://github.com/michael02022/yamahaAseries2wav) | Java converter of A3000/A4000/A5000 CD libraries (mounted ISO tree) to WAV; GPL-3.0, 2022; covers the A3000 CD layout which axklib may not |

No [MAME](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) driver for any A-series sampler exists as of 28 Dec 2026.
