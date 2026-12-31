# MOTU 828 (2024, USB-C): boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | an SPI NOR flash holding this image and the FPGA bitstream; the exact part was not read | inferred |
| B2 | Image read | the v1.1.8+2458f7dace00 update, 5,787,584 bytes ([sources.md](https://wiki.jamtronix.com/motu-828-2024/sources/index.md)) | code |
| B3 | Container | a brand-new MOTU format, ASCII magic **`MOTU828`**: a 64-byte header then one payload, then a trailer | code |
| B4 | Later releases | whether a build after v1.1.8 exists was not checked | — |

### The `MOTU828` container

A thin 64-byte header wraps a single standard **ARM ELF32** executable, followed by a 192-byte trailer. Parsed from
scratch; the payload is **not encrypted** (the ELF is plaintext and parses cleanly).

| ID | File offset | Contents | Tag |
|---|---|---|---|
| K1 | `0x00` | ASCII magic `MOTU828\0` | code |
| K2 | `0x0C` | format/major version = 1 | code |
| K3 | `0x10` | section count = 1 (one payload) | code |
| K4 | `0x14` | length of the version-string field = 8 | code |
| K5 | `0x18` | ASCII `2458f7dace00` (the 12-char git hash from the build string) | code |
| K6 | `0x24`–`0x3B` | `0xFF` padding | code |
| K7 | `0x3C` | little-endian `0x00584EC0` = 5,787,328 = the ELF payload length | code |
| K8 | `0x40` | the ELF payload begins (its length is the field at `0x3C`) | code |
| K9 | `0x584F00` | a 192-byte trailer: a signature/digest, not decoded (not a standard RSA-2048/SHA-2 size; entropy ≈ 7.05 bits/byte) | code |

The ELF payload is ELF32, little-endian, `ET_EXEC`, machine ARM, entry `0x84000000`, EABIv5 hard-float, with ARMv7-A
"7VE" attributes (TrustZone + Virtualization, Thumb-2, VFPv4, NEON) — a Cortex-A15-class MPU. It carries the MPU
application, the C66x DSP image, the PowerVR GPU image and the Lattice FPGA bitstream as named sections (the full map
is in [hardware.md](https://wiki.jamtronix.com/motu-828-2024/hardware/index.md#memory-map)). [code]

## Interesting strings

From the v1.1.8+2458f7dace00 update ([B1](https://wiki.jamtronix.com/motu-828-2024/sources/index.md#B1)); curated, not every string. Addresses are file offsets in
the `.update` file, as in the container table above; the ELF payload starts at `0x40` ([K8](#K8)). The firmware logs
in plain C strings with `INFO:`, `DEBUG:` and `ERROR:` prefixes; where they go (a USB serial console is likely) is
inferred.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x584A89 | version | GCC: (Arm GNU Toolchain 13.2.rel1 (Build arm-13.7)) 13.2.1 20231009 | the compiler that built the payload ([hardware H2](https://wiki.jamtronix.com/motu-828-2024/hardware/index.md#H2)) |
| W2 | 0xC5D0 | version | %lu.%lu.%lu+%c%c%c%c%c%c%c%c%c%c%c%c | the version format: three numbers, then the 12-character build hash, as in `1.1.8+2458f7dace00` ([K5](#K5)) (inferred) |
| W3 | 0xC5F8 | test mode | INFO: Factory Test Mode; INFO: Normal Run Mode; INFO: Erasing all settings | the run modes named at start-up; entry not determined ([S5](#S5)) |
| W4 | 0xCA7C | loader | INFO: Booting Into Recovery Mode... | the recovery path; entry not determined ([S5](#S5), [U4](#U4)) |
| W5 | 0xCDA0 | loader | INFO: Programming FPGA; ERROR: FPGA MISO not high before programming; ERROR: FPGA CDONE not high after programming | the iCE40 load and its checks ([S3](#S3)) |
| W6 | 0xC538 | loader | DEBUG: Start a SW force wakeup for DSP … DEBUG: Enable DSP Clock; DEBUG: DSP Loaded | the C66x DSP start-up ([S4](#S4)) |
| W7 | 0xC648 | menu | Sample Rate, Clock Source, Word Clock, Optical Expander Mode … Meter View, Display, Factory Reset, Confirm, Cancel, Device name:, Serial number:, Firmware version: | the front-panel settings menu |
| W8 | 0xCCFC | status | INFO: Factory Reset... | logged when the settings are erased ([menu-map TC2](https://wiki.jamtronix.com/motu-828-2024/menu-map/index.md#TC2)) |
| W9 | 0xD754 | test mode | INFO: Test Front panel | a front-panel test; entry not found (inferred) |
| W10 | 0xD854 | debug | mdio read, mdio write, recovery, factory, backlight, contrast, brightness, saturation, detach, attach; INFO: Command Not Recognized | command words of the diagnostic shell, each beside its log line (inferred); how the shell is reached was not determined ([menu-map TC2](https://wiki.jamtronix.com/motu-828-2024/menu-map/index.md#TC2)) |
| W11 | 0xDAFC | status | INFO: Got SysEx Property Set (key: %u, idx: %u len: %u) | the host SysEx property set ([README F6](https://wiki.jamtronix.com/motu-828-2024/index.md#F6)) |
| W12 | 0xDA38 | errors | No Error, Unrecoverable Error, Hard Fault, Memory Fault, Bus Fault, Usage Fault, MMU Fault, Imprecise Fault | fault names, printed after `DSP: %s` or `IPU: %s` (inferred) |

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| S1 | ROM / SPI | the SoC's boot ROM loads the image from SPI NOR; the boot stub lives in on-chip SRAM (`.boot` at `0x40300000`) | code (the section); inferred (the ROM path) |
| S2 | MPU bring-up | the Cortex-A15 application starts at `0x84000000` and brings up the clocks, DPLLs, PMIC and SmartReflex, and the DDR | code (the DRA7 clock/PMIC strings) |
| S3 | FPGA program | the MPU programs the Lattice iCE40 Ultra over SPI ("Programming FPGA", "FPGA CDONE not low/high…") | code |
| S4 | DSP + GPU | the MPU loads and starts the C66x DSP ("DSP Loaded") and brings up the PowerVR GPU for the colour LCD | code |
| S5 | modes | the strings name a "Normal Run Mode", a "Factory Test Mode" and a "Booting Into Recovery Mode…"; how each is selected was not determined | code (the modes exist); not determined (the entry) |

A debug/diagnostic shell is present in the firmware (I2C, PHY, panel and power commands), and a factory/recovery path
with **destructive items** (a factory reset that erases all settings). How any of these is entered was not determined,
and nothing was tried on a unit. See [menu-map.md](https://wiki.jamtronix.com/motu-828-2024/menu-map/index.md#take-care).

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Normal method | through MOTU's host software / the Discovery app over USB; the file is served from MOTU's CDN | documented; code (the CDN file) |
| U2 | Container | the `MOTU828` header, one ARM ELF payload, and a 192-byte trailer (above) | code |
| U3 | Signing | the 192-byte trailer is a signature/digest, not decoded; the payload itself is not encrypted, and nothing here proves or disproves a check at install or boot | code |
| U4 | Recovery | a "Recovery Mode" is named in the strings; how it is entered and what it accepts were not determined | code (the mode exists); not determined |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the 192-byte trailer is (the signature scheme), and whether anything verifies the image at install or boot |
| Q2 | How the factory, test and recovery modes are entered (a power-on key combination, a flag, or the USB serial console) |
| Q3 | The exact SPI-NOR part, the DDR part and size, and the DRA7/AM57xx part and speed grade |
| Q4 | The role of the Cortex-M4 "IPU" core |
