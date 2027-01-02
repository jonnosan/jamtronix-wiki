# DigiTech TSR-24 and TSR-24S: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROMs | main board: two 27C020 (U30, U33) for 2.00; one 27C4001 at U30 on board 05-6209 rev B, with no U33 socket (reported: the images' notes); sockets not found | TSR-24 builds before 2.00 (numbers not found); 2.00 on the TSR-24S and as the TSR-24 upgrade; **2.30** on the later single-EPROM board | documented (2.00); reported (2.30, the parts); code (2.30 differs from 2.00) |

DigiTech never published an image. The 2.00 EPROMs shipped with the PPC-200 card gave the card its name.

## Interesting strings

From 2.30 ([R1](https://wiki.jamtronix.com/tsr-24s/sources/index.md#R1)); curated, not every string. Addresses below 0x9000 are logical addresses in the fixed
common area (the same as the file offset); text in the banked part of the ROM is given as its physical address (file
offset) with the bank and logical address the code would use, as in the test menu's own description. The effect-module
names are 15-character fields padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | physical 0x338AA (bank 0x2A: 0x98AA) | credit | Who are those guys ? / Ron Baker - Smoke me a Kipper I'll be back for breakfast / Jim Pennock - ASIC Guru / Mark Greenhalgh - DSP Dude / Jason Lamb - elf helper | a credits screen naming four of the team, just before the sales lines and the test menu; its drawing code is live, and the screen number that selects it comes only from the panel scan, so a panel key or combination opens it; which one is not known |
| W2 | 0x830E | credit | DigiTech Crew | a second credit word, among the reset and transfer screens (W5) |
| W3 | 0x7679 | version | PPC Installed, Missing PPC-200, DigiTech Ver %c.%01X%01X%c 20MHz, DigiTech Ver %c.%01X%01X%c 10MHz | the power-on screens: the expansion card's check and the version with its measured clock ([B1](#B1), [B6](#B6)) |
| W4 | physical 0x33946 (bank 0x2A: 0x9946) | status | Digitech 24S, 1-Dream them up, 2-Lay them down, 94dB S/N Ratio, … Tap into the capabilities of parallel processing with the PPC-200 expansion board | the sales-banner lines ([B2](#B2), [menu-map S7](https://wiki.jamtronix.com/tsr-24s/menu-map/index.md#S7)) |
| W5 | 0x8301 | loader | Resetting..., … LOADING 1.., Xfer Prgs/Algs, ... INITING ..., Enter Prg:, Xfer Prgs, Xfer Algs | the hard reset's screen ([K1](#K1)) and transfer screens beside it; what the transfer words are for: inferred, a factory loading step |
| W6 | physical 0x33ADE (bank 0x2A: 0x9ADE) | test mode | 0 SDISC Test, 1 TBL SET=0xFF … 17 MC symbols, 18 NEW Program | the test menu's items ([T0](#T0) to [T18](#T18)) |
| W7 | 0x83E3 | test mode | Enter Test:, Enter Value:, Press … to Exit, SCAN= %02Xh %d | the test menu's prompts and its key-scan display ([test menu](#test-menu)) |
| W8 | 0x7BD6 | test mode | Select module to TEST, No Test Available | a per-module test prompt in the algorithm editor; entry not found (inferred) |
| W9 | 0x834A | debug | PI%06lX,%06lX, AI%06lX,%06lX, PR Loop,SD0, den=-1 | debug print-outs of program and algorithm table addresses (inferred) |
| W10 | 0x81FA | errors | Out of DRAM1, Out of SAMPLES1, Out of ZRAM1, Out of ZREGS1, Out of DRAM2 … Out of ZREGS2 | the DSP resource errors, one set per S-DISC |
| W11 | physical 0x33F4A (bank 0x2A: 0x9F4A) | errors | Whoa MIDI !!!, Recvd bad sysx, Wrong Version, Ignoring data | MIDI receive errors, one for a dump from another version |
| W12 | physical 0x40AB9 | algorithms | 4 Phase Chorus, Mono Chorus, … 2Tap Delay 0.5, … Progrmbl Whammy, … GigaVerb, VeraVerb, ExaVerb, Sampler 1.0 Sec … S-DISC Silencer | the effect-module names |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the version shows on the display at power-on; a suffix marks the 20 MHz clock, none means 10 MHz; with the card fitted a screen says the PPC is installed | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| B2 | an optional sales banner can show at power-on until a key is pressed; set in the Utility menu | documented |
| B3 | a weak lithium cell shows as lost programs at power-off or garbled characters; below about 2.7 V it should be changed | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| B4 | a display of 888 with level LEDs stuck is reported to be a power-supply solder fault, followed by a hard reset once mended | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| B5 | reset (2.30): stack to 0xFFFE, interrupt register 0x8F, IL 0, then the MMU (CBAR 0xB9, CBR 0x75) and initialisation; 2.00 does the same after four other bytes | code |
| B6 | at start-up the firmware times the CPU: a count above 5 sets the flag at 0xCAC7, and the version screen then shows the 20 MHz form, otherwise the 10 MHz one; so the suffix is measured, not set by a jumper | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Access 1** held at power-on until an asterisk shows by the DigiTech logo; release, then press **Program +** | "Resetting": a hard reset | yes: user programs and algorithms | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |

Not at power-on: Utility, Access 1 restores the factory programs, then optionally the global controller links
(documented).

### Test menu

In both images read; how it is opened was not found. Items in their own order and words.

All rows: code (the item names in the images).

| ID | Item | ID | Item |
|---|---|---|---|
| T0 | 0 SDISC Test | T10 | 10 INP: SAR/XDNE |
| T1 | 1 TBL SET=0xFF | T11 | 11 LED DIGIT |
| T2 | 2 FAST MIDI PRGS | T12 | 12 LED SEGMENTS |
| T3 | 3 RIGHT DRY LEVL | T13 | 13 SDISC 1 & 2 |
| T4 | 4 SEL ANL INPUT | T14 | 14 Xfer F Alg |
| T5 | 5 CONTRAST | T15 | 15 Re-Init Zregs |
| T6 | 6 INP: EXT SW | T16 | 16 NG Value |
| T7 | 7 LED Test | T17 | 17 MC symbols |
| T8 | 8 Buttons | T18 | 18 NEW Program |
| T9 | 9 SAR CONVERT | | |

Its prompts are "Enter Test:", "Enter Value:" and "Press … to Exit", with a key-scan display "SCAN= %02Xh %d" (code).

How the firmware reaches it (code): code in other banks is called through a far-call routine at 0x0845 (descriptor
address in HL) or 0x0848 (in BC), which saves the bank register, sets it from the descriptor and jumps in. The
descriptors are 4 bytes each (address, then bank) in a list at 0x8482–0x84FF; the one at 0x84BA points at the test
menu's item list (logical 0x9ADE in bank 0x2A), and its screen code is in bank 0x22. Reset sets up the memory map and
calls the boot code (descriptor 0x84D2, bank 0x08) without reading a key itself. The current user-interface page is
kept in RAM at 0xD531. What opens the test menu, a menu item or keys, was not found: no code outside bank 0x22 was
seen to use the descriptor at 0x84BA, and an emulator run did not get far enough to try keys. The front-panel keys are scanned through 0xC814 (written) and 0xC818–0xC81A (read).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | TSR-24 owners got 2.00 on EPROMs with the PPC-200 card; installing 2.00 needs a hard reset | reported ([tube-tester.com](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm), [TSR-24 page](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| U2 | the 20 MHz upgrade needs 2.00 first, and a hard reset; it speeds program changes, the display, controller response, booting and the compiling of algorithms | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| U3 | no loader over MIDI is documented or reported; a new program means new EPROMs | inferred |
| U4 | back up with a bulk dump before any change: the hard reset clears memory | documented (bulk dump); reported (reset) |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tsr-24s/ghidra-labels.csv) (29 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 2.30, 524,288 bytes ([R1](https://wiki.jamtronix.com/tsr-24s/sources/index.md#R1)) | code |
| J2 | Language | Ghidra's built-in `z180:LE:16:default`, raw binary | code |
| J3 | Memory blocks | the first 0x9000 bytes at `0x0000`; 8 KB overlays at `0x9000`, one a bank, from file offset `0x9000` + bank × 0x1000: `BANK08` (`0x11000`) and `BANK2A` (`0x33000`) for these labels; RAM `0xB000`–`0xFFFF` ([memory map](https://wiki.jamtronix.com/tsr-24s/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000`; the interrupt table `0x8F00`: timer 0 `0x603F`, timer 1 `0x60C9`, serial `0x0FD9`; the boot code `0xAA62` in bank 08 | code |
| J5 | Where to start | the far calls `0x0845` and `0x0848` and the screen descriptors `0x8482`; MIDI `0x105D` | code |
| J6 | Traps | code in other banks is reached only through the far calls, so the call graph stops at each until you add the reference from its descriptor by hand; the bank is the descriptor's third byte | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROMs are socketed; how the test menu is opened |
| Q2 | The TSR-24's versions before 2.00, and what the 20 MHz upgrade changes on the board (a crystal, the CPU, or both) |
| Q3 | Whether a TSR-24S can run a GSP 2101 build, since the engine is reported to be shared |
| Q4 | How the host loads the S-DISC with a compiled algorithm |
