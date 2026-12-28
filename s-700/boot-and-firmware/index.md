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

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | A new OS is a new system disk: write Roland's image to a floppy with [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/), boot from it, then save the system to the hard disk if one is used | documented |
| U2 | Iomega ZIP and Jaz drives need 2.24 on the S-760 and 2.25 on the S-770/750 | documented ([Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)) |
| U3 | Floppy emulators (Gotek with FlashFloppy) and SCSI2SD or ZuluSCSI adapters replace the drives; owners publish hard-disk boot images of 2.24 for ZuluSCSI | reported ([llamamusic.com](https://llamamusic.com/s50s550/s50s550_updates_archive.html), [S-760 Gotek guide](https://llamamusic.com/s50s550/S-760_USBFDE.html), [SCSI projects](https://llamamusic.com/s50s550/SCSI_and_ZIP.html)) |
| U4 | The boot EPROM is not written by an OS update, so a failed system disk cannot stop the unit booting from another | inferred |
| U5 | The S-770's EEPROM holds system settings; after it is replaced, the Hacker Menu's EEPROM Initialize restores them | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What else the Hacker Menu holds besides Tools and Analog Check, and whether the S-750 and S-760 keep it |
| Q2 | How "Hacker Mode" for DAT drives is reached |
| Q3 | What changed in each S-760 system from 2.0 to 2.24 |
