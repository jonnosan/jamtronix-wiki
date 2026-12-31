# E-mu Emulator IV and e64: boot and firmware

## Firmware images

The OS is kept in flash on the main board and runs from there; it arrives on a 1.44 MB floppy (documented: EIV manual). E-mu later
issued each OS as a DOS program that writes the floppy (documented for EOS 4; see [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)).
One build was read for this page: **EOS 3.00b** (© 1997), from an image of its OS-update floppy, compared with the Classic EOS
4.62 read in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md) (sizes and SHA-256 in [sources.md](https://wiki.jamtronix.com/emulator-iv/sources/index.md#firmware-builds-read)).

**Where it lives** (3.00b):

| ID | Flash range | Contents | Tag |
|---|---|---|---|
| F1 | 0x0–0xFFFF | the boot block ("E-mu boot v2.0a" on the E6400 studied in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)). It is **not on the OS-update floppy**: the boot program does not depend on the OS version, and its self-tests, debug monitor and flash-update code could not be compared from this image. On the later board an OS update never rewrites it ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images), code); the same is assumed here | code; inferred (not rewritten) |
| F2 | 0x10000–0xFF400 | the 3.00b OS: 979,968 bytes (0xEF400), loaded by the boot program to flash 0x10000 | code |
| F3 | (size) | 3.00b ends below 0x100000, so it **fits 1 MB of flash**; 4.62 (0x10000–0x140000) needs 2 MB. This agrees with E-mu's checklist, which asks for 2 MB of OS flash from 3.2 ([U6](#U6)) | code; documented (U6) |

**The update-floppy format** is byte for byte the 4.62 layout ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)):

| ID | Offset | Field | 3.00b | Tag |
|---|---|---|---|---|
| M1 | 0x00 (LBA 0) | magic, big-endian | `0x12345678` | code |
| M2 | header | build name | `EOS v3.00b` | code |
| M3 | header | payload length N in 512-byte sectors | 1912 (0x778); the OS payload is the first (N + 2) × 512 bytes of the floppy, 979,968 bytes | code |
| M4 | header | checksum: 32-bit wrapping sum of N × 128 big-endian longs from offset 0x400 | `0x2DF72B2B`, which the computed sum matches | code |
| M5 | header | RAM buffer address | `0x00E00000` | code |
| M6 | 0x400 | the 68020 vector table, then code | uncompressed; CPU address = floppy offset + 0x10000 (the magic lands at 0x10000, the vectors at 0x10400) | code |
| M7 | unused sectors | fill byte | `0x55`, where 4.62's PC-made images have `0xF6`: so this floppy was likely written by an EOS unit rather than by E-mu's DOS writer | code (fill byte); inferred (who wrote the disk) |

**At reset** (3.00b, code): the vectors give a stack top of `0x00FFBFFE`, the same as 4.62, and a reset entry at `0x00034FD0` (4.62:
`0x0012E408`). The entry copies 0x6000 bytes of initialised data from flash 0xF9400, the end of the OS image (0xF9400 + 0x6000 =
0xFF400), to RAM 0xF00400. 4.62 copies 0x8000 bytes from 0x138000 to the **same** RAM address: the RAM-variable base and stack top
are unchanged, and only the source and size scale with the build.

**Hardware detection** (3.00b, code): the hardware-detect messages are all there: 64 and 128 Channel Card, Effects Installed, the
MIDI and Output option cards, Code and Sound Flash Not Found, and the "…mb of Sound Memory Installed." message.

**Versions named in the sources:**

| ID | Version | What the sources say | Tag |
|---|---|---|---|
| V1 | 1.10f | 17 filter types are credited to it in a review | reported ([Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| V2 | 1.4 | bug fixes: a bus-error crash, sample feed-through at power-up | documented (software history) |
| V3 | 2.0 | bug fixes: the data encoder, a slow SyQuest boot, CD-ROM loading (Emax CD-ROMs), a loop screen | documented |
| V4 | 2.1 | presets and samples from floppy, scrub wheel, Program Change on/off, **SMDI**, PC and Mac support, EIIIX compatibility, the SCSI ID list, bank sizes, controller 32 fix; faster SCSI; better Akai and Emax II import; Avoid Host on ID | documented |
| V5 | 2.12 | support for newer Motorola CPU chips on existing boards | documented |
| V6 | 2.50F | on an E4X Turbo under review in May 1997 | reported ([Sound On Sound, May 1997](https://www.soundonsound.com/reviews/emu-e4x)) |
| V7 | 2.5, 2.51 | named in E-mu's update checklist with 2.0 and 3.0: each needs ".7" firmware or newer | documented (update checklist) |
| V8 | 2.8 | a file named `EOS28CL.EXE` stood on E-mu's download server in August 2000, beside the 4.10 Classic writer | inferred from the file name ([Wayback Machine capture](http://web.archive.org/web/20000829141745/http://www.emu.com:80/download/EOS28CL.EXE)) |
| V9 | 3.00 | 17 filter types, assignment groups, Sonic Enhancer, export, velocity ranges, output boost, the Turbo card; NEC CD-ROMs, disks to 4 GB, Jaz drives; pitch bend to ±12; a 48-track sequencer, preset editing from a computer, sound ROM and flash sample memory (these two need free slots) | documented (software history); reported ([Sound On Sound, May 1997](https://www.soundonsound.com/reviews/emu-e4x)) |
| V10 | 3.2 | needs the Flash Prep disk to install, and 2 MB of OS flash with boot ROM 2.0h (1 MB on an E-Synth with boot 1.0h) | documented (update checklist) |
| V11 | 4.01, 4.10 and later | the Classic EOS 4: see [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md) | documented |

## Interesting strings

From EOS 3.00b ([R1](https://wiki.jamtronix.com/emulator-iv/sources/index.md#R1)); curated, not every string. Addresses are 3.00b CPU addresses (payload offset +
0x10000), as everywhere in this folder.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0D4DCE | version, credit | Emulator Operating System; SW version: %s; © 1997 E-mu Systems, Inc.; Scotts Valley, California, USA | the about page; its buttons Cancel, Config, Sounds, Credits are at 0x0D4C52 |
| W2 | 0x0D53DC | credit | SOFTWARE/DESIGN Bob Bliss, Rob Boyer; HARDWARE/DESIGN Dan Freeman; MECHANICAL/DESIGN Steve Thompson; VLSI Scott Fuller, Dave Rossum; ADDITIONAL SOFTWARE John Mirassou, Brian Clark, Kevin Monahan | the first groups of the Credits page; more groups and names follow |
| W3 | 0x0D4F7C | status | Channels: %d, Sample RAM: %dMb, CPU RAM: %dMb, CPU FLASH: %dMb, Effects: %s, Digital I/O: %s, MIDI option: %s, Output option: %s | the Config page: what is fitted |
| W4 | 0x023D26 | status | 128 Channel Card Installed, 64 Channel Card Installed, Effects Installed, MIDI Option Card Installed, Output Option Card Installed, %dmb of Sound Memory Installed. | the start-up hardware detection (see "Hardware detection" above) |
| W5 | 0x0434FA | updater | Flash Prog Timeout, Flash Program Error, Flash Protect Error, Flash Partition Err, Snd Flash Not Found, Code Flash Not Found, Flash not initted | the flash writer's errors, for code and sound flash |
| W6 | 0x0B545A | menu | Master Utils: Assignable Keys, Channel Volume, Test Tones, Recalibrate, Initialize EEprom | the Master utilities ([U4](#U4), [D7](#D7)) |
| W7 | 0x04341C | errors | Incorrect Password | a wrong password; which page asks for it in 3.00b is open ([Q5](#Q5)) |
| W8 | 0x0FABD0 | status | E-mu    ESi-32  Sampler | an ESi-32 name field, very likely for reading that sampler's disks (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | All front-panel LEDs come on; each goes out as its test passes: Master (CPU), Preset Manage (the 68901 MFP: MIDI, timer, UART), Preset Edit (LCD write and read) | documented (the Classic boot diagnostics, which name the EIV and e64) |
| B2 | The LCD shows the boot version; the floppy is probed for an OS disk; the OS is started from flash | documented |
| B3 | The OS checks the memory, the ASCII keyboard (it must be plugged in before power-on) and the SCSI drives | documented; reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html)) |
| B4 | The Auto Load bank, if one is set, is loaded | documented |

**Power-on keys**: none in the EIV manual. On the E6400's boot v2.0a, Disk held at power-on skips the SCSI mount and auto-load
and the cursor keys start a debug monitor ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#boot-sequence), code); whether the EIV's boot
ROMs do the same is not known.

**In-OS diagnostics in 3.00b**: none of 4.62's named Diagnostics strings are in the 3.00b image (Diagnostics, Tests, the
disk, panel, jack, serial, CPU, sound and effects-RAM tests, Memory Line Tests, the bit, address-line and data-line FAILED messages,
the "Diagnostics password:" prompt) [code]. 3.00b does carry a password-gated Utils area: its strings include "Master Utils",
"Test Tones", "TESTING/QUALITY" and an "Incorrect Password" prompt [code]. So whether 3.00b has a test or service page under other
wording, like the password-gated Tests page of the documents below, is open ([Q5](#Q5)); what was found is the difference between
the two string sets, not that the tests arrived later. The boot program's self-tests are in the boot block, which is not on the
update floppy ([F1](#F1)).

**Diagnostics** (documented: EIV manual and technical documents). Master, Utils, Tests asks for a password, which the EIV manual
replaces with a reversed-text joke and the technical documents give as `1358`. The tests:

| ID | Test | What it does | Tag |
|---|---|---|---|
| D1 | Panel | LCD pixels, every button, the encoder and the volume pot; resets the LCD contrast | documented |
| D2 | RAM | CPU RAM, then sound RAM, four passes each | documented |
| D3 | Jack detection | the submix jack switches | documented |
| D4 | Serial | sends `AA` then `55` out of MIDI Out and expects them back on MIDI In; an RS-232 test is for development units only | documented |
| D5 | AutoTest | E-mu's burn-in loop of CPU RAM, sound RAM, the SCSI disk and the floppy: **destroys the hard disk's data** | documented |
| D6 | Hard disk | select, read, **write (destroys data)**, defect list, last sense code, checksum | documented |
| D7 | Floppy, effects RAM, sound SIMM utilities, Initialize EEPROM | the last puts factory settings back | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Power off, insert the OS floppy, power on; the screen shows the floppy's version and asks to update the flash: Enter updates, Exit cancels | documented (EIV manual) |
| U2 | Samples and presets are not touched | documented |
| U3 | Backup: in the Disk module, Utilities, CopySys writes the installed OS to a floppy, offering to format it | documented |
| U4 | After any new version: initialise the EEPROM and recalibrate | documented (update checklist) |
| U5 | Board requirements before updating: on the EIV (AP413, AP437-01), PAL IP860a at U46 and IP749c at U47 and polyswitch fuses, and a 48 kHz digital rework on AP413; on the e64 (AP437-02, AP500-02) PALs chosen by CPU RAM speed (IP860a and IP749c for 20–55 ns parts, IP861a and IP805 for 70 ns) | documented (update checklist) |
| U6 | EOS 3.2 and later: install with Flash Prep; 2 MB of OS flash needed | documented |

## Ghidra quick start

For your own session on your own copy of EOS 3.00b ([R1](https://wiki.jamtronix.com/emulator-iv/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emulator-iv/ghidra-labels.csv) (10 routines, tables and RAM addresses, as CPU addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 3.00b OS payload ([R1](https://wiki.jamtronix.com/emulator-iv/sources/index.md#R1), 979,968 bytes): the first (N + 2) × 512 bytes of the 1.44 MB update-floppy image ([R3](https://wiki.jamtronix.com/emulator-iv/sources/index.md#R3)), N = 1912 being the sector count in its header ([M1](#M1)–[M4](#M4)). Uncompressed: no unpacking beyond the cut | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:MC68020`, compiler spec `default`, raw binary loader | code |
| J3 | Memory blocks | the payload at `0x10000` (CPU address = floppy offset + `0x10000`), so it ends at `0xFF400`; uninitialised blocks for the H-chip window `0x464000`, the SCSI data port `0x4A0000`, the K-chip `0x500000`, the expansion bus `0x540000`, the LCD controller `0x580000`, the MFP `0x5A0000`, the jack-detect latch `0x5E0000`, and RAM from the loader's buffer `0xE00000` up past the stack top `0xFFBFFE` ([A1](https://wiki.jamtronix.com/emulator-iv/hardware/index.md#A1)–[A11](https://wiki.jamtronix.com/emulator-iv/hardware/index.md#A11)); how far the RAM reaches is not read | code |
| J4 | Entry points | the 68020 vector table at `0x10400`: stack top `0xFFBFFE`, reset `0x34FD0`. The reset code copies 0x6000 bytes from `0xF9400` to RAM `0xF00400`: copy them into the RAM block yourself (or map that range of the file there) to give the variables their start values | code |
| J5 | Where to start | the top SysEx handler `0x3F810`; the remote-panel dispatcher `0x8F5D0` and panel handler `0x8F7EE`; the editor handler `0x90EA4` ([midi-undocumented.md](https://wiki.jamtronix.com/emulator-iv/midi-undocumented/index.md)); the hardware-detect messages lead to the start-up checks | code |
| J6 | Traps | the boot block (`0x0`–`0xFFFF`) is not on the floppy, so calls into it go nowhere; the first 1 KB at `0x10000` is the floppy header, not code; the G-chip, floppy controller and EMU8000 are reached only through base pointers, so they have no literal addresses to find ([A8](https://wiki.jamtronix.com/emulator-iv/hardware/index.md#A8)); 4.62 has the same layout at other addresses, so its labels ([e6400](https://wiki.jamtronix.com/e6400/index.md)) do not apply here unchanged | code; inferred (A8) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How much OS flash an EIV or e64 board has as shipped (the schematic allows two sizes of part), and whether reaching 2 MB meant a board change; 3.00b itself fits 1 MB ([F3](#F3)) |
| Q2 | The boot ROM versions of these boards, and whether they have the power-on keys of boot v2.0a; the 3.00-era boot block is not on the OS floppy, so comparing it needs a dump of flash 0x0–0xFFFF from a unit still on 3.00, or a boot ROM of that time |
| Q3 | The release dates of each version before 4.0 |
| Q4 | What the ".7" firmware in the update checklist is |
| Q5 | Whether 3.00b has a password-gated test or service page under wording other than 4.62's "Diagnostics": it holds none of 4.62's Diagnostics strings but carries "Master Utils", "Test Tones", "TESTING/QUALITY" and an "Incorrect Password" prompt, and the 1994 manual describes a password-gated Tests page under Master, Utils. A trace of the Utils dispatch, or a unit on 3.00, would settle it |
