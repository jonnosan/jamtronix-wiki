# Akai X7000 and S700: boot and firmware

## Firmware images

One 16 KB EPROM holds the OS; the X7000 adds a mask-programmed keyboard processor (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). No image was read for this page.

| ID | Model | Version | Size | Tag |
|---|---|---|---|---|
| V1 | X7000 | 1.2 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V2 | X7000 | 1.6 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V3 | X7000 | keyboard processor, µPD78C11 mask ROM 044 | 4 KB, inside the chip | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V4 | S700 | 1.6, on a TMM27128 EPROM | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)) |
| V5 | S700 | 2.1 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

Later versions added crossfade looping (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)); which
version is not stated. No release dates are known.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the display shows the model's name | documented |
| B2 | every program is set up with a sine-wave test tone across keys 24 to 99, cleared for a sample number when a sample is recorded or loaded into it | documented |
| B3 | the unit waits ready to load sample 1 from disk; MIDI is omni on, program P1 | documented |

No key held at power-on is documented or reported.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the EPROM; there is no loader. The keyboard processor's program can't be changed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)); inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.2, 1.6 and 2.1, and whether the X7000 had a 2.x |
| Q2 | Whether the S700 and X7000 programs differ beyond the keyboard handling |
| Q3 | Whether a key held at power-on starts a test |
