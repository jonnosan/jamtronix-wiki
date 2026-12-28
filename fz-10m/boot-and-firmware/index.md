# Casio FZ-10M: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Where the program lives | two 32 KB EPROMs (low and high byte), 64 KB, on the main board | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V2 | FZ-1, FZ-10M | ROM version B; the two models have different images (FZ-1 "FZ1S/FZ2S", FZ-10M "MZ1B/MZ2B" by their dump names) | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V3 | FZ-20M | ROM version C, labelled for the hard disk | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V4 | Program files | a disk file of type 5 is loaded at 6000h and run; Casio's optional software (diagnostics, the FZ-20M's HDD Operator) is delivered this way | documented (programmer's reference, service manual); reported ([Sound On Sound, August 1989](https://www.muzines.co.uk/articles/casio-fz20m-sampler/5621)) |
| V5 | FZ-1 program | the two EPROMs interleave even and odd bytes; the reset vector jumps to `F000:0650`; one routine resets the sound engine at power-on and at every mode change; LOAD and SAVE share one path for floppy, the external port and SysEx, so a voice has the same bytes on disk as in a dump | reported ([filib.io](https://filib.io/posts/2026-05-31-notes-on-a-1987-samplers-firmware.html)), for the FZ-1's image |

No image is linked: Casio never issued one for download. A full disassembly of the FZ-1 OS (about 1 MB of source) and a help file on its ROM routines have been shared on an owners' site; they were not read for this page, and are not linked because they are made from the ROM image (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the system ROM and RAM are checked; a fault is reported on the LCD | documented (FZ-1 service manual) |
| B2 | the Casio banner, then the main menu | documented (FZ-1 service manual) |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | DISPLAY held while switching on | the main menu gains SYSTEM TOOLS: FLOPPY CHECK (read or write a chosen logical sector, head cleaning, alignment), LCD CHECK; the ROM version is shown there | documented (FZ-1 service manual); untried; the FZ-10M has a DISPLAY key in MAME's FZ-10M input map, reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); that it works at power-on there inferred |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader for the ROM program | inferred |
| U2 | Casio's diagnostic floppy: from the main menu's OPT SOFTWARE item, it adds checks for wave RAM, switches, keys and controllers, MIDI (with a loop cable), the external port (with a second FZ) and a floppy read/write test | documented (FZ-1 service manual) |
| U3 | third-party upgrades: 4 MB with SIMMs, an IDE interface, a 1 MB board for the FZ-1, an OLED display | reported ([Rainer Buchty](http://www.buchty.net/casio/fz1-simm.html), [Rainer Buchty](http://www.buchty.net/casio/fz1-ide.html), [Deftaudio/Casio-FZ-1](https://github.com/Deftaudio/Casio-FZ-1), [Dreambrother7/FZ1oledlc](https://github.com/Dreambrother7/FZ1oledlc)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether holding DISPLAY at power-on adds System Tools on the FZ-10M too |
| Q2 | A list of ROM versions with dates |
| Q3 | Whether the diagnostic floppy's write test (U2) erases the disk; the service manual warns that the floppy check destroys the disk's contents |
