# Novation Bass Station: hardware

No service manual is public. The Rack's board is described from its v1.5 program and from the [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack) and
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp) emulations; no unit was opened.

## I/O

The Rack, then the Super where it differs, then the keyboard.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Rack: CV In, Gate In | in | 2 sockets, type not stated | pitch CV and gate or S-trigger | converted to MIDI notes; six types, [G1–G4](https://wiki.jamtronix.com/bass-station/midi-documented/index.md#cv-and-gate-types-of-the-rack) |
| IO2 | Rack: CV Out, Gate Out | out | 2 sockets, type not stated | pitch CV and gate or S-trigger | played from MIDI on their own channel |
| IO3 | Rack: Filter Input | in | socket, type not stated | analogue audio; level and balanced or not: not stated | through the filter and envelopes, with the MIX knob on EXT |
| IO4 | Rack: Line Out | out | 1/4" jack | analogue audio, mono, line level; balanced or not: not stated | |
| IO5 | Rack: Headphones (front) | out | 1/4" jack | analogue audio; stereo or mono: not stated | |
| IO6 | Rack: MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO7 | Rack: Power In | in | DC socket (9 V) | power | centre positive, Novation PSU-3 |
| IO8 | Super: Master Outputs L, R | out | 2 sockets, type not stated | analogue audio, stereo, line level; balanced or not: not stated | left alone for mono |
| IO9 | Super: External Audio Input | in | socket, type not stated | analogue audio; balanced or not: not stated | can also trigger the envelopes |
| IO10 | Super: CV Out, Gate Out | out | 2 sockets, type not stated | pitch CV and gate | **no CV or Gate In** |
| IO11 | Super: Clock Out | out | socket, type not stated | analogue trigger pulses | from MIDI clock, an LFO or the arpeggiator |
| IO12 | Super: MIDI IN, OUT, THRU; Headphones; 9 V DC | — | as the Rack's | — | Novation PSU-4 |
| IO13 | Keyboard: Line Out | out | 1/4" jack | analogue audio, line level; balanced or not: not stated | |
| IO14 | Keyboard: MIDI IN, OUT | in, out | 5-pin DIN | MIDI | no THRU |
| IO15 | Keyboard: 9 V DC, controller grip | in | DC socket; grip connector not stated | power; an add-on wheel grip that was never sold | also runs on six AA cells |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Panasonic MN1880 family, 8 MHz, with a custom marking and no maker's part number | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)); code (v1.5 decodes as MN1880 code) |
| P2 | Sound | analogue, one voice: two oscillators timed by the CPU, 12 or 24 dB low-pass filter, amplifier. The Super adds a sub-oscillator, ring modulator, noise, distortion, chorus and panning | documented; reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) (the CPU's part in it) |
| P3 | Envelopes, LFO, portamento | calculated by the CPU, 250 times a second | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| P4 | Memories | keyboard 7; Rack 40 factory + 60 user; Super 50 + 150 | documented |
| P5 | Controls (Rack) | 18 knobs, of which the CPU reads 17 (VOLUME is analogue), and the switches | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| P6 | Oscillator sync, CV/Gate, external input | Rack and Super only, not on the keyboard | documented |
| P7 | Size (Rack) | 1U, 483 × 100 × 44 mm, under 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | MN1880-family CPU | everything digital; two of its timers time the oscillators | — | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| C2 | ST M27C256B, 32 KB (Rack) | program | CPU program `0x0000`–`0x7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)) |
| C3 | 2816-class EEPROM, 2 KB (Rack); 8 KB Microchip 28C64AF (Super) | user programs, settings | data `0x8000`–`0x87FF`; Super `0x6000`–`0x7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)); code (Rack) |
| C4 | 12-bit serial converter and eight sample-and-hold channels | the control voltages | CPU port 1; channel in latch `0xA000` | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| C5 | LM3080 transconductance amplifiers, TLC272/274 op-amps | mixer, filter, amplifier: traced on the **keyboard's** board | — | reported ([Zen Instruments](https://zeninstruments.blogspot.com/2017/09/novation-bass-station-schematic.html), [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |

## Memory map

The Rack with v1.5, found from the code.

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | program `0x0000`–`0x003F` | vectors, big-endian; reset goes to `0x3580` | code |
| A2 | program `0x0200` | oscillator period table: one octave in 384 steps | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| A3 | program `0x0C00`–`0x114F` | the 40 factory programs | code |
| A4 | data `0x0060`–`0x03CF` | RAM as v1.5 clears it. It runs the same with RAM only to `0x037F` | code (v1.5 run in an emulator with both sizes) |
| A5 | data `0x00C0`–`0x00E1` | the edit buffer | code |
| A6 | data `0x0187`–`0x018B` | program number, MIDI receive and transmit channel, CV/Gate channel and type | code (`0x0187`); reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| A7 | data `0x0220`–`0x022F` | the eight control voltages: CV Out, filter, pulse widths 2 and 1, pitches 2 and 1, resonance, amplifier | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| A8 | data `0x8000`–`0x87FF` | the EEPROM ([file-formats.md](https://wiki.jamtronix.com/bass-station/file-formats/index.md)) | code |
| A9 | data `0x8800` | read: the panel switches | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)) |
| A10 | data `0xA000` | write: knob selector (bits 0–3), voltage channel (4–6) and enable (7) | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| A11 | data `0xA800` | write: switch and key rows | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)) |
| A12 | data `0xB000`, `0xB800` | write: the lamps; the display segments | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |

The [Drum Station](https://wiki.jamtronix.com/drum-station/hardware/index.md) has the same CPU family and keys on the same port, but its chips sit at other addresses:
where the Rack has its EEPROM and switches, the Drum Station has the way into its sound chip.

## Sources

The manuals, the v1.5 program and the emulations above: [sources.md](https://wiki.jamtronix.com/bass-station/sources/index.md).
