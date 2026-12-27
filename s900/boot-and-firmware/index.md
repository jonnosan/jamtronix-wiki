# Akai S900: boot and firmware

## Firmware images

The OS is in two EPROMs, and from ROM version 1.2 a newer OS can be booted from floppy. No image was read for this
page; versions and chip details are others' reports.

| ID | Version | Where it lives | What is reported of it | Tag |
|---|---|---|---|---|
| V1 | ROM 1.0, 1.1 | EPROMs | cannot boot an OS from floppy; to use the boot disks a unit needs the 1.2 chips | reported ([polynominal.com](https://www.polynominal.com/site/studio/gear/sampler/akai_s900), [mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |
| V2 | ROM 1.2 (1.2a, 1.2b) | two 27128 EPROMs, low and high byte, 2 × 16 KB | adds one-shot mode, the previous sample's bandwidth display, program change on/off, MIDI loudness, held voices across program changes, and boot from floppy | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)); 1.2a sizes reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| V3 | ROM 1.2c | as V2 | the last known EPROM revision; no changes listed | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| V4 | disk OS 2.0, 2.1 | system floppy | pre-trigger recording, a one-shot mode for drum machines, crossfade looping, filter envelope, automatic start point, velocity release by note on, combining two samples into a velocity crossfade, crossfade curve, velocity time skew, keygroup copy. Akai's SysEx document is written for 2.0 | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)); documented (the SysEx document's version) |
| V5 | disk OS 4.0 | system floppy | all of 2.x, plus compressed samples on disk; reported to give most S950 functions, timestretch included. Akai's last known boot disk; an image travelled with the Atari utility AkaiSeX | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [Wikipedia](https://en.wikipedia.org/wiki/Akai_S900), [mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |

No release dates are known for any version. Size and SHA-256 of the images are not given here because none was read.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at reset the ROM occupies the top half of the address space, over RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| B2 | with ROM 1.2, a system disk in the drive at power-on is loaded and its OS run; otherwise the ROM's own OS runs | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [SuperOS303](https://superos303.com/doc/s900)) |
| B3 | the program can switch the ROM out (media-control port, bit 3), leaving all 1 MB as RAM, which is how a disk OS can replace it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); the purpose inferred |
| B4 | some owners found the 4.0 disk had to be loaded by hand rather than at power-on | reported ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |
| B5 | without a disk the unit starts on MIDI channel 1, mode 1 | documented |
| B6 | a fault: all eight function lights flash; a function button returns to normal | documented |
| B7 | after a machine fault the stock OS can enter a service engineer's memory monitor | reported ([SuperOS303](https://superos303.com/doc/s900)) |

No key held at power-on is documented or reported.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | ROM: replace the two EPROMs; owners burn 1.2 images onto 27128s | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| U2 | disk OS: keep the system disk in the drive at power-on; nothing is written to the unit, and the ROM OS returns when the disk is removed | reported ([S900FX](https://s900fx.com), [SuperOS303](https://superos303.com/doc/s900)) |
| U3 | [SuperOS-900](https://superos303.com/doc/s900) (SuperOS303, current 5.0.1): a replacement OS on a boot disk, needing ROM 1.2. Adds timestretch, zero-crossing snap, memory-sharing chops, portamento, transwave loops, live MIDI control of parameters. Removes the drum trigger board's support, the RS-232 port, compressed saves, the velocity crossfade pages and the service monitor, to keep all 464 KB of sample memory | reported ([SuperOS303](https://superos303.com/doc/s900), [matrixsynth](https://www.matrixsynth.com/2026/08/akai-s900-superos-v40-firmware-update.html)) |
| U4 | [S900FX](https://s900fx.com) (Mike Feedback, free): a boot disk that turns the S900 into a 12-bit real-time processor, line in to mix out at the set rate and filter, with no time limit | reported ([S900FX](https://s900fx.com), [matrixsynth](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.0, 1.1, 1.2a, 1.2b and 1.2c, and when each was issued |
| Q2 | How the ROM decides to boot from disk: which file or block it looks for |
| Q3 | Whether a key held at power-on skips the disk boot or starts a test |
| Q4 | Whether disk OS 2.0 existed beside 2.1, or 2.1 is the only 2.x disk in circulation |
