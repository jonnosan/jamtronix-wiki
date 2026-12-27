# Emax: boot and firmware

## Firmware images

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Boot ROM, 2732 (4 KB) | loader and power-on self-tests | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| V2 | Boot ROM revisions | an "A" boot ROM may fail to load disks: E-mu's fix is a "B" or later ROM | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| V3 | Boot ROM in MAME | version 2 for the Rev C main board, non-SE and non-HD, 4 KB; for SCSI units part IP424A, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| V4 | Scanner | mask ROM IM368 inside the R6500/11; not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| V5 | Operating system | on every sound disk; larger than its 64 KB of RAM, so parts load from disk as modules are opened | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| V6 | OS versions | the owner's manual is version 2.0 (1986); E-mu's test disk had to carry 2.3 or later; the SE upgrade (1988) came as disks for £199 | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)); reported ([Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| V7 | SE "BIOS" upgrade | E-mu instructions for an Emax SE BIOS upgrade and an SE update manual (revision C) are on the Internet Archive; not read | documented, by title only ([Internet Archive: SE BIOS upgrade](https://archive.org/details/EmaxSEBiosUpgrade); [Internet Archive: SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |

MAME's source gives each ROM's CRC and SHA-1 for checking a copy; no image is linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on every panel LED lights; each self-test that passes turns one off, and a failure leaves its LED on but goes on to the next test | documented ([diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| B2 | then the display asks for a disk; with one inserted it loads the software and the bank | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |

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

All rows: [Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics) (E-mu, 1987). The owner's
manual 2.0 lists Special functions 1 to 7, the last being Software Revision; the diagnostics manual shows the Special
prompt as 1 to 6. Either way 8 is not on the menu.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Special 1, Copy Software: boot the new software disk, then copy its OS onto other disks; it clears memory first, and the disks' sounds are kept | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| U2 | Special 7, Software Revision, shows the OS version; so does the top of the data slider's travel in Special | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| U3 | **Recovery**: the OS loads fresh from disk at every start and the boot ROM is not rewritten, so another good disk recovers a bad copy | documented (load from disk: [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); inferred (recovery) |
| U4 | boot ROM changes (A to B, the SCSI ROM) are chip swaps | documented ([diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| U5 | SCSI can be retrofitted to second- and third-revision main boards | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax)); E-mu's [SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions) (not read) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The list of OS versions and dates, and which boot ROM each needs |
| Q2 | What the SE BIOS upgrade changes |
| Q3 | Whether the HD models boot from the hard disk without a floppy |
