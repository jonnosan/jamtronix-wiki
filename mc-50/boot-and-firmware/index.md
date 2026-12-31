# Roland MC-50 and MC-50mkII: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Super-MRC and Super-MRP, 512 KB | one 4-Mbit mask ROM (LH534H, Roland part 15209267) on the main board; soldered, not socketed (reported, an owner's write-up, 2020) | MC-50: two revisions, the change at serial ZB74000 (V3); versions 0016 (reported, the same write-up) and 0017 (code, the image read). mkII: 0060, at IC7, named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp); 0060 is also the ROM a service centre fitted to MC-50s for MIDI file load and save (reported, the same write-up) | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=3)); versions as tagged |
| V2 | System programs on disk | Roland's MRB-500 (bulk librarian) and MRM-500 (Standard MIDI File converter) system disks for the MC-50; MRC-300/500, the system disk of the MC-300 and MC-500 | not stated | MRB-500 documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)); MRM-500 and MRC-300/500 documented ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/), where Roland issues both as SDISK images, with the SDISK program that writes them to floppy); MRM-500 also reported ([Music Technology, Mar 1991](https://www.muzines.co.uk/articles/roland-mrm-500/788)) |
| V3 | ROM change, MC-50 | IC9, part 15209267 for both | serials ZB40100–ZB73999 old ROM, ZB74000 on new. Fixes: FSK start-up when recording, tempo data in key-on recording, note-off in step write; the version numbers are unreadable in the scan | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)) |

No image is linked here; Roland never published one. The service notes' test screen shows the ROM revision as a
four-digit number (the example reads `0016`); the ROMs read carry the same kind of string, `ROM Version` followed by
the number, date and time, at `0501` (code, [J5](#J5)).

### What has been read

Two images, each 524,288 bytes, read in Ghidra and by byte search (hashes in [sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md#R1)). Both are
third-party dumps; their CRC-32 and SHA-1 match the two ROMs in the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp), so two sources agree.

| ID | Build | Version string | BIOS strings | Tag |
|---|---|---|---|---|
| R1 | MC-50 | `0017 90/05/27 12:38` | `BIOS TYPE-C 1990/ 2/24` | code |
| R2 | MC-50mkII | `0060 93/06/10 16:55` | `BIOS TYPE-C 1992/09/06` and a second, `BIOS TYPE-D 1992/10/01`, at `4000` | code |

The two share the reset code, the start-up's shape and the OVERLAY SYSTEM version 2.00 string (dated January 1990),
but 73% of their bytes differ and only 24 of 128 4 KB blocks are the same, so addresses move between them: each has its
own labels file. The mkII ROM carries the full test program (`MC-50 TEST PROGRAM Ver 1.02` at `2781`), which fits the
service notes' built-in test (K3); the MC-50 ROM carries only a four-item check menu (`1 FSK 2 MIDI 3 DISK 4 METRONOME`
at `0EC1`) beside the version screen (code). Neither image has a Roland (`F0 41`) or universal (`F0 7E`) SysEx header
anywhere (code).

The MC-50 is the first MC with its system in ROM: the MC-500, MC-500mkII and MC-300 loaded theirs from disk at every
power-on (reported: [Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761);
[Music Technology, Feb 1987](https://www.muzines.co.uk/articles/roland-mc500-microcomposer/246) for the MC-500). In
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) the MC-300 has only an 8 KB boot ROM, versions 1.01
and 1.02 (reported).

## Interesting strings

From the mkII's 0060 ([R2](https://wiki.jamtronix.com/mc-50/sources/index.md#R2)); curated, not every string. Addresses are file offsets in that image, as
elsewhere on this page; below `2000` they are also the CPU's ([J3](#J3)). The start-up, test and BIOS texts read
forwards; most of Super-MRC's screen text is stored backwards ([J6](#J6)): for those rows (marked "reversed") the text
is given the right way round and the address is where the stored run starts, at its last character. Screen texts are
20-character fields, one line of the display; the test program's are 40, both lines.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0100 | credit | Copyright (C)    1990 by Roland | the copyright just after the reset code; the MC-50's image has the same at `0100` ([R1](https://wiki.jamtronix.com/mc-50/sources/index.md#R1)) |
| W2 | 0501 | version | ROM Version, 0060 93/06/10 16:55 | the version screen of the power-on keys ([K3](#K3)); the MC-50's reads `0017 90/05/27 12:38` at the same place ([K2](#K2)) |
| W3 | 4010 | version | MC-50    BIOS TYPE-D    1992/10/01 18:15 | the second BIOS's banner ([R2](#R2)) |
| W4 | 7E53E | version | OVERLAY SYSTEM    VER 2.00 1990/01/08 | the overlay loader's banner, in the BIOS area ([Q6](#Q6)) |
| W5 | 7AFC8, 1AFC8 | version | Mask-MRC   Ver 2.00 (C)1988 Roland Corp.; SUPER-MRP  Ver 2.00 (C)1988 Roland Corp. (reversed) | the banners of the two programs in the ROM, the sequencer calling itself "Mask-MRC" ([V1](#V1)) |
| W6 | 0798 | loader | Loading System      Please Wait | shown while a system disk loads ([B3](#B3)) |
| W7 | 46B4 | errors | Error 3 DISK I/O, Not MC's SYSTEM DISK, See owner's manual!, Insert System DISK  and Press ENTER, Error 5 ILLEGAL OPEN | the system-disk loader's messages ([B5](#B5)) |
| W8 | 04A6 | errors | Error 1 RAM CHECK, RAM ACCESS ERROR !, SEE IC1 | the start-up RAM test's failures; the last names a chip on the board (inferred) |
| W9 | 2781 | test mode | MC-50 TEST PROGRAM  Ver 1.02    ROM, Now RAM checking..., RAM CHECK OK !, TEST PROGRAM DONE. | the built-in test program ([K3](#K3), [B7](#B7), [B8](#B8)) |
| W10 | 23D1 | test mode | RAM, METRO, SWITCH, LED, LCD, MIDI, FSK, DISK | the tests' names, 6-character fields ([B8](#B8) to [B15](#B15)) |
| W11 | 3845 | test mode | MIDI CHECK  CONNECT OUT 1 TO IN., OUT PILOT TONE, OUT FSK, WAITING FSK … RECEIVED!; at `300F`: DISK CHECK OK !, DISK READY SIGNAL   NOT RECEIVED !, TRACK 00 SIGNAL     NOT RECEIVED !, WRITE PROTECT SIGNALNOT RECEIVED ! | the MIDI, FSK and disk tests' prompts and results ([B13](#B13), [B14](#B14), [B15](#B15)) |
| W12 | C9C5 | menu | MODE 1 PLAY, MODE 2 CONFIG, MODE 3 UTILITY, Attn! NO SEQUENCE, OVER 32 SONGS/BANK, OVER INTERNAL MEMORY (reversed) | Super-MRP's mode list and refusals (inferred: it sits in the same 128 KB block as Super-MRP's banner) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | An M51953 supply detector holds the CPU in reset until the supply is up | documented (parts list); the role inferred from the part |
| B1a | Reset jumps to `0120` and then `0130`: interrupts off, mode 1, external INT0 on; two block outputs load the HD64180's registers (`OTDMR` at `0141` from the table at `03EA`, then `OTIMR` at `0149` for the serial channels from `03E4`), leaving CBAR `82`, BBR `3E`, CBR `40`, DRAM refresh on and the on-chip I/O at `00`. The board ports at `E0`–`F4` are set, the LCD is set up through port `F8` with its own characters loaded, and the keys on `F8`–`FC` are read for the power-on keys. The start-up then tests the DRAM, sets CBAR `A2`, BBR `40`, CBR `70` and copies code from ROM to DRAM by DMA (the BIOS's top 4 KB from `FF000` to `7F000`); the BIOS then installs its jump table at `0000`–`0066` and its interrupt table at `00E0` in RAM. MC-50 addresses; the mkII's sit a few bytes later | code |
| B2 | With no key held, Super-MRC starts from ROM: an initial display, then the standby display, within about three seconds. It sends Omni Off and Poly on all 16 channels as it starts | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)); the time reported ([Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761)) |
| B3 | Numeric key **3** held at power-on: the unit asks for a system disk; insert it and press ENTER, and the program on it runs in place of Super-MRC | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |
| B4 | A song disk put in while the initial display shows: Super-MRC loads the configuration file and the song named as its auto-load file | documented |
| B5 | A disk that is not an MC-series system disk, or a damaged one, is refused with a message | documented (error messages) |
| B6 | MC-50: the factory test disk in the drive at power-on starts the test program (B7) | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6)); how the ROM tells it from a song disk not known |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | numeric key **3** | boot a system program from disk (B3) | nothing in ROM; internal song memory is empty at power-on anyway | documented |
| K2 | **CANCEL + 0** (MC-50) | shows the ROM version number and its date; power off and on to leave | no | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)); key names read from a poor scan. Code: the start-up tests two key-matrix bits at `01A3` (`FA` bit 3, `FB` bit 2, all else up), then shows `ROM Version 0017 90/05/27 12:38`, runs the RAM test and loops until power-off; which panel keys the two bits are is not read from the code |
| K3 | two keys, names not legible in the scan (mkII) | the built-in test program: first the ROM version and date, then the nine tests (B7) | not stated | documented ([MC-50mkII service notes](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)). Code: the mkII tests the same two key-matrix bits (at `01AF`), shows its version, runs the RAM test, then jumps to code copied to DRAM instead of stopping; so the two keys are probably CANCEL + 0, as on the MC-50 (inferred) |

### Test program

Nine tests, from the service notes ([MC-50, pages 6–8](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6),
[mkII, pages 4–5](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)); all documented. ENTER runs each and
moves to the next; the cursor keys jump to one; SHIFT + STOP goes back to the first; the end shows that the test program is done.

All rows: documented (MC-50 and mkII service notes), unless a row says otherwise.

| ID | Test | What it needs and does |
|---|---|---|
| B7 | 1, version | the test program's version (lower left) and the ROM's (lower right) |
| B8 | 2, RAM | checks the DRAM; OK or ERROR |
| B9 | 3, metronome | a high beep then a low one at the metronome output |
| B10 | 4, switches | each key and the dial when asked, then a footswitch in START/STOP and in PUNCH IN/OUT |
| B11 | 5, LEDs | the beat LED red, then green, then all but DISK |
| B12 | 6, LCD | all dots off, all on, a test pattern |
| B13 | 7, MIDI | a cable from OUT 1 to IN, then OUT 2 to IN |
| B14 | 8, FSK | pilot tone and FSK on an oscilloscope (about 0.75 V peak to peak), then FSK received from a second MC-50 playing |
| B15 | 9, disk | writes and checks a blank work disk; errors name the WD1772 signal at fault (track 0, ready, write protect, data request) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The system is in a mask ROM, so an update is a new chip fitted by a service centre; Roland issued no owner update | inferred from the service notes (one ROM part, a change notice by serial number); a service-fitted 0060 ROM in an MC-50 reported (an owner's write-up, 2020) |
| U1a | No boot-time ROM checksum: the traced start-up checks only the RAM, so a changed ROM image is not refused at power-on. Whether the overlay system checks its overlays is not traced | code (start-up); overlays not read |
| U2 | A system disk changes what runs until the next power-on without touching the ROM: the owner's way to run other Roland software, which Roland still issues as SDISK images ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)). A disk of one's own would need the loader's check and load address (Q1), not yet read | documented (B3); that the ROM is untouched inferred |
| U3 | Mode 4's Restart starts Super-MRC, Super-MRP or a system disk without a power cycle, and erases the songs in memory first | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |

## Ghidra quick start

All rows: code (our reading of the two images), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | MC-50 0017 or mkII 0060, 524,288 bytes each ([sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md#R1)); load one per Ghidra program |
| J2 | Language | Ghidra's built-in `z180:LE:16:default` (HD64180 / Z180), raw binary; the base `z80` language rejects `IN0`, `OUT0`, `OTIMR`, `OTDMR` and `MLT` |
| J3 | Memory blocks | the CPU sees 64 KB at a time through its MMU ([A10](https://wiki.jamtronix.com/mc-50/hardware/index.md#A10)), so load pieces, not the whole file: file `00000`–`01FFF` at `0000` (the start-up area, always mapped); file `7E000`–`7FFFF` at `E000` (the BIOS, linked there: it starts `JP E015`); RAM blocks over `2000`–`DFFF`; the RAM copies at `0000`–`00FF` the BIOS makes (jump and interrupt tables) overlap the ROM, so put them in an overlay block. Overlays elsewhere in the file run at logical addresses set by the BBR and CBR writes; place each one as its own overlay block once its address is known |
| J4 | Entry points | reset `0000` (`JP 0120`); in the BIOS, the interrupt table copied to `00E0` (IL `E0`): INT1 `FD3D` (floppy controller), DMA 1 `FD4D`, CSI/O `FD9E`, INT0 through `0038` to `FD28` (MC-50 addresses) |
| J5 | Where to start | the start-up at `0130`; the register tables at `03E4` and `03EA`; the version-key test at `01A3` (mkII `01AF`); the ROM's MIDI check at `0B6D` (MC-50), which shows how the serial channels map to the sockets; the floppy routines at `F566`–`F5F0`. Labels: [ghidra-labels-mki.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mc-50/ghidra-labels-mki.csv) for the MC-50 (I/O ports as `io::0x..`, logical addresses for the BIOS), [ghidra-labels-mkii.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mc-50/ghidra-labels-mkii.csv) for the mkII |
| J6 | Traps | the text on screen is stored backwards in the ROM (`POTS sserP` for Press STOP), so search for reversed strings; the HD64180's serial channels are reached with `IN r,(C)` and `OUT (C),r` as well as `IN0`/`OUT0`, so a search for one form misses the other; the port at `C0` is the floppy controller, and its command bytes (`D0`, `F8`, `A8`) look like MIDI status bytes; the BIOS addresses in the labels are logical, not file offsets |

## Open questions

| ID | Question |
|---|---|
| Q1 | What marks a disk as an MC-series system disk (B5), where the loader puts the program and where it jumps; Roland's own SDISK images ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)) are the material to read, and have not been |
| Q2 | How the MC-50 ROM recognises the factory test disk at power-on without a key held (B6) |
| Q3 | Which of the MC-50's versions, 0016 and 0017, came before the change at ZB74000, and whether there were others; the mkII's versions other than 0060 |
| Q4 | Which EPROM a replacement would take, given that the mask ROM is soldered (reported); a 27C4001-size part is the likely fit (inferred) |
| Q5 | Which panel keys the two key-matrix bits in K2 and K3 are; the mkII's are probably CANCEL + 0 (inferred) |
| Q6 | How the overlay system finds, banks and runs an overlay, and whether it checks them; where Super-MRC services the serial channels for MIDI |
| Q7 | How the MC-50 ROM's four-item check menu is reached, and whether the test disk's program uses it |
