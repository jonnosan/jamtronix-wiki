# Behringer DSP2024P: hardware

From the firmware (the version 1.01 program EPROM) and the board photos in the dump. There is no schematic; chip
roles come from how the firmware drives them and from the photos. The DSP2024P shares its design with the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/hardware/index.md); differences are noted.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor | an 8051-family MCU, **8032-class**, a Philips part | code (the 8051 code and SFR use); reported (the Philips PLCC, from the dump's CPU photo) |
| H2 | Audio DSP | a **Texas Instruments TMS57002** (`TMS57002DPHA`) | reported (the dump's DSP photo) |
| H3 | Program memory | a **128 KB EPROM, Holtek HT27C010**, socketed; two 64 KB 8051 banks | code (the image is two banks); reported (the part) |
| H4 | Delay / work RAM | a **Hitachi HM514400** 4 Mbit DRAM | reported (the dump's photo) |
| H5 | CPU RAM | 256 bytes on-chip (8032-class); every `MOVX` is memory-mapped I/O, not a RAM | code |
| H6 | Non-volatile store | an I²C serial EEPROM for the presets and settings (as on the DSP1000P) | inferred (the DSP1000P uses one; not separately confirmed here) |
| H7 | Display | a **4-character alphanumeric display**, driven from XDATA `0x3f0` | code |
| H8 | Panel input | a key matrix and a data wheel (as on the DSP1000P) | inferred |
| H9 | MIDI | DIN in/out/thru on the MCU's UART; MIDI is handled on the serial interrupt | code |

Unlike the DSP1000P's 2½-digit numeric readout, the DSP2024P has a **4-character alphanumeric** display: the
menu labels (`CHAN`, `OMNI`, `MONO`, `EXTN`, …) are stored as plain 4-byte strings in the ROM.

## The data-line scramble

The EPROM's **data lines D3 and D4 are crossed** between the chip and the CPU, exactly as on the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/hardware/index.md): every byte read straight off the chip has bits 3 and 4 exchanged, and
swapping them back gives plain 8051 code. Before the swap was known the image disassembled to only ~19 functions;
after it, bank 0 gives 258. The address lines are not crossed. This is a board-level wiring choice shared across
the Virtualizer family [code].

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Philips 8051-family MCU (8032-class) | the host: panel, MIDI, DSP and store control | code; reported (the maker) |
| C2 | Holtek HT27C010 (128 KB EPROM) | the program, two 8051 banks | code; reported |
| C3 | TI TMS57002 | the audio DSP | reported |
| C4 | Hitachi HM514400 (4 Mbit DRAM) | delay / work memory for the DSP | reported |

## Memory map

| ID | Space | Address | Contents | Tag |
|---|---|---|---|---|
| M1 | code | `0x0000`–`0xFFFF`, banked | 8051 code; the reset vector at `0x0000` jumps to the initialiser at `0x179d`; two 64 KB banks, bank-switched | code |
| M2 | internal RAM | `0x00`–`0xFF` | the only CPU RAM: stack near `0xCE`, bit-addressable mode/status flags (e.g. the DSP-ready bit `0x19`), working buffers | code |
| M3 | external (MOVX) | XDATA `0x20` | the DSP host-port command register (written `0x7f` at init) | code |
| M4 | external (MOVX) | XDATA `0x3f0`–`0x3f5` | the 4-character display controller | code |
| M5 | I²C | a serial EEPROM | presets and settings | inferred |

The MCU sets port P2 = `0x80` at init (A15 high), selecting the external peripherals — the same arrangement as
the DSP1000P [code].

## Interrupts

| ID | Vector | Handler | Tag |
|---|---|---|---|
| I1 | reset (`0x0000`) | jumps to the initialiser at `0x179d`: stack, ports, DSP boot, then the main loop at `0x0400` | code |
| I2 | serial / UART (`0x0023`) | MIDI receive and transmit | code |
| I3 | timers / PCA | display multiplex and panel scan (as on the DSP1000P) | code; inferred |

## Sources

No schematic or service manual. The MCU facts are from the firmware; the chip identities are from the board
photos in the community dump (details in [sources.md](https://wiki.jamtronix.com/dsp2024p/sources/index.md)).
