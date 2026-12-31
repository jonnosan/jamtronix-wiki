# Emax: boot and firmware

## Firmware images

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Boot ROM, 2732 (4 KB) | loader and power-on self-tests | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| V2 | Boot ROM revisions | an "A" boot ROM may fail to load disks: E-mu's fix is a "B" or later ROM | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| V3 | Boot ROM in MAME | version 2 for the Rev C main board, non-SE and non-HD, 4 KB; for SCSI units part IP424A, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| V8 | HD boot ROM | the SCSI retrofit fits the HD boot EPROM, part IP355, in a 28-pin socket at IC13 in place of the 24-pin boot EPROM, with an HD timing PAL (IP356) at IC49 | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |
| V4 | Scanner | mask ROM IM368 inside the R6500/11; not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| V5 | Operating system | on every sound disk; larger than its 64 KB of RAM, so parts load from disk as modules are opened | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| V6 | OS versions | the owner's manual is version 2.0 (1986); E-mu's SysEx document is for 3.0 (December 1986); E-mu's test disk had to carry 2.3 or later; then the SE software (1988), sold as disks for £199; the SCSI "Emax Plus" software disk (ZD856) needs an SE | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [SysEx document](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics); [SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)); reported (price: [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| V7 | SE "BIOS" upgrade | the item titled so on the Internet Archive is E-mu's SE Update Manual (part FI349, rev A, 1988); rev C has the same text. No chip changes: the update is a disk that converts the unit once, then SE software runs from every disk ([Firmware update](#firmware-update)) | documented ([Emax SE update manual rev A](https://archive.org/details/EmaxSEBiosUpgrade); [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |

MAME's source gives each ROM's CRC and SHA-1 for checking a copy; no image is linked here. The v2 image was read ([boot ROM read](#boot-rom-read)); IP424A was not.

## Boot ROM read

The image is boot ROM v2 for the Rev C main board, non-SE, the one in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)'s `emax` set ([R1](https://wiki.jamtronix.com/emax/sources/index.md#R1): size and SHA-256). Read off line; no unit was involved.

**Scope**: this ROM loads the operating system from floppy. The OS, with the MIDI implementation, the voices and the hidden diagnostics, is on disk and was not read; the only MIDI fact the ROM gives is that a 6850 is there.

| ID | Item | What the code shows | Tag |
|---|---|---|---|
| BR1 | Layout | 4,096 bytes whose two 2,048-byte halves are byte-identical: one 2 KB program, stored twice. Its LCD texts sit at `0x30F`–`0x432` and again 2 KB higher | code |
| BR2 | CPU | NS32008, 8 MHz from a 16 MHz crystal, with an NS32C201 timing unit (MAME names the parts NS32008D-8 and NS32C201D-10); the service manual names the timing unit NS32201 | documented (CPU: [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); reported (parts, clock: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| BR3 | Size of the program | entry at `0x000000`, base 0; 31 functions, and about 45% of the 4 KB disassembles as instructions (half of the image is the second copy) | code |
| BR4 | Reset | sets up the stack below `0x18000`, calls the start-up routine at `0x69D`, clears the peripheral latches, resets the 6850 (control `0x03`, master reset), then writes `55` and `AA` to the top byte of program RAM through the stack and reads each back | code |
| BR5 | Loading the OS | drives the WD1772 (command `0x822000`, status `0x822400`, track, sector and data registers above it) to read the OS from the floppy, and jumps into it through a register at `0x2D7` | code; inferred (that `0x2D7` is the hand-off) |
| BR6 | Display | writes its texts to the HD44780 at `0x890000` (control) and `0x890004` (data): "Loading Software"; "Please" and "Insert Disk!", "Disk Not" and "Formatted!" (each pair two texts, probably one per line); "Disk Error!", "Read Error!", "Seek Error!", "Timeout Error!" | code (strings and their writes); inferred (lines) |
| BR7 | MIDI | none: the 6850 is reset and its status read, and no byte from it is acted on. No SysEx, no monitor, no serial loader | code |
| BR8 | Power-on keys | none found: the reset path reads no panel key | code |
| BR9 | Self-tests | E-mu's LED self-tests ([B1](#B1), [L1](#L1)–[L7](#L7)) are this ROM's; they were not matched to the code one by one. L1's address, `0x17FFF`, is the top byte the BR4 check writes | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)); inferred (the match) |

## Ghidra quick start

For your own session on your own copy of boot ROM v2 ([R1](https://wiki.jamtronix.com/emax/sources/index.md#R1)); we publish no image. The labels are in
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emax/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md));
the names are our own, and the I/O addresses are [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)'s.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `emax.bin` from MAME's `emax` set, 4,096 bytes, SHA-256 `6113e5ee8e3312dcd352ca7182bd3f1af39f803b67f4a269489cc7026b857538`; MAME's SHA-1 and CRC check a copy. No unpacking: the bytes load as they are | code |
| J2 | Language | stock Ghidra has no NS32000 support. Install the NS32016 extension from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare)'s releases (v1.1.0 has builds for Ghidra 12.1.3, 12.1.4 and 12.2; source: [aleph-void's NS32016 SLEIGH module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016), a fork of [raybellis/ghidra-NS32016](https://github.com/raybellis/ghidra-NS32016)), then import as a raw binary with `NS32016:LE:32:default`, base `0x0`. The NS32008 runs the same instruction set on an 8-bit bus, so the NS32016 language decodes it | code |
| J3 | Memory blocks | ROM `0x000000`–`0x000FFF` from the file; uninitialised, volatile blocks for RAM `0x008100`–`0x0081FF` and `0x010000`–`0x017FFF`, the 6850 at `0x818048`, the WD1772 at `0x822000`–`0x823C00`, the multiplexer and DAC at `0x824004`/`0x824006`, the LCD at `0x890000` and the timer at `0x2C0000` ([memory map](https://wiki.jamtronix.com/emax/hardware/index.md#memory-map)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| J4 | Entry points | reset at `0x000000`, the only one used here: it loads MOD and SB and branches to the start-up code | code |
| J5 | Where to start | reset `0x000000`, the start-up routine `0x69D`, the floppy load and the hand-off at `0x2D7`, and the LCD texts from `0x30F`; 31 functions in all | code |
| J6 | Traps | the second 2 KB is the same code again: work in the first. The module gives no p-code for the instruction at `0x2D7` (a known limitation of the module), so the decompiler stops there; a linear listing from MAME's NS32000 disassembler shows a register-indirect jump (`JUMP R4`). There is no MIDI code to find: it is in the OS on disk | code |

## Interesting strings

From boot ROM v2 ([R1](https://wiki.jamtronix.com/emax/sources/index.md#R1)); curated, though this small ROM has little more. Addresses are the ROM's
own (it runs at 0); every text is stored twice, the second copy 0x800 higher ([BR1](#BR1)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x2FE | credit | E-mu Systems Inc | the maker's name, just before the display texts; whether it is shown was not traced |
| W2 | 0x30F | loader | Loading Software | shown while the OS loads from floppy ([BR5](#BR5), [BR6](#BR6), [B2](#B2)) |
| W3 | 0x42B, 0x432 | loader | Please, Insert Disk! | the prompt for a disk, very likely one text per line ([BR6](#BR6)) |
| W4 | 0x407, 0x410 | errors | Disk Not, Formatted! | the disk can't be read as an Emax disk ([BR6](#BR6)) |
| W5 | 0x3DA | errors | Disk Error!, Timeout Error!, Read Error!, Seek Error! | the floppy controller's failures ([BR6](#BR6); very likely also the case where the Analog Processing LED stays lit, [L7](#L7), inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on every panel LED lights; each self-test that passes turns one off, and a failure leaves its LED on but goes on to the next test | documented ([diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| B2 | then the display asks for a disk; with one inserted it loads the software and the bank | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| B3 | SCSI units: "E-mu Systems Inc. / Diagnostics" for a few seconds while the unit checks itself, then "Just a Moment", Loading Software, Loading Bank; the SCSI software disk will not boot a non-SE unit, or one with no SCSI device attached | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |
| B4 | an SE-formatted disk loads sounds into a non-SE Emax but will not boot it ("Different Software Rev.") | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |

The LED left lit after power-on says which test failed:

| ID | LED | Test that failed | Tag |
|---|---|---|---|
| L1 | Enter | write and read back DRAM at `0x17FFF` | documented |
| L2 | Dynamic Allocation | start the LCD; **the unit then locks up** | documented |
| L3 | Transpose | a pattern through DRAM `0x8001`–`0x8100` | documented |
| L4 | Sequencer | write and read back an E-chip register | documented |
| L5 | Master | write and read back location 0 of the E-chip's RAM | documented |
| L6 | Preset Definition | the floppy controller did not answer, or the head never reached track 0 | documented |
| L7 | Analog Processing | the software did not load from disk | documented |

All rows: [Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics). No key held at power-on is documented.

### Hidden diagnostics

Reached from the running OS, not at power-on:

| ID | Do | Result | Tag |
|---|---|---|---|
| H1 | Master, 8 (Special), then **8**, which the Special menu does not offer | asks whether to enter diagnostics; Yes | documented |
| H2 | 1 Bank RAM Test | tests the CPU's bank RAM; errors give the byte read, the byte expected, the likely chip and address | documented |
| H3 | 2 ERAM Test | the E-chip's sound RAM, both banks: walking-bit, address, crossed-bit, then a full comb with `AA` and `55` | documented |
| H4 | 3 RS-422 Test | writes `AA` and `55` out and reads them back; needs a plug joining pins 4–8 and 5–9 | documented |
| H5 | 4 Wr/Ver Fl Test | writes and reads worst-case patterns, seeking from outer to inner track and back, until the disk is ejected; **destroys the disk's data** | documented |
| H6 | 5 Ver Fl Test | verifies a disk written by H5 | documented |
| H7 | 6 Panel Test | each button toggles its LED or shows its value; ENTER twice leaves | documented |
| H8 | 7 Filter Trims | cutoff and resonance per channel, stored in the EEPROM and added to the control voltages | documented |

All rows: [Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics) (E-mu, 1987; the Internet Archive's Emax [service notes](https://archive.org/details/E-mu_Emax_service_notes) are another copy of it). The SE software makes test mode harder to enter, to prevent accidental recalibration, without saying how ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)); the route above is for the earlier software. The owner's
manual 2.0 lists Special functions 1 to 7, the last being Software Revision; the diagnostics manual shows the Special
prompt as 1 to 6. Either way 8 is not on the menu.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Special 1, Copy Software: boot the new software disk, then copy its OS onto other disks; it clears memory first, and the disks' sounds are kept | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| U2 | Special 7, Software Revision, shows the OS version; so does the top of the data slider's travel in Special | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| U3 | **Recovery**: the OS loads fresh from disk at every start and the boot ROM is not rewritten, so another good disk recovers a bad copy | documented (load from disk: [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); inferred (recovery) |
| U4 | boot ROM changes (A to B, the SCSI ROM) are chip swaps | documented ([diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| U5 | **SE update**: with the write tab closed, boot the SE Update disk; it updates the unit by itself and shows "SE updated. Please Re-boot"; switch off, boot the disk again, then Master, Special 1 (Copy Software) onto every library disk. HD units copy from floppy to the hard disk and should keep two SE floppies. Afterwards check the footswitch polarity in Recalibrate, which the update may change | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| U6 | the update converts one unit, and its disks then carry the SE software; where the unit keeps the "updated" state is not said (the calibration EEPROM is the likely place) | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)); inferred (where) |
| U7 | **SCSI retrofit** ("Emax Plus", service centres only, SE units only): kits 2007 (keyboard), 2008 (keyboard HD), 2009 (rack), 2011 (rack HD). CPU boards: Rev 1 cannot be converted and is replaced; Rev 2 needs cuts and jumpers, a 28-pin socket at IC13 and the PC335 adapter board on the 50-pin connector; PC333 boards need few changes and have their own SCSI connector. Fit IP355 at IC13, IP356 at IC49 and an NCR 5380 at IC6; a DB-25 goes on a plate cut into the case or on a new rack bottom panel | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |
| U8 | if a retrofitted unit will not start, E-mu's check is to put the old boot PROM back: if it boots, the new PROM or its socket work is at fault | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The list of OS versions and dates, and which boot ROM each needs |
| Q2 | How the SE software's harder test-mode entry works |
| Q3 | Whether the HD models boot from the hard disk without a floppy |
| Q4 | Which code in the boot ROM runs each LED self-test (L1–L7) |
| Q5 | What the Emax Plus boot ROM IP424A ([R2](https://wiki.jamtronix.com/emax/sources/index.md#R2)) adds to the floppy loader: not read |
