# Behringer TD-3: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 1/4" TRS | analogue audio, mono unbalanced | +8 dBu max; the controls page calls it TS |
| IO2 | PHONES | out | 3.5 mm TRS | analogue audio, headphones; mono or stereo not stated | |
| IO3 | FILTER IN | in | 3.5 mm TS | analogue audio, mono unbalanced | replaces the VCO; +12 dBu |
| IO4 | SYNC IN | in | 3.5 mm TS | analogue clock and start/stop | above 2.5 V |
| IO5 | CV OUT | out | 3.5 mm TS | CV (pitch), 1 V/oct | +1 to +5 V |
| IO6 | GATE OUT | out | 3.5 mm TS | gate | 0 V off, +12 V on |
| IO7 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO8 | MIDI OUT/THRU | out, thru | 5-pin DIN | MIDI | |
| IO9 | USB | in, out | USB-B | USB MIDI | does not power the unit (the documents list other power sources only); no USB audio |
| IO10 | DC input | in | DC barrel (9 V) | power | centre negative; 670 mA |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voice | one analogue VCO (saw / square), a low-pass VCF, envelope, accent, analogue distortion | documented |
| H2 | Processor | **GigaDevice GD32F350C8T6**, an Arm Cortex-M4 | reported ([mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf)); consistent with the code |
| H3 | Program flash | 64 KB on chip (from the part number); the application is 45,764 bytes and a 10 KB loader sits below it | inferred; code |
| H4 | RAM | 8 KB on chip; the application's initial stack is 0x20001A20 | inferred; code |
| H5 | Settings and pattern storage | an I2C serial EEPROM, bus address 0xA0 (8-bit form), 16-bit addressing, 5 ms after each write | code |
| H6 | Pitch CV | a timer PWM output filtered to a voltage, not a DAC; slides are made in software | reported ([mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf)); code (the PWM compare register is written directly) |
| H7 | USB | full-speed device, class-compliant MIDI; VID 0x1397, PID **0x1226** running, **0x1227** in the loader; device release 0x0200; product "TD-3", vendor "Behringer" | code; measured 15 Dec 2026 (the loader PID reported) |
| H8 | DIN MIDI | one UART (USART0) for MIDI IN and OUT/THRU | code |
| H9 | Panel read by the processor | TEMPO, the TRACK / PATTERN GROUP and MODE switches (on ADC channels) and 24 keys; the sound and distortion knobs are not read | measured 15 Dec 2026 (test mode) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| X1 | GD32F350C8T6 | the processor | — | reported |
| X2 | serial EEPROM (part not identified) | settings, patterns, calibration | I2C 0xA0 | code |

## Memory map

From the code of firmware 1.3.7: the vector table, the linked addresses and the peripheral registers the code
touches. Internal flash and RAM follow the GD32F3x0 family map.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | 0x08000000–0x080027FF | the loader (10 KB); never in an update file | code (the application is linked above it) |
| A2 | 0x08002800–0x0800DAC3 | the application (1.3.7), starting with its vector table | code |
| A3 | 0x1FFFF800 | the flash read-protection option byte, which the application sets (see [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md)) | code |
| A4 | 0x20000000–0x20001FFF | RAM (8 KB) | inferred (the family's map; the stack and every RAM address the code uses fall inside it) |
| A5 | 0x40000034 | the pitch PWM's compare register (timer 1, channel 0) | code |
| A6 | 0x40012C34 | the second PWM's compare register (timer 0, channel 0), driven by CC 74 on one variant (1.3.7 only; not used by 1.2.6) | code |
| A7 | 0x40013800 | USART0, DIN MIDI | code |
| A8 | 0x40022000 | the flash controller | code |
| A9 | 0x48000410 | GPIO B inputs: bit 15 is the hardware-variant strap read at start-up (1.3.7 only; not used by 1.2.6) | code |

The byte layout of the EEPROM — the 64 patterns, the settings block and the calibration — is in [file-formats.md](https://wiki.jamtronix.com/td-3/file-formats/index.md).

## Sources

The processor and the PWM pitch CV come from [a published mod guide](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf); everything else
from the firmware code and from tests on a unit.
