# Akai samplers from the S612 to the Z8, side by side

Akai's rack samplers ran from a six-voice, one-sample 12-bit box with a Quick Disk drive (S612, 1985) to a
StrongARM-based 24-bit, 96 kHz machine with USB and FAT disks (Z4 and Z8, 2001). On the way the line used three CPU
families (Z80; NEC's x86-compatible V30, V50 and V53, and on the S5000 and S6000 probably x86 again, inferred; then
an ARM), moved its sound from discrete DMA
channels and DACs to custom voice chips, and moved its operating system from EPROM to disk, back to ROM, and finally
to flash. This page sets the models side by side, with a table for the MPCs, which share some of the same parts.

Each row comes from the model's own folder; follow the links for the evidence. **Nothing here was tried on a unit.** The S612, X7000/S700, S900 and S950 folders are now written from off-line
firmware reads (their ROMs disassembled); the rest are written from Akai's documents, reviews, MAME's drivers and
other people's tools. Tags: **documented** (Akai's own documents), **reported** (a review, MAME, a tool or a post),
**inferred**. See the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

| ID | Folder | Models | Year | Study level |
|---|---|---|---|---|
| A1 | [s612](https://wiki.jamtronix.com/s612/index.md) | S612, with the MD280 drive | 1985 | firmware read |
| A2 | [x7000](https://wiki.jamtronix.com/x7000/index.md) | X7000 (keyboard), S700 (rack) | 1986 | firmware read |
| A3 | [s900](https://wiki.jamtronix.com/s900/index.md) | S900 | 1986 | firmware read |
| A4 | [s950](https://wiki.jamtronix.com/s950/index.md) | S950 | 1988 | firmware read |
| A5 | [s1000](https://wiki.jamtronix.com/s1000/index.md) | S1000, S1000HD, S1000KB, S1000PB, S1100 | 1988 (S1100 1990) | documents only |
| A6 | [s01](https://wiki.jamtronix.com/s01/index.md) | S01 | 1992 | documents only |
| A7 | [s3000](https://wiki.jamtronix.com/s3000/index.md) | S2800, S3000, S3200 (built on the XL hardware, by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)), CD3000, CD3000i | 1993 | documents only |
| A8 | [s3000xl](https://wiki.jamtronix.com/s3000xl/index.md) | S2000, S3000XL, S3200XL, CD3000XL | 1995 | documents only |
| A9 | [s5000](https://wiki.jamtronix.com/s5000/index.md) | S5000, S6000 | 1998 | documents only |
| A10 | [z4](https://wiki.jamtronix.com/z4/index.md) | Z4, Z8 | 2001 | documents only |

Years are as each folder gives them, from reviews, MAME and Akai's dated documents (reported; documented where a
document is dated).

```mermaid
flowchart LR
  s612["S612<br/>Z80, 12-bit"] --> x7000["X7000 / S700<br/>Z80, 12-bit"] --> s900["S900<br/>V30, 12-bit"] --> s950["S950<br/>V30, 12-bit"]
  s950 --> s1000["S1000 / S1100<br/>V50, 16-bit, L6009"] --> s3000["S3000 family<br/>V53, L7A1045"] --> xl["S3000XL / S2000<br/>V53, L7A1045"]
  xl --> s5000["S5000 / S6000<br/>CPU not identified"] --> z4["Z4 / Z8<br/>StrongARM"]
  s01["S01<br/>budget, 16-bit"]
  s1000 -.->|"disks read"| s01
```

## The machines at a glance

| ID | Model | CPU | Converters, bits, rate | Voices | Sample memory | Tag |
|---|---|---|---|---|---|---|
| G1 | [S612](https://wiki.jamtronix.com/s612/hardware/index.md) | Z80, 4 MHz | 12-bit; 4, 8, 16 or 32 kHz, chosen by the key pressed before sampling | 6, all of one sample | 32 K 12-bit words, one bank | documented (sampling, voices); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp): CPU, memory) |
| G2 | [X7000, S700](https://wiki.jamtronix.com/x7000/hardware/index.md) | Z80, 4 MHz; the X7000 adds a µPD78C11 to scan its keys | 12-bit, 4 to 40 kHz; six 12-bit DACs | 6 | 3 banks of 64 K words, 8 with the ASK70 board | documented (sampling, voices); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| G3 | [S900](https://wiki.jamtronix.com/s900/hardware/index.md) | NEC V30, 8 MHz | 12-bit, 7.5 to 40 kHz; eight 12-bit DACs | 8 | 750 KB | documented (rate, memory); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp): CPU, DACs) |
| G4 | [S950](https://wiki.jamtronix.com/s950/hardware/index.md) | NEC V30, 8 MHz | 12-bit, 7.5 to 48 kHz; eight 12-bit DACs | 8 | 750 KB; 2.25 MB with two EXM006 boards | documented (rate, memory); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp): CPU, DACs) |
| G5 | [S1000, S1100](https://wiki.jamtronix.com/s1000/hardware/index.md) | NEC V50 (µPD70216); 16 MHz crystal, 20 MHz on the S1100 | 16-bit, 44.1 or 22.05 kHz, mono or stereo; Burr-Brown PCM56P DACs (S1100) | 16, on Akai's ITP-L6009 and FLR-L6009 | 2 MB, to 32 MB | documented (S1100 parts list and manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| G6 | [S01](https://wiki.jamtronix.com/s01/hardware/index.md) | not identified | 16-bit linear, a fixed 32 kHz, mono | 8 | 1 MB; 2 MB with the EXM01 | documented (16-bit, voices, memory); reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362): the rate) |
| G7 | [S3000 family](https://wiki.jamtronix.com/s3000/hardware/index.md) | NEC V53 (V53A), 32 MHz crystal | 16-bit, 44.1 or 22.05 kHz; 20-bit main DACs (18-bit on the S2800), 18-bit individual | 32, on the L7A1045 | 2 MB (8 MB on the S3200), to 32 MB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525), [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| G8 | [S3000XL, S2000](https://wiki.jamtronix.com/s3000xl/hardware/index.md) | NEC V53 (V53A), 32 MHz crystal (31.9488 MHz on the S2000) | 16-bit, 44.1 or 22.05 kHz (48 kHz offered) | 32, on the L7A1045 | 2 MB, to 32 MB in SIMMs; flash cards of 8 MB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| G9 | [S5000, S6000](https://wiki.jamtronix.com/s5000/hardware/index.md) | not identified; x86 family, as the OS was built with Watcom | 44.1 and 48 kHz; 18-bit A/D, 20-bit D/A | 64 or 128 | 8 MB, to 256 MB in SIMMs | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)); inferred (the CPU family) |
| G10 | [Z4, Z8](https://wiki.jamtronix.com/z4/hardware/index.md) | Intel StrongARM, part not stated | 16 or 24-bit, 44.1, 48 or 96 kHz; 24-bit converters | 64; 32 at 96 kHz | 16 MB, to 512 MB in DIMMs | documented (Z4/Z8 user guide); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8): the CPU) |

## Operating system, storage and remote control

| ID | Model | Where the OS lives | Storage | Disk format | SysEx and MIDI surface | SCSI | Tag |
|---|---|---|---|---|---|---|---|
| O1 | [S612](https://wiki.jamtronix.com/s612/boot-and-firmware/index.md) | one 8 KB EPROM; updates were chip swaps (1.0, 1.1) | 2.8" Quick Disk in the MD280 (one sample a side); a Commodore cassette on early units | its own Quick Disk format, unlike the S700's | notes, bend, wheel, sustain, four MIDI modes; the Akai `@ A B D E` command set read from the image (pre-SDS; `@` overwrites sample RAM) | no | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288)) |
| O2 | [X7000, S700](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md) | one 16 KB EPROM (X7000 1.2, 1.6; S700 1.6, 2.1) | built-in 2.8" Quick Disk, 128 KB over both sides | its own; reads S612 disks, not the other way | nine MIDI modes; the Akai `F0 47` command set (ops 01–0A) and full Sample Dump Standard read from the code; Akai says its sample dump is the S900's | no | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| O3 | [S900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md) | two 16 KB EPROMs (ROM 1.2a, 1.2c); ROM 1.2 boots a newer OS from floppy (disk OS 2.x, 4.0) | 3.5" DD floppy, 800 KB; hard disk through an interface option | Akai's own: 1 KB blocks, 64-entry directory, a block map; not a PC format | `F0 47 cc ff 40 …`: programs, samples, settings, catalogue; a pre-standard sample dump; **peek, poke and call** memory messages, read from the code | no; a hard-disk interface | documented (Akai's SysEx document); reported ([akaiutil](https://sourceforge.net/projects/akaiutil/), [SuperOS303](https://superos303.com/doc/s900)) |
| O4 | [S950](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md) | two 32 KB EPROMs (1.0a, 1.2a, 1.2b) | 3.5" floppy, DD 800 KB or HD 1.6 MB; hard disk or CD-ROM through the IB-105 or IB-109 | the S900's, plus an HD layout; reads S1000 disks with the extra bits dropped | the S900's messages, confirmed in the S950's own code, plus a poke/execute/peek memory interface read from the code (ops 0C/0D/0E), reachable over MIDI and the shared ACIA's RS-232 | the IB-109 board (ROM 1.2b) | documented; code (memory interface); reported ([akaiutil](https://sourceforge.net/projects/akaiutil/), [polynominal.com](https://polynominal.com/akai-s950)); inferred (model byte) |
| O5 | [S1000, S1100](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md) | two EPROMs (OS 2.00 to 4.40; S1100 to 4.30); a newer OS can load from floppy or hard disk | 3.5" DD or HD floppy; SCSI disks, magneto-optical, CD-ROM; DAT backups through the IB104 | Akai's own: 1 KB blocks, a 64-entry directory, an allocation table at `0x600`; partitions and volumes on hard disks | `F0 47 cc ff 48 …` (the exclusive channel after the maker byte): programs, keygroups, samples, deletes; the same messages **over SCSI** reported | IB103 card on the S1000; built into the S1100 | documented (Akai's notes, a transcription of Akai's SysEx document); reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai](https://github.com/HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai)) |
| O6 | [S01](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md) | not known; probably two EPROMs | 3.5" DD or HD floppy; numbered files, no names | its own; reads S1000 samples, and S900 floppies by one review and not by another | Sample Dump Standard, or its own SysEx (model `57`), never published | no | documented (chart, bulk dump); reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)); inferred (EPROMs) |
| O7 | [S3000 family](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md) | two 128 KB EPROMs (1.50, 2.0; CD3000i 1.60, 2.00) | 3.5" DD or HD floppy; SCSI disks, magneto-optical, CD-ROM; DAT through the IB-302D | the S1000 layout with a 512-entry directory and S3000 file types | model `48` again, with **byte-offset reads and writes of every header** and flags that hold back the screen update | an IB-301S card on the S2800 and S3000; standard on the S3200 and CD3000 | documented (Akai's SysEx document, through a transcription); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| O8 | [S3000XL, S2000](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md) | XL: a 512 KB ROM, OS 2.00; it also starts a disk OS found at SCSI ID 5. S2000: a 32 KB boot ROM loads the OS from floppy or hard disk | floppy, SCSI disks, CD-ROM, magneto-optical; FMX008 flash cards | as the S3000; also DOS floppies for MIDI files | model `48`, multi edition; byte 91 sets the mode, and some values crash the unit; the stock S2000 OS has **a SCSI remote front panel** | XL: built in, a 25-pin D; S2000: disputed between sources | documented (Akai's SysEx document, through a transcription); reported ([lentferj/s3ked](https://github.com/lentferj/s3ked), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS), [LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| O9 | [S5000, S6000](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md) | flash, a 1 MB image (last OS 2.14); a new OS from floppy at power-on, or over USB with ak.Sys | floppy, SCSI disks, removable drives, CD-ROM | PC FAT (FAT32 on hard disks); reads S1000, S3000, E-mu and Roland disks | `F0 47 5E …` (specification 2.10): key presses (a remote panel); a screen dump and level meters over USB | built in; USB board from OS 2.0 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| O10 | [Z4, Z8](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md) | flash, updated with ak.Sys over USB (to OS 1.45) | SCSI, USB and internal IDE disks, CD-ROM | DOS FAT16 and FAT32; reads S1000, S3000, S5000 and EIII media, and EIV CD-ROMs from 1.45 | `F0 47 5F …`: **key hold and release, wheel, Q-Link, a click at a screen position**, a front-panel lock-out; the screen read over USB | built in, beside USB | documented (user guide, Akai's notes); reported ([watzo/aksy](https://github.com/watzo/aksy)) |

### Hidden tests and service routes

| ID | Model | What | Tag |
|---|---|---|---|
| T1 | [S900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md) | a service engineer's memory monitor after a machine fault (reported); peek, poke and call over SysEx (read from the code) | code; reported ([SuperOS303](https://superos303.com/doc/s900)) |
| T2 | [S1100](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md) | after power-on, MARK/# with NAME, then +/<: CPU and wave memory tests, ADC trims; untried on an S1000 | documented (S1100 service manual) |
| T3 | [S3000](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md) | the same keys run a wave memory test | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| T4 | [S2000](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md) | PAGE UP held at power-on runs a wave memory test | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| T5 | [S5000](https://wiki.jamtronix.com/s5000/midi-documented/index.md) | a documented disk command (`10 01`) restarts the sampler on OS 2.14 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| T6 | [Z4, Z8](https://wiki.jamtronix.com/z4/menu-map/index.md) | a SysEx message locks the front panel until another unlocks it | documented (Akai's SysEx specification, through [watzo/aksy](https://github.com/watzo/aksy)) |

## Block-level differences

| ID | Stage | S612, S700 | S900, S950 | S1000 | S3000, S3000XL | S5000 | Z4, Z8 | Tag |
|---|---|---|---|---|---|---|---|---|
| B1 | Voice engine | DMA channels paced by timers read RAM straight to a DAC each | the same, with µPD71071 DMA and crossfade tables in ROM | custom chips: ITP-L6009 voices, FLR-L6009 filters and mixer | one custom chip, the L7A1045, with a delay line; the S3200 adds filter and effects chips | chip not named | Akai's own engine, not named | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sonicstate](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/)) |
| B2 | Filters | analogue filters whose cut-off a timer clocks | the same: MF6-50 switched-capacitor filters, nine on the S900 | digital, in the FLR-L6009 | digital, in the L7A1045 | digital | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| B3 | Effects | none | none | none; a DSP56001 on the S1100 | none as standard: the EB16 board or the S3200; the voice chip's delay line drives the stock effects (inferred) | the EB20 board | four processors; standard on the Z8, an option on the Z4 | documented (S1100, Z4/Z8 guide); reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)); inferred |
| B4 | Outputs | a mix and one voice (S612); a mix and the six voices on a 13-pin DIN (S700) | eight outputs, a stereo pair, a mix, and the voices on a 13-pin DIN (S900) | stereo, eight assignable, an effect send (S1100) | stereo and eight assignable (two on the S2800; on the S2000 only with the IB208P) | stereo and 8 individual (16 with the IBS508P); 16 on the S6000 | stereo; eight assignable with the IB-48P | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| B5 | Display | one digit and LEDs (S612); 16-character LCD (S700) | 2 × 40 characters | 240 × 64 graphics | 240 × 64 graphics; 16 × 2 characters on the S2000 | 320 × 240 | 248 × 60 | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### What each step added

| ID | Step | What changed |
|---|---|---|
| W1 | S612 to S700 | programs and up to 16 samples instead of one; the drive moved inside; S612 disks still load |
| W2 | S700 to S900 | a 16-bit x86-family CPU, eight voices, 3.5" floppies and the SysEx document that later models extend |
| W3 | S900 to S950 | 48 kHz, more memory, HD floppies, SCSI as an option; the S900's SysEx kept |
| W4 | S950 to S1000 | 16-bit sound on custom voice chips, a graphic display, SCSI, a new disk layout and model byte `48` |
| W5 | S1000 to S3000 | a V53 and one voice chip for 32 voices; the S1000's disks and SysEx kept and extended |
| W6 | S3000 to S3000XL | the OS in one large ROM (or loaded from disk on the S2000), SIMM memory, flash cards |
| W7 | S3000XL to S5000 | an OS in flash, PC FAT disks, USB, a new SysEx header (`5E`) with key presses |
| W8 | S5000 to Z4 | an ARM CPU, 24-bit and 96 kHz, IDE and USB disks; the remote panel grows a wheel, knobs and screen clicks |

## The MPCs beside them

The MPCs are sequencers with a sampler built in, and the later ones share the S3000 family's CPU and voice chip.

| ID | Model | Year | CPU | Sound | OS | Storage | Tag |
|---|---|---|---|---|---|---|---|
| P1 | [MPC60, MPC60-II](https://wiki.jamtronix.com/mpc60/index.md) | 1988, 1991 | Intel 80186 (Fujitsu MBL80186-10) and a µPD78C11 panel processor | L4003, 16 voices; 16-bit converters, samples kept as 12-bit words | four EPROMs (Akai to 2.14, Roger Linn Design 3.10); the stock OS runs a `.SYS` program from floppy at power-on | 3.5" DD floppy in its own 793 KB format; SCSI option | documented (manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |
| P2 | [MPC3000](https://wiki.jamtronix.com/mpc3000/index.md) | 1994 | NEC V53 (µPD70236), 16 MHz, and a µPD78C10 panel processor | L7A1045, 32 voices | two EPROMs (3.10 to 3.12); a third-party 3.50 | floppy (HD, or the MPC60's DD format); SCSI | documented (manuals); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| P3 | [MPC2000, MPC2000XL](https://wiki.jamtronix.com/mpc2000/index.md) | 1997, 1999 | NEC V53 and a µPD78C10 panel processor | L7A1045, 32 voices; 16-bit, 44.1 kHz | MPC2000: loaded from disk at every start. XL: 512 KB flash (to 1.20) | floppy; SCSI; the XL's ATA (Zip); FAT12 or FAT16 with 16.3 names | documented (XL manual, service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [izzyreal/akaifat](https://github.com/izzyreal/akaifat)) |

## Not known

| ID | Question |
|---|---|
| Q1 | The CPU and voice chips of the S01 and the S5000/S6000 |
| Q2 | Whether the S1000 has the S1100's hardware test, and whether the S3000XL has the S2000's SCSI front panel |
| Q3 | Whether a real S950 answers the poke, execute and peek messages found in its code (untried on a unit) |
| Q4 | How the S612's `@ A B D E` set and the X7000/S700 `F0 47` set, both read from the code, behave on a real unit (untried) |

## Sources

Each folder's sources page lists everything: [S612](https://wiki.jamtronix.com/s612/sources/index.md), [X7000](https://wiki.jamtronix.com/x7000/sources/index.md), [S900](https://wiki.jamtronix.com/s900/sources/index.md),
[S950](https://wiki.jamtronix.com/s950/sources/index.md), [S1000](https://wiki.jamtronix.com/s1000/sources/index.md), [S01](https://wiki.jamtronix.com/s01/sources/index.md), [S3000](https://wiki.jamtronix.com/s3000/sources/index.md),
[S3000XL](https://wiki.jamtronix.com/s3000xl/sources/index.md), [S5000](https://wiki.jamtronix.com/s5000/sources/index.md), [Z4](https://wiki.jamtronix.com/z4/sources/index.md), [MPC60](https://wiki.jamtronix.com/mpc60/sources/index.md),
[MPC3000](https://wiki.jamtronix.com/mpc3000/sources/index.md), [MPC2000](https://wiki.jamtronix.com/mpc2000/sources/index.md). This page leans most on Akai's manuals and SysEx documents,
[MAME's Akai drivers](https://github.com/mamedev/mame/tree/master/src/mame/akai),
[akaiutil](https://sourceforge.net/projects/akaiutil/), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS),
[lentferj/s3ked](https://github.com/lentferj/s3ked), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools) and
[watzo/aksy](https://github.com/watzo/aksy). Disk formats and the tools for them are on
[Sampler disk formats](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).
