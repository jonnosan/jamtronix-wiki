# Roland MC-50 and MC-50mkII: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Super-MRC and Super-MRP, 512 KB | one 4-Mbit mask ROM (LH534H, Roland part 15209267) on the main board; socketed or soldered not stated | MC-50: two revisions, the change at serial ZB74000 (V3); mkII: an image labelled version 0060, at IC7, is named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=3)); the mkII label reported |
| V2 | System programs on disk | Roland's MRB-500 (bulk librarian) and MRM-500 (Standard MIDI File converter) system disks for the MC-50; MRC-300/500, the system disk of the MC-300 and MC-500 | not stated | MRB-500 documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)); MRM-500 and MRC-300/500 documented ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/), where Roland issues both as SDISK images, with the SDISK program that writes them to floppy); MRM-500 also reported ([Music Technology, Mar 1991](https://www.muzines.co.uk/articles/roland-mrm-500/788)) |
| V3 | ROM change, MC-50 | IC9, part 15209267 for both | serials ZB40100–ZB73999 old ROM, ZB74000 on new. Fixes: FSK start-up when recording, tempo data in key-on recording, note-off in step write; the version numbers are unreadable in the scan | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)) |

No image is linked here; Roland never published one. The service notes' test screen shows the ROM revision as a
four-digit number (the example reads `0016`) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)'s mkII
image is labelled `0060`: so the ROM probably numbers its builds that way (inferred).

The MC-50 is the first MC with its system in ROM: the MC-500, MC-500mkII and MC-300 loaded theirs from disk at every
power-on (reported: [Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761);
[Music Technology, Feb 1987](https://www.muzines.co.uk/articles/roland-mc500-microcomposer/246) for the MC-500). In
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) the MC-300 has only an 8 KB boot ROM, versions 1.01
and 1.02 (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | An M51953 supply detector holds the CPU in reset until the supply is up | documented (parts list); the role inferred from the part |
| B2 | With no key held, Super-MRC starts from ROM: an initial display, then the standby display, within about three seconds. It sends Omni Off and Poly on all 16 channels as it starts | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)); the time reported ([Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761)) |
| B3 | Numeric key **3** held at power-on: the unit asks for a system disk; insert it and press ENTER, and the program on it runs in place of Super-MRC | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |
| B4 | A song disk put in while the initial display shows: Super-MRC loads the configuration file and the song named as its auto-load file | documented |
| B5 | A disk that is not an MC-series system disk, or a damaged one, is refused with a message | documented (error messages) |
| B6 | MC-50: the factory test disk in the drive at power-on starts the test program (B7) | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6)); how the ROM tells it from a song disk not known |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | numeric key **3** | boot a system program from disk (B3) | nothing in ROM; internal song memory is empty at power-on anyway | documented |
| K2 | **CANCEL + 0** (MC-50) | shows the ROM version number and its date; power off and on to leave | no | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)); key names read from a poor scan |
| K3 | two keys, names not legible in the scan (mkII) | the built-in test program: first the ROM version and date, then the nine tests (B7) | not stated | documented ([MC-50mkII service notes](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)) |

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
| U1 | The system is in a mask ROM, so an update is a new chip fitted by a service centre; Roland issued no owner update | inferred from the service notes (one ROM part, a change notice by serial number) |
| U2 | A system disk changes what runs until the next power-on without touching the ROM: the owner's way to run other Roland software, which Roland still issues as SDISK images ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)). A disk of one's own would need the loader's check and load address (Q1), not yet read | documented (B3); that the ROM is untouched inferred |
| U3 | Mode 4's Restart starts Super-MRC, Super-MRP or a system disk without a power cycle, and erases the songs in memory first | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What marks a disk as an MC-series system disk (B5), where the loader puts the program and where it jumps; Roland's own SDISK images ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)) are the material to read, and have not been |
| Q2 | How the MC-50 ROM recognises the factory test disk at power-on without a key held (B6) |
| Q3 | The ROM version numbers before and after the MC-50's change at ZB74000, and the mkII's versions |
| Q4 | Whether the mask ROM is socketed, and which EPROM a replacement would take (a 27C4001-size part is the likely fit, inferred) |
| Q5 | The two keys that start the mkII test program |
