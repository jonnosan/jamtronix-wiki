# Roland S-770, S-750 and S-760: boot and firmware

## Firmware images

A boot program in EPROM, and the system (OS) on disk, loaded into RAM at every start.

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | S-770 boot EPROM | one 128 Kbit EPROM; the service notes list a blank one as a spare part | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)) |
| V2 | S-760 boot EPROM | 32 KB at IC15; the last version is 1.11 | reported ([JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator), [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| V3 | S-770/750 system ("SYS-772") | 1.03 when the S-770 was reviewed; 2.03 on the S-750 by late 1991; 1.04, 1.06, 2.19, 2.21 and 2.25 seen on CD-ROMs; 2.23 and 2.24 also kept by owners; **2.25 the last** | reported ([Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912), [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md), [llamamusic.com](https://llamamusic.com/s50s550/s50s550_updates_archive.html)); documented (2.25, [Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)) |
| V4 | S-760 system | 2.19 to 2.24 carry CD-audio drivers for seven drive families; 2.23Y and 2.24s seen on CD-ROMs; **2.24 the last** | documented ([Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)); reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)) |
| V5 | What 2.x added | on the S-750 at 2.03: a second sample-edit menu (auto loop, cut and splice, digital filter, compressor, time stretch, rate convert, wave draw), performance resampling, Analog Feel | reported ([Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912)) |
| V6 | Maker's downloads | [S-750 and S-770 System 2.25](https://www.roland.com/us/support/by_product/all/general_apps_tools/fd5600e0-0f34-4b85-acec-f2d7e7aa2abd/) and [S-760 System Version 2.24](https://www.roland.com/global/support/by_product/s-760/updates_drivers/71a5ebcf-820a-446c-ace9-91c98b5b11a1/), each a floppy image for Roland's [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/) | documented |
| V7 | Image format | a raw image of a 1.44 MB floppy; on a hard disk or CD the system sits in the same filesystem as the sounds, with its name and version in the header's text field | reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)) |
| V8 | S-760 system disk, 2.24 | a raw 1.44 MB floppy image (1,474,560 bytes): a volume header at `0x0`–`0x1FF` (the filesystem's magic and the text `S-760 System Disk Ver. 2.24` with Roland's copyright), an allocation table at `0x200`–`0x47FF` (free entries `0x0F`), the OS code at `0x4800`–`0x84FFF` (526,336 bytes), resource strings from about `0x87000` and 1-bit font bitmaps near `0xF0000` | code |
| V9 | S-760 OS code | **37 modules**, each aligned to `0x400`, padded with zeros and (35 of them) ending in `RET` (`0xF0`); **plain MCS-96 code, not compressed**: decoded straight through, the region gives 156,973 instructions with no undefined opcode, where about 15% of byte values are undefined on this CPU, so a packed stream or another CPU's code would not decode cleanly; relative branch targets land on instruction boundaries (short jumps and conditional branches all, `SCALL` 99.7%, `LJMP` 93%). Ghidra's decode of module 0 matches our own decoder script byte for byte | code |
| V10 | S-760 OS structure | a resident kernel (reset, main loop, MIDI, key and display drivers, event queue, SysEx) and overlays, each linked at its own run-time base, so the file's layout is not the run-time layout; the code is position-independent; fixed RAM words carry call arguments (`0x102`, `0x104`) and a saved context (`0x10c`), in the style of PL/M-96 ([hardware.md](https://wiki.jamtronix.com/s-700/hardware/index.md#memory-map)) | code; inferred (the overlay scheme) |
| V11 | S-760 boot monitor, "Ver. 1.01" | a third-party 32,768-byte image (labelled 1.0.1) is a **composite, not a clean read of the 27C256**: a 16-bit x86 DOS EPROM-programmer fragment (a PSP, an INT 21h dispatcher, programmer and compiler strings) fills `0x0`–`0x7FF` and `0x6E00`–`0x7FFF`; 1-bit S-760 font bitmaps fill `0x800`–`0x1BFF`; the MCS-96 monitor code (`S-760 Monitor Ver. 1.01`) is at `0x2000`–`0x5DFF` with its strings and tables at `0x5C00`–`0x6EFF`. The fragment overwrote the monitor's low region, so the reset and interrupt vectors (`0x2000`–`0x2080`) and the early boot code cannot be recovered from this file. The surviving upper half is position-independent and reads at CPU address = file offset + `0x2400` (the `S770 MR25A` string at file `0x5f5a` is CPU `0x835a`; the EEPROM signature pointer at `0x8302` is file `0x5f02`). The clean 1.11 image ([V12](#V12)) has the vectors and early boot code | code |
| V12 | S-760 boot monitor, "Ver. 1.11" | a third-party **clean 27C256 image**, 32,768 bytes: `0x0`–`0x1FFF` is `0xFF` filler with no x86 fragment, the MCS-96 interrupt vectors at `0x2000`–`0x201F` and the reset entry at `0x2080` are intact, and CPU address = file offset (no shift). A different build from 1.01, doing the same job | code |
| V13 | S-760 boot monitor 1.11, cold start | at `0x2080`: interrupts off; two dispatch words seeded (`0x10a` = `0x3f0`, `0x102` = `0x790`); stack at `0x4800`; RAM `0x4000`–`0x7FFF` zero-filled; then the peripherals set up ([V14](#V14)) | code |
| V14 | S-760 boot monitor 1.11, peripheral set-up | the same I/O map as the OS and 1.01's surviving code ([hardware.md](https://wiki.jamtronix.com/s-700/hardware/index.md#chips)): LCD and panel `0xf000`–`0xf012`, the uPD765-class FDC `0xe400`–`0xe41c`, the disk gate array `0xe000`/`0xe002`, the MB89352-class SCSI `0xe800`–`0xe81e`, voice registers `0xc000`/`0xc002`/`0xc006`, and further ones at `0xd010`/`0xd012` and `0xdc00`–`0xdc0a`, the framebuffer `0xf800`/`0xf802` | code |
| V15 | S-760 boot monitor 1.11, banking | **no bank or memory-map latch**: every absolute store in the 32 KB image lands on CPU registers, the `0x100`-page dispatch and UART words, RAM or the I/O above. With the OS also writing none ([V10](#V10)), the S-760 has no hardware code banking: the large OS runs by software overlays ([hardware.md](https://wiki.jamtronix.com/s-700/hardware/index.md#memory-map)) | code; the overlay model inferred from the absence |

## Interesting strings

From the S-760 System 2.24 floppy image ([R1](https://wiki.jamtronix.com/s-700/sources/index.md#R1)) and the boot monitor 1.11 ([R3](https://wiki.jamtronix.com/s-700/sources/index.md#R3)); curated,
not every string. Rows marked "image" give offsets in the 1.44 MB floppy image, as [V8](#V8) and [B16](#B16) do; rows
marked "1.11" give the monitor's CPU addresses, which equal its file offsets ([V12](#V12)). Screen texts are padded
with spaces and ended by a zero byte.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | image 0x0020 | version, credit | S-760 System Disk    Ver. 2.24, Copyright   Roland | the volume header's text ([V8](#V8)) |
| W2 | image 0x97665 | version, credit | S-760 System  Ver. 2.24, Copyright  Roland | the OS's own version text; where it is shown not traced (inferred: a start or info screen) |
| W3 | image 0xAC932 | version | S-760 Formatted Disk, S-760 Sound Disk, S-760 Backup Disk, SYS-772 HardDisk Sys … Ver. 2.24 | header texts for the disks the OS formats and saves (inferred) |
| W4 | image 0xB98D6 | version | SYS-772 HardDisk Sys Ver. 2.15 | an older version's header text left in the image (inferred) |
| W5 | 1.11 0x64A6 | version | S-760 Monitor Ver. 1.11, Hello, I am a Monitor. | the boot monitor's name and a greeting ([V12](#V12)); where the greeting is shown not traced |
| W6 | 1.11 0x6302 | loader | RolandVer. 1.116 | 1.11's EEPROM signature; 1.01's is `RolandVer. 1.016` ([B15](#B15)) |
| W7 | 1.11 0x6575 | loader | Please Insert System Disk, Not S-760 System Disk !, System Loading, Floppy Disk Read Error, SCSI Scanning, System Loading from SCSI, SCSI Comunication Error | the monitor's boot screens ([B12](#B12)) |
| W8 | 1.11 0x2918 | test mode | Self Check Mode : waiting for MIDI, RAM Check [0000], Peripheral Check, Now Initializing; Check Memory  OK! / NG! (0x67F0) | the self check ([B14](#B14)) |
| W9 | 1.11 0x727C | menu | >>Setup Menu<<, "Press [EXIT] for Booting", 1.Self SCSI ID, 2.Boot Drive, 3.Controller, 4.LCD Contrast, 5.TV System; Panel+LCD, Mouse+CRT, RC100+CRT; NTSC, PAL | the Setup Menu ([B15](#B15)); 1.11 lists a fifth item, the TV system |
| W10 | image 0xBB400 | menu | !! Hacker Mode Enable !!, Perform, Patch, Partial, Sample, Disk, System | Hacker Mode and its full menu ([B16](#B16)) |
| W11 | image 0xA3949 | test mode | Analog Input Monitor, Module Monitor (0x92E74), MIDI Monitor (0x8FA8E), Tapestreamer Check (0xB95AB) | the OS's read-only check pages ([B16](#B16)) |
| W12 | image 0xB8F7F | errors | SPC Hardware Error, Target ID Error, Self ID Error, Phase Error … Version Error, HD MODE ERROR, CD MODE ERROR, Save System Error | disk and SCSI error messages |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the boot program loads the system from the hard disk or the floppy into DRAM and runs it | documented (S-770 service notes) |
| B2 | The S-760 boots from floppy (about 36 s) or from a SCSI hard disk, ZIP or SD-card adapter (under a second) | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| B3 | **S-770 "Hacker Menu"**: hold **F2** at switch-on (booting from floppy or hard disk is fine); in Sound, Edit Sample, name a sample "Dragon"; in Performance, Monitor, Module, double-click the right mouse button in the screen's lower right corner. The test mode offers Tools (EEPROM initialise, wave memory check) and Analog Check; it needs a mouse and a monitor | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)) |
| B4 | S-770 service checks of the digital-input PLL start with **F1 + F4** held at switch-on, after which the LCD shows Play Page 1 | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)); what the keys change is not stated |
| B5 | Roland's 1997 guide says the S-770/750 needs "Hacker Mode" to use data DAT drives | documented ([Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)) |
| B6 | S-760: **PREVIEW (push) + F1** held at power-on shows the boot firmware version | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| B7 | S-760: **MODE** held for about 15 s at power-on opens a setup mode (controller: panel, mouse or RC-100 with a monitor; LCD contrast); owners give key sequences to use it blind when the LCD is unreadable | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| B8 | S-760: a Roland test disk checks the floppy, SCSI, LCD, SIMMs, LEDs, dials and MIDI, described in the December 1993 service notes | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| B9 | The clean-room S-760 boot ROM from [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) has its own MODE setup menu and an F3 diagnostic (RAM, SCSI scan, video board, EEPROM) | reported |
| B10 | S-760 OS cold start (module 0, image `0x4800`): interrupts off, RAM `0x120`–`0x1120` cleared, the stack at `0x1120`, the I/O registers set up (IOS0, IOS1, INT_MASK, TIMER1, PORT1, PORT2), interrupts on, then `LJMP 0x07b1` to the main loop | code |
| B11 | S-760 main loop (`FUN_07b1`): each pass empties the display command queue (`FUN_3468`), services MIDI (`FUN_08a3`, `FUN_5d3a`), runs the periodic ticks of each part of the system and the current page's handler | code |
| B12 | S-760 boot monitor, disk check: a 9-byte command to the disk interface and one 512-byte sector read into `0x4822`; the sector must hold `00 00 00 00`, `S770 MR25A`, `00` and a type byte, `0x40` or `0x50` for the two kinds of disk; after three failures the monitor shows `Not S-760 System Disk !`. The part that loads the whole OS and jumps to it is not in the surviving code (V11) | code |
| B13 | S-760 boot monitor, **keys held at power-on**: `FUN_6008` strobes the key matrix (`0xf00a`) and reads four columns, active low, into `0x4d27`–`0x4d2a`; `FUN_655f` and `FUN_6540` branch on the held keys to the Setup Menu (B15), the EEPROM Initialize and Renew flows, and other boot paths. Which physical key is which bit needs the panel wiring. [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html) reports MODE held about 15 s for a setup mode with the controller and LCD contrast ([B7](#B7)) and PREVIEW (push) + F1 for the boot version ([B6](#B6)); which held-key bit leads to which is not traced | code; reported (the keys, llamamusic.com) |
| B14 | S-760 boot monitor, **Self Check Mode**: RAM check, peripheral check, a wait for MIDI (the monitor sets the MIDI UART's control register for it) and initialising | code |
| B15 | S-760 boot monitor, **Setup Menu** (`>>Setup Menu<<`): Self SCSI ID, Boot Drive, Controller (panel and LCD, mouse and monitor, or RC-100 and monitor) and LCD Contrast (1.11 adds a fifth, TV System: NTSC or PAL, [W9](#W9)), with EXIT to boot. The settings live in the 93C46-class EEPROM with a 16-byte signature, `RolandVer. 1.016`, which tells a set-up EEPROM from a blank one: a blank one is formatted (`EEPROM Initializing`), a changed one rewritten (`EEPROM Renewing`) | code |
| B16 | S-760 OS, **"Hacker Mode"**: the string `!! Hacker Mode Enable !!` (disk image `0xbb400`) and an alternate main screen with the full Perform, Patch, Partial, Sample, Disk and System menu, the counterpart of the S-770's Hacker Menu (B3). The code that enables it is in overlay and page code beyond the OS region read (from image `0x85000`), so its entry is not pinned; probably a key held at power-on, as F2 is on the S-770 (documented, [B3](#B3)), or a System-menu sequence (inferred; no source reports it). The same OS has read-only MIDI Monitor, Module Monitor, Analog Input Monitor, SCSI device check and Tape Streamer check pages, and Clear Internal Memory, disk Format and EEPROM Initialize | code; inferred (the entry) |
| B17 | S-760 OS, **SCSI drives**: a built-in list of drive makers it accepts (SONY, TOSHIBA, MATSHITA, CHINON, PIONEER, IOMEGA, SyQuest, SMO and `* ROLAND S-550 *`), and an `ASCII Keyboard` input | code (strings) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | A new OS is a new system disk: write Roland's image to a floppy with [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/), boot from it, then save the system to the hard disk if one is used | documented |
| U2 | Iomega ZIP and Jaz drives need 2.24 on the S-760 and 2.25 on the S-770/750 | documented ([Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)) |
| U3 | Floppy emulators (Gotek with FlashFloppy) and SCSI2SD or ZuluSCSI adapters replace the drives; owners publish hard-disk boot images of 2.24 for ZuluSCSI | reported ([llamamusic.com](https://llamamusic.com/s50s550/s50s550_updates_archive.html), [S-760 Gotek guide](https://llamamusic.com/s50s550/S-760_USBFDE.html), [SCSI projects](https://llamamusic.com/s50s550/SCSI_and_ZIP.html)) |
| U4 | The boot EPROM is not written by an OS update, so a failed system disk cannot stop the unit booting from another | inferred |
| U5 | The S-770's EEPROM holds system settings; after it is replaced, the Hacker Menu's EEPROM Initialize restores them | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)) |

## Ghidra quick start

For your own session on your own copies of the S-760 System 2.24 disk and the boot monitor 1.11
([R1](https://wiki.jamtronix.com/s-700/sources/index.md#R1), [R3](https://wiki.jamtronix.com/s-700/sources/index.md#R3)). The two images are two Ghidra programs, each with its labels file:
[ghidra-labels-os.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s-700/ghidra-labels-os.csv) (56 routines, tables, RAM and I/O addresses of the OS) and
[ghidra-labels-monitor.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s-700/ghidra-labels-monitor.csv) (5, the boot monitor), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Images | **OS:** from the 1,474,560-byte 2.24 floppy image, take `0x4800`–`0x84FFF` (526,336 bytes): 37 modules, each aligned to `0x400` and padded with zeros, plain MCS-96 code, nothing compressed ([V8](#V8), [V9](#V9)). **Boot monitor:** the clean 1.11 EPROM, CPU address = file offset ([V12](#V12)). Don't start from the 1.01 image: it is a composite with its vectors overwritten ([V11](#V11)) | code |
| J2 | Language | `MCS96:LE:16:default`; the 80C196KB/KC instructions (`PUSHA`, `POPA`, `DJNZW`, `CMPL`) decode. To check the module split, import with auto-analysis off and sweep linearly; for reading, turn it on | code |
| J3 | Memory blocks | the OS is position-independent, so its load base is free for code, but data and I/O operands are real addresses. RAM: `0x0000`–`0x00FF` the CPU's registers, `0x0100`–`0x011F` fixed call words (`0x0114`–`0x0116` is the MIDI UART), `0x0120`–`0x1120` cleared RAM and the stack, `0x1120`–`0x1FFF` variables, `0x2000`–`0x3FFF` OS work RAM (the monitor's EPROM at reset); battery RAM `0x8000`–`0x8FFF`; I/O: voice and DSP `0xC000`–`0xCFFF` (and `0xd010`, `0xd012`, `0xdc00`–`0xdc0a` from the monitor), disk gate array `0xE000`/`0xE002`, FDC `0xE400`–`0xE41C`, SCSI `0xE800`–`0xE81E`, LCD and panel `0xF000`–`0xF012`, framebuffer `0xF800`/`0xF802`. **Overlays**: each module not resident is linked at its own run-time base, and the table of those bases is not worked out yet ([Q4](#Q4)), so map the resident kernel and leave overlay call targets unresolved | code; the overlay bases open |
| J4 | Entry points | **monitor:** reset `0x2080`, interrupt vectors `0x2000`–`0x201F` ([V13](#V13)). **OS:** no reset vector of its own (the monitor loads it and jumps in); module 0, at image `0x4800`, is the cold start and ends in a long jump to the main loop at `0x07b1` | code |
| J5 | Where to start | MIDI service `0x08a3`, which drains the receive ring at `0x196c`–`0x1b6b` through `0x5d3a`; the status classifier `0x5d74` with its length table `0x9c21`; the **SysEx dispatcher `0x9b6f` and its jump table `0x9bb0`**, with handlers RQ1 `0x9c49`, DT1 `0x9e61`, WSD `0xa28e`, RQD `0xa2b5`, DAT `0xa394`, ACK `0xa3d0`, EOD `0xa3fe`, ERR `0xa423`, RJC `0xa43e` and the reject `0x9c30`; the address-area table `0xafb6` (21 records); sending: header `0xa4ab`, byte `0xa49d`; sample dump: `0xa876`, and the sub-ID dispatch `0xa8dd` with its table `0x6d02`; display: `0x3468` drains the queue at `0x21b0`; keys: `0xf00a` read, handled at `0x7a14`. Monitor: the held-key read `0x6008` and the Setup Menu branch `0x655f` | code |
| J6 | Traps | overlay targets are run-time addresses, not file offsets: one module calls into 812 bytes of padding between modules; `0x102`, `0x10a` and `0x10c` are fixed-RAM call arguments, not bank registers, and there is no code-bank latch at all ([V15](#V15)); the 1.01 boot image is a composite, read at file + `0x2400` ([V11](#V11)); the OS labels are **run-time** addresses: with the overlay bases open, a program loaded straight from the image's OS region does not have them at those addresses, so use them as a map of the run-time layout rather than importing them into a linear load | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What else the S-770 Hacker Menu holds besides Tools and Analog Check, whether the S-750 keeps it, and how the S-760's Hacker Mode (B16) is entered |
| Q2 | How "Hacker Mode" for DAT drives is reached, and whether it is the S-760's Hacker Mode beside its Tape Streamer check |
| Q3 | What changed in each S-760 system from 2.0 to 2.24 |
| Q4 | The S-760 monitor's OS-load loop and its hand-over to the OS (the long jumps in 1.11's early code were not fully traced), which would give the overlay window's base and the relocation offset; a disassembly task on the clean 1.11 image ([V12](#V12)), no hardware needed |
| Q5 | Which physical key is each bit the S-760 monitor reads at power-on (B13), and whether its "waiting for MIDI" self-check is a test path triggered by MIDI |
| Q6 | Whether the S-770 and S-750 systems (2.25) are the same plain MCS-96 code; not read |
