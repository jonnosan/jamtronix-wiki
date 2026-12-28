# Akai MPC3000: boot and firmware

## Firmware images

No image was read here. The sizes and versions are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) lists; hashes are in MAME's driver.

| ID | Version | Chips | What is known | Tag |
|---|---|---|---|---|
| V1 | 3.0 | — | the version the May 1994 manual describes; reviewed in October 1994 | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc3000)) |
| V2 | 3.10 | two 27C020, 262,144 bytes each, low and high bytes | adds MIDI files, S1000/S3000 sample loading, several SCSI devices without a restart, MMC, MTC out, Sample Dump, faster hard disk saves | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); documented (the 3.1 update manual's features; that 3.1 is 3.10 is inferred) |
| V3 | 3.11 | as V2 | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| V4 | 3.12 | as V2 | MAME's default; the newest Akai version found | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| V5 | Vailixi 3.50 | as V2, fitted in place of Akai's | third party, EPROMs only; the version on the boot screen, more system information, sample editing while playing, more timing-correct and swing values, MIDI clock and MTC on all four outputs, a rewritten SCSI engine with a disk copier and low-level format, full use of 32 MB; fixes to MIDI input, long recordings and disk noise. The product page names Mansell Labs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), [mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)) |
| V6 | panel 1.0 | one 27C256, 32,768 bytes | the µPD78C10's program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the OS runs from the EPROMs; Akai's own versions need no disk to start | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); inferred |
| B2 | with a floppy in the drive at power-on, the first `.APS` file is loaded with its sounds; with none, up to 24 `.PGM` files; then the first `.ALL` file | documented |
| B3 | with no floppy and a SCSI hard disk, `STARTUP.APS` (with its sounds) and `STARTUP.ALL` are loaded from partition A | documented |
| B4 | with a floppy (or Gotek image) holding an OS file (`STARTUP.SYS`) in the drive at power-on, that OS is loaded and run in place of the EPROMs' own; it is looked for on the floppy only, not on SCSI | reported ([3K PLUS on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/3k-plus), [SPODMOD on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/spodmod-mpc3000xl), [Deep88](https://www.deep88.com/vibecod/mpc3000/)) |

No key held at power-on, test mode or diagnostics was found in the manual, the service manual or any other source read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two OS EPROMs: Akai's only route; no Akai update disk is known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); inferred |
| U2 | third-party OS chip sets go in place of Akai's: Vailixi 3.50, [SPODMOD](https://www.mpc3000xl.com/) EPROM 1.1, and the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/)'s LS and MS pair | reported ([mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000), [SPODMOD](https://www.mpc3000xl.com/), [Deep88](https://www.deep88.com/vibecod/mpc3000/)) |
| U3 | a third-party OS on a boot floppy or Gotek image, loaded at each power-on ([B4](#B4)) and gone when the disk is removed: the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/) Floppy 1.0 (on Vailixi 3.50 only) and [3K PLUS](https://altstrument.org/firmware/akai-mpc3000/3k-plus) | reported ([Deep88](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/), [3K PLUS on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/3k-plus)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a test mode exists, as on the [MPC2000](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#boot-sequence) |
| Q2 | What changed in 3.11 and 3.12 |
| Q3 | Whether Vailixi 3.50 changes any MIDI message handling beyond what its product page lists |
