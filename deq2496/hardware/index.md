# Behringer DEQ2496: hardware

V2 hardware unless said otherwise. Addresses are runtime addresses in firmware 2.5.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN IN L, R | in | 2 × XLR | mono balanced each | 22 kΩ, max +12 or +22 dBu |
| IO2 | MAIN OUT L, R | out | 2 × XLR | mono balanced each | 100 Ω, max +12 or +22 dBu |
| IO3 | AUX OUT L, R | out | 2 × 1/4" TRS | mono balanced each | 100 Ω, max +12 dBu |
| IO4 | RTA/MIC IN | in | XLR | mono balanced | 2 kΩ, switchable +15 V phantom |
| IO5 | DIGITAL IN 1 | in | XLR | digital stereo (AES/EBU or S/PDIF) | 110 Ω |
| IO6 | DIGITAL OUT 1 | out | XLR | digital stereo (AES/EBU or S/PDIF) | 110 Ω |
| IO7 | DIGITAL IN 2 | in | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO8 | DIGITAL OUT 2 | out | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO9 | WORDCLOCK IN | in | BNC | clock | 44.1–96 kHz |
| IO10 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO11 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO12 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO13 | Mains | in | IEC | mains power | 85–250 V |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor (V2) | Analog Devices Blackfin ADSP-BF531 | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code (the instruction set) |
| H2 | Host processor (V1) | an ARM core: the 1.4 application opens with an ARM exception vector table | code |
| H3 | Audio DSPs | 2 × Analog Devices ADSP-21065L (SHARC) | reported |
| H4 | Program flash | 512 KB, SST39SF040 | reported; code (its unlock sequence) |
| H5 | RAM | 2 MB SDRAM | reported |
| H6 | Converters | AKM 24-bit (AK5393 ADC, AK4393 DAC, AK4524 codec), AK4114 digital audio transceiver | reported |
| H7 | Display | 320 × 80 monochrome LCD with no controller of its own (see M6) | code |
| H8 | MIDI | DIN in, out and thru on the UART | documented; code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | SST39SF040 | program, presets, settings, boot logo | async bank 0, `0x2000_0000` | code |
| C2 | ADSP-21065L (A) | audio DSP | async bank 1, `0x2010_0000` | code; that it is the DSP's host port is inferred |
| C3 | ADSP-21065L (B) | audio DSP | async bank 2, `0x2020_0000` | code; inferred as C2 |
| C4 | AKM converters / AK4114 | audio I/O | SPI (master, 16-bit words) | code (the SPI set-up); the target inferred |

## Memory map

From the code: the application's boot-stream block headers give every load address, and the code's own
accesses give the rest.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x0000_8000`–`0x0006_B312` | SDRAM: application code and data (the boot stream loads them here) | code |
| M2 | `0x2000_0000`–`0x2007_FFFF` | flash: JEDEC unlock at `0x2000_5554` / `0x2000_AAAA` (the chip's `5555` / `2AAA`). Accesses up to `0x200F_BFFF` also occur, presumably a mirror reaching the preset and settings areas | code; the mirror inferred |
| M3 | `0x2010_0000`, `0x2020_0000` | the two SHARCs: a 32-bit word moved as four byte accesses to one address, register = offset ÷ 2 | code |
| M4 | `0xFF80_6000`–`0xFF80_7937` | L1 data, zero-filled at boot: DMA buffers for SPORT0 receive (`0xFF80_6010`), SPORT1 transmit (`0xFF80_6024`) and the **LCD frame** (`0xFF80_6038`, 6,400 bytes) | code |
| M5 | `0xFFA0_8000`–`0xFFA0_8211` | L1 instruction memory: the start-up code (the entry point) | code |
| M6 | PPI + DMA channel 0, timers 0 and 1 | **the LCD is driven directly**: the PPI streams the frame buffer in an endless DMA loop; timer 0 is the line pulse and timer 1 the frame pulse (every 80 lines) | code; the pulse roles inferred from their periods |
| M7 | Timer 2 (PWM, period 1,000) | set from the CONTRAST value | code; that it is the LCD bias is inferred |
| M8 | SPORT0 receive and transmit, SPORT1 transmit | 32-bit words, small 4-word DMA loops: the running link to the DSPs or converters | code; the role inferred |
| M9 | UART | MIDI; the receive state machine reads `UART_RBR` (`0xFFC0_0400`) | code |
| M10 | GPIO | pins 2, 6 and 7 inputs, the rest outputs | code |

## Sources

Chip list from [Malvineous' write-up and photo](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) of the main board; everything else from the 2.5 code
([sources.md](https://wiki.jamtronix.com/deq2496/sources/index.md)).
