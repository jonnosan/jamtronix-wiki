# Akai S950: boot and firmware

## Firmware images

The OS is in two EPROMs; the S900's disk-booted updates are built in (documented; reported:
[Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)). No image was read
for this page.

| ID | Version | Where it lives | What is reported of it | Tag |
|---|---|---|---|---|
| V1 | 1.0a | two 32 KB EPROMs, low and high byte | early units; among the most common | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [polynominal.com](https://polynominal.com/akai-s950)) |
| V2 | 1.2a | as V1 | the other common version | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [polynominal.com](https://polynominal.com/akai-s950)) |
| V3 | 1.2b | as V1 | needed for the IB-109 SCSI board | reported ([polynominal.com](https://polynominal.com/akai-s950), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) (as its SCSI set)) |

No release dates are known. Size and SHA-256 are not given here because no image was read.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the ROM OS starts and announces the machine and its memory | reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| B2 | a disk in the drive at power-on is loaded automatically | documented |
| B3 | a bootable system disk takes over from the ROM OS; removing it and switching off and on again brings the ROM OS back | reported ([S950FX](https://s950fx.com)) |
| B4 | without a disk the unit starts on MIDI channel 1, omni on | documented |

No key held at power-on is documented or reported.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the two EPROMs (1.2b for SCSI) | reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| U2 | boot a system disk; nothing is written to the unit | reported ([S950FX](https://s950fx.com)) |
| U3 | [S950FX](https://s950fx.com) (Mike Feedback, free): a boot disk that makes the S950 a real-time 12-bit processor of its line input, with the sample rate and filter changeable live and an option to switch off the anti-alias filter | reported ([S950FX](https://s950fx.com), [matrixsynth](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html)) |

No Akai boot disk for the S950 is known.

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.0a, 1.2a and 1.2b, and when |
| Q2 | How the ROM recognises a bootable disk |
| Q3 | Whether a key held at power-on starts a test or skips the auto-load |
