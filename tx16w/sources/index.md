# Yamaha TX16W: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TX16W owner's manual, with the MIDI implementation chart | chart version 1.0, 24 Oct 1987 | [polynominal.com](https://www.polynominal.com/yamaha-tx16w/) | specifications, panel, memories, jobs, MIDI |
| D2 | TX16W product page with the OS disks | updated 10 Apr 2000 | [yamahasynth.com, archived](https://web.archive.org/web/20070630034936/http://www.yamahasynth.com/products/tx16w/) | Yamaha's OS versions 1.1, 2.04, 2.06 |
| D3 | TX16W circuit diagram | — | [bhamadicharef/Yamaha-TX16W-Schematics](https://github.com/bhamadicharef/Yamaha-TX16W-Schematics) | not read here; the source of D4 |
| D4 | TX16W Technical Information, by Oskar Enoksson and Magnus Lidström | 1990s | [archived on the TX16W Homepage](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec); [youngmonkey.ca copy](http://www.youngmonkey.ca/nose/audio_tech/synth/Yamaha-TX16W.html) | chips, memory map, boot, disk and wave formats |
| D5 | NuEdge Development: Typhoon 2000 pages | 2000 | [What is Typhoon](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm), [What is Typhoon 2000](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm), [download](http://www.nuedge.net/typhoon2000/DownloadTyphoon2000.htm) | Typhoon's features, versions, licence, how to make the disk |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Yamaha TX16W OS 2.06, the 720 KB system floppy as an image, `TX16W System 2.06.img` | 737,280 | `935e0b6b84defa6f208a8fff55841be8df19b6b9af192cf5ed59daecbdeb62d9` | the factory OS disks in the [Yamaha TX16W Archive, r-massive](https://zine.r-massive.com/yamaha-tx16w-archive/). Read off line only |
| R2 | `T8WSYS.SYS`, the resident OS file of R1, copied out of its file system | 60,384 | `e4c8b076e485f52a5ca7d8b05c892919f922eec096b9b92da8a6fe8a1cb56181` | derived from R1 |

Yamaha's OS disks were issued by Yamaha ([archived page](https://web.archive.org/web/20070630034936/http://www.yamahasynth.com/products/tx16w/)); Typhoon 2000 is
issued as freeware by NuEdge ([download page](http://www.nuedge.net/typhoon2000/DownloadTyphoon2000.htm)) and was not read. No firmware image or disk image is included in this repository.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | Cyclone, Sonic Charge ([download page](https://soniccharge.com/download)) | free plug-in (VST, AU) emulating the whole TX16W, running Typhoon 2000; disk images made with its Floppy Baker ([FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all)) |
| L2 | [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c) | reads and writes TX16W wave files (format `txw`) |
| L3 | [yu2924/TXWConvert](https://github.com/yu2924/TXWConvert) | converts waves to WAV and whole disks (performances, voices, waves) to SFZ |
| L4 | [TX16W to WAV Converter](https://zine.r-massive.com/yamaha-tx16w-archive/) | converts HFE and IMG images and Yamaha or Typhoon files to WAV, as listed on that archive page |
| L5 | [HxC floppy emulator](https://hxc2001.com/floppy/forum/viewtopic.php?p=5938) | images the disks and stands in for the drive |
| L6 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, built-in 68000 | disassembling OS 2.06's `T8WSYS.SYS` at `0x400` |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [TX16W Technical Information](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec) | Oskar Enoksson and Magnus Lidström's hardware, boot and format notes, with a bootable example |
| A2 | [TX16W Homepage (archived)](https://web.archive.org/web/20250609223653/http://www.dompselaar.org/Yamaha/TX16W/MP/) | Muki Pakesch's owners' site as salvaged: FAQ, memory-board plans, NuEdge's free filter tables, sample lists |
| A3 | [Typhoon FAQ](http://www.pierregander.com/typhoon/) | Pierre Gander's FAQ: features, versions, SysEx, file formats, tips |
| A4 | [Sound On Sound: Typhoon OS, June 1994](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w) | review of Typhoon 1.0, with the TX16W's history |
| A5 | [Cyclone FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all) and [launch post](https://soniccharge.com/forum/topic/433-a-blast-from-the-past) | what the emulator covers; Typhoon's history |
| A6 | [Yamaha TX16W Archive, r-massive](https://zine.r-massive.com/yamaha-tx16w-archive/) | manuals, service manual scan, OS and sound disks, drive notes |
| A7 | [Music Technology review](https://www.muzines.co.uk/articles/yamaha-tx16w-sampler/3944) | review when new |
| A8 | [Wikipedia: Yamaha TX16W](https://en.wikipedia.org/wiki/Yamaha_TX16W) | specifications, history |
| A9 | [Vintage Synth Explorer: TX16W](https://www.vintagesynth.com/yamaha/tx16w) | overview |
| A10 | [HxC forum: TX16W](https://hxc2001.com/floppy/forum/viewtopic.php?p=5938) | disk geometry and emulator set-up |
| A11 | [SoX tx16w.c](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c) | the wave format in working code, with its history from 1993 |
| A12 | [bhamadicharef/Yamaha-TX16W-Schematics](https://github.com/bhamadicharef/Yamaha-TX16W-Schematics) | the TX16W's schematics as images and PDF |
| A13 | [jacobvosmaer/dwvw](https://github.com/jacobvosmaer/dwvw) | DWVW encoder/decoder converting to/from AIFF; Typhoon's lossless wave codec |
| A14 | [The DWVW audio compression format](https://blog.jacobvosmaer.nl/0055-dwvw/) | bit-level description: (width delta, sample delta) pairs, width delta unary coded with stop bit, sign omitted for zero delta, implied leading 1 dropped, widths wrap mod 16, deltas mod 65536, ratio about 50% |
| A15 | [Converting AKWF waveforms to TX16W format](https://blog.jacobvosmaer.nl/0042-akwf-tx16w/) | worked conversion into the native Yamaha wave format on disk |

No [MAME](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) driver for the TX16W exists as of 28 Dec 2026.
