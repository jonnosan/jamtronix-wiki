# Boss GT-Pro: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | System program | the 1 MB flash, with the DSP tables and the USB chip's program | **1.01** (`Ver. 1.01` at `0x7631C`) read here; none published; the identity reply's software revision is `00 00 00 00` in Boss's document | code (1.01); documented (the reply) |

Boss's support page for the GT-PRO carries the GT-PRO Editor for Windows and Mac, USB drivers from Windows 98 to
Windows 8.1 and Mac OS 9 to 10.9, and a USB driver clean-up tool, but no system program (documented,
[boss.info](https://www.boss.info/us/support/by_product/gt-pro/)).

## Interesting strings

From 1.01 ([R1](https://wiki.jamtronix.com/gt-pro/sources/index.md#R1)); addresses in the 1 MB image. Curated, not every string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x7631C | version | Ver. 1.01, GT-PRO Build | the version screen ([V1](#V1)) |
| W2 | 0x01801 | updater | Now Checking..., Wrong Data!, Device Error!, Check Sum Error!, Sum=, Boot Block Data Verify Error !, Flash Erase Err!, Different Boot!, Flash Write Err!, [Turn Power Off], All Completed. | the boot block's flash updater ([U3](#U3)) |
| W3 | 0x01E7C | updater | SRAM check..., SRAM error !, Flash Update, Flash Verify, ALL Block, except BOOT, USB Init Error ! | the updater's start and its two ranges: every block, or all but the boot block |
| W4 | 0x97964 | updater | USB Prg. Update, Now Writing..., Update Error !, USB Info | the USB program update ([U3](#U3)) |
| W5 | 0x79DCF | test | 1.EEPROM Check … 20.Factory Load, PRAM:-- ERAM:--, Now DSP checking, DSP Error!, DRAM Pin Error! | the test menu ([T1](#T1)) and its DSP and RAM results |
| W6 | 0x7E158 | test | Test Completed !, Turn Power OFF, VALUE Locked !, MIDI Off Line ! | the test menu's end, and two status messages |
| W7 | 0x7761C | menu | USB:Monitor Cmd, USB:Dir Monitor, USB:Driver Mode, MIDI:RX Channel … MIDI:CTL2 OUT, FC-200:Setup | the SYSTEM pages' titles |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The unit comes up on the Play screen with the last patch | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PREAMP/SPEAKER On/Off + TYPE VARIATION** held at power-on | Factory Reset: a screen to choose the range (system settings, Quick settings, user patches 1-1 to 20-10), then a confirmation; EXIT cancels | the chosen range | documented |

No test mode is documented.

### Test menu

In the 1.01 program; how it is opened was not found (code). It ends with "Test Completed ! Turn Power OFF".

All rows: code (the menu's texts in the image).

| ID | Item | ID | Item |
|---|---|---|---|
| T1 | 1 EEPROM Check | T11 | 11 MAIN OUT |
| T2 | 2 DSP Check | T12 | 12 SUB OUT |
| T3 | 3 Display | T13 | 13 SEND 1/2 |
| T4 | 4 LCD Contrast | T14 | 14 GUITAR IN |
| T5 | 5 Switch, then 5 LED (7seg) | T15 | 15 RETURN 1/2 |
| T6 | 6 VR Check (the knobs) | T16 | 16 DSP INT0 |
| T7 | 7 PEDAL: CTL1,2, CTL3,4, EXP1, EXP2 | T17 | 17 Noise (IN~OUT) |
| T8 | 8 Battery | T18 | 18 Noise (LOOP) |
| T9 | 9 MIDI IN/OUT | T19 | 19 USB OUT/IN |
| T10 | 10 AMP CTRL | T20 | 20 Factory Load |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No update was published and no update procedure is documented. Later Boss GT units take system programs as SysEx or over USB (the [GT-10's](https://tr.boss.info/support/by_product/gt-10/updates_drivers/506840) is a SysEx file); whether the GT-PRO has such a loader is not known | documented (none for the GT-PRO); not known (a loader) |
| U2 | Back up with System, MIDI Bulk Dump, or the editor, before trying anything | documented |
| U3 | The program holds two updaters Boss never used: one in its boot block ("Now Checking...", "Flash Update", "Flash Verify", "ALL Block" or "except BOOT", "Different Boot!", "Check Sum Error!", "Turn Power Off") and a USB one in the USB chip's part ("USB Prg. Update", "Now Writing...", "Update Error !"); what starts them was not found | code |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/gt-pro/ghidra-labels.csv) (16 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 1.01, the whole 1,048,576-byte flash ([R1](https://wiki.jamtronix.com/gt-pro/sources/index.md#R1)), no byte swap | code |
| J2 | Language | `h8s:BE:32:advanced`, from the Ghidra-Rare module [AV-Ghidra-SLEIGH-Hitachi-H8](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Hitachi-H8/blob/ghidra-rare/GHIDRA-RARE.md) | code |
| J3 | Memory blocks | the image at `0x000000`; uninitialised: DRAM `0x600000`, peripherals `0x640000`–`0x66FFFF`, on-chip RAM and registers `0xFF0000`–`0xFFFFFF` ([memory map](https://wiki.jamtronix.com/gt-pro/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x00441C`, from vector 0; the other vectors are 4 bytes each, most of them to the default `0x00600A` | code |
| J5 | Where to start | the texts: the test menu `0x079DCF`, the two updaters `0x001801` and `0x097964`, the SYSTEM pages `0x07761C`; follow their references back to the code | code |
| J6 | Traps | a second program is inside this one: the USB chip's 8051 code at `0x095BC6`. Load that part as its own 8051 program, and keep Ghidra from reading it as H8S code | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the program is in a socket, and how close the GT-PRO's program is to the GT-8's |
| Q2 | Which keys open the test menu ([T1](#T1)) and the updaters ([U3](#U3)) |
