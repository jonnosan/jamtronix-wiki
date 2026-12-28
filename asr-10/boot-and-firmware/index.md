# Ensoniq ASR-10 and EPS-16 Plus: boot and firmware

## Firmware images

Two parts: a boot ROM in EPROMs, which Ensoniq calls the O.S. EPROMs and owners the ROM BIOS, and the operating system, loaded from disk at every start (documented: service manual).

| ID | Part | Versions | Tag |
|---|---|---|---|
| V1 | ASR-10 boot ROM | 1.00 (early keyboards), 1.50B (keyboards with SCSI, and every rack), 3.50 (ASR-88 only) | documented (service manual) |
| V2 | ASR OS on disk | 1.25 (8 Feb 1993, for ROM 1.00 only), 1.50 (28 Jan 1993), 1.60 (25 Feb 1993), 1.61 (16 Apr 1993), 2.01, 2.07, 2.51, 3.00, 3.52, 3.53 (the last) | documented (service manual, dates and notes to 3.00); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |
| V3 | What changed | 2.01 adds audio tracks in RAM and on disk (and a larger OS); 3.00 adds Akai and Roland disk translation; 3.52 fixes a phaser-and-reverb fault brought in with 3.00 | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)); documented (service manual, for 2.00 and 3.00) |
| V4 | Sizes on disk | 173–174 blocks for 1.x, 222 for 2.x, 382 for 3.x | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |
| V5 | EPS-16 Plus OS | 1.00, 1.10, 1.17 and 1.19 (unreleased betas with a load-file sequencer event), 1.30 (the last); boot ROM 1.00F in MAME's set | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html), [MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| V6 | Keyboard scanner | keyboard software 2.40, then 2.41 from 16 March 1993 (fixes missed buttons and garbled display) | documented (service manual) |

No image is linked: Ensoniq's OS disks were sent to owners, not published by Ensoniq for download.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the LEDs over the instrument buttons light; the display reads ENSONIQ ASR-10 | documented (service manual) |
| B2 | with SCSI fitted: SCSI INSTALLED, then SEARCHING FOR SCSI DEVICE; an OS on a SCSI drive can boot the unit without a floppy | documented; reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| B3 | PLEASE INSERT DISK; with an OS disk, LOADING SYSTEM | documented (service manual) |
| B4 | keyboard models calibrate the keys: TUNING KBD - HANDS OFF | documented (service manual) |
| B5 | a load failure of the ESP microcode shows as SYSTEM ERROR or dry outputs | documented (service manual) |
| B6 | before B1, at reset: the boot ROM runs from `0x000000`, copies a short stub into the 68302's internal RAM at `0xFC0800`, and the stub moves chip select 0 so the ROM sits at `0xFFF80000` and low memory becomes RAM, then continues at `0xFFF80210` | reported ([I-Machine](https://www.i-machine.fr/reverse/asr10)) |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | none known at power-on | no power-on key combination was found in the sources | — |
| K2 | COMMAND, then ENV1, then the arrow keys (after start-up) | hidden pages: SOFTWARE INFORMATION (OS, ROM and keyboard versions), CALIBRATE KEYBOARD, EXAMINE DOS STATUS, EXAMINE ANALOG INPUT, DC OFFSET, MIDI LOOP (with a loop cable), GPR MONITOR and INSTRUCTION MONITOR (read or write; can damage data), ESP TESTS (low voltage, high voltage, ESP RAM) | documented (service manual: the first, fourth, fifth and sixth); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)): the rest, on the EPS, EPS-16 Plus and ASR alike |
| K3 | a jumper on the digital board (minus side of C83 to pin 1 of U64) | forces the panel into its self-test: each button prints a character | documented (service manual) |

### Error codes

The service manual lists system errors (for example 009, no LRCLK to the 68302; 040, an ESP fault; 144, out of buffers) and disk errors (00–22, SCSI 18–21, floppy controller 32–35 and 40–44) with their likely cause (documented). It also names a Communication Test Board that replaces the keyboard to test the panel link (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | OS: boot from the new OS disk; COPY OS TO DISK copies the running OS to another disk, with limits: a destination must be empty, or of the same density, depending on the ROM and OS versions involved; COPY DISK has no such limits | documented (service manual) |
| U2 | Boot ROM: replace the two EPROMs (U19 lower, U22 upper); OS 1.50 and later need ROM 1.50B, which came with the SCSI and DI-10 kits | documented (service manual) |
| U3 | A bad OS disk leaves the boot ROM untouched: any good OS disk starts the unit again | inferred |
| U4 | Rack units run the same OS disk as keyboards; the ASR-88 has its own EPROMs | documented (service manual) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Dates and notes for OS 2.01 to 3.53 beyond the service manual's |
| Q2 | Whether any key held at power-on does anything on the ASR-10 |
| Q3 | Whether 3.53 differs from 3.52 at all (the knowledge base does not know) |
