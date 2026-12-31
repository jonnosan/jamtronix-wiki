# TC-Helicon VoicePrism Plus: boot and firmware

From TC's [VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf),
from TC's service site, and the [VoicePrism Plus manual supplement](https://web.archive.org/web/20110617100829/http://www.tc-helicon.com:80/download/manuals/voiceprismplus/VoicePrismPlus_11.pdf).
The images themselves were read off line ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4)). Nothing was tried on a unit.

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Host program (Philips XA) | the main unit's flash at U38, which the clear-flash file erases | 1.05 read (512 KB), also a 1.05 build carrying demo content; TC names its files `VPxxx` for the version | documented (flash, file names); code (1.05); reported (U38) |
| V2 | VoiceCraft card software (DSP56362) | on the card: a loader, the application and the card's flash ([M8](https://wiki.jamtronix.com/voiceprism-plus/hardware/index.md#M8)) | 1.14 read (512 KB); shown on the Version page beside the host's | documented (the Version page); code (1.14) |
| V3 | Voice engine `vmx306` (ADSP-2181) | its own EPROM; a loader (the DSP's boot DMA or the host) places the code, which never writes its own program memory | `vmx306` read (256 KB); not updated in TC's procedure, and no update path was seen, so very probably a chip swap | code; inferred (the chip swap) |
| V4 | Demo audio | very probably the audio ROM the self test checks | — | inferred |

The update files are SysEx files named for the version; TC did not publish their format, and none was read here.

### Image formats

| ID | Image | Format | Tag |
|---|---|---|---|
| W1 | Host OS | 512 KB as eight 64 KB banks, image offset = bank × `0x10000` ([M1](https://wiki.jamtronix.com/voiceprism-plus/hardware/index.md#M1)–[M6](https://wiki.jamtronix.com/voiceprism-plus/hardware/index.md#M6)); a four-byte word `5D B9 0A 54` at `0x7FFFC`, not resolved; the CMX-RTX kernel and IVL's copyright in the strings | code |
| W2 | Voice engine | 24-bit ADSP-2181 instructions as three big-endian bytes from file offset `0x2000`: 24,128 instructions, none undecodable; the bulk is IVL's pitch and formant coefficient tables | code |
| W3 | VoiceCraft card | DSP56362 words in the module's little-endian byte order; the sections sector-aligned with `0xFF` fill between them; the copyright word-aligns and a sweep finds no undecodable words | code |

## Interesting strings

From host OS 1.05 ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)); image offsets, which are where the code runs ([W1](#W1)). Curated, not every
string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x1013E | credit | Copyright (c) 1984-1997 IVL Technologies Ltd. | IVL, who made the voice engine |
| X2 | 0x141F6 | credit | Copyright (c) CMX Co. 1996-1997. All Rights Reserved | the CMX real-time kernel ([B4](#B4)) |
| X3 | 0x6DC25 | credit | PROJECT LEAD: KEVIN ALEXANDER. PRODUCT DESIGN: MIKE RAY, EUGENE PRETORIUS, TOM LANG, DAMON LANGLOIS. VP SOFTWARE: MIKE RAY, EUGENE PRETORIUS, YONG JEONG CHO, DON GOODEVE, MIKE BANDSMER, BRENT WEEKS, STEPHEN EVANS. HARDWARE: STEW GILL, GREG JACKLIN, TODD RAYSON, ERIN MCPHALEN, DAVID HILDERMAN | the credits, first half; each heading starts with `@` in the image |
| X4 | 0x6DD94 | credit | INDUSTRIAL DESIGN: DAMON LANGLOIS, JIM WARD. TESTING: STEVE POOLE, PETER ZAZA, BRIAN HAMM. DEVELOPMENT SUPPORT: TOM LANG, ALANA CLARKE, CHULWOONG JEON, ANDY ALBERS, COLLEEN MCCARTHY, STEWART MCLELLAN, UFFE KJEMS HANSEN. VOICECRAFT SOFTWARE: ERIK BROCKHOFF, STEPHEN EVANS, DAN WINNER, KERRY CHIN. VM ALGORITHMS: PATRICK BASTIEN, PETER LUPINI, CAROLA BEHRENS, GLEN RUTLEDGE, ALEX RADISAVLJEVIC, DYLAN PASSMORE | the credits, second half |
| X5 | 0x6DFC4 | version | VERSION, ALPHA, %s %1d.%02d, COPYRIGHT 2000-2001 TC-HELICON, VOICECRAFT V%d.%d%d, BETA, PRE-ALPHA | the version screen: builds can be marked pre-alpha, alpha or beta |
| X6 | 0x500F9 | menu | MIDI, PREFERENCES, AUDIO, DIGITAL I/O, ROUTING, FOOTSWITCH, GLOBAL, MIDI DUMP, RESTORE/ERASE, VERSION, UPGRADE | the utility pages |
| X7 | 0x5027C | updater | TO UPLOAD A NEW VERSION OF THE SOFTWARE ENTER THE 3 DIGIT ALPHA-NUMERIC UPGRADE CODE; ENTER CODE, FIRST DIGIT … THIRD DIGIT (at 0x4F598) | the upgrade page's code entry ([Q1](#Q1)) |
| X8 | 0x6D767 | test | EXP FLASH..., EXP DSP..., 2181 DSP..., MANUAL BIST, RAM..., ADDR BUS..., AUDIO ROM..., EEPROM..., VC AUDIO..., FPGA..., PASS, **FAIL** | the self test's steps ([K1](#K1)), with a manual built-in self test (BIST) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The unit comes up with the last settings and preset | documented |
| B2 | After an interrupted update with the old program still in the flash, it comes up as usual; with the flash erased, nothing happens at power-on until a program is sent | documented (upgrade guide) |
| B3 | The VoiceCraft card's on-chip boot ROM (P:`0xFF0000`) loads the loader at P:`0x0`, which leads to the application at P:`0x20000`; its init is at P:`0x202ED` when the reset-mode bit (Y:`0xFFFFA1` bit 3) is clear. At boot the card sends the host a burst of about ten words, its answer to the host's software check | code |
| B4 | The host prints its banner from bank 1 (the routine at `0x1144B` loads the banner text's address and far-calls a formatter at `0x24A1A`) and starts the CMX-RTX kernel | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Left arrow + Preview + Store**, held within three seconds of power-on until the screen fills | built-in self test: LCD patterns, then pass or fail for the FPGA, address bus, flash, audio ROM, bit bus, RAM, EEPROM and 2181 DSP; then a manual stage for the LEDs, soft knobs, wheel and level knobs. Will not start with a cable in any MIDI jack. Leave by switching off | not stated | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **Owner**: Utility, Version page (note the version), then the Upgrade page to its right; enter the three-letter code; soft knob 1, EXECUTE; confirm twice. The screen shows that the upload may start | documented |
| U2 | **Technician**: send the internal `Upload` SysEx file instead; every unit chained by MIDI Thru goes to the upload screen, with no code | documented |
| U3 | Send the `ClearFlash` file and wait at least 10 seconds: it erases the program flash, the user presets and the preferences | documented |
| U4 | Send the version file, with a pause of about 60 ms after each F7 (MIDI-OX's SysEx setting); the unit restarts when it ends; check the Version page | documented |
| U5 | **Recovery**: after a power cut or an error, switch off and on; if the old program is still there, start again; if nothing comes up, send `ClearFlash` again and carry on from U3. The loader therefore survives an erase | documented; the survival inferred |
| U6 | The owner's code is a fixed three-letter code, printed in TC's guide; it is the same for every unit there | documented |
| U7 | The VoiceCraft card's software has its own version; TC's public sources don't say how it is updated, but the host OS has a VOICECRAFT UPGRADE that takes the card's image over SysEx, checks it before writing the card, and reports a failure; the bytes are not read. The card programs its own flash (at P:`0xD00000`) from what the host passes it through the HDI08 port ([V1](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#V1)); the host's flash routine ([U8](#U8)) is not used for it | documented (the version); code (strings; the card's own flash writing) |
| U8 | **The host writes its own flash**: the program carries a JEDEC flash erase and program routine, the classic AMD and SST command protocol: the `AA`, `55` unlock writes around `0x23167`–`0x2326F` and the `A0` program command at `0x18C3E`, in a writer routine at `0x18C32` that sets its data segment to the host's own flash at U38. So this is the host OS upgrade's path (code); that the UPGRADE menu is what calls it was not traced from the menu (inferred) | code; inferred (the menu path); reported (U38) |
| U9 | **Custom firmware**: feasible at the mechanism level, as the stock program erases and rewrites its own flash from a MIDI upload (U8). What stands between a new image and the flash is the ENTER CODE step and the upload data's packing and any checksum or signature, none of which was read | code (the mechanism); not read (the gates) |

## Ghidra quick start

For your own session on your own copies of the images ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4)). Each image is its own
Ghidra program. The labels file is [ghidra-labels-voicecraft.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/voiceprism-plus/ghidra-labels-voicecraft.csv) (13 routines and
registers of the VoiceCraft card, in its P, X and Y spaces), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)); it was not tried with the script. The voice engine has no labels file yet. The host OS
can't be loaded in Ghidra, which has no XA module, so its addresses are given in J3 to J5 for an XA disassembler.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Images | host OS 1.05 ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1), 524,288 bytes); voice engine `vmx306` ([R3](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R3), 262,144 bytes); VoiceCraft 1.14 ([R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4), 524,288 bytes). Each loads as raw bytes, no container | code |
| J2 | Language | VoiceCraft: `DSP56300:LE:24:default`. Voice engine: `ADSP218x:BE:16:default`, the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) module. Host OS: a Philips XA, big-endian with 20-bit addresses, for which Ghidra has no module: use [MAME's XA disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/xa/xadasm.cpp) (`xadasm.cpp` in [mamedev/mame](https://github.com/mamedev/mame/tree/master/src/devices/cpu/xa), GPL), which builds on its own and decodes the whole OS coherently; IDA Pro [lists a 51XA-G3 module](https://docs.hex-rays.com/8.4/user-guide/disassembler/supported-processors); or write an XA language for Ghidra | code; reported (IDA's module) |
| J3 | Memory blocks | **VoiceCraft** (P space): the loader at P:`0x0`, the application at P:`0x20000`, the flash at P:`0xD00000`, the on-chip boot ROM at P:`0xFF0000` (not in the image); the image is the card's byte-wide flash as seen at P:`0xD00000` (file offset N is P:`0xD00000` + N); the loader section, file `0x120`–`0x5af`, is copied to run at P:`0x0`, and the application, file `0x1000`–`0x31e6a`, is copied to run at P:`0x20000`, so map those two file ranges there; in X, the HDI08 registers `0xFFFFC2`–`0xFFFFC7`; in Y, the reset-mode input `0xFFFFA1`. **Voice engine**: program memory as 24-bit words of three big-endian bytes from file offset `0x2000`; the code fits the 16K-word program memory; I/O `0x0`–`0x3` is the mailbox. **Host OS**: load the image at address 0: code runs at its file offset, as the far calls' and jumps' absolute 20-bit targets land on routine starts at the same offsets; eight 64 KB banks, image offset = bank × `0x10000`, reached through the segment registers (`CS` for table reads with `MOVC`, `ES` and `SSEL` for data); MIDI and SysEx parser RAM from `0x15C` to `0x46D` and at `0x125A`–`0x125E` | code |
| J4 | Entry points | **VoiceCraft**: the boot ROM runs the loader at P:`0x0`, then the application at P:`0x20000`, init at P:`0x202ED`. **Voice engine**: placed by a loader (boot DMA or the host); it never writes its own program memory. **Host OS**: the word at `0x7FFFC` looks like a vector or signature and is not resolved; the banner routine `0x1144B` is a known starting point for the call graph | code |
| J5 | Where to start | **VoiceCraft**: the HDI08 command dispatch P:`0x2006C` and the receive interrupt P:`0x20024`, which hold the whole host protocol ([V1](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#V1)–[V7](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#V7)). **Voice engine**: the mailbox burst on I/O `0x0`–`0x3` and the serial-port handlers. **Host OS**: the MIDI receive state machine `0x14C88` and the channel-message dispatch `0x14E2C`; the SysEx classifier `0x203D0`, its dispatch `0x204B6`, transition table `0x4EB14` and handler table `0x4EB38` ([H1](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#H1)–[H6](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#H6)); the dump template `0x3E556`; the flash writer `0x18C32`, its unlock writes from `0x23167` and program command at `0x18C3E` (U8); the dense application code is `0x39000`–`0x4D000`; the top menu's strings at `0x500F9` | code |
| J6 | Traps | the host is **not** the ADSP-2181: the ADSP-218x module "decodes" the host OS without any coherent flow, and the XA shares the 8051's mnemonics but not its encoding, so the 8051 module is wrong too; inside the host's SysEx handlers, compares with `1F` and `20` are a parameter range test, not a maker-ID check; the voice engine and the card are separate processors, each with its own image and instruction set; the card's image has `0xFF` fill between sector-aligned sections | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file format, and whether it carries a checksum or a signature; how the ENTER CODE step gates the flash routine (U8) |
| Q2 | Where the MIDI loader lives, and whether it can itself be rewritten |
| Q3 | The host CPU's exact part and clock, and the flash part and size |
| Q4 | Whether the ADSP-2181's program can be changed by any update |
| Q5 | The released versions, and what changed in each |
| Q6 | The VoiceCraft upgrade's SysEx format and the host's check on it |
