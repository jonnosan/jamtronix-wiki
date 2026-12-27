# Akai S1000 family: boot and firmware

## Firmware images

The OS is in two EPROMs on the main board, and the same OS can also be loaded from a floppy or a hard disk (documented:
Akai UK's version 2.0 notes). No image was read for these pages. Akai issued version 2.00 as a free floppy that owners
could copy, or on chips for a fee (documented: version 2.0 notes); a copy from the maker's own site was not found.

| ID | Model | Version | Seen in | Tag |
|---|---|---|---|---|
| V1 | S1000 | before 2.00 | the 2.0 notes refer to the older versions and what changed | documented |
| V2 | S1000 | 2.00 (1989): timestretch, resampling, sample merge, loop tuning, S900 programs loaded, program change loads a disk volume, disks over 60 MB in partitions, sample data out over SCSI, DAT backup through the IB104 | Akai UK's version 2.0 notes | documented |
| V3 | S1000 | 2.21 | a two-chip set in [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), with "Oct 91" in its chip labels | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| V4 | S1000 | 4.30, 4.40 | [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp); 4.40 is its default and the version third-party OS patches start from ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced)) | reported |
| V5 | S1100 | 1.01 | the EPROM part names in the S1100 parts list | documented |
| V6 | S1100 | 2.02, 4.30; 1.36 for the S1100EX | [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) | reported |
| V7 | S1000, S1100 | an update to read S3000-series disks, announced in 1993 | [Sound On Sound, March 1993](https://www.muzines.co.uk/articles/raising-the-standard/10525) said it was planned within a year; which version it became is not stated | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| V8 | S1000PB, S1000HD | run the S1000 OS; the PB cannot use the sampling and sample-editing functions | the 2.0 notes | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | With an OS disk in the drive at power-on, the sampler loads that OS | documented (version 2.0 notes) |
| B2 | With an OS saved on the first volume of a hard disk, it loads at power-on | documented (version 2.0 notes) |
| B3 | With version 2.00 in ROM and a 2.00 floppy in the drive at power-on, the ROM wins; the disk OS can still be loaded afterwards from DISK mode, and then replaces the ROM's | documented (version 2.0 notes) |
| B4 | So the choice probably goes by version number: a disk OS newer than the ROM's starts, an equal one does not. A third-party delay OS reports itself as 4.99 so that it is the one chosen | inferred; the 4.99 reported ([HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)) |
| B5 | A disk OS can carry the owner's sampling defaults and the hard disk's SCSI ID: set them, then save the OS back to its disk. This is not possible with the OS in ROM | documented (version 2.0 notes) |
| B6 | No key held at power-on is documented in what was read here. The hardware test ([K1](#hidden-modes)) is entered after power-on | documented (S1100 service manual) |

### Hidden modes

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | after power-on, MARK/# and NAME together (every red LED lights), then +/< | **hardware test menu**: F1 CPU memory test, F2 wave memory test (about 35 seconds; a bank without a board shows that no card is fitted), F5 and F6 left and right ADC offset trims, F8 restarts. F3, F4 and F7 are not used | documented (S1100 service manual) |
| K2 | MARK/# and NAME together, then −/> | sets the default values, used before the DAC adjustment; whether it clears memory is not stated | documented (S1100 service manual) |
| K3 | the same keys on the S1000 | not described in anything read; the same panel and OS family make it likely | inferred |
| K4 | the same keys on later Akai samplers | the wave memory test is reached the same way on the S3000, S3000XL, CD3000i and CD3000XL | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **From floppy**: insert the OS disk and switch on; the OS runs from RAM until power-off. To keep a copy, DISK, save, choose OPERATING SYSTEM; this clears memory | documented (version 2.0 notes) |
| U2 | **To a hard disk**: save the OS to the first volume of the first disk; it loads at each power-on | documented (version 2.0 notes) |
| U3 | **In ROM**: replace the two OS EPROMs. Nothing writes to them, so a bad disk OS is cured by removing the disk | documented (2.0 notes: installing on chip); inferred (recovery) |
| U4 | **Third-party OS**: [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced) (Enhanced OS 6.x: MIDI control of cutoff, envelope depth, key tracking, sample start, glide, effect send) and [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay) (a tape-style delay). Both are made by patching the owner's own stock 4.40 disk OS and booted from a hard-disk image; neither ships Akai's code | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced), [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)) |
| U5 | Hardware upgrades: EXM005 and EXM008 memory, IB103 SCSI, IB104 AES/EBU, IB102 Atari/Supra hard-disk interface | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)); documented (S1100 options) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The rule the boot code uses to choose between ROM, floppy and hard disk, and whether it checks a checksum |
| Q2 | Whether the S1000 has the S1100's hardware test (K1) |
| Q3 | What changed in 2.21, 4.30 and 4.40, and when each came out |
| Q4 | Which version first reads S3000-series disks |
| Q5 | Whether the S1000KB has its own build |
