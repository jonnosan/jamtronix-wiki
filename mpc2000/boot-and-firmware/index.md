# Akai MPC2000 and MPC2000XL: boot and firmware

## Firmware images

No image was read here. Sizes, dates and checks are as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) and the
emulator projects give them.

| ID | Model, version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | MPC2000 boot ROM | — | 32,768 bytes; the CPU starts in it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V2 | MPC2000 OS 1.72 | — | the files `MPC2000.EXE` (196,404 bytes, a DOS-style MZ executable) and `MPC2000.SYS` on the boot disk | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)) |
| V3 | MPC2000XL 1.07 | 8 Nov 1999 | a 524,288-byte flash image | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V4 | MPC2000XL 1.10, 1.11 | 2 and 23 Mar 2000 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V5 | MPC2000XL 1.12 | 15 Dec 2000 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V6 | MPC2000XL 1.14 | 16 May 2001 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V7 | MPC2000XL 1.20 | 7 Feb 2005 | as V3; the last | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V8 | panel 1.0 | — | the µPD78C10's 32 KB program, one for each model | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V9 | third-party modifications | 2026 | assembly source for features added to the Classic (lines named C17 R2 and 2.1) and the XL (named Update 1.3); no images are published | reported ([dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack)) |

### The XL flash image

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Size | 524,288 bytes (`MPC2KXL.BIN`) | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| X2 | Checksum | the sum of the 16-bit little-endian words from 0 up to `0x77FFE`, stored at `0x77FFE` | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| X3 | Boot area | `0x78000`–`0x7FFFF`; the reset vector at `0x7FFF0` jumps to `FC00:0400` | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| X4 | Start | the boot code copies the OS into RAM and sets up the V53's paging itself | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | **MPC2000**: the boot ROM loads `MPC2000.SYS` and `MPC2000.EXE` from a disk at every power-on; without them there is no OS | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| B2 | **Test mode**, after start-up: SHIFT + MIXER, then OPEN WINDOW, then SHIFT + 0. The flash memory test page shows first | documented (MPC2000 service manual); reported for the XL ([mpc-forums.com](https://www.mpc-forums.com/viewtopic.php?p=1023040)) |
| B3 | In test mode: F1 wave memory test (erases all sample memory), F2 pad test (pad number, velocity, pressure), F3 flash memory test (erases the flash board), F4 individual-output test with the IB-M208P, F1 then F5 SMPTE test with the IB-M20T. MAIN SCREEN or power-off leaves | documented (MPC2000 service manual) |
| B4 | Only the two memory tests can be run one after the other; after the pad, output or SMPTE test, leave by MAIN SCREEN and enter again. The service manual warns the tests may differ by OS version | documented (MPC2000 service manual) |

No key held at power-on is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **MPC2000**: replace the OS files on the boot disk; nothing is written to the unit | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)); inferred |
| U2 | **MPC2000XL**: put the OS on a floppy or SCSI disk, SHIFT + LOAD, choose `MPC2KXL.EXE` or `MPC2KXL.SYS`, DO IT (F6) twice; the flash is written and the unit asks to be restarted | documented (XL manual) |
| U3 | **MPC2000XL**: the flash is a boot-block part, so the boot area can survive a failed write (inferred, from X3 and the part) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the XL does at power-on when its flash OS fails the checksum |
| Q4 | Where the Classic's boot ROM looks for the OS, and in what order |
| Q2 | The Classic's OS versions before 1.72, and whether 1.72 was the last |
| Q3 | Whether the test mode differs on the XL |
