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

## Interesting strings

From `T8WSYS.SYS` of OS 2.06 ([R2](https://wiki.jamtronix.com/tx16w/sources/index.md#R2)); curated, not every string. Addresses are run-time addresses (file
offset + `0x400`, [J3](#J3)). The resident file holds little text: the error messages, the start-up screens and the
names of the files it loads; the page and job names are not in it as plain text.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x21DE | version | *****        YAMAHA  TX16W         ***** | the start-up banner |
| W2 | 0x2208 | status | EMPTY >           < FULL | a bar gauge's ends, shown beside the banner while the OS loads (inferred) |
| W3 | 0x2222 | status | ***** READY !!!  Hit function key  ***** | the home screen once the OS is in ([B4](#B4), [menu-map S1](https://wiki.jamtronix.com/tx16w/menu-map/index.md#S1)) |
| W4 | 0x224C | loader | T8WSYS  SYS, FILSYS  SYS, BC       SYS | file names in the disk's 8.3 form: the OS itself ([B2](#B2)), its curve tables ([file-formats X1](https://wiki.jamtronix.com/tx16w/file-formats/index.md#X1)), and a third file whose job was not found |
| W5 | 0x226C | version | LM8953, Y LM T8W | identification words; LM8953 is very likely Yamaha's internal project code for the unit (inferred) |
| W6 | 0x2554 | version | VERSION **.** | the version screen's template, the digits filled in at run time (inferred) |
| W7 | 0xA4A | voices | i n i t   v o i c e | the default voice name, stored with a space after each letter |
| W8 | 0xE65 | errors | FD not ready, FD hardware error, … File not found, Illegal file format, MIDI buffer full, … Partner wave data is missing, … File copy protected !!!, Function is not available !! | the message table, disk errors first, then MIDI and wave memory |
| W9 | 0x22EC | errors | RS422 not ready, RS422 receive error | the fast serial port's errors ([midi-undocumented U9](https://wiki.jamtronix.com/tx16w/midi-undocumented/index.md#U9)) |
| W10 | 0x234C | status | MIDI wait  ENTER key is break, MIDI bulk rejected by dev# conflict ! | waiting for a bulk dump, and refusing one sent to another device number |
| W11 | 0x23C0 | status | wave memory ****** BL used ***** BL free | the wave-memory use display, in blocks |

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

## Ghidra quick start

For your own session on your own copy of the Yamaha OS 2.06 floppy ([R1](https://wiki.jamtronix.com/tx16w/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tx16w/ghidra-labels.csv) (15 routines, tables, RAM and I/O addresses of the resident program
`T8WSYS.SYS`, every one at its run-time address: file offset + `0x400`), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 737,280-byte 720 KB system floppy, OS 2.06 ([R1](https://wiki.jamtronix.com/tx16w/sources/index.md#R1)). Copy the file `T8WSYS.SYS` out of its FAT12 file system, working on the image file only: 60,384 bytes ([R2](https://wiki.jamtronix.com/tx16w/sources/index.md#R2)). Its header holds the entry point's file offset, `0x2420`, and the file's length ([B3](#B3)); the rest is plain 68000 code, not compressed | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | the whole file at `0x000400`, where the boot ROM loads it ([B2](#B2)), so run-time address = file offset + `0x400`; the rest of system RAM, `0x000000`–`0x0003FF` and from the end of the file to `0x01FFFF`, uninitialised (the OS's variables and the stack are there); the tone generator board `0x080000`–`0x0BFFFF`, the panel and other I/O `0x0C0000`–`0x0FFFFF`, the slow bus with the LCD, floppy controller and both UARTs `0x100000`–`0x17FFFF`, wave memory from `0x800000` ([hardware.md](https://wiki.jamtronix.com/tx16w/hardware/index.md#memory-map)). The overlay files `Mn.SYS` on the same disk (M0 to M19, not every number) are loaded separately, at about `0x14000`; each is its own program | code (the load address); reported, the other blocks ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)); inferred (the overlays' exact base) |
| J4 | Entry points | the entry `0x2820` (file offset `0x2420`): it sets the stack to `0x20000`, the top of system RAM, clears the low exception vectors, calls the initialisation and then the main loop. The 68000 vectors at `0x0`–`0x3FF` are in RAM, set by the OS, and not part of the file | code |
| J5 | Where to start | the MIDI receive byte parser `0x4F92` and its 9-entry data-byte jump table `0x5080` (control change `0x50B6`); the SysEx classifier `0x5672`, which takes only Yamaha (`43`) and Universal Non-Realtime (`7E`) messages; the Parameter Change receiver `0x595E` with its end-of-message dispatch `0x5B08`; the voice parameter setter `0x284C`, which the panel's edit pages and MIDI both call; the Sample Dump Standard receiver `0x60F8`; the MIDI UART `0x100081` | code |
| J6 | Traps | **the base is `0x400`, not `0`**: at base `0` almost no absolute call lands on a routine start (3 of 422), at `0x400` nearly all do (423 of 425). The header's entry and any disassembly at base `0` give file offsets, while the jump tables hold run-time addresses, so the two differ by `0x400`. Calls into the overlays (about `0x14000` up) have no block in this program. The filter controller's code is not on the floppy | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between Yamaha OS 1.1, 2.04 and 2.06 |
| Q2 | Whether the boot ROM has a test mode reached by a key at power-on: OS 2.06 itself has no test, service or diagnostic text in its main file or any overlay, so such a mode would be in the boot ROM or the sub-CPU's ROM, neither read |
| Q3 | Which Yamaha OS version the owner's manual describes |
