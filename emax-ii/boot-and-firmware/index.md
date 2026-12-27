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

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit checks its drives for a few seconds | documented |
| B2 | a formatted floppy in the drive is always booted from | documented |
| B3 | otherwise the preferred SCSI drive (Master Special 6) is tried; with no disk, the display asks for one | documented |
| B4 | the OS is read into RAM; a hard disk boot shows the SCSI ID it is checking and booting from | documented |
| B5 | removable media can't be booted from | documented |

No key held at power-on is documented or reported.

### Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Diagnostics** | Master, 9 (Special), which lists 1 to 8; press 9, then the code 3629 | reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| K2 | Bird Run | Master 7: a joke page, an emu crossing the display | documented |

The diagnostics are a set of SCSI hard-disk, floppy, RAM and GRAM tests (reported: [Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)); their pages, and which of them write to a disk, are not described in the sources found. The first Emax's are a RAM test, a sound-RAM
test, an RS-422 loop-back, floppy write and verify tests, a panel test and filter trims (documented:
[E-mu, Emax Diagnostics and Trims, 1987](https://synth-diy.org/yg-archives2/raw/emax/files/33_EmaxDiagnostics.pdf)); the
Emax II's floppy and hard-disk tests may likewise write to the disk (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | boot from a disk with the new OS | documented |
| U2 | Master Special 1, Copy Software: clears memory, loads the OS from the source drive, then writes it to the drive chosen, floppy or hard disk. Samples, presets and sequences on the target disk are kept | documented |
| U3 | Master Special 8, Install Disk: installs new features from an E-mu kit disk, memory expansions above all | documented; reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| U4 | Recovery: nothing is written to a chip, so any good OS disk boots the unit (inferred) | inferred |

Memory upgrades need both the chips and the install disk; memory fitted without it is not used (reported: [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)). Where the setting is kept is not stated; the serial EEPROM is a likely place (inferred).

## Open questions

| ID | Question |
|---|---|
| Q1 | The diagnostics' pages, and whether the floppy and hard-disk tests overwrite the disk |
| Q2 | What the boot PROM does before the OS loads, and whether it has a test mode of its own, like the first Emax's LED tests |
| Q3 | What the install disk writes, and whether it is the EEPROM |
| Q4 | The OS versions between the first and 2.14, and their dates |
