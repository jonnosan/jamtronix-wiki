# DigiTech TSR-24 and TSR-24S: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROMs | main board: two 27C020 (U30, U33) for 2.00; one 27C4001 at U30 on board 05-6209 rev B, with no U33 socket (reported: the images' notes); sockets not found | TSR-24 builds before 2.00 (numbers not found); 2.00 on the TSR-24S and as the TSR-24 upgrade; **2.30** on the later single-EPROM board | documented (2.00); reported (2.30, the parts); code (2.30 differs from 2.00) |

DigiTech never published an image. The 2.00 EPROMs shipped with the PPC-200 card gave the card its name.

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

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROMs are socketed; how the test menu is opened |
| Q2 | The TSR-24's versions before 2.00, and what the 20 MHz upgrade changes on the board (a crystal, the CPU, or both) |
| Q3 | Whether a TSR-24S can run a GSP 2101 build, since the engine is reported to be shared |
| Q4 | How the host loads the S-DISC with a compiled algorithm |
