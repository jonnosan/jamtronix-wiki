# E-mu Emulator IV and e64: boot and firmware

## Firmware images

The OS is kept in flash on the main board and runs from there; it arrives on a 1.44 MB floppy (documented: EIV manual). The boot
program is separate and is not replaced by an OS update on the later board ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images),
code); the same is assumed here [inferred]. No image was read for this page. E-mu later issued each OS as a DOS program that
writes the floppy (documented for EOS 4; see [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)).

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

## Open questions

| ID | Question |
|---|---|
| Q1 | How much OS flash an EIV or e64 board has as shipped (the schematic allows two sizes of part), and whether reaching 2 MB meant a board change |
| Q2 | The boot ROM versions of these boards, and whether they have the power-on keys of boot v2.0a |
| Q3 | The release dates of each version before 4.0 |
| Q4 | What the ".7" firmware in the update checklist is |
