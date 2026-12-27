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
