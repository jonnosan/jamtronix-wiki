# Behringer Virtualizer 3D FX2000: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer 3D FX2000 User Manual | Music Group era, 28 pages | Behringer's PDF, hosted by a retailer at [junocdn](https://imagescdn.juno.co.uk/manual/493489-01U.pdf) | controls, effect list, SETUP pages, MIDI chart and controller table, specifications |
| D2 | FX2000 Virtualizer 3D Quick Start Guide, multi-language | Rev. 2, July 2010 | [Behringer's media server](https://cdn-media.empowertribe.com/95e84a962ab04fa9889ad56d1a16917b/IMPL%20Grap%20PH_P0A3P_QSG%20Web%20EN%20A4_2010-07-08_Rev.2.pdf) | hook-up only; its file name carries the code `P0A3P`, also printed on the main board ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md#C9)) |
| D3 | FX2000 Virtualizer 3D Quick Start Guide, Chinese, with the preset sheet | V 9.0, 2023 | [Behringer's media server](https://cdn-media.empowertribe.com/7c5e6c4bbfb245ba9cedec72402460a7/QSG_BE_0828-AAG_FX2000_CN.pdf), product 0828-AAG | the factory preset names, numbered I.001–I.100 and U.001–U.100 |
| D4 | STM32F103xC/D/E data sheet; the F101xC, F105 and F107 data sheets | current ST editions | ST: [STM32F103RC](https://www.st.com/resource/en/datasheet/stm32f103rc.pdf), [STM32F101RC](https://www.st.com/resource/en/datasheet/stm32f101rc.pdf), [STM32F105RC](https://www.st.com/resource/en/datasheet/stm32f105rc.pdf) | the controller's pins (Table 5, the 64-pin LQFP column) and memory map |
| D5 | PM0075, STM32F10xxx flash memory programming manual | current ST edition | [ST](https://www.st.com/resource/en/programming_manual/pm0075-stm32f10xxx-flash-memory-microcontrollers-stmicroelectronics.pdf) | read protection and the option-byte register (section 2.4.1) |
| D6 | AN2606, STM32 microcontroller system memory boot mode | current ST edition | [ST](https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf) | the factory boot loader that BOOT0 selects |
| D7 | DSP56303EVM user's manual | Motorola | Motorola / Freescale (now NXP) | the DSP563xx debug (OnCE/JTAG) header: 14 pins (Table 3-6) |

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | the controller's whole flash: update loader, application (with the DSP's program) and one unit's presets; build string dated September 2009 | 262,144 | `abc8c8e60e66ec930cb06a31c53b95e4527dfc22fa68084fe35c20c940fc447c` | read from a unit over SWD, three reads alike; the top seven pages hold that unit's presets, so another unit's read differs there |

Behringer has issued no FX2000 firmware (searched 16 Dec 2026: the maker's site and download servers, owners'
forums). The nearest relative read here is the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/sources/index.md), version 1.01, a different design.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A multimeter, unit unpowered | continuity of the header X25 and the controller's pins to ground |
| T2 | Photographs of the opened board | the chip markings and the tracks from X25 |
| T3 | A Raspberry Pi Debug Probe (CMSIS-DAP) on X25, at 200 kHz | the SWD read: the ID code, the option bytes and the flash, read only |
| T4 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `ARM:LE:32:Cortex` | the decompile of the loader and the application ([Ghidra quick start](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#ghidra-quick-start)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | no public reverse-engineering of the FX2000's firmware, SysEx or board was located. The Virtualizer relatives read here are the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) and the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) |
