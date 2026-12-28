# Roland S-550 and S-330: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | S-550 owner's manual | version 1.1, 1987 | [Roland](https://cdn.roland.com/assets/media/pdf/S-550_OM.pdf) | modes, booting, connections, MIDI implementation, specifications |
| D2 | S-330 owner's manual | 1988 | [Roland](https://cdn.roland.com/assets/media/pdf/S-330_OM.pdf) | MIDI implementation (model ID, address map), disks, controllers |
| D3 | S-330/550 Basics, supplemental notes | 20 Mar 1998 | [Roland](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf) | last OS versions, CD-5 features, SCSI, monitors |
| D4 | Roland US downloads: SDISK, S-550 System Utility 1.13, CD-5 and HD5-IF utilities | undated | [Roland](https://www.roland.com/us/support/general_apps_tools/) | OS versions offered by the maker |
| D5 | A History of Roland Samplers | undated | [Roland articles](https://articles.roland.com/a-history-of-roland-samplers/) | family context |

Facts are paraphrased from these documents, not quoted. The manuals are scans; values were read with OCR and checked
against the page images.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | S-550 boot ROM 2.0.0 (IC3 and IC6 hold the same bytes) | 16,384 bytes | `bbaac03e0cfffcab32b809ec4295127365fd8af5d6c145276cab611a01fc2a4c` | a public collection of EPROM images on the Internet Archive; its SHA-1 matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)'s `s550` set |

## Tools

None run; everything here is from documents and other people's code.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME: roland_s50.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) | driver for the S-50, S-550, W-30 and S-330: chips, memory map, panel, boot-time controller choice; S-330 and W-30 run |
| A2 | [MAME: roland_sa16.cpp](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_sa16.cpp) | the RF5C36 and SA-16 sampler chips |
| A3 | [MAME: roland_dsk.cpp](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp) | the `.out` floppy image format |
| A4 | [giulioz/s550util](https://github.com/giulioz/s550util) | Peter Heitzer's s550util (2004–2006): lists S-50, S-550 and S-330 disks and extracts tones; carries rs12.h |
| A5 | [dobbymoodge/roland-sampler-tools](https://github.com/dobbymoodge/roland-sampler-tools) | Gary Murakami's rs12 package (1992): the first published S-550 disk format |
| A6 | [gordonjcp/s50tools](https://github.com/gordonjcp/s50tools) | writes samples onto S-series disks |
| A7 | [laurenrad/RLook](https://github.com/laurenrad/RLook) | RISC OS explorer for 12-bit Roland disk images |
| A8 | [Chentempe/S-330-Archiver](https://github.com/Chentempe/S-330-Archiver) | Mac tool that images S-330 floppies and converts the tones |
| A9 | [moebiusrising/s550sysexdump](https://github.com/moebiusrising/s550sysexdump) | SysEx dump utility for the S-50 and S-550 |
| A10 | [NutsoSix/sector9](https://github.com/NutsoSix/sector9) | sampler plugin that plays 12-bit Roland disks among others |
| A11 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | notes the S-550 CD-ROM signature; reads the S-7xx format only |
| A12 | [hsiboy/roland-w30-tools](https://github.com/hsiboy/roland-w30-tools) | W-30 programs by Gabor Pikacs and Andor Kocsi: an 8096 assembler and disassembler, disk tools, a game |
| A13 | [llamamusic.com: S-50/S-550/S-330/W-30](https://llamamusic.com/s50s550/sinfo.html) | an owner's site: OS disks and versions, power-on keys, monitors, mice, SCSI, floppy emulators |
| A18 | [llamamusic.com: DIY page](https://llamamusic.com/s50s550/DIY_page.html) | video to VGA, EXT CTRL repairs, the HD5-IF replacement, version display at power-on |
| A14 | [llamamusic.com: updates archive](https://llamamusic.com/s50s550/s50s550_updates_archive.html) | its change history: disk image reader, SCSI2SD and ZuluSCSI, hidden S-50 modes |
| A15 | [OmniFlop](http://www.shlock.co.uk/Utils/OmniFlop/OmniFlop.htm) | Windows floppy tool that reads and writes Roland 720 KB disks |
| A16 | [PCtoS550](http://www.hitsquad.com/smm/programs/PCtoS550/) | a Windows tool, no longer offered, that turned WAV files into S-550/S-330 SysEx dumps |
| A17 | [Wikipedia: Roland S-50](https://en.wikipedia.org/wiki/Roland_S-50) | the family, the S-550 and S-330 in brief |
| A19 | [ChipLuxury-EWA/roland-s50](https://github.com/ChipLuxury-EWA/roland-s50) | S-50 notes, a SysEx map and scripts that run it in MAME; its [other-samplers page](https://github.com/ChipLuxury-EWA/roland-s50/tree/main/other-samplers) runs the S-550 in MAME ([B8](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#B8)) |
| A20 | [slittorin/roland-w30-midi-serial](https://github.com/slittorin/roland-w30-midi-serial) | an adapter that links a PC to the W-30's ROM monitor through its MIDI sockets ([B9](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#B9)) |
| A21 | [galchinsky/w30put](https://github.com/galchinsky/w30put) | an update of [wput.c](https://github.com/galchinsky/w30put/blob/master/wput.c), a script that stores samples as W-30 tones |
