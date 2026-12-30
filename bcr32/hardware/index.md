# Behringer BCR32: hardware

Everything here is from the maker's documents: the user manual (D1) and the open-source hardware documents in
[MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (D3: its MCU interface document,
schematic and READMEs), plus the C sources of the maker's demo application in the same repository, tagged code with
the file named. No unit was examined.

## I/O

All rows: documented (user manual D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT A | out | 5-pin DIN | MIDI | |
| IO3 | MIDI OUT B/THRU | out, thru | 5-pin DIN | MIDI | second out, or thru of MIDI IN and USB |
| IO4 | USB POWER | in | USB-C | power only | **powers the whole unit: runs on USB alone** |
| IO5 | USB POWER/DATA | in, out | USB-C | USB-MIDI and power | **powers the whole unit: runs on USB alone** |
| IO6 | SYNC IN | in | 3.5 mm TRS | clock (tip), start/stop (ring) | |
| IO7 | SYNC OUT | out | 3.5 mm TRS | clock and start/stop | |
| IO8 | CV OUT 1–4 | out | 4 × 3.5 mm TS | CV, 1 V/oct, 0 to +10 V | |
| IO9 | GATE OUT 1–4 | out | 4 × 3.5 mm TS | gate, 5 V or 10 V | |
| IO10 | FOOTSWITCH 1, 2 | in | 2 × 1/4" TS | footswitch | polarity not stated |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry data (MIDI, files, CV and gate levels), dotted arrows control.

### Physical: chips and sockets

The processor and everything that feeds it is digital; analogue levels exist only at the CV and gate outputs. From the maker's hardware documents; how the footswitches reach the processor is inferred.

```mermaid
flowchart LR
  din(["MIDI IN"]):::ext --> cpu["GD32F405"]:::dig
  usb(["USB-C"]):::ext <--> cpu
  cpu --> out(["MIDI OUT A, B/THRU, SYNC OUT"]):::ext
  panel["74HC165 chain: keys, encoders"]:::dig -.-> cpu
  fs(["footswitches, SYNC IN"]):::ext -.-> cpu
  cpu -.-> leds["LED drivers, SSD1306 OLED"]:::dig
  cpu <--> flash["SPI flash, 512 KB"]:::dig
  cpu --> dac["DAC, demultiplexer, sample-and-hold"]:::conv --> cv(["CV OUT 1-4"]):::ext
  cpu --> gate["gate stages"]:::ana --> g(["GATE OUT 1-4"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the GD32F405, stock firmware

One program holds the Zaquencer and the controller. No image has been read: these are the functions the manual describes, and the way they are joined is inferred.

```mermaid
flowchart LR
  inp(["MIDI IN, USB"]):::ext --> thru["THRU, plain or filtered"]:::dig
  inp --> rec["record, transpose, pattern switch"]:::dig --> seq["ZAQ sequencer: tracks, steps"]:::dig
  clk["clock: internal, MIDI, USB or SYNC IN"]:::dig -.-> seq
  wave["wave generator"]:::dig -.-> seq
  panel(["keys, encoders, footswitches"]):::ext -.-> seq
  panel -.-> ctrl["CTRL mode: 64 presets"]:::dig
  seq --> route["output and channel routing"]:::dig
  ctrl --> route
  thru --> ports(["DIN A, DIN B, USB"]):::ext
  route --> ports
  seq --> cv(["CV, GATE"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sequencer (ZAQ) | steps with pitch, velocity, length, delay, chord and two controller values, sent as MIDI and CV/gate | digital, GD32F405 | documented |
| K2 | Controller (CTRL) | each key, encoder and footswitch sends the message assigned to it | digital, GD32F405 | documented |
| K3 | Routing and thru | each track picks its outputs and channel; thru copies DIN or USB input, optionally filtered | digital | documented |
| K4 | Clock | internal, MIDI, USB or analogue sync; SYNC IN's tip is a timer capture input | digital | documented |
| K5 | CV out | one SPI DAC shared between four outputs through a demultiplexer with sample-and-hold | converter | documented |
| K6 | Gate out | three select lines per gate set 0, 5 or 10 V | analogue | documented |
| K7 | Panel | 128 inputs in a shift-register chain; LEDs on five I2C drivers; OLED on SPI | digital | documented |
| K8 | Sound source | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | GigaDevice GD32F405RE, Arm Cortex-M4F, LQFP64 (pin-compatible with the STM32F405Rx); 8 MHz crystal, PLL to 120 MHz | documented (D3) |
| H2 | Program memory | 512 KB on-chip flash | documented (D3) |
| H3 | RAM | 128 KB SRAM plus 64 KB core-coupled (TCM) SRAM; the TCM is not reachable by DMA, and the demo leaves it unused | documented (D3); code (demo `Board/bcr32_demo.sct`, `Board/bsp_midi_uart.c`) |
| H4 | Data flash | 512 KB SPI NOR flash (W25X40CL), on the same SPI bus as the display | documented (D3) |
| H5 | Display | 128 × 32 monochrome OLED, SSD1306 controller, 4-wire SPI | documented (D3) |
| H6 | Controls | 32 push-encoders with 15-LED rings, 16 RGB keys plus single-colour keys, a SELECT encoder with push | documented (D1 p.16–17, D3) |
| H7 | MIDI | 5-pin DIN IN, OUT A, OUT B/THRU (B can mirror MIDI IN and USB) | documented (D1 p.24) |
| H8 | USB | two USB-C sockets: one power only, one power and data. Class-compliant USB-MIDI device with two ports, `BCR-32 CTRL` and `BCR-32 ZAQ`; USB full speed; no USB host | documented (D1 p.24, D3) |
| H9 | CV OUT 1–4 | 3.5 mm TS; 1 V/oct, 0 to +10 V | documented (D1 p.18, p.24) |
| H10 | GATE OUT 1–4 | 3.5 mm TS; 5 V or 10 V, chosen in the ZAQ settings | documented (D1 p.17, p.24) |
| H11 | SYNC IN | 3.5 mm TRS: clock on the tip, start/stop on the ring; 1, 2, 4, 24 or 48 PPQN | documented (D1 p.17, p.24) |
| H12 | SYNC OUT | 3.5 mm TRS: clock on the tip, start/stop on the ring; 1, 2, 4, 24 or 48 PPQN | documented (D1 p.17, p.24; D3 for the contacts) |
| H13 | FOOTSWITCH 1, 2 | 6.35 mm TS; polarity not stated | documented |
| H14 | Power | USB-C only, from either socket. Voltage and current draw are not stated | documented |
| H15 | Inputs | no CV or gate inputs: besides MIDI and USB, only SYNC IN and the two footswitches | documented (D1 p.24, D3) |

Sync input threshold, impedance and shortest pulse, and the sync output's level and pulse width, are not stated.

## Chips

| ID | Part | What it does | Address | Tag |
|---|---|---|---|---|
| C1 | GD32F405RE | everything: sequencer, controller, MIDI, USB | — | documented (D3) |
| C2 | SPI NOR flash, 512 KB, 4 KB erase sectors | device data and the factory CV calibration (see the memory map) | SPI1, chip select PC7 | documented (D3) |
| C3 | SSD1306 | display controller | SPI1, chip select PC12 | documented (D3) |
| C4 | 5 × HT16K33 | LED drivers: one for the keys, four for the encoder rings (one per row of eight) | I2C 0x70, 0x72–0x75 | documented (D3) |
| C5 | 16 × 74HC165 | shift-register chain reading every key, encoder push and encoder phase (128 inputs) | GPIO PA5–PA7 | documented (D3) |
| C6 | one SPI DAC and a 4-way demultiplexer with sample-and-hold | the four CV outputs, 0–10 V | SPI2; select PC0–PC1, enable PB10 | documented (D3) |
| C7 | gate output stages | three select lines per gate set 0 V, 5 V or 10 V | GPIO | documented (D3) |
| C8 | SWD debug connector | SWDIO PA13, SWCLK PA14. The SWO pin (PB3) is joined to PB11 by a board routing error, so trace output is not available | — | documented (D3) |

The MIDI ports are UARTs at 31,250 baud: IN and OUT A on one, OUT B on a transmit-only second; SYNC IN's tip is a
timer capture input and its ring an interrupt pin (D3) (documented).

### Pin map

The GD32F405RE in LQFP64, by function.

All rows: documented (D3, MCU interface document), unless a row says otherwise.

| ID | Function | Pins | Peripheral |
|---|---|---|---|
| P1 | USB-MIDI (the data USB-C socket) | PA11 D−, PA12 D+ | USBFS, full speed, device only |
| P2 | MIDI IN, MIDI OUT A | PA3, PA2 | USART1, 31,250 baud, 8N1 |
| P3 | MIDI OUT B | PC6 | USART5, transmit only |
| P4 | key and encoder scan (16 × 74HC165) | PA7 parallel load, PA5 clock, PA6 serial data in | GPIO, bit-banged |
| P5 | SELECT encoder | PA15 phase A, PA4 phase B | GPIO, read directly, outside the chain |
| P6 | LED drivers (5 × HT16K33) | PB8 SCL, PB9 SDA | I2C0 |
| P7 | OLED (SSD1306) | PB13 SCK, PB15 MOSI, PC12 CS, PB12 data/command, PA8 reset | SPI1 |
| P8 | SPI NOR flash | PB13 SCK, PB14 MISO, PB15 MOSI, PC7 CS | SPI1, shared with the OLED |
| P9 | CV DAC | PC10 SCK, PB5 data, PC11 CS | SPI2, transmit only |
| P10 | CV demultiplexer | PC0, PC1 select CV 1–4; PB10 enable (low enables, high holds all four) | GPIO |
| P11 | GATE 1–4, three lines each (0 V, 5 V, 10 V) | GATE 1 PC4/PC3/PC2; GATE 2 PC9/PC8/PC5; GATE 3 PB6/PB1/PB0; GATE 4 PC15/PC14/PC13 | GPIO; GATE 4's are backup-domain pins with weak drive |
| P12 | SYNC IN | PA9 tip (clock), PA10 ring (start/stop) | TIMER0 channel 1 capture; EXTI line 10 |
| P13 | SYNC OUT | PA0 tip (clock), PA1 ring (start/stop) | GPIO |
| P14 | FOOTSWITCH 1, 2 | PB4, PB7 | GPIO |
| P15 | power supply status | PD2 | GPIO input |
| P16 | SWD | PA13 SWDIO, PA14 SWCLK | debug port |
| P17 | boot pins | BOOT0 low (start from main flash); PB2 (BOOT1) and PB11 unused | — |
| P18 | crystal | PH0, PH1, 8 MHz | HXTAL |

A gate is 0 V with only its 0 V line high, 5 V with only its 5 V line high, and 10 V with both the 5 V and 10 V lines
high (documented). The CV DAC has a gain register (`0x04`) and a 16-bit data register (`0x08`) (documented). The demo
drives it at its nominal scale, 0 V at code 0 and 10 V at 65535 (documented, demo README).

## Memory map

From the maker's demo firmware: its linker files and README (D3). They describe the layout that the demo firmware
must respect, so they also describe the boot loader and the areas the official firmware keeps (documented). How the
official application uses sectors 4 and 5 is not stated.

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | `0x08000000`–`0x0800FFFF` (internal flash sectors 0–3, 64 KB) | boot loader; never written by a firmware update. Its last word, `0x0800FFFC`, points to a block holding its entry address and the validity marker `0x0B0C3204` | documented; code (demo `App/boot_jump.c`) |
| M2 | `0x08010000`– (sector 4 on) | the application. It starts with a pointer and a 16-byte software information block that the boot loader checks before jumping to it ([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#F2)) | documented; code (demo `Board/startup_bcr32.s`) |
| M3 | `0x08020000`–`0x0803FFFF` (sector 5, 128 KB) | free in the demo layout; the demo's linker file allows the application 192 KB (sectors 4–5) | documented; inferred (that the official application occupies part of it) |
| M4 | `0x08040000`–`0x0807FFFF` (sectors 6–7, 256 KB) | device presets and settings (the demo's linker file calls it the EEPROM emulation area) | documented |
| M5 | `0x20000000`–`0x2001FFFF` | SRAM, 128 KB | documented |
| M6 | SPI flash `0x000000`–`0x04FFFF` (sectors 0–79, 320 KB) | device data: presets, settings and factory information, with the CV calibration in sector 50 (`0x032000`). The demo's flash driver refuses to program or erase this range | documented (demo README); code (demo `Board/bsp_flash.h`, `Board/bsp_flash.c`) |
| M7 | SPI flash `0x050000`–`0x07FFFF` (sectors 80–127, 192 KB) | free in the demo layout; what the official firmware keeps there is not stated | documented |

Where the 192 Zaquencer patterns and 64 controller presets are stored is not stated: the maker's demo marks both M4 and M6 as holding presets and settings.

## Sources

[sources.md](https://wiki.jamtronix.com/bcr32/sources/index.md): the user manual D1 for the specifications; the maker's
[MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (D3: README, MCU interface document,
schematic, and the demo application's sources and linker files) for the chips, pin map and memory map.
