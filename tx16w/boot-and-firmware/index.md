# Yamaha TX16W: boot and firmware

## Firmware images

The unit holds only a boot loader in ROM. Everything else, Yamaha's OS or Typhoon, is a file on a floppy, loaded at every power-on.

| ID | Build | Where it lives | Issued by | Tag |
|---|---|---|---|---|
| V1 | Boot ROM | one 16 KB EPROM (27128 type), socketed; hardware tests, set-up and the floppy boot | Yamaha | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| V2 | Yamaha OS 1.1 | system floppy, with filter tables and a demo setup | Yamaha: download, from about 2000 ([Yamaha's TX16W page, archived](https://web.archive.org/web/20070630034936/http://www.yamahasynth.com/products/tx16w/)) | documented |
| V3 | Yamaha OS 2.04 | system floppy | the same page | documented |
| V4 | Yamaha OS 2.06 | system floppy; the newest Yamaha offered | the same page | documented |
| V5 | Typhoon 1.0 | system floppy, sold by NuEdge from December 1993 at 159 US dollars; copy-protected, with a backup copier for owners of the original disk | NuEdge Development | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w), [TX16W Homepage, archived](https://web.archive.org/web/20250609223653/http://www.dompselaar.org/Yamaha/TX16W/MP/)) |
| V6 | Typhoon 2000 | the second and last public release, freeware from 1 January 2000; a 720 KB disk image for WinImage (Windows) or Disk Copy (Mac OS), with PDF manuals | NuEdge Development ([download page](http://www.nuedge.net/typhoon2000/DownloadTyphoon2000.htm)) | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm)) |

Yamaha's page also offered sample disks. A 1.1 that was promised to follow Typhoon 1.0 never came out as such: the next release was Typhoon
2000 (reported: [NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm)). Typhoon was written between 1991 and 1993 and last
built in 1999 (reported: [Cyclone FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all)).

### What Typhoon changes

| ID | Change | Version | Tag |
|---|---|---|---|
| T1 | New interface; whole OS held in memory, so the system disk is never swapped in again; starts in about 20 s | 1.0 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w)) |
| T2 | About 500 KB less wave memory used than Yamaha's OS (which takes about 700 KB) | 1.0 | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| T3 | Dynamic voice allocation with priorities; stereo waves as one item; up to 250 performances, voices and waves | 1.0 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| T4 | Eight modulation routings per channel, two LFOs, two four-stage envelopes; portamento and other play modes | 1.0 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| T5 | Loop finder, pitch tracker, trimmer, resampling to 3–50 kHz; a 25 kHz sampling rate | 1.0 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| T6 | Lossless compressed audio files, AIFF read and write, incremental saving; reads ordinary 720 KB DOS disks | 1.0 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm), [Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| T7 | Import of Yamaha setups; a new low-pass filter table; fade, mix, reverse, emphasise and time-stretch; up to 20 filter tables (from 16); keys up to C8 | 2000 | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At reset the boot ROM appears at address 0; its code copies itself to RAM at `0x018000` and switches the map back | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| B2 | It tests and sets up the hardware, then loads the file `T8WSYS.SYS` from the floppy, at `0x000400` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| B3 | The file starts with two 32-bit words: the entry point's offset from the start of the file, and the file's length; code follows. A 92-byte "hello world" built this way boots and writes to the display | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| B4 | Yamaha's OS then loads its filter tables and waits for a key; the display asks for a function key | documented |
| B5 | Yamaha's OS accepts only a disk with the sector-0 mark that its own format writes ([file-formats.md](https://wiki.jamtronix.com/tx16w/file-formats/index.md#disk)); Typhoon reads ordinary DOS disks | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |

No power-on key combination is documented for either OS, and none was found in the sources.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change OS: insert another system disk and switch on. Nothing is written inside the unit, so a bad disk cannot harm it | documented; inferred |
| U2 | Make a Typhoon 2000 disk: write its image to a 720 KB double-density floppy with WinImage or Disk Copy, as NuEdge's [download page](http://www.nuedge.net/typhoon2000/DownloadTyphoon2000.htm) explains; a floppy emulator holding the image also boots it (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5938)) | reported |
| U3 | Boot ROM: an ordinary 27128-type EPROM that can be swapped; no one is known to have published a new one | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| U4 | Wave memory: three EMM15 modules from Yamaha, or home-built boards with 1 MB DRAMs or 72-pin SIMMs; plans are on the [TX16W Homepage (archived)](https://web.archive.org/web/20250609223653/http://www.dompselaar.org/Yamaha/TX16W/MP/) | documented; reported |
| U5 | Extra RAM boards are the usual cause of crashes blamed on a Typhoon disk | reported ([Typhoon FAQ, part 2](http://www.pierregander.com/typhoon/typhoon2.html)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between Yamaha OS 1.1, 2.04 and 2.06 |
| Q2 | Whether the boot ROM has a test mode reached by a key at power-on |
| Q3 | Which Yamaha OS version the owner's manual describes |
