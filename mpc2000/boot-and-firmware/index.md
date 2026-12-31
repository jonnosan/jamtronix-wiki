# Akai MPC2000 and MPC2000XL: boot and firmware

## Firmware images

The MPC2000XL OS 1.20 image was read ([sources.md R1](https://wiki.jamtronix.com/mpc2000/sources/index.md#R1)); the other versions were checked against MAME's hashes and not
compared by instruction. Sizes and dates of the rest are as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) and the
emulator projects give them.

| ID | Model, version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | MPC2000 boot ROM | — | 32,768 bytes; the CPU starts in it; not read here | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V2 | MPC2000 OS 1.72 | — | the files `MPC2000.EXE` (196,404 bytes, a DOS-style MZ executable) and `MPC2000.SYS` on the boot disk | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)) |
| V3 | MPC2000XL 1.07 | 8 Nov 1999 | a 524,288-byte flash image | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V4 | MPC2000XL 1.10, 1.11 | 2 and 23 Mar 2000 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V5 | MPC2000XL 1.12 | 15 Dec 2000 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V6 | MPC2000XL 1.14 | 16 May 2001 | as V3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V7 | MPC2000XL 1.20 | 7 Feb 2005 (MAME's date); the image's own build stamp reads `Last Build:Sep 25 2002 18:21:48` | as V3; the last; read here, one flat image (no byte-wide halves to interleave), banner `MPC2000XL`, version shown as `1.2` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)); code (the stamp) |
| V8 | panel 1.0 | — | the µPD78C10's 32 KB program, one for each model | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| V9 | third-party modifications | 2026 | assembly source for features added to the Classic (lines named C17 R2 and 2.1) and the XL (named Update 1.3); no images are published | reported ([dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack)) |

### The XL flash image

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Size | 524,288 bytes (`MPC2KXL.BIN`) | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| X2 | Checksum | the sum of the 16-bit little-endian words from 0 up to `0x77FFE`, stored at `0x77FFE` | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| X3 | Boot area | `0x78000`–`0x7FFFF`; the reset vector at `0x7FFF0` jumps to `FC00:0400`. In 1.20 the bytes there are `EA 00 04 00 FC`, a far jump to physical `0xFC400` (file offset `0x7C400`) | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)); code (1.20 bytes) |
| X4 | Start | the boot code copies the OS into RAM and sets up the V53's paging itself | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |

## Interesting strings

From MPC2000XL OS 1.20 ([R1](https://wiki.jamtronix.com/mpc2000/sources/index.md#R1)); curated, not every string. Addresses are physical, with the image
loaded at `8000:0000` (file offset + `0x80000`), as in [J3](#J3). Screen labels are zero-terminated; on the test
pages each is preceded by its screen position.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x80461 | version | MPC2000XL | the model banner near the start of the image ([V7](#V7)) |
| W2 | 0xD4E58 | credit | MPC2000XL Development Team | the image's only credit line; no names |
| W3 | 0x904B5 | loader | This is MPC2000XL System program file $----TEST-------- | a file identification line; where it is checked was not traced |
| W4 | 0x82037 | loader | JP20 Change P-ROM ==> F-ROM, GO | a boot-area prompt to move jumper JP20 from the programmable ROM to the flash ROM (inferred: a factory programming step; its use was not traced) |
| W5 | 0x8129A, 0x82080 | updater | Boot ROM:, FROM Boot write complete !!, Flash block 1-7 erase !, … Boot block erase !, Flash memory write 100% | the flash writer's progress messages ([U4](#U4)) |
| W6 | 0x91282, 0x91435 | errors | F-ROM erase error !!, Boot ROM Not found !!, Boot ROM erase error !!, … VPP error !!, … command error !! | the flash writer's errors ([U4](#U4)) |
| W7 | 0x9163F | errors | OS version too old !! | an update refused because the file is older (inferred from the text) |
| W8 | 0x9E8A5, 0x9EA70 | updater | This writes OS to Flash memory., MPC2KXL.EXE, MPC2KXL.SYS, MPC2KXL.BIN | the update screen and the file names it loads ([U2](#U2)) |
| W9 | 0xB0E15 | test mode | VER., Operating system:, INIT, [ PAD TEST ], Velocty, After touch, [ CPU Memory Test ], Memory test OK !, Memory test NG !, [ JOG TEST ] | the 1.20 test menu's pages ([B6](#B6)); `Velocty` is spelled so in the image |
| W10 | 0xDE59C | test mode | DETECT, CHECK, PADCHK, RETURN, Wave memory size: Mwords, Wave memory check:, test 1, test 2, test 3 | the wave memory check in three passes ([B6](#B6)) |
| W11 | 0xDE64C | debug | CREATE, IDsort, RE-ID, VER, MEMCHK, RETURN, WPTR:, SIZE:, LOOPX:, LOOPY:, snds:, free: | a further page on sample memory: sound IDs, pointers, loop points and free space (inferred: a developer page; entry not found) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B5 | **MPC2000XL 1.20**: the reset vector at `FFFF:0000` jumps to `FC00:0400`; the code there first sets the V53's own peripheral registers (I/O `0xFFFC`–`0xFFFF`), as the MPC3000's start-up code does, then brings the system up | code |
| B1 | **MPC2000**: the boot ROM loads `MPC2000.SYS` and `MPC2000.EXE` from a disk at every power-on; without them there is no OS | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| B2 | **Test mode**, after start-up: SHIFT + MIXER, then OPEN WINDOW, then SHIFT + 0. The flash memory test page shows first | documented (MPC2000 service manual); reported for the XL ([mpc-forums.com](https://www.mpc-forums.com/viewtopic.php?p=1023040)) |
| B3 | In test mode: F1 wave memory test (erases all sample memory), F2 pad test (pad number, velocity, pressure), F3 flash memory test (erases the flash board), F4 individual-output test with the IB-M208P, F1 then F5 SMPTE test with the IB-M20T. MAIN SCREEN or power-off leaves | documented (MPC2000 service manual) |
| B4 | Only the two memory tests can be run one after the other; after the pad, output or SMPTE test, leave by MAIN SCREEN and enter again. The service manual warns the tests may differ by OS version | documented (MPC2000 service manual) |

| B6 | **MPC2000XL 1.20 test menu**: the image holds a test menu of its own: VER. (shows the OS version), INIT, a pad test (velocity, pressure and the slider), a CPU memory test with an OK or NG result, a jog wheel test (left and right) and a wave memory check in three passes. Its items differ from the service manual's Classic list (B3), as B4 warns they may. Which keys open it on the XL was not traced in the code; owners report the B2 keys work on the XL | code; reported ([mpc-forums.com](https://www.mpc-forums.com/viewtopic.php?p=1023040)) |

No key held at power-on is documented, and none was found in the 1.20 code.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **MPC2000**: replace the OS files on the boot disk; nothing is written to the unit | reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)); inferred |
| U2 | **MPC2000XL**: put the OS on a floppy or SCSI disk, SHIFT + LOAD, choose `MPC2KXL.EXE` or `MPC2KXL.SYS`, DO IT (F6) twice; the flash is written and the unit asks to be restarted | documented (XL manual) |
| U3 | **MPC2000XL**: the flash is a boot-block part, so the boot area can survive a failed write (inferred, from X3 and the part) | inferred |
| U4 | **MPC2000XL 1.20's flash writer**: the OS loads the update file (its loader names `MPC2KXL.BIN`) and writes the flash itself, switching the programming voltage. Its messages cover a boot-ROM check, boot block erase, a completed boot write, and errors for a missing boot ROM, erase, write, programming voltage and command. Whether an ordinary update rewrites the boot block was not traced | code |

## Ghidra quick start

| ID | Row | What to do |
|---|---|---|
| J1 | Image | MPC2000XL OS 1.20, one 524,288-byte file ([sources.md R1](https://wiki.jamtronix.com/mpc2000/sources/index.md#R1)); load it as it is: unlike the [MPC3000](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#ghidra-quick-start) there are no two halves to interleave (code) |
| J2 | Language | `x86:LE:16:Real Mode`, built into Ghidra; the V53 runs 8086 code (code) |
| J3 | Memory blocks | the image at `8000:0000` (physical `0x80000`–`0xFFFFF`; [A2](https://wiki.jamtronix.com/mpc2000/hardware/index.md#A2)); RAM below it from `0x000000`, and the XL's further RAM blocks above 1 MB ([A4](https://wiki.jamtronix.com/mpc2000/hardware/index.md#A4)), reached through the V53's extended addressing (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| J4 | Entry points | reset `0xFFFF0`, a far jump to `0xFC400` ([B5](#B5)) (code) |
| J5 | Where to start | the MIDI serial routine `0xFC84A` (more at `0xFC8B6` and `0xFC96C`), which works on I/O `0x182`; the Universal SysEx branch `0xBD7C0`; both in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mpc2000/ghidra-labels.csv) (code) |
| J6 | Traps | the reset vector's segment is `FC00`: starting at `0xF0000` is wrong. By [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator) the boot code copies the OS into RAM and sets the V53's paging (reported), so the flat load gives flash addresses, not where all code runs. I/O ports are in the x86 I/O space and left out of the labels. The panel's µPD78C10 has its own 32 KB image, not covered (code) |

## Open questions

| ID | Question |
|---|---|
| Q5 | Which keys open the XL 1.20 test menu (B6), and whether it is the B2 test mode by another name |
| Q6 | Whether an ordinary OS update rewrites the boot block (U4), and how the 1.20 loader checks the file |
| Q7 | The Classic's 32 KB boot ROM (V1): not obtained here, not read |
| Q8 | How the XL versions 1.07 to 1.14 differ from 1.20 in the code |
| Q1 | What the XL does at power-on when its flash OS fails the checksum |
| Q4 | Where the Classic's boot ROM looks for the OS, and in what order |
| Q2 | The Classic's OS versions before 1.72, and whether 1.72 was the last |
| Q3 | Whether the test mode differs on the XL |
