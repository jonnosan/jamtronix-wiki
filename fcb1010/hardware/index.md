# Behringer FCB1010: hardware

No unit was opened for this write-up and no schematic was found. The board facts below come from the code of
[jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib), a from-scratch firmware whose author ran it on a real
FCB1010, and from Behringer's manual.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | can be merged into OUT |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO3 | SWITCH 1 | out | 1/4" jack | relay contact (footswitch output) | |
| IO4 | SWITCH 2 | out | 1/4" jack | relay contact (footswitch output) | |
| IO5 | Mains | in | IEC mains inlet | power | 10 W |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controls | 10 numbered footswitches with LEDs, UP and DOWN, two expression pedals | documented |
| P2 | Display | 3-digit LED display, plus status LEDs (DIRECT SELECT, MIDI FUNCTION, CONFIG, SWITCH 1/2, SELECT, NUMBER, VALUE 1, VALUE 2, MIDI CHAN) | documented |
| P3 | MIDI | 5-pin DIN IN and OUT; no THRU, but IN can be merged into OUT | documented |
| P4 | Switching outputs | two 1/4" jacks (SWITCH 1, SWITCH 2), relay contacts | documented |
| P5 | Power | internal supply, IEC mains inlet, 10 W | documented |
| P6 | Size, weight | about 60 × 221 × 687 mm, 4.34 kg | documented |
| P7 | Expression pedals | optical: a strip graded from dark to clear, read by an infrared LED and sensor, not a potentiometer | reported ([el34world](https://el34world.com/Misc/Music/FCB_1.htm)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-family MCU | main processor; MIDI on its own UART | — | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H2 | Winbond W78C032 | the stock MCU | — | inferred (its datasheet is in [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); the author replaced the stock MCU with an AT89C51RD2 for development) |
| H3 | PROM (EPROM-type, one-time programmable) | program memory, socketed | MCU code space | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); [fcb1010.eu](https://www.fcb1010.eu/uno.html)) |
| H4 | 24C16 | 2 KB I²C EEPROM: presets and settings | bit-banged on P3.5 (SDA), P3.4 (SCL) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H5 | ADC0832 | 2-channel 8-bit ADC for the two pedals | CS P1.0, data P1.1/P1.2, clock P3.4 (shared with the EEPROM's clock) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H6 | latches | display, LEDs, key columns, relays | external data `0x1FF8`–`0x1FFF` (see the memory map) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H7 | two relays | SWITCH 1 and 2 | latch at `0x1FFD`, bits 0 and 1 | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |

## Memory map

From [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)'s `hardware.h` and timer code (reported). Its
writes to a latch are bracketed by writes to the dummy-mux address.

| ID | Address (external data) | Contents | Tag |
|---|---|---|---|
| A1 | `0x1FF8` | display/LED common (column) latch | reported |
| A2 | `0x1FF9` | segment latch: the bits of the selected column; six columns cover the three digits and the LEDs | reported |
| A3 | `0x1FFA` | dummy mux (written before and after each latch write) | reported |
| A4 | `0x1FFD` | relays (bits 0–1) and the key-matrix column select (bits 2–7, one bit per column); the keys of the selected column are read on P1.6 and P1.5, so 6 columns × 2 rows = the 12 switches | reported |
| A5 | `0x1FFE` | resets the common and segment latches | reported |
| A6 | `0x1FFF` | resets the relay/key-column latch | reported |

The UART runs from timer 1 with the 8051's double-speed bit set (reported). Program-space layout: unknown (no image
read).

## Sources

Behringer's user manual and [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); details in
[sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md).
