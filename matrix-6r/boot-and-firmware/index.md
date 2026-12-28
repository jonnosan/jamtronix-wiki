# Oberheim Matrix-6R: boot and firmware

## Firmware images

The 6R's 2.13 was read here ([sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md#firmware-builds-read)); Oberheim never published an image.

| ID | Version | Where it lives | What is known of it | Tag |
|---|---|---|---|---|
| V1 | 1.04, 1.05 | Matrix-6 keyboard, EPROM | 1.05 added pressure threshold (master 44) and the SQUICK keypad mode (57) | documented ([2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)) |
| V2 | 2.11 | 6R, 27256 at U5 | carried by MAME as an alternative 6R set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| V3 | 2.13 | 6 and 6R, 27256 at U5 | the MIDI revision: 19 MIDI parameters, MIDI echo, spillover, patch mapping, MIDI memory protect, active sensing switch, transpose; ROTROB keyboard mode removed. The 6R image read here is a flat 32 KB 6809 program, no packing or encryption, byte for byte the same as MAME's 6R 2.13 set; the keyboard's 2.13a is a different image | documented ([2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)); MAME carries 6 and 6R sets ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code (the 6R image) |
| V4 | 2.13a | Matrix-6 keyboard | adds a dead-band on the keyboard | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| V5 | 2.14, 2.15 (Tauntek) | 27256 for both 6 and 6R | faster MIDI parameter updates (VCA, VCF, DCO pulse width and others), signed modulation amounts over MIDI through four settings of the SysEx enable master parameter, range-checked values; 2.15 accepts negative MIDI detune. Matrix modulation over MIDI not added, for lack of space | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |

ROM0 (U47, a 2764 socket) is addressable at 6000–7FFF when the VIA's BSEL bit is set, but is not fitted; ROM1 (U4) is
neither fitted nor decoded in the shipped jumper setting (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)).
Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
lists the Matrix-6 or 6R (searched 28 Dec 2026); altstrument's [Matrix-1000 page](https://altstrument.org/devices/oberheim-matrix-1000/)
mentions Tauntek's Matrix-6 firmware.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The program polls the REMOTE connector; if a device is there it sends about 32 clock pulses and reads the data bits back, ORed with the panel switches. The same bits must be seen about five times before they act | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| B2 | MASTER parameter 54 shows the software version | documented ([2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)) |
| B3 | Memory is kept by a battery: the service manual's limits are 2.4–3 V at pin 28 of U7 or U8 off, 4.4 V on | documented |
| B4 | Reset enters at 0x8000; the initialisation sets up the timers, the ACIA and the VIA and reads the panel for power-on keys ([K3](#K3)). The IRQ handler is reached through a RAM pointer (0x3A29) | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **STORE** held while switching on, released when one or two characters flicker | processor reset and initialise: the display blanks, then shows patch 00 while the initialised patch plays | edit state; patches not stated | documented ([service manual](https://www.polynominal.com/oberheim-matrix-6/)) |
| K2 | the same, after changing a Matrix-6 from an early version such as 1.05 | may be needed for it to boot; then TUNE and CALIBRATE | as K1 | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| K3 | the key read as bit 3 of panel row 0x1F81, held at power-on; then the key at bit 7 of the same row | the code at 0x8173 sees bit 3, sets a flag (0x3B26) and restarts the initialisation at 0x8005, which keeps the flag; later 0xEFD7 tests the flag, and if bit 7 is also held the program returns out of the normal startup at 0xEFE9, skipping its call to 0xBB27, into a diagnostic path. What that path then does was not read; which panel buttons these bits are is open | not examined | code (mechanism); the buttons open |

### Service modes

All from MASTER EDIT, parameter select, with `52 CALIBRATE` shown; the four grey buttons under the display are A–D
(documented: [service manual](https://www.polynominal.com/oberheim-matrix-6/)).

| ID | Keys | Mode | Tag |
|---|---|---|---|
| T1 | B | AutoTune (TUNE): tunes the oscillators, about three seconds, `TUNING...` | documented |
| T2 | A, 52, then VALUE and YES | CALIBRATE: oscillators, VCF frequency, pulse widths, resonance and VCA 2 on each voice | documented |
| T3 | C held after a calibration, display blank | shows failures: BAD OSC, BAD WAVE, BAD RES, BAD VCF, each with a number whose bits are the failing voices | documented |
| T4 | D, then C, then B held | DAC calibration: zero the DAC at U712; MASTER leaves | documented |
| T5 | C then B held | HFO calibration: set L2, L3, L1 to 3.500–3.505 MHz; MASTER leaves | documented |

No SysEx message reboots the unit into a test mode; Tune Request (F6) runs the autotune from the wire
([U6](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U6), code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No loader is documented or reported: Oberheim's updates were EPROMs fitted by service centres | documented ([2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)); the absence of a loader inferred |
| U2 | A custom build is a 27256 programmed and fitted in U5; Tauntek's 2.14/2.15 image also runs a Matrix-6; back up patches first | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| U3 | After a change: TUNE and CALIBRATE | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| U4 | 2.13 has no loader and no message writes the program: no SysEx reaches the EPROM, so no message can brick the unit. The image carries no checksum or signature the program checks | code |

## Custom firmware

Feasible, from the 2.13 read; no image was built.

| ID | Point | Tag |
|---|---|---|
| CF1 | The image is a flat 32 KB EPROM with sane vectors; a 6809 disassembler reads it directly, with no wrapper, packing or encryption | code |
| CF2 | MIDI dispatch goes through jump tables (the SysEx opcodes at 0xC7AE) and the IRQ through a RAM pointer (0x3A29): both are easy places to hook | code |
| CF3 | Nothing to satisfy: no update checksum, no code signing; the build is burnt into a 27256 and fitted at U5 | code |
| CF4 | Room: the 32 KB is nearly full; the unpopulated ROM0 socket, banked in at 0x6000–0x7FFF in place of RAM2 ([A11](https://wiki.jamtronix.com/matrix-6r/hardware/index.md#A11)), is a place for more | code; reported (the socket) |
| CF5 | Limits: the patch layout split across RAM1 and RAM2 ([L1](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md#L1)) must be kept, and 6809 PC-relative branches have a limited range | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The REMOTE connector's pinout and bit order |
| Q2 | Whether K1 keeps the patches on the 6R |
| Q3 | What 2.11 and 2.13 change on the 6R besides the addendum's list (2.11 was not read) |
| Q4 | Which panel buttons are bits 3 and 7 of row 0x1F81, and what K3's diagnostic path does: read-only checks or something that writes memory |
