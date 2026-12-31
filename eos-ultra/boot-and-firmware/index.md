# E-mu EOS Ultra series: boot and firmware

## Firmware images

The boot loader lives in the first 128 KB of the CPU flash and EOS from `0x20000`; EOS runs in place (reported:
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)). E-mu issued each OS as a DOS
program that writes a 1.44 MB floppy, the floppy image appended to a 5,668-byte stub (reported there; code in
[e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)), and from 4.7 also as a file to copy to a DOS floppy (documented: EOS 4.7
addendum). The 4.70 OS floppy ([R1](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R1)) was read for this page: its header and its compressed stream, unpacked to the
raw image ([R2](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R2)). All rows: code (EOS 4.70), unless a row says otherwise.

| ID | Offset | Field | Tag |
|---|---|---|---|
| M1 | `0x00` | magic `0x76543211` on the floppy (compressed); `0x76543210` in the raw image | code; reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |
| M2 | `0x04`, `0x08` | checksum, then its complement (4.70: `0x08860E57`, `0xF779F1A8`): the 32-bit byte sum of the whole raw image, header included | code: the sum of R2 equals the stored value |
| M3 | `0x0C` | entry point: `0x00020602` in 4.70 | code |
| M4 | `0x10` | length: on the floppy of the compressed stream (4.70: `0x14F755`), in the raw image of the image (`0x1DFE80`) | code |
| M5 | `0x18` | name, space-padded: `EOS v4.70` | code |
| M6 | `0x200` | the data: LZ77, MSB-first bits; a 0 bit then an 8-bit literal, or a 1 bit then 8-bit distance and 8-bit length into a 256-byte ring; distance 0 ends. Unpacks 4.70 to exactly the M4 length with the M2 checksum | code; also in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images) |

**The EOS family.** One OS line on two generations of hardware, with one SysEx surface:

| ID | Item | Classic ([e6400](https://wiki.jamtronix.com/e6400/index.md), [emulator-iv](https://wiki.jamtronix.com/emulator-iv/index.md)) | Ultra (this folder) | Tag |
|---|---|---|---|---|
| G1 | CPU | 68020 (68C020) | ColdFire 5206 ([P1](https://wiki.jamtronix.com/eos-ultra/hardware/index.md#P1)); MCF5206e by [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md) | documented; code; reported |
| G2 | Newest OS | EOS 4.62 (4.6x) | EOS 4.70 | documented; code |
| G3 | Image | magic `0x12345678`, uncompressed, loads at `0x10000` | magic `0x76543211`, LZ77, unpacked into flash at `0x20000` | code (both) |
| G4 | Over MIDI | no OS download | the loader takes an OS by MIDI File Dump ([K1](#K1)) | code ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-update)); documented |
| G5 | SysEx | editor `F0 18 21 dd 55 …` and remote panel `F0 18 7F …`, every command read in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) | the same two families ([midi-undocumented.md](https://wiki.jamtronix.com/eos-ultra/midi-undocumented/index.md)) | code (Classic); reported (Ultra) |
| G6 | Cross-loading | won't run on an Ultra ([U7](#U7)) | won't run on a Classic | code ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)) |

| ID | Version | What is known | Tag |
|---|---|---|---|
| V1 | 4.01 | the version the Ultras shipped with in 1999; word clock (Ultra only), ADAT dither, Beat Munger, 24 cords, WAVE and AIFF | documented (comparison chart, software history) |
| V2 | 4.02 | an Ultra file `eos402ul` stood on E-mu's server ([Wayback capture](http://web.archive.org/web/20130206044251/http://www.emu.com/download/eos402ul.zip)) | inferred from the file name |
| V3 | 4.10 | Proteus Sound Authoring (Ultra only), Write SIMM, DVD and Orb drives, SMDI fixes; E-mu's Ultra writer `EOS410UL.EXE` ([Wayback capture](http://web.archive.org/web/20010622011006/http://www.emu.com:80/download/EOS410UL.EXE)) | documented |
| V4 | 4.5 | supports the RFX-32 card | reported ([Sound On Sound, May 2002](https://www.soundonsound.com/reviews/emu-rfx32)) |
| V5 | 4.6, 4.61 | Multisetups; most 4.61 changes are for the RFX-32; E-mu's writer `EOS_V461.EXE` ([Wayback capture](http://web.archive.org/web/20010723152804id_/http://www.emu.com:80/download/EOS_V461.EXE)) | documented (4.6 addendum); reported ([Sound On Sound, May 2002](https://www.soundonsound.com/reviews/emu-rfx32)) |
| V6 | 4.7, 4.70 | EOS FAT disks, the RFX Compressor plug-in; the RFX plug-ins must be erased before installing; the last E-mu release (`EOS470.EXE`). The 4.70 image reads "© 2001 E-mu Systems" ([R1](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R1)) | documented (4.7 addendum); code (the year); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| V7 | 4.71-beta2 (unofficial) | builds 1–4 and b3+LfoCk, made by patching the owner's 4.70; E-mu's code is not distributed | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| V8 | Ultra FLASH Prep v1.0 | installs the Ultra boot loader; E-mu's writer `FLASHPRP.EXE` ([Wayback capture](http://web.archive.org/web/20010622011552id_/http://www.emu.com:80/download/FLASHPRP.EXE)) | code in [e6400](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read) |
| V9 | Primary Loader 01f05 | an Ultra boot loader; it decompresses the floppy image, checks the checksum in RAM and writes flash | code in [e6400](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |

## Interesting strings

From EOS 4.70, unpacked ([R2](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R2)); curated, not every string. Addresses are 4.70 CPU addresses (raw-image
offset + 0x20000), as everywhere in this folder.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0C41B4 | version, credit, date | Emulator Operating System; SW version: %s; © 2001 E-mu Systems, Inc.; Scotts Valley, California, USA | the about page ([V6](#V6)); its buttons Cancel, Config, Sounds, Credits sit just before |
| W2 | 0x0C3DF4 | credit | EOS 4.6 / 4.7: Bob Bliss, Eduardo Trama, Steve Hoge; RFX-32 / EOS 4.5: Tony Dean, Sean Wilhelmsen, Brent Elder, Linda Haas, David Fitzpatrick, Riley Smith | the Credits page's first groups, by release ([V4](#V4)–[V6](#V6)) |
| W3 | 0x0C3E9C | credit | \* \* E4 Ultra \* \*: SOFTWARE Brian Clark, Colin Clark, John Mirassou, Niel Warren; HARDWARE Andrei Veltchev; MECHANICAL Steve Thompson, John Fertig; MARKETING Kevin Monahan; MANAGEMENT Aime McNamara, Mike Price; FINANCE Darragh Lawrence; QUALITY ASSURANCE Ed Rudnick; ENGINEERING STAFF Jeannie Morgan, Whitney Preston, Danny Gross, Brian Hess, Steve Spirn; MANUFACTURING STAFF Tom Hendricks, Joe Stachula; DOCUMENTATION; SOUNDS Tim Swartz; SPECIAL GUEST Jean LaRoche; TESTING Kevin Moore, David Frost, Terry Grame, Noah Katz, Conrad Praetzel, Rob Pratt, Stuart Ponder, Peter Elsea; ALUMNI Rob Boyer, Dave Bristow, Dan Freeman, Scott Fuller, Dave Rossum; SPECIAL THANKS Everyone at E-mu | the Ultra team on the same page; no name follows the DOCUMENTATION heading in the run |
| W4 | 0x0C4220 | status | Hardware Configuration: Channels: %d, Sample RAM: %dMb, CPU RAM: %dMb, CPU FLASH: %dMb, Effects: %s, Digital I/O: %s, MIDI option: %s, Analog Options: %s | the Config page: what is fitted |
| W5 | 0x02AE3C | status | 128 Channel Card Installed, 64 Channel Card Installed, PC-AT Keyboard Enabled, Sound FLASH Installed., E4X Ultra Turbo, E4X Ultra | the start-up hardware detection and the model name ([B4](#B4)) |
| W6 | 0x02CFB0 | updater | Flash not initted, Code Flash Not Found, Snd Flash Not Found, Flash Partition Err, Flash Protect Error, Flash Program Error, Flash Prog Timeout | the flash writer's errors, for code and sound flash |
| W7 | 0x0C1B34 | test mode | Internal Use Only; 1358; Diagnostics password: | the diagnostics password prompt with the password beside it (Diagnostics, under Boot sequence) |
| W8 | 0x0A515C | test mode | Diagnostics, Tests, Disk Diagnostics, Hard Disk Diagnostics, Floppy Disk Diagnostics, Test FX RAM, Panel Test, Cpu/Sound RAM Test, Jack Detection Test, Auto Test, Serial Test | the diagnostics' test list (Diagnostics, above; [emulator-iv D1–D7](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#D1)) |
| W9 | 0x0C1FF4 | test mode | Serial Diagnostics, X-MIDI, … no RS232 to test!!  (;-O) | the serial test, with the Ultra's second MIDI port and E-mu's joke when there is no RS-232 to test (inferred) |
| W10 | 0x0C2330 | test mode | Copying sound ROM to FLASH..., Duplicate ROM->FLASH, compare SIMMs, or verify device 9 or 10 checksum | the sound SIMM utilities ([emulator-iv D7](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#D7)) |
| W11 | 0x0EF43C | test mode | Memory Line Tests BAD!, Memory LineTests OK, Bit Test FAILED!, Addrline Test FAILED!, Dataline Test FAILED! | the RAM test's line checks |
| W12 | 0x0208B3 | errors | Fatal: Debug Interrupt, Fatal:Memory Test Failed | fatal stops; the first very likely an unexpected debug exception (inferred) |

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
Ultra the serial test has an X-MIDI key for the second port. The 4.70 image holds the prompt "Diagnostics password:", the string
`1358` beside it, "Incorrect Password", "Serial Diagnostics" and "X-MIDI" (code: strings only, the check itself not traced).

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

## Ghidra quick start

For your own session on your own copy of the 4.70 OS floppy ([R1](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/eos-ultra/ghidra-labels.csv) (25 routines, tables, RAM and I/O addresses, as CPU addresses; the header, the
reset code, the addresses it sets and one string are code, the rest reported from [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)), loaded
by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The boot loader (flash `0x0`–`0x1FFFF`) is not on
the floppy.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 4.70 floppy ([R1](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R1), 1,474,560 bytes): unpack its stream from `0x200` with the LZ77 codec of [M6](#M6) to the raw image ([R2](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R2), `0x1DFE80` bytes, SHA-256 in sources); check it by the [M2](#M2) byte sum. A writer `.EXE` holds the same floppy after its 5,668-byte stub | code; reported (the stub, [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)) |
| J2 | Language | Ghidra's built-in `68000:BE:32:Coldfire`, raw binary loader, big-endian; no extra module | code |
| J3 | Memory blocks | the raw image at `0x20000` (file offset = address − `0x20000`); DRAM `0x10000000`–`0x107FFFFF`; on-chip SRAM at `0x107FE000` (8 KB); the module registers at `0x20000000`; uninitialised blocks for the other chip selects ([A3](https://wiki.jamtronix.com/eos-ultra/hardware/index.md#A3)) | code (`0x20000`, SRAM, registers); reported (DRAM size, chip selects: [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |
| J4 | Entry points | the header's entry `0x20602`: it masks interrupts, sets the stack to `0x10000000` and the vector base there, then the stack to `0x10800000`, the SRAM base `0x107FE000`, the cache, a jump to `0x2064E`, the module base `0x20000000`, then writes to module registers (offsets `0xCA`, `0x64`, `0x68`, …) | code |
| J5 | Where to start | the editor SysEx dispatcher `0x5870C` (registered at `0x53372`) and its 271-entry parameter table `0x63E58`; the remote-panel handler `0x348E8`; the disk block driver `0x7F8B8` | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)) |
| J6 | Traps | the floppy is compressed: load R2, not R1; the first `0x200` bytes at `0x20000` are the header, and the entry is at `0x20602`, not at the start; the vector base is in DRAM (`0x10000000`), not in the image; Classic addresses in [e6400](https://wiki.jamtronix.com/e6400/index.md) don't apply | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Ultra loader has other power-on keys (the Classic's boot block has a debug monitor) |
| Q2 | The release dates of 4.02 to 4.70 |
| Q3 | What the FPGA's configuration is, and where the loader keeps it |
