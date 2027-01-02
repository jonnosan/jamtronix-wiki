# Emax II: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Boot PROM | 16 KB in two EPROMs on the main board; MAME's set is labelled IP43A and IP43B | not known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| V2 | Operating system | on every Emax II floppy and hard disk; formatting a disk writes the OS the unit is running onto it | 2.14 is the last; no list of the versions before it found | documented ([Master](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf)); reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| V3 | Install disks | E-mu disks that enable new hardware, memory expansions above all | not known | documented; reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |

The OS on a floppy is kept apart from the bank data: [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)
copies it to and from a PC file (`.emx`) on its own (reported). Part of every formatted floppy is taken by the OS, which
is why a floppy holds about 0.5 MB of samples (reported: [Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)).

## Interesting strings

From the boot ROM, IP43A and IP43B joined ([R3](https://wiki.jamtronix.com/emax-ii/sources/index.md#R3)); curated, not every string. Addresses are offsets in
the joined image, which are also the CPU's addresses (the ROM sits at 0, [memory map A1](https://wiki.jamtronix.com/emax-ii/hardware/index.md#A1)). The
monitor's RAM-test menu is a block of 8-character fields.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0463 | credit | E-mu Systems Inc | the maker's name, shown with the loader's texts (inferred) |
| W2 | 0x0474, 0x0496 | loader | Checking Floppy, Loading Software | the floppy boot ([B1](#B1), [B2](#B2), [X1](#X1)) |
| W3 | 0x1CE9, 0x1E07 | loader | Checking SCSI, Boot from SCSI | the hard disk boot ([B3](#B3), [B4](#B4)) |
| W4 | 0x04A8 | errors | This is not / an EMAX II disk! | a disk that is not an Emax II disk is refused ([X1](#X1)) |
| W5 | 0x0588 | errors | Disk Error!, Timeout Error!, Read Error!, Disk Not / Formatted!, Seek Error!, Please / Insert Disk! | the floppy errors and the prompt for a disk ([X1](#X1), [B3](#B3)) |
| W6 | 0x15E1 | debug | GMX Monitor 0.0 | the debug monitor's banner; entered by a CPU trap ([X2](#X2), [X6](#X6)) |
| W7 | 0x0B5A | debug | huzybqvmtafdlpcrwxisg | its one-letter commands, as one string ([X2](#X2)) |
| W8 | 0x10C4, 0x101A | debug | CNL ADDR INCR VOL START LAST; CNL b-s a-s ltgi rtgi ftgi flg | the headings of its voice-channel dumps ([X3](#X3)) |
| W9 | 0x1259, 0x133A | test mode | ram begins:, ram ends:, test ends:; parity, addr ->, addr <-, doubles, e. words, e. bytes | its RAM test: the range, then the test kinds, by words or bytes, up or down ([X4](#X4)) |
| W10 | 0x1544 | test mode | Failure(=addr=xor=test=mem) | the RAM test's failure line ([X4](#X4)) |
| W11 | 0x15F3 | debug | NVI NMI ABT FPU ILL SVC DVZ FLG BPT TRC UND | the NS32000 trap names the monitor reports ([X5](#X5)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit checks its drives for a few seconds | documented |
| B2 | a formatted floppy in the drive is always booted from | documented |
| B3 | otherwise the preferred SCSI drive (Master Special 6) is tried; with no disk, the display asks for one | documented |
| B4 | the OS is read into RAM; a hard disk boot shows the SCSI ID it is checking and booting from | documented |
| B5 | removable media can't be booted from | documented |

### Power-on self-test

The boot PROM tests the hardware at every power-on, using the panel LEDs as a status display: the hardware lights them all
at reset, and each goes out when its part passes; a failure leaves its LED lit and the boot carries on (documented: [E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)).

| ID | LED | Goes out when | Tag |
|---|---|---|---|
| P1 | ENTER | the CPU runs its first instruction | documented |
| P2 | SEQUENCER | CPU RAM basically works (no RAM is used before this) | documented |
| P3 | TRANSPOSE | the analogue board's jack port is found | documented |
| P4 | DRIVE SELECT | custom chip LSI 2 can be written and read | documented |
| P5 | MASTER | LSI 1 can be written and read and sample memory is fitted (on a Turbo, the expansion board too) | documented |
| P6 | SAMPLE | the 8254 timer works | documented |
| P7 | DIGITAL PROC. | the MIDI/RS-422 UART works | documented |
| P8 | PRESET MAN | the panel scanner is present and initialised | documented |
| P9 | PRESET DEF. | the floppy controller seeks track 0 (chip and drive connected) | documented |
| P10 | DYNAMIC PROC. | the OS has booted | documented |

All LEDs lit means a dead CPU; the unit boots with the output board unplugged (documented).
No key held at power-on is documented or reported.

### A monitor in the boot ROM

The 16 KB boot ROM holds a debug monitor besides the loader (each row's tag says how it was read):

| ID | Item | Tag |
|---|---|---|
| X1 | loader texts: checking the floppy, loading, a refusal of a disk that is not an Emax II disk, disk errors | strings |
| X2 | "GMX Monitor 0.0", with one-letter commands: `b` boots, `p` and `c` show or change a register or memory, `d` dumps, `f` fills, `m` moves, `v` checksums, `l` and `i` load bytes, `x` reads and writes ports, `t` tests RAM, `a` lists the registers, `s` steps, `g` runs; `h` and `y` list the voice channels, `u` loads words into the sound registers at `0x8E8300` and `z` dumps those at `0x8E8400`; `q`, `r` and `w` were not traced to an action | code; inferred (that these are sound registers) |
| X6 | the monitor is entered by any CPU trap: an NMI, a breakpoint, a single step, an illegal instruction or a fault (the trap table `0x19D0`) | code |
| X3 | dumps of the voice channels' state (address, increment, volume, start, last; loop and trigger flags) | strings |
| X4 | a RAM test that reports address, XOR, test and memory values on a failure, by words or bytes, up or down | strings |
| X5 | NS32000 register and trap names (NMI, abort, FPU, illegal, divide by zero, breakpoint, trace…) | strings |

What raises a trap on a stock unit (a button, a jumper) was not found. The [Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md)'s
boot ROM 2.0 has the same monitor as "EMX Monitor", without the commands `h u z y`.

### Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Diagnostics** | Master, 9 (Special); press the number one past the last item listed (9), then the code 3629 (EMAX on a phone dial); tests 1–9 by keypad or slider and ENTER | documented ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| K2 | Bird Run | Master 7: a joke page, an emu crossing the display | documented |

The diagnostics, from E-mu's service document ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)):

| ID | Test | What it does | Tag |
|---|---|---|---|
| G1 | 1 Bank RAM | the NS32CG16's own RAM, which the diagnostics run from | documented |
| G2 | 2 GRAM | sound RAM, two write-and-read passes; a failure shows the data found, the data expected and the address (the chip number it also shows never worked) | documented |
| G3 | 3 RS-422 | writes `AA` and `55` through the RS-422 port and reads them back, with a loop-back plug (pins 4–8 and 5–9 joined); it also tests most of the MIDI circuit, which shares the UART | documented |
| G4 | 4 Write/Verify floppy | worst-case patterns in a butterfly seek pattern, counting hard and soft errors; **destroys the floppy's data**; runs until the disk is taken out | documented |
| G5 | 5 Verify floppy | the same read pass on a disk already written by G4 | documented |
| G6 | 6 Panel | each button toggles its LED or shows its value; ENTER twice leaves | documented |
| G7 | 7 Adjust Features | restores the options kept in the EEPROM (memory size, stereo sampling) after it is erased or damaged; E-mu gave the steps by phone | documented |
| G8 | 8 HD Diagnostics | select drive; read only; read and reassign bad blocks (error correction off); write/read/reassign (**destroys all data**, the drive must then be formatted); error correction on/off; last SCSI sense key, code and sector; the defect list in hex | documented |
| G9 | 9 Serial Number | meant to store the serial number in the EEPROM against theft; never implemented | documented |

The 1990 document's screen picture shows the Special menu as items 1 to 6 while its text says to press 9, one past the
last item; the same 1 to 6 picture appears on its nine-test diagnostics menu, so it is probably a generic illustration
rather than the real item count, which the operation manual gives as eight (inferred). The first Emax's diagnostics are
much the same set (documented: [E-mu, Emax Diagnostics and Trims, 1987](https://synth-diy.org/yg-archives2/raw/emax/files/33_EmaxDiagnostics.pdf)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | boot from a disk with the new OS | documented |
| U2 | Master Special 1, Copy Software: clears memory, loads the OS from the source drive, then writes it to the drive chosen, floppy or hard disk. Samples, presets and sequences on the target disk are kept | documented |
| U3 | Master Special 8, Install Disk: installs new features from an E-mu kit disk, memory expansions above all | documented; reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| U4 | Recovery: nothing is written to a chip, so any good OS disk boots the unit (inferred) | inferred |

Memory upgrades need both the chips and the install disk; memory fitted without it is not used (reported: [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)). The enabled memory size and stereo sampling are kept in the EEPROM, which the hidden Adjust Features test can rewrite (documented: [Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)).

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emax-ii/ghidra-labels.csv) (30 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two chips joined, even bytes first, 16,384 bytes ([R3](https://wiki.jamtronix.com/emax-ii/sources/index.md#R3)) | code |
| J2 | Language | `NS32016:LE:32:default`, from the Ghidra-Rare module [AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016/blob/ghidra-rare/GHIDRA-RARE.md) (the CPU is an NS32CG16) | code |
| J3 | Memory blocks | the image at `0x000000`; RAM `0x008000`–`0x01FFFF` and the I/O ranges, uninitialised ([memory map](https://wiki.jamtronix.com/emax-ii/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x000000`, on to `0xA0`; the trap table `0x19D0`, which leads through eleven stubs at `0xA8E`–`0xAB6` | code |
| J5 | Where to start | the monitor's dispatch `0xBB6`, its letters `0xB5A` and jump offsets `0xB2A`; the handlers are in the labels file, one a letter | code |
| J6 | Traps | these addresses were read with MAME's disassembler; the labels file has not been loaded in Ghidra. The trap table holds a module number and an offset to add to that module's base, `0xA0`, not addresses | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | What raises the trap that enters the monitor on a stock unit, and which port it talks over |
| Q3 | What exactly the install disk writes into the EEPROM, and what else the EEPROM holds |
| Q4 | The OS versions between the first and 2.14, and their dates |
