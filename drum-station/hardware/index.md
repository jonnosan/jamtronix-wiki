# Novation Drum Station: hardware

No schematic or service manual is public. The chip list and the CPU's data-space map below are how
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) models the board; that driver marks the clocks and the DAC wiring as unverified, and its source calls the CPU
"custom silkscreen", so the part number is MAME's identification. Chip markings and the program-space layout were
read from one opened unit and its program ROM.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Master Output L, R | out | 2 × jack, size not stated | analogue audio, mono each, line level; balanced or not: not stated | stereo pair |
| IO2 | Individual Outputs 1–6 | out | 6 × jack, size not stated | analogue audio, mono each; balanced or not: not stated | a drum sent here leaves the mix and phones |
| IO3 | Headphones (front) | out | 1/4" jack | analogue audio, stereo (the stereo mix); balanced or not: not stated | |
| IO4 | DIN Sync Out | out | DIN, pin count not stated | clock: 24 ppqn and start/stop | made from incoming MIDI clock |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO8 | 9V DC INPUT | in | DC barrel (9 V) | power | 500 mA, centre positive, Novation PSU-4 |

Size, level and balancing of the rear audio outputs are not stated in the manual.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Main CPU | Panasonic MN1880 family. The chip on our 1.3 unit has a custom marking, **"NOVATION BASS STATION"** and "JAPAN", with no Panasonic part number; code we assembled for the MN1880 runs on it ([firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4/index.md)). [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) models an MN1880023 at 8 MHz (clock unconfirmed) | measured 20 Dec 2026 (marking) and 25 Dec 2026 (our code runs); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (exact part, clock) |
| P2 | DSP | Analog Devices ADSP-2181, marked `ADSP-2181 KS-133`, date code 9639. The measured 44.1 kHz sample rate points to a 33.3 MHz clock ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md), P1). Programs we wrote for the ADSP-2181 run on it | measured 20 Dec 2026 (marking) and 25 Dec 2026 (our programs run); inferred (clock) |
| P3 | Program memory | 32 KB ROM at CPU program addresses `0x0000`–`0x7FFF` | measured 20 Dec 2026 (chip read); code |
| P4 | Sample memory | 512 KB ROM, read by the DSP over its byte-memory DMA | measured 20 Dec 2026 (chip read); code (the DMA) |
| P5 | User memory | 2 KB: a Microchip 28C17AF parallel EEPROM on the 1.3 unit we opened ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) has an 8 KB Atmel AT28C64 and maps 2 KB of it) | measured 20 Dec 2026 (chip marking) and 26 Dec 2026 (all 2 KB read and written) |
| P6 | Sound | analogue drums modelled in the DSP ("Analogue Sound Modelling"); rim shot, clap, cowbell, 909 cymbals, maracas and claves are samples; 8 voices | documented |
| P7 | Outputs | stereo pair, six individual mono outs, headphones; DIN Sync out | documented |
| P8 | MIDI | IN, OUT, THRU, on the CPU's own serial port | documented (ports); code; measured 25 Dec 2026 (our firmware answers through it) (the CPU's UART) |
| P9 | Power | 9 V DC, 500 mA, centre positive | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | MN1880-family CPU `U1`, marked "NOVATION BASS STATION" | main controller: panel, MIDI, driving the DSP | — | measured 20 Dec 2026 (marking); code |
| C2 | ADSP-2181 | sound engine. Its program and data memory are its own internal RAM (16 K words each); it boots from the sample ROM and the CPU writes it over IDMA ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md)) | CPU data `0x8000`/`0x8800` | measured 20 Dec 2026 (marking) and 25 Dec 2026 (loaded over IDMA); code |
| C3 | Program ROM `u15` | 32 KB; on our unit a socketed 28-pin EPROM labelled "DRUM V1.3" | CPU program `0x0000`–`0x7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured 20 Dec 2026 (label and read) |
| C4 | Sample ROM `u28` | 512 KB; on our unit a socketed 32-pin AMD 27C040-class EPROM labelled "DRUM V1.3" | DSP byte memory | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured 20 Dec 2026 (label and read) |
| C5 | EEPROM `U17`: Microchip 28C17AF, 2 KB (our unit); AT28C64 in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) | user programs and settings | CPU data `0xB000`–`0xB7FF` (2 KB) | measured 20 Dec 2026 (chip marking) and 26 Dec 2026 (address) |
| C6 | AD1859 × 4 (`U5`, `U6`, `U9`, `U12`, marked AD1859JRS) | stereo DACs: one for the stereo mix, three for the six individual outputs; fed from the DSP's two serial ports, with DSP flag pins choosing the DAC | — | measured 20 Dec 2026 (marking, count); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (wiring) |
| C7 | three 8-way analogue multiplexers | the 24 knobs into the CPU's ADC, chosen by the control latch | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |

## Memory map

The CPU's data space, as MAME's driver maps it (found by the driver's authors; not from a schematic):

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `0x8000` | write: IDMA high byte latch | code (`0x0E00`, `0x0E13`); measured 25 Dec 2026 (our programs loaded through it) |
| A2 | `0x8800` | write: IDMA low byte; with the control latch's top two bits `00` it writes a DSP data word, with `11` it sets the IDMA address | code (`0x0E00`, `0x0E13`); measured 25 Dec 2026 (our programs loaded through it) |
| A3 | `0x9000` | write: control latch: bits 0–2 the knob channel, bits 3–5 the multiplexer enables (active low), bits 6–7 the IDMA mode | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A4 | `0x9800` | write: row select: bits 0–3 the switch rows, bits 4–7 the key rows (active low) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A5 | `0xA000` | write: the eight LEDs (active low) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A6 | `0xA800` | write: 7-segment segments; CPU port 3 bit 5 picks the digit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A7 | `0xB000`–`0xB7FF` | the EEPROM: 15 user programs, then 8 bytes of settings ([file-formats.md](https://wiki.jamtronix.com/drum-station/file-formats/index.md)) | measured 26 Dec 2026 |
| A8 | `0xB800` | written, purpose unknown (MAME's guess: a watchdog) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A9 | `0x0237`, `0x0238` | the display's left and right digit, as segment bits: g 0, f 1, a 2, b 3, c 4, e 5, d 7 | code; measured 25 Dec 2026 |
| A10 | `0x008F` | the lamps, lit when the bit is 0: bit 0 909, 7 808, 1 Write, 6 to 2 PROGRAM, RX, TX, UTILITY, SAVE | code |
| A11 | `0x006F` | the drum selected for editing, which is the one AUDITION plays: 0-10 909, 11-21 808 | code; measured 26 Dec 2026 (four drums) |
| A12 | `0x009C`, `0x00FD`, `0x008C` | the Select switches, decoded. `0x009C`: bits 0-1 tom (1 low, 2 mid, 3 high), bits 2-3 rim / clap / cowbell (1, 2, 3), bits 4-7 congas low, mid, high (1 to 3), maracas (4), claves (5). `0x00FD`: bit 4 hi-hat open, bit 2 ride. `0x008C` bit 6: the WRITE switch | code; measured 26 Dec 2026 (the page that reads them followed the switches) |
| A13 | `0x0100`–`0x018B` | the edit buffer: the 140 bytes of the program being played. Each drum's level is one byte: bits 0-6 the level (0 silent, 127 full), used at the next hit; bit 7 set: velocity moves the level, clear: every hit equally loud. The places are in [file-formats.md](https://wiki.jamtronix.com/drum-station/file-formats/index.md#the-edit-buffer). Level has no CC; [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4/index.md) can write it here | code (emulator); measured 26 Dec 2026 (all 27, by sound) |

CPU ports: keys on port 9 (four rows: digits 0–9, the −/COMPARE/SAVE TYPE and +/WRITE/SAVE buttons, MODE, and the
two kit buttons), switches on port 8 (each section's Select switch and the WRITE switch), AUDITION on port 2 (reported
([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp))).

## Program space — no MMU, flat 16-bit, big-endian

MAME builds this CPU as an **MN1880023 with the MMU disabled**, so the program space is a **flat 16-bit space**
and the register file at data `0x00`–`0x5F` is ordinary registers, not bank registers. There is one 32 KB program
ROM at `0x0000`–`0x7FFF`, and **all code and every branch/call target lives in that range** — there is no high
half and no ROM mirror.

The program space is **big-endian**: the reset vector is bytes `0E C0` at `0x0000`, read as `0x0EC0`, and that is
a valid instruction start. This matters when reading the code, because the 16-bit operand of an absolute `br`/`call`
is big-endian too; decoding it little-endian invents targets above the ROM (e.g. an operand `50 E0` reads as the
real `0x50E0`, not `0xE050`). Read correctly, the start-up's absolute calls all land inside `0x0000`–`0x7FFF`.

### Program-space landmarks (code, 20 Dec 2026)

| ID | Address | What |
|---|---|---|
| G1 | `0x0000`–`0x003F` | interrupt/reset vector table (big-endian words, two CPU contexts); reset → `0x0EC0` |
| G2 | `0x0EC0` | reset start-up: stack, device init, then the AUDITION power-on test |
| G3 | `0x3252` | SIO-receive interrupt (MIDI in): byte at data `0x1B` → 32-byte ring buffer at data `0x0200` |
| G4 | `0x33AE` | System Real-Time handler (`0xF8`–`0xFF`), called from the receive interrupt |
| G5 | `0x3289` | MIDI running-status parser; status dispatched at `0x2FAA` (`0xF0`/`0xF7` to the SysEx handlers) |
| G6 | `0x584C` | send one MIDI byte: wait for UART transmit-ready, then write the byte to the SIO data register (data `0x1A`) |
| G7 | `0x58B5` / `0x585C` | transmit the single-program dump / the bulk dump (each called only from the panel dump function) |
| G8 | `0x0DB3` | display multiplex: segment patterns from data `0x3702`/`0x3802`, digit select and LEDs at data `0x00A0` |
| G9 | `0x0493` | the main loop (`0x2F60`) is a round-robin task scheduler: an index at data `0xBF` (cleared at boot, stepped `+2` each loop, byte-wrapped) reads a big-endian handler pointer from this table and calls it, so one task runs per loop. Frequent tasks (key scan, display) are listed several times; unused slots hold a bare `ret` (code) |

Interrupts vector through the big-endian word at `0x0004 + 2n` for level n (second context at `+0x20`); the MIDI
receive is level 9 (vector `0x0016` → `0x3252`).

## Sources

The MAME driver source and the owner's manual (details in [sources.md](https://wiki.jamtronix.com/drum-station/sources/index.md)). No schematic, parts list or
service manual was available.
