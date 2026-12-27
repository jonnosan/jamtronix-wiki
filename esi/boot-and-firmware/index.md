# ESI: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Operating system | flash memory; a socketed PLCC-32 chip, by a parts listing | 1.04 is named in the ESI-32 manual; 3.00 (©1997) on the version page of the later ESI manual for the ESI-4000 and ESI-2000; an official ESI-32 upgrade to 2.0 was sold boxed; 3.02 for all three models | documented ([ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html); [ESI manual](https://www.manualslib.com/manual/1105146/Esi-Esi2000.html?page=82)); reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/); [emu3fs](https://github.com/dagargo/emu3fs)) |

The 3.02 chip is offered for the ESI-32 as well as the later models, so the three appear to share one OS (inferred).
The dumps read here (1.04, 2.10, 3.0, 3.02; [sources.md](https://wiki.jamtronix.com/esi/sources/index.md#firmware-builds-read)) are each two 256 KB chips
holding the high and low bytes of a 512 KB program for a 68000-family CPU, with its vector table at address 0 (code).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the OS starts from flash, with no disk needed, and shows its version | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| B2 | Master/Global, Special 5 shows the OS version later; the right cursor key then lists the design team | documented |

No key held at power-on is documented or reported.

### Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Diagnostics** | Master/Global, Special (8), then 0, which the menu doesn't list, and the code 1358; a page there sends 1 kHz or 19 kHz test tones from every output | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); the code check and the menu read from OS 3.02 (code, below) |
| K2 | RAM test | Master/Global, Special 8: fills CPU and sample memory with numbers and reads them back, to be run after fitting SIMMs; clears sample memory | documented |

### The diagnostics module, from OS 3.02

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G1 | Entry | the Diagnostics item (handler `0x40B32`) asks "Enter MagicCode:" with a number entry of 0 to 9999; the answer is compared with `0x54E` (1358); a match sets a flag at `0xF875CA` and opens the menu, anything else leaves | code |
| G2 | Asked once | the flag is written nowhere else, so after one right answer the menu opens directly until the unit is switched off | code (only writer); inferred (cleared at start-up) |
| G3 | Panel/Kybd Test | each key and control shown as it is used; ENTER twice leaves | code (menu item); strings (page) |
| G4 | Ram Test | CPU RAM, then fixed and random sound-RAM patterns; reports address-line, data-line and crossed-bit failures and the bad module; **clears sample memory** | code (menu item); strings |
| G5 | Serial Test | MIDI ports with MIDI Out joined to In: passed, failed or no data per port, sub-boards 2 and 3 included | code (menu item); strings |
| G6 | Jack Detection Test | plug a jack into a sub output and watch the change | code (menu item); strings |
| G7 | Effects Ram Test | the effects processor's RAM | code (menu item); strings |
| G8 | EEprom Tests | a submenu: Verify EEprom, Initialize EEprom (EEPROM and system initialisation, after a warning), Init Digital I/O (the S/PDIF board, inferred) | code (menu items); strings |
| G9 | Sinewave Test | 1 kHz (YES) or 19 kHz (NO) on the outputs; **destroys sample memory** | code (menu item); strings |
| G10 | AutoTest | runs SCSI, CPU RAM, sound RAM, effects RAM, floppy and EEPROM tests in turn and reports passed, failed or aborted | code (menu item); strings |
| G11 | Disk Diagnostics | a submenu: floppy read-only and write/verify tests with a test floppy and an error log; hard disk select, read-only, read/reassign, write/read/reassign (**destroys the drive's data**), error correction, result, media defects; an HD autotest that may format the drive | code (menu items); strings |
| G12 | Disk Utilities | Create Checksum and Verify Checksum (of the program, inferred) | code (menu items) |

The item names and handler addresses come from a table of 24-byte menu records at `0x69900`–`0x69CC0`, which holds
the documented Special items 1 to 8 too, in their documented order (code). How the hidden item is reached from the
Special menu (the reported key 0) was not traced. "strings" marks a page whose texts sit in the item's code but whose
use was not followed line by line.

The Emulator III's hidden diagnostics use the same code from its Special submodule ([Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md)), so the
ESI's module very probably descends from it and may hold similar trims and disk tests (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | how E-mu delivered updates (floppy, SCSI, or a new flash chip) is not stated in the sources read; upgrade kits and flash chips were sold | reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How an OS update is installed, and whether a boot loader survives a failed one. E-mu's "ESI 3.02 Installation Guide" and "ESI Diagnostics Manual" were listed on the [Emulator Archive's ESI page](https://web.archive.org/web/2002/http://www.emulatorarchive.com/Manuals/ManualsESI/manualsesi.html) and were not read |
| Q2 | How the Special menu reaches the hidden Diagnostics record, and whether 1.04 and 2.10 ask the same code |
| Q3 | The version history and dates |
