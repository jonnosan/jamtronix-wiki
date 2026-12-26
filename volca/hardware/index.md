# Korg volca bass and volca beats: hardware

The CPU, memory map and peripheral addresses are read from the two firmware images, which have the same shape.
The part number, the unpopulated MIDI OUT and the sync input circuit are from the volca bass service manual; no
beats service manual was found.

## I/O

### volca bass

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker |
| IO2 | MIDI IN | in | not stated | MIDI | |
| IO3 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO4 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO5 | DC 9V | in | DC barrel (9 V) | power | centre positive; optional adaptor |

### volca beats

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO6 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker |
| IO7 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO8 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO9 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO10 | DC 9V | in | DC barrel (9 V) | power | centre positive (symbol on the case); optional adaptor |

### volca fm

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO11 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker |
| IO12 | MIDI IN | in | not stated | MIDI | |
| IO13 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO14 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO15 | DC 9V | in | DC barrel (9 V) | power | centre positive; optional adaptor |

The volca fm has its own page, [volca-fm.md](https://wiki.jamtronix.com/volca/volca-fm/index.md). All three also run on six AA cells.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU core | ARM Cortex-M3, Thumb-2 | code |
| H2 | Microcontroller | bass: Korg house-marked `XV09211YNPV25U` (about 100 pins), 10.000 MHz crystal. [REWORKD](https://github.com/labestiaroot/vbassreworkd) names it a Toshiba TMPM330 | documented (service manual); reported |
| H3 | Program memory | flash at `0x0`. Bass application 65,536 bytes; beats 32,768 bytes | code |
| H4 | RAM | 8 KB at `0x20000000`; initial stack pointer `0x20002000` | code |
| H5 | Build | release builds: no symbols, asserts or source paths | code |
| H6 | MIDI | MIDI IN fitted. Bass: a MIDI OUT footprint with the transmit line routed to the MCU, unpopulated. Beats: a transmit pad on the board | documented (bass service manual); [reported](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/) (beats) |
| H7 | Display | LEDs: a 7-segment display and 16 step LEDs. No framebuffer | documented |

## Chips

| ID | Part / block | Role | Tag |
|---|---|---|---|
| C1 | MIDI UART | base `0x40020000`; transmit data register `0x400200c4`; receive by interrupt into a 256-byte ring | code |
| C2 | NVIC | `0xE000E100` | code |
| C3 | SYNC IN comparator | the jack feeds a transistor comparator that gives the MCU a digital edge, not an audio ADC. This is why the update audio is read as edge timing | documented (bass service manual) |
| C4 | Touch controller (bass) | a separate controller for the touch keyboard. The application image carries an 8 KB programming image for it at `0xE000` and a routine that clocks it into the chip. [REWORKD](https://github.com/labestiaroot/vbassreworkd) identifies a PSoC 1 on I2C | code; reported |

## Memory map

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x0` | vector table: stack `0x20002000`, reset `0x10d` on both models | code |
| M2 | bass `0xAF48` | the eight factory patterns, 256 bytes each | code |
| M3 | bass `0xE000` | touch-controller programming image | code |
| M4 | bass flash `0x10000` up | append journal: pattern pages and the global-settings page | code |
| M5 | beats flash `0x8000`–`0xFFFF` | append journal, 128 pages | code |
| M6 | beats flash `0x10000` up | second bank: factory patterns (found through a pointer at `0x10010`); not part of the system update | code |
| M7 | bass RAM `0x200012b4` | eight pattern memories, 256 bytes each; working pattern at `0x20001ab4`; sequencer run state at `0x200008bc` | code |
| M8 | beats RAM `0x20000000` | the 512-byte working pattern; eight memories at `0x200005f8`, 512 bytes each | code |
| M9 | `0x40020000` | MIDI UART | code |

Key routines, for anyone reading the same builds:

| ID | Routine | bass 1.02 | beats 1.04 |
|---|---|---|---|
| R1 | MIDI transmit enqueue | `0x00001bcc` | `0x00004654` |
| R2 | MIDI receive parser | `0x00001df8` | `0x0000488c` |
| R3 | SysEx reply header | `0x00001c66` | `0x000046f0` |
| R4 | Pattern address for memory n | `0x00006680` | `0x00002ed8` |
| R5 | Update receiver | `0x0000369c` | — |
| R6 | SYNC edge interrupts | `0x0000266c`, `0x000026cc` | — |
| R7 | SYNC self-test | `0x000097cc` | — |

## Sources

The two firmware images and the volca bass service manual. See [sources.md](https://wiki.jamtronix.com/volca/sources/index.md).
