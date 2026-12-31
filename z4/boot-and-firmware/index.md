# Akai Z4 and Z8: boot and firmware

## Firmware images

OS 1.45 was read off line for this folder: one image serves both models ([sources.md](https://wiki.jamtronix.com/z4/sources/index.md#firmware-builds-read)).
The OS lives in flash ROM and can be replaced (documented: user guide). The flash is a 4 MB Fujitsu MBM29DL322TE on the
CPU board the Z8 shares with the MPC4000; the same board runs either product's OS, whichever is in its flash
[documented: [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)].

| ID | Version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.0 | 2001–2002 | the version the user guide describes | documented |
| V2 | 1.10 | 2002 | the version reviewed; 1.11 was due with small fixes | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| V3 | 1.20 | not found | new features; projects saved with it don't load on 1.15 or earlier | documented (Akai's V1.20 addendum, copy at [manualmachine.com](https://manualmachine.com/akai/z4/27595352-120-addendum/), seen in an excerpt) |
| V4 | 1.45 | 30 Apr 2003 (the image's internal date) | reads Roland and E-mu EIV CD-ROMs; the newest version found; the build read here | documented (Akai's V1.45 notes, copy at [manualmachine.com](https://manualmachine.com/akaï/z48/14938686-information-manual), seen in an excerpt); code (the date) |

### The OS 1.45 image

| ID | Item | What the image shows | Tag |
|---|---|---|---|
| V5 | Format | a raw 32-bit little-endian ARM image, 4,194,304 bytes, loaded at `0x0`: offset 0 holds the eight ARM exception vectors, and the reset vector branches to `0x90`, where the code begins. No 7-bit packing, no XOR layer, no header shift | code |
| V6 | Header | the text `Z48 Operating System` at `0x20`–`0x33` (`z48` is the platform's internal name); a word at `0x40` (`0x000021D4`) whose meaning (length, version or checksum) was not pinned | code; inferred (the candidates) |
| V7 | Both models | one image carries `Z4 Sampler`, `Z8 Sampler` and `AKAI Z4/8 Sampler`; that it picks the model at run time is inferred, the mechanism not traced | code (the strings); inferred |
| V8 | Build | a debug build: its assertion messages (file, line and expression) are compiled in, and one source-file path survives as text | code |

### Flash layout

| ID | Range | Contents | Tag |
|---|---|---|---|
| L1 | `0x0`–`0x3E0000` | the OS: the in-image updater ([U5](#U5)) erases and writes only here, every erase and write checked to lie below `0x3E0000` | code |
| L2 | `0x3E0000`–`0x400000` | the top 128 KB, which the updater never touches: taken to hold the separate boot block and FlashLoader that the OS's messages name ([B6](#B6)) | code (never written); inferred (what is there) |

No third-party OS or patch for the Z4 or Z8 was found.

## Interesting strings

From OS 1.45 ([B1](https://wiki.jamtronix.com/z4/sources/index.md#B1)); curated, not every string. Addresses are CPU addresses at base `0x0`, the same as
file offsets ([J2](#J2)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x20 | version | Z48 Operating System | the image's own name, `z48` the platform's ([V6](#V6)) |
| W2 | 0x3C1C, 0x1C3670 | version | AKAI Professional M.I. Corp, AKAI Z4/8 Sampler, Z4 Sampler, Z8 Sampler | the maker and the model names one image carries ([V7](#V7)) |
| W3 | 0x3A1F | debug | %s:%u: failed assertion `%s', startup/main.c | the assertion format of the debug build and the one source path left as text ([V8](#V8)) |
| W4 | 0x3A68 | loader | Boot block error, Boot block exception, FlashLoader Invoked (%lx / %lx)!, Flash ROM failure: ROM code is invalid!, Please reload system via USB OSLoader., System Verification Failed (%lx / %lx)! | the start-up checks and the recovery path ([B5](#B5), [B6](#B6)) |
| W5 | 0x1B75E0 | updater | Z48 Operating System, MPC4000 Operating System, Validating the OS File, Do you want to upgrade the Flash to OS Version %s, Erasing Flash Memory %lu%%, Writing OS to Flash Memory %lu%% | the OS updater, which also names the MPC4000's OS: very likely code shared with that model (inferred) |
| W6 | 0x1B73F8 | errors | Fatal Error! "%s", Please pass this info to Akai support:, [FSR: %08lX, FAR: %08lX], Processor halt in abort | the crash screen, with the CPU's fault status and address |
| W7 | 0x19F2DC | debug | Debug - General, Debug Enable :, This is a place where we can display wee heap info1 … info4, MEM(FREE:TOTAL), Debug - Tasks | debug pages with placeholder text for heap figures; how they are reached: entry not found (inferred) |
| W8 | 0x19F4FC | test mode | Memory Test, Processing..., The memory is OK, Memory test failed | the Memory Test page ([T1](#T1), [menu-map S25](https://wiki.jamtronix.com/z4/menu-map/index.md#S25)) |
| W9 | 0x1C4BB4 | test mode | THIS IS A TEST PAGE, MsgBox, Sysex Param:, Invert Screen:, Copy OS to FLASH !!, Do not touch !!, You pressed YES, You pressed NO | the developer test page and the words beside it ([T2](#T2)) |
| W10 | 0x1FD4F0 | menu | TEST+WRITE, TEST ONLY | the CD writer's simulated-burn modes ([T3](#T3), [menu-map S27](https://wiki.jamtronix.com/z4/menu-map/index.md#S27)) |
| W11 | 0x19EEB0 | menu | OS Version =, akSys Name =, Sampler Name, … Memory Fitted =, Wave Memory Free = | the Utilities system pages ([midi-undocumented U5](https://wiki.jamtronix.com/z4/midi-undocumented/index.md#U5)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on the Startup page shows for a few seconds, then the unit is ready | documented |
| B2 | a Utilities setting decides whether default items are created at start-up | reported ([watzo/aksy](https://github.com/watzo/aksy), `07 07`) |
| B3 | the SA-1110 starts from static bank 0: the flash, or a ROM card in socket J7 if one is fitted, which the CPU board's logic then puts at 0 instead | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf); [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| B4 | the CPU loads the FPGA (IDE, DMA, MIDI) at start-up through its configuration pins | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): the FPGA's configuration lines from the CPU) |
| B5 | the start-up code near the bottom of the image runs two checks; if they fail it shows `Flash ROM failure: ROM code is invalid!` and `Please reload system via USB OSLoader.`, and if they pass it sets up and enters the OS | code |
| B6 | the image also carries `Boot block error`, `Boot block exception` and `FlashLoader Invoked`: a separate boot block and FlashLoader check the OS and recover it over USB | code (the messages); inferred (that they are separate from the OS) |

No key held at power-on was found in the user guide, in any other source read, or in the image's strings and test
functions; the boot code's key scan was not fully traced [code; inferred]. **A CPU-board test mode exists**: Akai's
[MPC4000 service manual, test mode](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html?page=9) runs the CPU board's test with the board fitted in a Z4/Z8 and sends the reader to the Z4/Z8 service manual (not
found) for its steps [documented]. The user-facing memory test is on the Utilities MEMORY page ([menu map](https://wiki.jamtronix.com/z4/menu-map/index.md#tasks)).

### Test surface in the image

| ID | What | How it is reached | Tag |
|---|---|---|---|
| T1 | a Memory Test page: a confirm-and-run dialog, then a pass or `Memory test failed` | a page action in the normal menus ([menu map](https://wiki.jamtronix.com/z4/menu-map/index.md#S25)), not a key held at power-on | code |
| T2 | a developer page, `THIS IS A TEST PAGE`: a scratch page with a message-box button and a few sample widgets | no menu leads to it; only selecting its page number would show it | code; inferred (that it is a leftover of development) |
| T3 | the CD writer's Mode settings `TEST+WRITE` and `TEST ONLY`, which simulate the burn (`Writing MEMORY to CD (TEST)`) | the CD page ([menu map](https://wiki.jamtronix.com/z4/menu-map/index.md#S27)) | code |
| T4 | no calibration page (the text `Calib` is in the image but nothing uses it), and no factory or service menu | — | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the OS is in flash and can be updated | documented |
| U2 | Akai's ak.Sys, over the rear USB port, works as an OS updater for the Z series and the S5000/S6000 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| U3 | Akai's service route is an "OS Loader" program of the **Boot Overwrite** type, run over USB: it installs a Z4/Z8 or MPC4000 OS on the shared CPU board, the boot block included | documented ([MPC4000 service manual, test mode](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html?page=9)); reported ([MPC-Forums thread quoting it](https://www.mpc-forums.com/viewtopic.php?p=1191959)) |
| U4 | An owner's account says Akai told another owner that rewriting the boot block needs a jig; the service manual names none | reported ([MPC-Forums thread quoting it](https://www.mpc-forums.com/viewtopic.php?p=1191959)) |
| U5 | **The updater inside the OS**: it validates the OS file (`Validating the OS File`, or `File version error`), asks `Do you want to upgrade the Flash to OS Version %s` (yes or no), then erases and writes the flash in `0x4000`-byte (16 KB) blocks, showing `Writing OS to Flash Memory %lu%%`; every erase and write is checked to lie below `0x3E0000`, so the boot block is left alone ([L1](#L1)) | code |

### Custom builds

| ID | Finding | Tag |
|---|---|---|
| C1 | feasible, not attempted: the whole validate-and-write path is in the OS, so an OS file that passes its validation would be written like any update, with the boot block and its USB OSLoader recovery left in place. The validation check (checksum or signature) was not solved | code; inferred |

## Ghidra quick start

For your own session on your own copy of OS 1.45 ([B1](https://wiki.jamtronix.com/z4/sources/index.md#B1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/z4/ghidra-labels.csv) (47 routines and tables), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 4,194,304-byte OS 1.45 image, loaded as it is; one image serves the Z4 and the Z8 | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:v4` (StrongARM SA-1110), raw binary loader, base `0x0` | code |
| J3 | Memory blocks | the OS fills flash `0x0`–`0x3E0000`; the top 128 KB, `0x3E0000`–`0x400000`, is the separate boot block and flash loader, which is not in the image. At run time add the SA-1110's fixed map: DRAM from `0xC0000000`, its registers from `0x80000000` | code |
| J4 | Entry points | the ARM exception vectors at `0x0`; reset branches to `0x90`; boot validation in low ROM at `0x2210` | code |
| J5 | Where to start | the MIDI and SysEx handler `0x109A1C` (Akai `F0 47`: `5F` goes to `0xC3AA4`, `5E` is handled at `0xC17C0`, replies built at `0xBEF2C`); the ak.Sys USB command dispatcher `0x10C134` with its descriptors at `0x10B740` and control handling at `0x10BEF8`; the OS updater `0x992A8` (erase `0x164EC`, write `0x169E8`); the Memory Test page `0x4C774` | code |
| J6 | Traps | a debug build, so assertion strings exist but no symbols: every function starts unnamed; the boot block is not in the file; the base is plain 0, with no offset to hunt; ak.Sys command arguments are 4-byte big-endian handles (`0x10CBFC`) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's validation check, and whether the OS can be loaded from a USB or SCSI disk at power-on |
| Q2 | What an ordinary OS Loader over USB writes, compared with the Boot Overwrite type |
| Q3 | The versions between 1.20 and 1.45, and their dates |
| Q4 | Whether production boards fit socket J7 (the ROM card), and where the SA-1110's JTAG pins go |
| Q5 | The meaning of the header word at `0x40`, from a second OS version compared with 1.45 |
| Q6 | Whether the boot code's key scan has a power-on combination into a factory or diagnostic mode |
