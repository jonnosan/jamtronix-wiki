# Yamaha A3000, A4000 and A5000: boot and firmware

## Firmware images

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | A3000, first version (1997) | ROM chips on the main board | reported ([Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| V2 | A3000 Version 2 (1998) | new chips: sold fitted in new units, and as an upgrade kit for owners (about £100 in the UK); software only, the hardware unchanged | reported ([Sound On Sound, September 1998](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| V3 | A4000/A5000 OS | flash; issued as files, `0475mst1.pgm` for the master CPU and, on the A5000, `0475slv1.pgm` for the second. The master file is the same, byte for byte, in the A4000 and A5000 downloads: one master OS for both models. The loader also takes and programs a third type, a boot or monitor file (`0475BOT1.PGM`); that such a file rewrites the boot block is inferred, and none is public | documented (the update path); code (the names, the shared file, the third type); inferred (what a boot file writes) |
| V4 | A4000/A5000 OS 1.50 | the last version found; its files are dated May 2001 and their header reads `V1.50`; the emulator's image reports `V1.50A` for both CPUs | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/what-current-os-for-a5000/), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (the header) |
| V6 | A4000/A5000 OS 1.07 | the last version issued as MIDI files as well as for disk ([the MIDI update files](https://wiki.jamtronix.com/a5000/file-formats/index.md#midi-update-file)) | documented (Yamaha's readme); code (the files) |
| V5 | A4000/A5000 boot block | flash below `0x040000`, with an 11-character version string that the OS prints at start-up | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |

### What the A4000/A5000 versions change

From the readme in Yamaha's 1.50 download (Japanese), restated.

| ID | Version | Change | Tag |
|---|---|---|---|
| W6 | 1.07 to 1.50 | sample import bugs fixed; a freeze when the internal IDE disk was used in the first 40 seconds after power-on fixed; small fixes | documented |
| W7 | earlier to 1.07 | more hard disk and CD-R drive models; the unit's hardware version shown; Volume Copy and WAV import fixes | documented |

### What A3000 Version 2 changes

| ID | Change | Tag |
|---|---|---|
| W1 | Easy Edit reworked over eight pages; knob reset values; input meters on the recording pages | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W2 | Program LFO synced to MIDI clock; effects to any output, digital included | reported (the same review, [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W3 | Loop Divide and Loop Remix; ten more filter types, 16 in all; arrange, move, copy, freeze, stereo to mono | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W4 | Safer saving, quick format, saves across several floppies, AIFF export; disks to 8 GB in partitions of 1 GB at most | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W5 | Roland sample import, better Akai import | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |

## Interesting strings

From the OS 1.50 master image, decoded ([R3](https://wiki.jamtronix.com/a5000/sources/index.md#R3)); curated, not every string. Addresses are the CPU's:
the decoded image loaded at `0x040000` ([J3](#J3)). Most text is zero-terminated; the effect names sit in 8-byte
fields (seven characters and a zero), and the test program's input and output names in 8-character fields with no
terminator.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0x1986B8 | credit | YAMAHA PROFESSIONAL SAMPLER, Copyright 1999 YAMAHA Corporation | the OS's own name and copyright line |
| X2 | 0x1A8D44, 0x1CE6DC | credit, date | MDU by ooshima (Last Released: Sep 13 2000); VDM by ooshima (Last Released: Nov 27 1999) | two modules signed by their programmer, with release dates; what MDU and VDM stand for is not known |
| X3 | 0x1AA32B, 0x1C95AC, 0x1C9DFC, 0x1CA57C, 0x1C9ED4 | version, date | DDM/DDS Version 0.33f Oct/13/1995; SPE Version 2.53a Oct/18/1995; AKA Version 0.03b Nov/06/1995; CDF Version 0.10d Nov/06/1995; EMU Version 2.00 Apr/06/1999 | version lines of internal libraries; most date from 1995, before the A4000/A5000, so very probably carried over from earlier Yamaha samplers (inferred) |
| X4 | 0x041718 | credit | Copyright 1993 Hitachi,Ltd., HI-SH7(HS0700ITCN1SM)V1.2 1996 | Hitachi's SH C compiler and its run-time library (inferred) |
| X5 | 0x197ADC | version | MST:V%.1s.%.3s SLV:V%.1s.%.3s  BOOT:%.11s | the boot log's first line: master, second-CPU and boot-block versions ([B6](#B6)) |
| X6 | 0x1A1B98 | updater | 0475MST1.PGM, 0475SLV1.PGM, 0475BOT1.PGM | the three OS file names LOAD OS takes: master, second CPU, boot ([V3](#V3)) |
| X7 | 0x1CA364 | updater | MONITOR OS FILE, SUB OS FILE, MAIN OS FILE, Load OK. Upgrade OS? | the OS file types and the question after loading one ([U3](#U3)); the monitor type is the third, boot or monitor file ([V3](#V3)) |
| X8 | 0x1A0EF0 | errors | OS Load ERROR!, OS will not be upgraded. | LOAD OS failing, and the answer NO ([U3](#U3)) |
| X9 | 0x1A8E94 | test mode, version | A5000 TEST PROGRAM V1.02, A4000 TEST PROGRAM V1.02 | the factory test program's title for each model ([midi-undocumented U2](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#U2)) |
| X10 | 0x1A8EDC | test mode | TEST MODE = MIDI, TEST MODE = MANUAL, NOW TESTING!! | the test program's two modes, as stored by the test-entry routine ([midi-undocumented U1](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#U1)) |
| X11 | 0x1A8DA8 | test mode | MLAN, L OUT, R OUT, IND1 OUT … IND6 OUT, L IN, R IN, IND1 IN … IND6 IN, MIDI OUT, MIDI IN | the inputs and outputs the test program checks (inferred); MLAN very probably the optional mLAN8E board, which has its own test message (inferred) |
| X12 | 0x1AFA38 | algorithms | Through Celeste Flanger X-Delay T-Flang Rot2Way Tremolo AutoPan … LPFiltr HPFiltr BPFiltr Chorus2 Isolatr | effect type names |

## Boot sequence

A4000/A5000, as the [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) project traced it in emulation.

| ID | Step | Tag |
|---|---|---|
| B1 | The OS copies its vector table to RAM, probes the board (SCSI chip, a jumper byte at `0xF80003`, an expansion probe) and sets flags | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B2 | Prints a boot log (`MST:V… SLV:V… BOOT:…`, then `init` lines and a SIMM check) to its debug console, which is silent unless the jumper byte's bit 3 is set | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B3 | On the A5000, waits for the second CPU through the dual-port RAM and reads its version | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B4 | Loads the settings from EEPROM; asks for a factory set if they are bad | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B5 | Mounts a floppy in the drive. An A3000 floppy in the drive at power-on is loaded by itself | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B6 | The boot log's first line, with the master, second-CPU and boot-block versions, is a format string at `0x197ADC` in the 1.50 master image | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | F1 + ASSIGNABLE (A4000/A5000) | factory reset: all memory and settings back to factory values; release when the confirmation shows | yes | documented |
| K2 | COMMAND/EXIT + ASSIGNABLE + AUDITION (A4000/A5000) | firmware update mode: the display shows FIRMWARE VERSION UP MODE and a loader in the boot block takes an OS sent as MIDI files to MIDI IN-A (`main.mid`, then `sub.mid` on the A5000), even when the installed OS is corrupt | the OS, when one is sent | documented (Yamaha's readme for the 1.07 MIDI update); reported ([Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)); the loader not read (it is in the boot block, which no OS file holds) |
| K3 | EDIT + REC + DISK (A4000/A5000) | the master CPU's LOAD OS mode | the OS, when one is loaded | documented (the readme in Yamaha's 1.50 download) |

K2 and K3 are not in the owner's manual; Yamaha's update readmes give them. No other key held at power-on is known. The factory test program is entered through a flag in EEPROM, which the Test Entry message very probably sets ([midi-undocumented.md](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#U1)).

## Firmware update

### A4000/A5000

| ID | Step | Tag |
|---|---|---|
| U1 | Put the OS file on a disk the sampler reads (floppy, hard disk or CD-ROM) | documented |
| U2 | DISK, then COMMAND/EXIT, then LOAD OS; choose the OS file type and the disk, then run it. Everything in memory is erased | documented |
| U3 | When the file has loaded, the unit asks whether to upgrade; NO leaves the OS as it was and asks for a restart | documented |
| U4 | YES writes the flash; wait until the F1–F6 lamps are all lit red, then switch off and on | documented |
| U7 | What the loader does (1.50): it reads the file's header and checks the `AOSF` tag and the CPU type (master, second CPU, or boot), decompresses the file block by block straight into flash from `0x040000`, and keeps an additive sum of the bytes and a count, which its last step writes into a record in flash (very probably for the boot block's own check at start-up; inferred). Nothing in the file is compared with them: the header holds no checksum, and no CRC or signature was found. The checks are the `AOSF` tag, the CPU type and sane load and end addresses. Routines in [the Ghidra quick start](#ghidra-quick-start) | code |
| U5 | Recovery from an interrupted write: not documented by Yamaha. An owner's write-up recovers a unit with a corrupt OS through the update mode ([K2](#K2)): the 1.07 update, the newest found as MIDI files, over MIDI IN-A, then 1.50 from floppy (reported: [Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)). A master or second-CPU file is written from `0x040000` up and never covers the boot block (code), so an interrupted disk update leaves the boot block and its MIDI loader as they were (inferred) | reported; code; inferred |

### A3000

| ID | Step | Tag |
|---|---|---|
| U6 | Replace the ROM chips with the Version 2 set; there is no flash and no loader | reported ([Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |

### Hardware options

| ID | Option | What it adds | Tag |
|---|---|---|---|
| O1 | AIEB1 I/O expansion board | S/PDIF optical and coaxial in and out, six more assignable outputs; fits all three models | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000)) |
| O2 | SIMMs | 72-pin, 70 ns or faster, 4–32 MB each, in pairs, 18 chips a module at most | documented |
| O3 | Internal drive | hard disk or ZIP in the bay | documented |
| O4 | Encoder replacement by a mouse | an owner's modification for failed knobs: an Arduino reads a PS/2 mouse in their place | reported ([jonyism/a4000-mouse](https://github.com/jonyism/a4000-mouse)) |

## Ghidra quick start

For your own session on your own copy of the 1.50 files ([R1, R2](https://wiki.jamtronix.com/a5000/sources/index.md#firmware-builds-read)). There are two
programs, one for each CPU, each with its labels file: [ghidra-labels-main.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/a5000/ghidra-labels-main.csv) (master) and
[ghidra-labels-sub.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/a5000/ghidra-labels-sub.csv) (the A5000's second CPU), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `0475mst1.pgm` (master) and `0475slv1.pgm` (second CPU) from Yamaha's 1.50 download. Each is compressed: decode it first ([the OS file](https://wiki.jamtronix.com/a5000/file-formats/index.md#os-update-file)). The decoded master is 1,664,000 bytes and the second CPU's 489,472 bytes, hashes in [sources.md](https://wiki.jamtronix.com/a5000/sources/index.md#firmware-builds-read); the [A-Series emulator](https://github.com/finny76/A5005-FB) has a decoder too | code |
| J2 | Language | Ghidra's built-in `SuperH:BE:32:SH-2`, raw binary loader | code |
| J3 | Memory blocks | the decoded image at `0x040000`. For the master, add uninitialised blocks for the I/O the labels name: dual-port RAM `0x400000`, SCSI `0x800000`, SPF `0x880000`, SMI `0x980000`, panel `0xA00000`, LEDs `0xB80000`, IDE `0xC80000`, SWP30B `0xD80000`, floppy `0xE00000`, LCD `0xE80000`, DIP byte `0xF80000` ([hardware.md](https://wiki.jamtronix.com/a5000/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the SH-2 vector table at `0x040000`, 256 four-byte addresses; reset (vectors 0 and 2) `0x0451B4` on the master, `0x043D98` on the second CPU | code |
| J5 | Where to start | master: LOAD OS `0x143962`, its header check `0x143810`, the byte sum `0x1437F0`, the DISK command dispatcher `0x142264`, the OS file types `0x140F14`; the test-entry routines `0x043A46` (read) and `0x043A82` (set), the test program's start `0x09733A`, its mode menu `0x0949A6` and loop `0x097CE0`; the system error handler `0x040D4C`. Second CPU: start from reset; it runs the second SWP30B and talks to the master through the dual-port RAM | code |
| J6 | Traps | the boot block (`0x000000`–`0x03FFFF`) is in neither file, so calls into it go nowhere; decode before loading; both CPUs are big-endian | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The A4000/A5000 versions before 1.07, and their dates |
| Q2 | Where Yamaha published the A4000/A5000 OS files, and whether a copy of that page survives |
| Q3 | Whether the Test Entry message is what sets the test-entry flag (the routine is found; the path from the message to it is not traced) |
| Q4 | The A3000's CPU and version numbering |
| Q5 | What reads the stored byte sum and count, and what it does when they disagree |
| Q7 | What the header word at `0x2C` holds |
| Q6 | The boot block's code, with the MIDI update loader: no public file holds it |
