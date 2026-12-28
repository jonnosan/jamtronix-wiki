# Akai S3000 family: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S2800/S3000/S3200 MIDI system exclusive document | undated | transcription by Frank Neumann, 5 Feb 2002, on [lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html) | SysEx messages |
| D2 | Akai S1000 MIDI system exclusive document | undated | [lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html) | the inherited set |
| D3 | Akai S2800 operator's manual | undated | [Internet Archive](https://archive.org/details/akai-s-2800-sampler-operators-manual) | listed; not read |
| D4 | Akai CD3000 / CD3000i operator's manual | version 1.0 | [Internet Archive](https://archive.org/details/akai-cd-3000-user-manual-v-1) | listed; not read |
| D5 | Akai CD3000 and S3000 version 2.0 manual update | 2.0 | [Internet Archive](https://archive.org/details/akai-cd-3000-s-3000-v-2-0-user-manual-update) | that version 2.0 exists for both (title only) |
| D6 | Akai's 3000 series: the MT guide | Music Technology, February 1993, Simon Trask | [muzines.co.uk](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420) | models, specifications, options, prices |
| D7 | Review: Akai S3000 and S2800 ("Raising the Standard") | Sound On Sound, March 1993, David Mellor | [muzines.co.uk](https://www.muzines.co.uk/articles/raising-the-standard/10525) | effects, compatibility, panel |
| D8 | Review: Akai CD3000 | Sound On Sound, September 1993 | [muzines.co.uk](https://www.muzines.co.uk/articles/akai-cd3000/10709) | CD3000 details, software 1.3 |
| D9 | Solving Akai sampler SCSI CD-ROM problems | Sound On Sound | [soundonsound.com](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems) | SCSI connectors |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No image was read for these pages.

## Tools

None: no tool was run.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) | by R. Belmont: the S2000, S3000, CD3000i, S3000XL and CD3000XL (marked not working); memory and I/O maps, memory board identity, ROM sets, the wave memory test keys |
| A2 | [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) | the voice chip shared with the MPC2000, MPC3000 and the Hyper NeoGeo 64 |
| A3 | [lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html) | Frank Neumann's transcriptions of Akai's SysEx documents |
| A4 | [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) | Hiroyuki Ohsaki's S3000 format summary and disk tools |
| A5 | [akaiutil](https://sourceforge.net/projects/akaiutil/) | Klaus Michael Indlekofer's disk and image tool for S900, S1000 and S3000 filesystems |
| A6 | [kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode) | the DAT backup format |
| A7 | [lentferj/s3ked](https://github.com/lentferj/s3ked) | a SysEx editor for the S1000/S3000 family, verified on an S3000XL; [notes](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) |
| A8 | [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) | S2000 findings on the same voice chip and disk layout ([notebook](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| A9 | [michaelsanois/mesa2-research](https://github.com/michaelsanois/mesa2-research) | Akai's MESA II editor's SCSI traffic to an S2000, with header sizes |
| A10 | [akaifs](https://aeb.win.tue.nl/linux/fs/akaifs/akaifs.html) | a Linux kernel module for S1000, S2000 and S3000 media |
| A11 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes S1000 and S3000 volumes in disk and CD-ROM images; reads MESA `.S3P` |
| A12 | [antoniograzioli/VintageEmulatorStudio](https://github.com/antoniograzioli/VintageEmulatorStudio) | Vintage Emulator Studio, a plug-in built on a patched MAME 0.289: its machine list includes the S2000, S3000, S3000XL, CD3000i and CD3000XL; [download page](https://www.autodafe.net/vintage-emulator-studio.html) |
| A13 | [yuyoi/AKAI-CD-ISO-MAKER](https://github.com/yuyoi/AKAI-CD-ISO-MAKER) | builds, reads and edits S1000/S2000/S3000 sample CD images; its S3000 mode marked experimental and its discs untried on a sampler |
| A14 | [egasimus/mpcemu](https://github.com/egasimus/mpcemu) | a NEC V53 emulator and disassembler written for the MPC2000XL's OS; the same CPU family as the S3000's |
| A15 | [altstrument: S3000 / S3000XL](https://altstrument.org/devices/akai-s3000/) | the custom-firmware directory's entry: no custom firmware known; lists the Akai CD ISO Maker |
| A17 | [Lakai: S2000/S3000XL/S3200XL SysEx notes](https://lakai.sourceforge.net/docs/s2000_sysex.html) | Frank Neumann's 2002 notes (typed from a printout): multi-part layout with 16 parts, program change channel selects the multi part, multi header and part byte offsets |
| A18 | [Akai S3000 Floppy Disk Editor](https://github.com/pageorge/Akai-S3000-Floppy-Disk-Editor) | SwiftUI macOS app to read and write S3000XL floppy .img images (programs, keyzones, filter/loop settings), using Greaseweazle to get the images |
