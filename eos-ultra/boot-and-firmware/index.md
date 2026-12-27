# E-mu EOS Ultra series: boot and firmware

## Firmware images

The boot loader lives in the first 128 KB of the CPU flash and EOS from `0x20000`; EOS runs in place (reported:
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)). E-mu issued each OS as a DOS
program that writes a 1.44 MB floppy, the floppy image appended to a 5,668-byte stub (reported there; code in
[e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)), and from 4.7 also as a file to copy to a DOS floppy (documented: EOS 4.7
addendum). No image was read for this page; the files below are linked only where E-mu issued them.

| ID | Offset | Field | Tag |
|---|---|---|---|
| M1 | `0x00` | magic `0x76543210` (raw image) or `0x76543211` (compressed, on floppy) | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |
| M2 | `0x04`, `0x08` | checksum: the byte sum of the raw image, header included; then its complement | reported |
| M3 | `0x0C` | entry point (`0x00020602` in 4.70) | reported |
| M4 | `0x10` | length (on floppy, of the compressed stream) | reported |
| M5 | `0x18` | name, e.g. `EOS v4.70` | reported |
| M6 | `0x200` | the data: LZ77, MSB-first bits; a 0 bit then an 8-bit literal, or a 1 bit then 8-bit distance and 8-bit length into a 256-byte ring; distance 0 ends | reported; code in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images) |

| ID | Version | What is known | Tag |
|---|---|---|---|
| V1 | 4.01 | the version the Ultras shipped with in 1999; word clock (Ultra only), ADAT dither, Beat Munger, 24 cords, WAVE and AIFF | documented (comparison chart, software history) |
| V2 | 4.02 | an Ultra file `eos402ul` stood on E-mu's server ([Wayback capture](http://web.archive.org/web/20130206044251/http://www.emu.com/download/eos402ul.zip)) | inferred from the file name |
| V3 | 4.10 | Proteus Sound Authoring (Ultra only), Write SIMM, DVD and Orb drives, SMDI fixes; E-mu's Ultra writer `EOS410UL.EXE` ([Wayback capture](http://web.archive.org/web/20010622011006/http://www.emu.com:80/download/EOS410UL.EXE)) | documented |
| V4 | 4.5 | supports the RFX-32 card | reported ([Sound On Sound, May 2002](https://www.soundonsound.com/reviews/emu-rfx32)) |
| V5 | 4.6, 4.61 | Multisetups; most 4.61 changes are for the RFX-32; E-mu's writer `EOS_V461.EXE` ([Wayback capture](http://web.archive.org/web/20010723152804id_/http://www.emu.com:80/download/EOS_V461.EXE)) | documented (4.6 addendum); reported ([Sound On Sound, May 2002](https://www.soundonsound.com/reviews/emu-rfx32)) |
| V6 | 4.7, 4.70 | EOS FAT disks, the RFX Compressor plug-in; the RFX plug-ins must be erased before installing; the last E-mu release (`EOS470.EXE`) | documented (4.7 addendum); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| V7 | 4.71-beta2 (unofficial) | builds 1–4 and b3+LfoCk, made by patching the owner's 4.70; E-mu's code is not distributed | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| V8 | Ultra FLASH Prep v1.0 | installs the Ultra boot loader; E-mu's writer `FLASHPRP.EXE` ([Wayback capture](http://web.archive.org/web/20010622011552id_/http://www.emu.com:80/download/FLASHPRP.EXE)) | code in [e6400](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read) |
| V9 | Primary Loader 01f05 | an Ultra boot loader; it decompresses the floppy image, checks the checksum in RAM and writes flash | code in [e6400](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | All front-panel LEDs on; each goes out as its test passes: Master (CPU, CPU flash), Preset Manage (DRAM), Preset Edit (FPGA loaded), Disk (G-chip registers and sound memory), Sample Manage (FPGA register), Sample Edit (LCD), MIDI (K-chip) | documented (technical documents) |
| B2 | On some failures the loader enters a **bus loop**: it toggles data bits 16–31 and address bits 9–23 for checking with a scope. Removing the DRAM SIMM forces it | documented |
| B3 | All passed: the boot screen; the floppy is checked for an OS, else EOS boots from flash, else it checks the floppy again | documented |
| B4 | EOS prints "PC-AT Keyboard Enabled" when the keyboard controller answers | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/ascii_keyboard.md)) |

| ID | Keys held at power-on | Result | Tag |
|---|---|---|---|
| K1 | Enter | the loader asks "Download OS from MIDI?" and waits for an OS by MIDI File Dump | documented (E-Loader manual); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| K2 | none, with an OS floppy in | "Update FLASH from floppy?" | documented (4.7 addendum) |

**Diagnostics** are as on the Classic: Master, Utils, Tests and the password 1358 (documented: technical documents), with
the same destructive hard-disk and AutoTest entries ([emulator-iv](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#boot-sequence)); on an
Ultra the serial test has an X-MIDI key for the second port.

## Firmware update

| ID | Route | Steps | Tag |
|---|---|---|---|
| U1 | Floppy | insert the OS disk, power on; "Update FLASH from floppy?" Enter; "Loading OS…" for a minute or two; "Burn to flash?" Enter; then restart | documented (4.7 addendum) |
| U2 | MIDI (E-Loader) | a MIDI connection both ways; power on holding Enter ("Searching for OS…"); E-Loader sends the `.dli` file; the unit asks to commit to flash and shows a checksum to compare with the release notes | documented (E-Loader manual) |
| U3 | MIDI, in a browser | [emu.tools](https://www.emu.tools/) re-implements E-Loader, with the `.dli` header and its compression | reported ([emu.tools](https://www.emu.tools/)) |
| U4 | MIDI, unofficial | [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)'s EOS Flasher builds the image from the owner's EOS470.EXE and sends it the same way, about 9 minutes | reported |
| U5 | Before 4.7 | erase all RFX plug-ins (Master, Bank, Flash, Erase); 4.7 reinstalls them | documented (4.7 addendum) |
| U6 | After any update | initialise the EEPROM and recalibrate | documented (technical documents) |
| U7 | Classic images | won't run: the Classic OS is 68020 code with another header | code in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Ultra loader has other power-on keys (the Classic's boot block has a debug monitor) |
| Q2 | The release dates of 4.02 to 4.70 |
| Q3 | What the FPGA's configuration is, and where the loader keeps it |
