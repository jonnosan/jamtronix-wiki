# Emulator III: boot and firmware

## Firmware images

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Boot PROMs | two 27128s at IC3 and IC4, 16 K × 16: the bootstrap, lookup tables and National's dbmon monitor; E-mu parts IP380A and IP381A (high and low bytes) | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)); reported (part numbers: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| V2 | Scanner | mask ROM IM368 inside the R6500/11; not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| V3 | Operating system | on the hard disk, or a floppy; on an EMU3 disk it is a system file ([file-formats.md](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md#formats)) | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349); [emu3fs](https://github.com/dagargo/emu3fs)) |
| V4 | EIII versions | 1.01 (the first, with a hard-disk filesystem bug); 1.13 of 17 March 1988; 1.21 of 15 June 1988; 2.4, the first with SCSI bus arbitration (needed when a computer shares the bus) | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), software update notes; 2.4: [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| V5 | EIIIX versions | 2.03 (interim, first with Akai import) and 2.1 (free upgrade, by October 1994) | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |
| V6 | OS 2.42 | an EIII version an emulator boots, unmodified, from a hard-disk image, with the boot ROMs from IC3 and IC4 | reported ([parguinsys/Emulated-3](https://github.com/parguinsys/Emulated-3), [challanger2000/125A-Emulator-III-Windows-VST3](https://github.com/challanger2000/125A-Emulator-III-Windows-VST3)) |

MAME's source gives the boot PROMs' CRC and SHA-1 for checking a copy; no image is linked here.

## Interesting strings

From boot ROM 2.0, the two chips joined ([R3](https://wiki.jamtronix.com/emulator-iii/sources/index.md#R3)); curated, not every string. Addresses are offsets in
the joined image, which are also the CPU's addresses (the ROM sits at 0, [memory map A1](https://wiki.jamtronix.com/emulator-iii/hardware/index.md#A1)). The
floppy messages are 20-character fields, one display line each (inferred); the monitor's RAM-test menu is a block of
8-character fields.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0F00 | version, credit, date | EMULATOR; 1988 E-mu Systems; Firmware: v2.00 | the boot banner ([X2](#X2)) |
| W2 | 0x0F8C | loader | Checking Floppy..., Checking SCSI ..., Booting from Floppy, Booting from SCSI | the boot's search for a system disk ([X2](#X2)) |
| W3 | 0x11B7 | errors | Insert Unlocked FD!, Insert a Floppy Disk, Floppy Not Formatted, Floppy Seek Error!, FD Data Lost Error!, Floppy Disk Failure!, FD Data CRC Error!, FD Data Save Error! | the floppy errors ([X2](#X2)) |
| W4 | 0x1F9A | debug | EMX Monitor | the debug monitor's banner, reached with the Debug/Extender board's NMI button ([E1](#E1), [X3](#X3)) |
| W5 | 0x06FB | debug | bqvmtafdlpcrwxisg | its one-letter commands, as one string ([X3](#X3)) |
| W6 | 0x0B1B, 0x0BFC | test mode | ram begins:, ram ends:, test ends:; parity, addr ->, addr <-, doubles, e. words, e. bytes | its RAM test: the range, then the test kinds ([X3](#X3)) |
| W7 | 0x0E06 | test mode | Failure(=addr=xor=test=mem) | the RAM test's failure line ([X3](#X3)) |
| W8 | 0x0E87 | debug | NVI NMI ABT FPU ILL SVC DVZ FLG BPT TRC UND | the NS32000 trap names the monitor reports ([X3](#X3)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the boot PROMs start the NS32016; the OS loads into 128 KB of DRAM and brings in further modules from disk as needed | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| B2 | running from the hard disk, module changes are almost instant | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| B3 | the analogue trims are read from the hard disk with the OS | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| B4 | if the hard disk will not boot, the OS can be booted from floppy and copied back to the hard disk; reformatting is the last resort | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), troubleshooting; [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual), troubleshooting) |

### A monitor in the boot ROM

E-mu documents it ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), "The Debug/Extender Board"): the boot PROMs hold **dbmon**, National Semiconductor's monitor for
Series 32000 boards. It is reached with E-mu's Debug/Extender board, a card-cage extender with two buttons:

| ID | Item | Tag |
|---|---|---|
| E1 | **NMI** stops whatever runs and enters dbmon, which shows `NMI` and a `*` prompt; RESET restarts the unit | documented |
| E2 | the board's serial parts (6850 ACIA, 1489, clock) are not fitted by E-mu: a service centre stuffs them; a 16-pin socket cable to a DB-25 goes to the terminal | documented |
| E3 | terminal: 9600 baud, full duplex, hardware handshake; the text says even parity, its Radio Shack Model 100 settings say none | documented |
| E4 | E-mu's examples: `T2 addr count` memory test, `F start stop byte` fill, `CMB addr=byte` and `CMW addr=word` change memory (`CMW DB0000=FFFF` lights every LED), `D addr count` display | documented |
| E5 | dbmon's own reference, bound into the manual: print and change registers and memory (`p…`, `c…`), MMU registers, `x` set configuration, move, fill, dump and load (with checksums), a binary image loader, single step and go, checksum, RAM probe and memory tests; numbers in hex | documented |
| E6 | the [hardware.md](https://wiki.jamtronix.com/emulator-iii/hardware/index.md#memory-map) memory map is E-mu's table for use from this monitor | documented |

From the boot ROM 2.0 image (each row's tag says how it was read):

| ID | Item | Tag |
|---|---|---|
| X1 | reset: sets the module and static-base registers, waits, sets the configuration, puts the stack at `0x1A000`, loads the interrupt base, then boots | code |
| X2 | the banner "EMULATOR", 1988, firmware v2.00; boots from floppy or SCSI, with floppy error texts | strings |
| X3 | "EMX Monitor", with one-letter commands: `b` boots, `p` and `c` show or change a register or memory, `d` dumps, `f` fills, `m` moves, `v` checksums, `l` and `i` load bytes, `x` reads and writes ports, `t` tests RAM, `a` lists the registers, `s` steps, `g` runs; `q`, `r` and `w` do nothing. It names the NS32000 registers and traps, and its RAM test reports address, XOR, test and memory values on a failure | code |
| X5 | the monitor is entered by any CPU trap: an NMI, a breakpoint, a single step, an illegal instruction or a fault; no key at power-on was found in this ROM | code |
| X4 | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) maps the debug board's 6850 at `0xEF0001`–`0xEF0007`; the monitor talks over it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)); documented (the board: [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |

The "EMX Monitor" name and the one-letter commands are dbmon's (inferred, from the match). The
[Emax II](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md)'s boot ROM has the same monitor under another name.

No key held at power-on is documented. The hidden mode is reached from the running OS:

| ID | Do | Result | Tag |
|---|---|---|---|
| D1 | Master, then Special (8), then **8**, which the menu does not list (from software 1.21): E-mu's rule is one past the last listed choice | asks for a code, "Enter Magic Code" | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics); [memory upgrade manual](https://archive.org/details/eiii-memory-upgrade); [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| D2 | enter **1-3-5-8** | the Diagnostics submodule: nine pages, chosen with the data slider or keypad | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| D3 | 1 Panel/Keyboard Test | all LCD pixels on; each button shows its name and toggles its LED; keys show note on, off and velocity | documented |
| D4 | 2 Sound RAM Test | finds the RAM size, then tests address and data lines and combs the whole RAM; reboot afterwards, as memory is left with test data | documented |
| D5 | 3 Serial Test | loop-back of MIDI through the SCC, and of RS-422 with a plug joining pins 4–8 and 5–9; SMPTE has no automatic test | documented |
| D6 | 4 Freq. Response Test | with mono mix out patched to the right sample input: measures every channel at 32 Hz, 1 kHz and 16 kHz, flags bad and dead ones | documented |
| D7 | 5 Analog Trims | manual and automatic trims of volume, cutoff and resonance for each channel, saved with the OS | documented |
| D8 | 6 ADC Trims | guides the input converter's offset, slope and second-harmonic trimmers | documented |
| D9 | 7 Sample Gain Check | calibrated left and right input meters | documented |
| D10 | 8 Disk Diagnostics | hard-disk read, read and reassign, **write/read/reassign (erases the drive)**, error correction state, last SCSI sense data, defect list; floppy read and **write/verify (overwrites the floppy)** | documented |
| D11 | 9 Disable Channels | silences chosen channels (also offered to users in Master, Special) | documented |

D3 to D11: documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)). A public copy is also at [synthmania.com](https://synthmania.com/wp-content/uploads/2020/06/EmulatorIII_Diagnostics.pdf).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | a new OS comes on floppy and is loaded onto the hard disk | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U2 | Disk Utilities 4 saves the OS, with the trims, from the hard disk to a floppy: E-mu advises a copy as backup against a disk failure | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U3 | loading the OS from floppy onto a disk that already has an OS keeps the disk's trims; onto a disk without one it brings the floppy's trims. So to restore trims, erase the OS on the disk first | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U4 | switching off during a continuous hard-disk test leaves the drive's error correction off | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U5 | the boot PROMs are changed as chips; E-mu's change-order checklist names the boot PROMs (IC3, IC4), the CS PAL (IC27) and the serial PAL (IC32) to check, and change order 1131 fixes a MIDI crash (a chip select not qualified by read/write) | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| U6 | E-mu's steps for 1.21: do not Erase Software; Copy Software from floppy to hard disk, reboot, then copy the software and system back to a floppy, which then holds the unit's trims and becomes its master system disk | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| U7 | units made in December 1987 or January 1988 may not take 1.21 ("Drive Not Formatted" or "SCSI Hardware Error" after reboot): reformat, go back to 1.13 and have the hardware updated; on 8 MB units avoid Interactive Backup/Restore with 1.21 | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| U8 | EIIIX: Master/Globals 7 (Disk Utilities), 4 (Copy Software) copies a new OS from floppy to one hard disk; samples, presets and sequences are kept; Special 6 shows the version | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emulator-iii/ghidra-labels.csv) (30 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | boot 2.0, the two chips joined, 32,768 bytes ([R3](https://wiki.jamtronix.com/emulator-iii/sources/index.md#R3)) | code |
| J2 | Language | `NS32016:LE:32:default`, from the Ghidra-Rare module [AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016/blob/ghidra-rare/GHIDRA-RARE.md) | code |
| J3 | Memory blocks | the image at `0x000000`; program RAM `0x008000`–`0x027FFF` and the I/O ranges, uninitialised ([memory map](https://wiki.jamtronix.com/emulator-iii/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x000000`, on to `0x500`; the trap table `0x0EB8`, which leads through eleven stubs at `0x637`–`0x65F` | code |
| J5 | Where to start | the boot `0x118`; the monitor `0x725`, its letters `0x6FB` and jump offsets `0x6D3`; the handlers are in the labels file, one a letter | code |
| J6 | Traps | these addresses were read with MAME's disassembler; the labels file has not been loaded in Ghidra. The trap table holds a module number and an offset to add to that module's base, `0x500`, not addresses. The commands `q`, `r` and `w` do nothing in this build | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | The list of EIII versions after 1.21, and their dates |
| Q3 | Whether any EIII version after 2.4 exists, and the EIIIX's versions before 2.03 |
