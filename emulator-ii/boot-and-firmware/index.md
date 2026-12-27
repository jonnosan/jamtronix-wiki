# Emulator II: boot and firmware

## Firmware images

Two kinds: ROMs on the board that start the machine and run the panel, and the operating system on disk.

| ID | Item | Versions known | Tag |
|---|---|---|---|
| V1 | Main boot ROM, 8 KB (IC42) | 2.1 (an EII+ chip) and 2.3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| V2 | **Debug ROM** for the same socket | E-mu, 1986, part IP341, for the EII+; MAME lists it as the diagnostics choice in place of the boot ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| V3 | Scanner ROM, 8 KB (IC28) | 2.1 and 3.1 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| V4 | Operating system, on floppy or hard disk | 2.3, the last with a full E-mu manual (1985); 3.1 and 3.1 HD in late 1987. 3.1 needs a new scanner EPROM (3.0 in E-mu's notes, 3.1 in MAME's list), fitted by a service person | documented ([E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf): versions, scanner EPROM); reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| V5 | Boot ROM versions on a unit | under paper labels on the digital board; worth checking before adding a CD-ROM | reported ([synth-diy.org EII list archive](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11)) |

MAME's source gives each ROM's CRC and SHA-1 for checking a copy; no image is linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit starts with no sounds and no operating system; a disk must be booted before it plays | documented ([owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127)) |
| B2 | the operating system loads from disk, taking about 25 s; library disks carry it with the samples | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| B3 | modules not in memory load from the disk when chosen, so a system disk stays in the drive | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| B4 | EII+HD: the floppy drive is tested first; **with no floppy in drive 1 it boots from the hard disk**, with one it boots from the floppy | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| B5 | EII+HD: the hard disk tests itself for about 30 s, green light on, then shows its red ready light | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |

No key held at power-on is documented in the pages read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | a new operating system comes on disk; boot from it | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)): new functions arrive by software |
| U2 | EII+HD: Special 17 copies the hard-disk software; Special 18 backs the hard disk up | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| U3 | **Recovery** on the hard-disk model: boot from the hard-disk software floppy, which can also reformat the drive | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| U4 | the boot and scanner ROMs are changed as chips | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp): several versions); inferred (no loader) |
| U5 | E-mu's procedure for 3.1: boot the new disk, Special 14 (Copy Software) clears memory and writes the OS to each sound disk, to avoid an overlay load error from older disks; hard-disk units use Special 17 | documented ([E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the debug ROM tests, and whether it talks over a serial port |
| Q2 | What each operating system version added between 2.3 and 3.1 |
| Q3 | Which boot ROM a given OS or option (hard disk, CD-ROM) needs |
