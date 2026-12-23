# Arturia MiniBrute 2S: boot and firmware

## Firmware images

Arturia distribute **one update file for both the MiniBrute 2 and the MiniBrute 2S**. The file is
`minibrute2_Firmware_Update_<version>.led`; the latest is `1.0.18.73` (Feb 2018), and `1.0.12.37` is an earlier
build. Sizes and SHA-256s are in [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md).

The `.led` is plain ASCII hex, two characters per byte, no line breaks. Decoded, it is 80 records:
`<length, 2 bytes, high byte first> 68 74 DA 44 <payload> <checksum, 2 bytes, low byte first>`. The length counts everything after
itself. The checksum is the two's complement of the byte sum of everything between the length and the checksum. All 80 verify in both
builds. (code)

| ID | Records | Payload | Tag |
|---|---|---|---|
| R1 | 68, length `0x081C` | `09 <addr24> 00 00`, `0A 00 00 00 08 00`, 2048 data bytes, `0B <addr24> 08 00`, four zero bytes; addresses `0x004000` to `0x025800` | code |
| R2 | 11, length `0x0010` | an address only, `0x026000` to `0x02B000`; by their form "erase this page" | code; inferred |
| R3 | last, length `0x0828` | page `0x02B800`, all `0xFF` but its last two bytes, then closing `0D` and `0E` fields | code |

The image starts with a Cortex-M3 vector table at `0x08004000`. Code and constants end at `0x08025DD0` (about 135.5 KB; `0x08025F08` in
`1.0.12.37`), and the covered range ends at `0x0802BFFF`. The two bytes at `0x0802BFFE` are an **image checksum**: the 16-bit two's
complement, low byte first, of the byte sum of `0x08004000` to `0x0802BFFD`, with empty bytes as `0xFF`. It is `0x71E2` in `1.0.18.73`
and `0xD074` in `1.0.12.37`. (code)

## Boot sequence

The reset vector is `0x0800DD2D`; `main()` is at `0x0800B84C`. It reads a strap on pin PC15 to learn the model, loads settings, patterns
and chain, reads the keys once, and shows the version (`1.0.18`) on the four-character display. (code)

On the 2S two key combinations are tested at that moment (`0x0800BDD6` to `0x0800BE7C`). **Neither asks first.**

| ID | Held at power-on | Display | What it erases | Tag |
|---|---|---|---|---|
| P1 | **SAVE + COPY + PASTE + ERASE** | `Rst ` | all 64 patterns, the chain and the settings; the settings return to their defaults, the factory patterns do not come back | code; untried |
| P2 | **16 + 32 + 48 + 64** (page buttons) | `Calb` | the pad calibration; all pads fall back to one common threshold. Patterns and settings are kept | code; untried |

The MiniBrute 2 has a power-on reset of its own (`0x0802289C`) with the same erase as P1. (code)

## Firmware update

The update is installed with the MIDI Control Center over USB (documented). The application does not program itself. **The message
`F0 5A 57 6E 28 3C 4E 44 F7`, and command `26` of the SysEx protocol, erase the flash page at `0x0803F800` and write the eight bytes
`FF 95 3A A3 55 5A A5 AA` there**; the application then carries on and never reads them (`0x0802088C`) (code). The likely reading is a
request to a resident bootloader, in the 16 KB below `0x08004000`, to take an update at the next power-on (inferred). **Don't send
either to try it.**

The application also writes its own flash for the USB serial text and the calibration (`0x08020908`). No signature check was found in
the application; what the bootloader checks is not known, as it is not in the file. (code)

**Version between builds:** the two builds differ across the whole image. The version is held as constants: `1, 0, 0x12` where it is put
on the display, and `49 12 00 01` in the Identity Reply, for 1.0.18.73. There is no build date. The label table gains one entry, `Gold`.
(code)

## Open questions

| ID | Question |
|---|---|
| Q1 | What does the resident bootloader do with the marker, and what does it check in a file? |
| Q2 | Do P1 and P2 behave as read? Both are destructive |
