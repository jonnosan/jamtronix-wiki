# E-mu samplers from the Emulator to the Ultras, side by side

E-mu's samplers ran from the Emulator of 1981, a Z80 with 128 KB and 8-bit companded sound split across two halves of
the keyboard, to the Ultra models of 1999 and 2000, with a ColdFire CPU, 128 voices on custom chips and an OS that
can be sent over MIDI. Between them the line went through two National NS32000-family designs (Emax and Emulator III,
then Emax II), a budget branch (ESI) and Motorola's 68020 (Emulator IV, e64, E6400 and its siblings). The SP-12 and
SP-1200 drum machines, E-mu's other sampling line, are in a table of their own.

Each row comes from the model's own folder; follow the links for the evidence. **Nothing here but the [E6400](https://wiki.jamtronix.com/e6400/index.md) was tried on a unit.** The E6400 folder is the only one written from both a
firmware read and a unit; the Emulator I, Emulator II, Emulator III, Emax II, ESI and Emulator IV folders are written from off-line
firmware reads not yet tried on a unit; the rest are written from E-mu's documents, reviews, MAME's drivers and
other people's tools. Tags: **documented**
(E-mu's own documents), **reported** (a review, MAME, a tool or a post), **code** (read from a firmware image), **measured** (on a unit, the E6400's
folder only), **inferred**. See the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

| ID | Folder | Models | Year | Study level |
|---|---|---|---|---|
| E1 | [emulator](https://wiki.jamtronix.com/emulator/index.md) | Emulator (Emulator I) | 1981 | firmware read (boot ROM) |
| E2 | [emulator-ii](https://wiki.jamtronix.com/emulator-ii/index.md) | Emulator II, II+, II+HD | 1984 | firmware read |
| E3 | [emax](https://wiki.jamtronix.com/emax/index.md) | Emax, Emax HD, SE, SE HD, Emax Plus | 1986 | documents only |
| E4 | [emulator-iii](https://wiki.jamtronix.com/emulator-iii/index.md) | Emulator III, EIIIX, EIII XP | 1987–88 (EIIIX later) | firmware read |
| E5 | [emax-ii](https://wiki.jamtronix.com/emax-ii/index.md) | Emax II, Emax II Turbo | 1989 | firmware read |
| E6 | [esi](https://wiki.jamtronix.com/esi/index.md) | ESI-32, ESI-4000, ESI-2000 | 1994, 1997, about 2000 | firmware read |
| E7 | [emulator-iv](https://wiki.jamtronix.com/emulator-iv/index.md) | Emulator IV, e64 (and their OS before EOS 4) | 1994, 1995 | firmware read (EOS 3.00b) |
| E8 | [e6400](https://wiki.jamtronix.com/e6400/index.md) | E6400, E4XT, E4X, E-Synth Rack (Classic boards) | 1997 | tried on a unit |
| E9 | [eos-ultra](https://wiki.jamtronix.com/eos-ultra/index.md) | E4XT, E6400, E5000 and E-Synth Ultra; E4 Platinum | 1999–2000 | documents only |

Years are as each folder gives them, from reviews and E-mu's dated documents (reported; documented where a document is
dated).

```mermaid
flowchart LR
  e1["Emulator<br/>Z80, 8-bit"] --> e2["Emulator II<br/>2 × Z80A, 8-bit"] --> emax["Emax<br/>NS32008, 12-bit, E-chip"]
  emax --> e3["Emulator III<br/>NS32016, 16-bit"] --> e3x["EIIIX"]
  emax --> emax2["Emax II<br/>NS32CG16, 16-bit"] --> esi["ESI<br/>68000 family"]
  e3x --> esi
  e3 --> e4["Emulator IV, e64<br/>68020, G-chip"] --> e6400["E6400 Classic family<br/>68020, G-chip"] --> ultra["Ultras<br/>ColdFire, G-chip"]
```

The arrows follow the folders' own lineage notes: the EIIIX is described by one user as two Emax II engines with the
EIII OS, the ESI is reviewed as its successor, and EOS reads EIII and ESI banks (reported; code on the E6400).

## The machines at a glance

| ID | Model | CPU | Converters, bits, rate | Voices | Sample memory | Tag |
|---|---|---|---|---|---|---|
| G1 | [Emulator](https://wiki.jamtronix.com/emulator/hardware/index.md) | Z80, clock not stated | 8-bit companded; 30 kHz by one source, 27 kHz by another | 8, on two cards of four; each half of the keyboard holds one sound | 128 KB | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784), [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator)) |
| G2 | [Emulator II](https://wiki.jamtronix.com/emulator-ii/hardware/index.md) | 2 × Z80A, 4 MHz (main and panel) | 8-bit companded, an apparent 14 bits; 27,777 Hz | 8 | 512 KB; 1 MB on the EII+ | documented (EII service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp), [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| G3 | [Emax](https://wiki.jamtronix.com/emax/hardware/index.md) | NS32008, 8 MHz, with an NS32201 | 12-bit, stored compressed about 2 to 1; six rates, 10 to 42 kHz, 27.778 kHz the default; one multiplexed 6012 DAC | 8, on the E-chip | 512 KB | documented (service manual, owner's manual); reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| G4 | [Emulator III](https://wiki.jamtronix.com/emulator-iii/hardware/index.md) | NS32016, 10 MHz, with an NS32201 timing unit and an NS32081 FPU | 16-bit linear, 33.333 or 44.053 kHz from 1.21 (33.1 or 44.1 before), mono or stereo | 16, with CEM3387 analogue filters; the EIIIX 32, all digital | 4 or 8 MB; EIIIX 8 MB, 32 MB on the Turbo | documented (EIII technical manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp), [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349), [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| G5 | [Emax II](https://wiki.jamtronix.com/emax-ii/hardware/index.md) | NS32CG16, 10 MHz | 16-bit in, 18-bit out; 20 to 39.0625 kHz | 16 | 1 to 8 MB | documented (operation manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| G6 | [ESI](https://wiki.jamtronix.com/esi/hardware/index.md) | 68000 family, by its vector table (code); the part not identified | 16-bit in, 18-bit out; 44.1 or 22.05 kHz | ESI-32: 32 mono or 16 stereo; ESI-4000, 2000: 64 or 32 | ESI-32: 2 to 32 MB; the others to 128 MB | documented (manual, brochure); reported ([Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)) |
| G7 | [Emulator IV, e64](https://wiki.jamtronix.com/emulator-iv/hardware/index.md) | 68C020, 25 MHz | 16-bit sigma-delta ADC, eight 18-bit DACs; 22.05 to 48 kHz | EIV 128, e64 64, on G-chips | EIV 8 to 128 MB; e64 to 64 MB | documented (EIV manual, E-mu's technical documents) |
| G8 | [E6400 Classic family](https://wiki.jamtronix.com/e6400/hardware/index.md) | 68C020, 25 MHz, no FPU | 16-bit sigma-delta ADC, eight 18-bit AD1860 DACs | 64 a G-chip; 128 with a second | 4 to 128 MB in four SIMMs | documented (parts list, schematic); code; measured 11 Dec 2026 (memory, in the [E6400 folder](https://wiki.jamtronix.com/e6400/hardware/index.md)) |
| G9 | [Ultras](https://wiki.jamtronix.com/eos-ultra/hardware/index.md) | ColdFire 5206 (an MCF5206e, read from the code) | 20-bit converters (CS4329 DACs, CS5335 ADC) | 64; 128 with option 6860, standard on the E4XT Ultra | to 128 MB in two SIMMs | documented (parts list); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta), [Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |

## Operating system, storage and remote control

| ID | Model | Where the OS lives | Storage | Disk format | SysEx and MIDI surface | SCSI and computer port | Tag |
|---|---|---|---|---|---|---|---|
| O1 | [Emulator](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md) | loaded into RAM, probably from the disk | 5.25" floppy: two sounds, upper and lower | its own track format, decoded by the Software Preservation Society | no MIDI as built (retrofits reported); CV and gate | none; RS-232 | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784), [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)); inferred (the OS source) |
| O2 | [Emulator II](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md) | an 8 KB boot ROM; the OS (to 3.1, late 1987) loads from floppy or the EII+HD's hard disk | 5.25" DS/DD floppy; an internal hard disk on the EII+HD | its own; library and performance disks | channel, modes, program change, local control; no SysEx document found | a computer port: RS-232 in E-mu's 1985 service manual (used by the debug ROM), RS-422 on most units; the CD-ROM link is disputed | documented (EII+ owner's manual, EII service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| O3 | [Emax](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md) | a 4 KB boot EPROM loads the OS from every sound floppy into 64 KB, in overlays | 3.5" DS/DD floppy; a 20 MB hard disk (HD); CD-ROM from the SE | 800 KB, 80 × 2 × 10 sectors of 512 bytes, shared with the Emax II | [E-mu's SysEx](https://wiki.jamtronix.com/emax/midi-documented/index.md#sysex) `F0 18 02 …`: parameters, presets, samples, machine status, bank load, erase; no key press | RS-422, 500 kbaud; SCSI on the Emax Plus or retrofitted | documented (service manual, E-mu's 1986 SysEx document); reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)) |
| O4 | [Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) | 32 KB of boot PROMs; the OS (1.21 in 1988; EIIIX 2.1) loads from the hard disk or floppy, with the trims | an internal 40 MB hard disk, SCSI disks, CD-ROM; 3.5" floppy, 800 KB | the **EMU3** filesystem: 512-byte blocks, one folder of 100 banks; banks start `EMULATOR THREE ` | E-mu's charts: EIII SysEx marked for October 1988, no list found; the EIIIX's 1992 chart says none, though its Mac librarian is said to control every function over MIDI; hard-disk banks load by two program changes | NCR5380 SCSI; RS-422 computer port, sharing the SCC with MIDI | documented (diagnostics manual, technical manual, EIIIX reference manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp), [dagargo/emu3fs](https://github.com/dagargo/emu3fs), [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| O5 | [Emax II](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md) | a 16 KB boot PROM loads the OS (to 2.14) from floppy or SCSI disk at every start | 3.5" DD floppy; SCSI hard disks (internal on the Turbo) and CD-ROM | the Emax's floppy format; 100 bank slots on a hard disk | `F0 18 02 …`, as for the Emax, reported from an editor and by an owner; no whole-preset dump; the Emax II's own document not found | SCSI; RS-422 | documented (operation manual); reported ([CTRLR panel](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel), [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt), [Emax users' group](https://synth-diy.org/yg-archives2/group/emax/thread/1567/)) |
| O6 | [ESI](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md) | two OTP EPROMs (MSB and LSB), no flash and no boot ROM; an update is a chip swap; boots without a disk (last OS 3.02) | 3.5" floppy, 1.44 MB; SCSI disks, Zip, CD-ROM | EMU3, one folder; banks start `EMU SI-32 v3`; imports Emax II, EIII and Akai S1000 data | the chart marks SysEx "no", but the firmware receives an E-mu SysEx command set (cmd 0–5, read from the code) and the catalogue dump replies; plus Sample Dump Standard and SMDI | an option board on the ESI-32; standard on the ESI-4000 and 2000; SMDI | documented (manual, brochure); code (the EPROMs, the SysEx set); reported ([dagargo/emu3fs](https://github.com/dagargo/emu3fs), [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| O7 | [Emulator IV, e64](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md) | flash, written from a floppy at power-on; versions 1.4 to 3.2 before EOS 4 | SCSI disks, magneto-optical, CD-ROM; 3.5" HD floppy | EMU3 with folders at the root | EOS 4's SysEx when updated; identity member codes `00 05` (EIV) and `01 05` (e64); on EOS 3.00b the input half of the remote front panel (keys, wheel, LEDs, LCD drawing) without the screen read-back; an ASCII keyboard reaches every panel function | SCSI, two 50-pin | documented (E-mu's technical documents, EOS SysEx Draft #30); code (EOS 3.00b); reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| O8 | [E6400 Classic family](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md) | a flash SIMM: boot block, EOS (to 4.62), Resident Flash; updated from floppy at power-on | SCSI disks, CD-ROM; 1.44 MB floppy in EOS or DOS form | EMU3; an EOS floppy holds one bank as a raw stream after a 76-byte header | E-mu's EOS SysEx Draft #30, and **a remote front panel** (every key, the wheel, the screen) read from the firmware and used on a unit | SCSI with SMDI | documented; code; tried on a unit, with dates, in the [E6400 folder](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) |
| O9 | [Ultras](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md) | flash; an OS by floppy, or **over MIDI with Enter held at power-on** (to 4.70; an unofficial 4.71-beta2) | hard disks, removable disks, CD-ROM, DVD | EMU3, or from 4.7 **EOS FAT** | as the Classic; the remote front panel reported on Ultras | SCSI | documented (EOS 4.7 addendum, E-Loader manual); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta), [lentferj/eosed](https://github.com/lentferj/eosed), [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility)) |

### Hidden tests and service routes

The same four-digit code, 1358, reaches diagnostics on three generations.

| ID | Model | Way in | What | Tag |
|---|---|---|---|---|
| T1 | [Emulator II](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md) | E-mu's debug EPROM in place of the boot ROM, with a terminal on the RS-232 port at 9600 baud | a monitor: memory, ports, disk tracks, disk and memory tests; also scanner and memory test disks | documented (EII service manual); reported (the 1986 version: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| T2 | [Emax](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md) | Master 8, then the unlisted 8, then Yes | seven tests: RAM, sample RAM, RS-422, floppy (destructive), panel, filter trims | documented (Emax Diagnostics and Trims) |
| T3 | [Emax](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md) | power-on | each panel LED goes out as its self-test passes; the one left lit names the fault | documented (Emax Diagnostics and Trims) |
| T4 | [Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) | Master, Special, the unlisted 8, then 1-3-5-8 | nine pages, including trims and a hard-disk write test that erases the drive | documented (EIII Diagnostics and Trims) |
| T9 | [Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) | NMI on E-mu's Debug/Extender board | National's dbmon monitor in the boot PROMs, on a 9600-baud terminal | documented (EIII technical manual) |
| T5 | [Emax II](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md) | Master, Special, the unlisted 9, then 3629 | nine tests: CPU and sound RAM, RS-422 loop-back, floppy and SCSI disk tests (some destroy data), panel, EEPROM options (Adjust Features); a power-on LED self-test as well | documented ([E-mu, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| T6 | [ESI](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md) | Master/Global, Special, the unlisted 0, then 1358 (asked once per power-on in 3.02) | panel, RAM, serial, jack detection, effects RAM (from 3.0), EEPROM, 1 kHz or 19 kHz sine (destroys sample memory), autotest, disk diagnostics, checksums | code (the code check and the menu, in all four versions, 1.04 to 3.02); inferred (once per power-on); reported (the way in: [Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| T7 | [Emulator IV](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md) | Master, Utils, Tests, password 1358 | diagnostics, some of which erase disks; the EOS 3.00b image holds none of 4.62's Diagnostics strings but carries "Test Tones", "TESTING/QUALITY" and an "Incorrect Password" prompt, so whether it has the page under other wording is open | documented (E-mu's technical documents); code (EOS 3.00b) |
| T8 | [Ultras](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md) | the password diagnostics; boot LEDs; on some failures the loader toggles bus lines for a scope | service tests | documented (E-mu's Ultra service documents) |

## Block-level differences

| ID | Stage | Emulator, EII | Emax | Emulator III | Emax II, ESI | EIV, E6400 | Ultras | Tag |
|---|---|---|---|---|---|---|---|---|
| B1 | Voice engine | no sound chip: discrete logic; on the EII a logic-built microcontroller (PROMs, register file, ALU) fetches samples for each channel | the E-chip, a 50,000-transistor custom chip: playback, expansion, volume | a PAL-microcoded microcontroller like the EII's, with an E-mu F-chip per channel for pitch and 2× oversampling | chips not identified | E-mu's G-chip (voices) and H-chips (filters) | G2.0 and H1.5 chips, as the EIV | documented (EII service manual, Emax service manual, EIII technical manual, EIV parts lists); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| B2 | Filters | a low-pass that falls with lower notes (Emulator); an SSM2045 four-pole resonant low-pass per voice (EII) | SSM2047 analogue | 16 × CEM3387 analogue; digital on the EIIIX | digital low-pass with Q, made to sound like the Emax's (Emax II) | digital, in the H-chips | digital | documented; reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784), [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii), [Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300), [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| B3 | Effects | none | none | none | a chorus by doubling voices (Emax II); none on the ESI-32; two processors on the ESI-4000's and 2000's Turbo board | the EMU8000, on an option card or the board | the EMU8000; the RFX-32 option | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| B4 | Output conversion | a 6072 companding 8-bit DAC per channel (EII) | one 6012 12-bit DAC, multiplexed, feeding a sample-and-hold per channel | a 16-bit DAC per channel (PCM53, reported) after the F-chip, then a CEM3387 | 18-bit out | eight 18-bit output DACs, fixed outputs | 20-bit DACs | documented (EII service manual, Emax service manual, EIII technical manual, EIV parts list); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| B5 | Display | none (Emulator); a backlit LCD (EII) | 2 × 16 characters | 4 × 20 characters | 2 × 16 (Emax II); 4 × 20 (ESI) | 240 × 64 graphics | 240 × 64 graphics | documented; reported |

### What each step added

| ID | Step | What changed |
|---|---|---|
| W1 | Emulator to EII | MIDI, an eight-track sequencer, an LCD, a filter per voice and a second Z80 for the panel |
| W2 | EII to Emax | a custom chip in place of the discrete logic, 12-bit sound, 3.5" disks and a SysEx command set, at well under half the EII's price |
| W3 | Emax to Emulator III | 16-bit stereo sound, megabytes of memory, a hard disk and SCSI, and the EMU3 filesystem that later models keep |
| W4 | Emax to Emax II | 16-bit sound and SCSI on a faster NS32000; the floppy format and, by report, the SysEx set kept |
| W5 | EIIIX and Emax II to ESI | the OS in two EPROMs, so it boots without a disk; cheaper; the EIII's banks and diagnostics code kept |
| W6 | EIII to EIV | a 68020, E-mu's G-chip, 128 voices, an OS in flash updated from floppy, folders on EMU3 disks |
| W7 | EIV to E6400 | a new board (AP524) with a flash SIMM; EOS 4 runs on both |
| W8 | E6400 to Ultras | a ColdFire CPU and an FPGA, 20-bit converters, an OS over MIDI, EOS FAT disks |

## The SP-12 and SP-1200 beside them

| ID | Model | Year | CPU | Sound | OS | Storage | MIDI | Tag |
|---|---|---|---|---|---|---|---|---|
| P1 | [SP-12, SP-12 Turbo](https://wiki.jamtronix.com/sp-12/index.md) | 1985 | Z80A, 3.3 MHz, with a CTC and SIO | 12-bit linear; 27.5 kHz by E-mu's owner's manual (documented), 26.04 kHz by most other sources (reported); eight channels on E-mu's discrete playback microcontroller and one shared 12-bit DAC; 1.2 s of user sampling, 5 s on the Turbo | 24 KB of EPROM; updates were chip swaps (2.4, 2.6 reported); E-mu's debug EPROM gives 17 tests | cassette; a Commodore 1541 floppy over the CBM serial bus; JL Cooper MIDIdisk with 2.4 | channel, modes, note map; no chart or SysEx; a Mac librarian's dumps show an unpublished protocol | documented (service manual 1.1, owner's manual 2.3); reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12), [R-Massive](https://zine.r-massive.com/?p=5771)) |
| P2 | [SP-1200](https://wiki.jamtronix.com/sp-1200/index.md) | 1987; E-mu again 1993–98; Rossum's reissue from 2021 | Z80A, 3.3 MHz | 12-bit linear, 26.04 kHz; eight channels, the same discrete design; 10 s (20 s on the reissue) | an 8 KB boot EPROM loads the OS from every floppy into 64 KB; **SETUP at power-on: 12 tests; DISK: an SP-12 importer**. Reissue: firmware 1.01–1.04 from an SD card | 3.5" DS/DD floppy; the reissue's SD card, with `.HFE` image import | E-mu's implementation of 21 May 1987: clock, song position, the Sample Dump Standard | documented (E-mu's service and owner's manuals; [Rossum's documentation](https://www.rossum-electro.com/pages/documentation)) |

## Not known

| ID | Question |
|---|---|
| Q1 | The ESI's CPU part and sound chips; the part numbers of the Emax II's custom LSI 1 and LSI 2 |
| Q2 | The Emulator III's SysEx (promised for October 1988) and the EIIIX librarian's messages |
| Q3 | Whether the Emax II answers the first Emax's SysEx requests and dumps; one owner reports its voice-parameter edit (`1A`) working |

## Sources

Each folder's sources page lists everything: [Emulator](https://wiki.jamtronix.com/emulator/sources/index.md), [Emulator II](https://wiki.jamtronix.com/emulator-ii/sources/index.md),
[Emax](https://wiki.jamtronix.com/emax/sources/index.md), [Emulator III](https://wiki.jamtronix.com/emulator-iii/sources/index.md), [Emax II](https://wiki.jamtronix.com/emax-ii/sources/index.md), [ESI](https://wiki.jamtronix.com/esi/sources/index.md),
[Emulator IV](https://wiki.jamtronix.com/emulator-iv/sources/index.md), [E6400](https://wiki.jamtronix.com/e6400/sources/index.md), [Ultras](https://wiki.jamtronix.com/eos-ultra/sources/index.md), [SP-12](https://wiki.jamtronix.com/sp-12/sources/index.md),
[SP-1200](https://wiki.jamtronix.com/sp-1200/sources/index.md). This page leans most on E-mu's service, diagnostics and owner's manuals,
[MAME's E-mu drivers](https://github.com/mamedev/mame/tree/master/src/mame/emusys), [dagargo/emu3fs](https://github.com/dagargo/emu3fs),
[FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc), [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)
and the reviews in Sound On Sound and Music Technology. Disk formats and the tools for them are on
[Sampler disk formats](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).
