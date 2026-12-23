# Arturia MiniBrute 2S: hardware

No schematic or service manual was used; everything here is read from the firmware image.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | ARM Cortex-M3, STM32F103xC-class | code / inferred |
| H2 | Program memory | about 135.5 KB of code and constants, linked at `0x08004000`; the records used at `0x0803F000` and `0x0803F800` fit a 256 KB part | code; inferred |
| H3 | RAM | SRAM at `0x20000000`; initial stack pointer `0x2000C000` (≈ 48 KB) | code |
| H4 | Build | release build — no debug symbols, asserts or source paths | code |
| H5 | Image serves | both models; a strap on PC15 is read at start-up (`0x0800B044`) | code |

The MCU family is inferred from the SRAM size and the set of STM32F1 peripheral base addresses referenced by the
code (below); no part number is printed in the image.

## Chips

Peripheral blocks by the base addresses the code references (no part is named in the image).

| ID | Part / block | Role | Address | Tag |
|---|---|---|---|---|
| C1 | USB full-speed device | class-compliant USB-MIDI; product ID `0404` for the 2S, `0405` for the MiniBrute 2 | `0x40005C00` (start-up code `0x0800D104`, `0x0800D1A0`) | code |
| C2 | FLASH interface | writes the calibration, the USB serial text and the update marker | `0x40022000` | code |
| C3 | RCC | clocks | `0x40021000` | code |
| C4 | GPIO ports | panel I/O, CS lines, the model strap | `0x40010800` (A), `0x40010C00` (B), `0x40011000` (C), `0x40011400` (D) | code |
| C5 | USART1 | 5-pin DIN MIDI | `0x40013800` | code |
| C6 | ADC1 / ADC2 / ADC3 with DMA | pads and analogue controls (set-up `0x0800C19C`) | `0x40012400`, `0x40012800`, `0x40013C00` | code |
| C7 | key shift registers | 22 keys in 4 bytes, read over SPI2 (`0x0801BCCC`, `0x0801E678`) | on SPI2 | code |
| C8 | SPI1 | a DMA stream with its chip-select pulses on port B (set-up `0x0801F4B0`); probably the CV DAC | `0x40013000` | code; inferred (the DAC) |
| C9 | SPI2 | serial flash (chip select PA8; ID bytes `62 06 13`) and the panel shift registers | `0x40003800` | code |
| C10 | internal DAC | switched off by the factory test; its use was not traced | `0x40007400` | code |
| C11 | display | four characters of 14 segments with dots, 60 segments; character table `0x08022E6C` | – | code |

## Memory map

Flash, base `0x08004000`; `0x08000000` to `0x08003FFF` is not in the update file.

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x08004000` | vector table (SP `0x2000C000`, reset `0x0800DD2D`, default handler `0x0800DD75`) | code |
| M2 | `0x08010498` / `0x080102F4` / `0x08010200` | SysEx dispatch / writes / reads | code |
| M3 | `0x0800ED64` / `0x0800E84C` | pattern data read / write | code |
| M4 | `0x08010DBC` | receive state machine (jump table `0x08010DD0`, finalise `0x08010D24`, value table `0x08010D5A`, answer header `0x080115E4`, serialiser `0x08011610`, byte input `0x08011938`) | code |
| M5 | `0x080117B4` / `0x08011784` / `0x08011814` | Identity Reply builder / header / transmit | code |
| M6 | `0x0800FC54` / `0x0800FBEC` | note-in / note priority | code |
| M7 | `0x0800F914` / `0x0801B8F8` | LED or group by id (table from `0x080229E0`) / single LED | code |
| M8 | `0x0800A904` | settings defaults (id = byte offset) | code |
| M9 | `0x08006120` | flash unlock; used by `0x08020908` and `0x0802088C`, which SysEx can reach, and by `0x08020B3C` (power-on only) | code |
| M10 | `0x0800B84C` | `main()`, with the power-on combinations at `0x0800BDD6` | code |
| M11 | `0x08023174` / `0x08023184` / `0x08023194` | step-encoder acceleration tables; the pad curves are computed (`0x0801DFD0`), not stored | code |
| M12 | `0x08025478` | twelve 16-bit values `0x8000·2^(n/12)`; envelope and LFO tables follow | code |
| M13 | `0x080230A8` (demo names `0x08023114`) | label table for the display | code |
| M14 | `0x080229C0` | `Rst ` and `Calb`, shown by the two power-on combinations | code |
| M15 | `0x08025C0C` | USB device descriptor (VID/PID at `0x08025C14`, ID patched at start-up); name template `0x08025C24`; names `0x08022994` (2S), `0x080229AC` (MiniBrute 2) | code |
| M16 | `0x08025DD0` / `0x0802BFFE` | end of content / image checksum | code |

## Sources

No schematic or service manual; addresses are from the firmware image. See [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md).
