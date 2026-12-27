# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader; the FPGA's configuration(s) and the DSP's program in the 2 MB serial flash | code; reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html), the chips) |
| B2 | Latest release | v1.01 (29 Nov 2012) is the Hybrid's, per owners' posts; the FireWire 828mk3's last release is v1.06, offered by MOTU | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)); documented ([MOTU download](https://motu.com/en-us/download-center/download/149)) |
| B3 | Images read | the Hybrid's v1.01 (`828mk3Hybrid.bin`, 998,296 bytes) and the FireWire 828mk3's v1.06 (`828mk3.bin`, 693,612 bytes) — see [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md) | code |
| B4 | FireWire v1.06 layout | three sections, all byte-sum checks matching: the ARM application (245,760 bytes, to internal flash from `0x4000`); the FireWire FPGA bitstream (283,776 bytes, an XC3S500E configuration, to the serial flash); the DSP program (163,680 bytes, to the serial flash). **No USB FPGA section** — the FireWire-only model carries a single FPGA configuration, where the Hybrid carries two | code |

## Boot sequence

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | Normal | the boot loader validates the application and runs it | inferred |
| S2 | Invalid application | if the application fails its check the unit shows **"CPU not valid, update firmware"** and stops in the boot loader (its screen reads "828 BootLoader v1.01"). An application whose flash has lost retention after years unpowered lands here | measured 27 Dec 2026 |
| S3 | Forced update mode | holding the front-panel **Page** knob at power-on enters the boot loader | measured 27 Dec 2026; documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware)) |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Documented method | MOTU's firmware updater application; the FireWire 828mk3 updates over FireWire, the Hybrid over USB | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | How the updater actually talks | MOTU's updater (one unified "FX Updater" binary for the whole mk3 family) carries the per-model images and flashes **over USB-HID**, using the protocol in the table below; it selects the image file from the boot loader's reported USB version number | code |
| U3 | File format | a 24-byte header (a magic word, the header length, the byte count that follows, an image checksum, a packed version number, a build date), then a list of sections. Each section begins with a per-record header (its length is the record's second word, `0x1c` bytes on v1.06) whose first five words are id, header size, data length, type (internal/byte-addressed or external/block-addressed), load address (a byte address, or a 528-byte block number); the section's data follows | code |
| U4 | Signing | only byte sums and a CRC-16 in the file and in the update protocol; no cryptographic signature seen. The boot loader itself is not in the update file | code |

## USB boot loader and its flash protocol

The board carries an internal USB Type-B socket wired to the microcontroller, and the microcontroller presents a
class-compliant **USB-HID** interface on it. This is a flash and recovery path over USB that needs no vendor driver,
on a model whose rear panel is FireWire only.

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Identity | in the boot loader the unit enumerates as `VID 0x07FD / PID 0x0003`, product string "828mk3 Bootloader", manufacturer "MOTU", USB version number `0x16`, vendor usage page `0xFF00` | measured 27 Dec 2026 |
| H2 | Driver | class-compliant HID — it binds with a plain cross-platform HID library, no vendor driver. (MOTU's own updater does not offer this model over USB; it maps only the Hybrid models to an image by version number, so a custom tool speaking the protocol below is what reaches the FireWire model's boot loader) | measured 27 Dec 2026; code |
| H3 | Report framing | report id 0, fixed 64-byte reports. A command is four 32-bit little-endian words (opcode, arg1, arg2, flags) followed by up to 48 data bytes. A reply is a 64-byte report: byte 0 report id, byte 1 `0x10 \| opcode`, bytes 2–4 zero, **payload from byte 5** (read-back data, or the verify value). Every command returns one reply, the LCD write included | code; measured 27 Dec 2026 |
| H4 | Verified link | a read-only HID probe drove the boot loader on a real unit: the LCD-write opcode put a chosen string on the front panel; read-back returned the microcontroller's exception-vector table from memory; and a region's additive sum and CRC-16, computed on the host, matched the values the verify opcodes returned. Reads, verify and the LCD write are confirmed on hardware; a full reflash with the write/commit opcodes has not been performed | measured 27 Dec 2026 |

Protocol opcodes (first command word), read from the updater and partly confirmed on hardware:

| ID | Op | Meaning | Tag |
|---|---|---|---|
| P1 | 4 | write data (up to 48 bytes per report, at an offset within the current chunk) | code |
| P2 | 6 | commit/erase an external-flash region, addressed in 528-byte blocks | code |
| P3 | 8 | commit/erase an internal-flash region, addressed in bytes | code |
| P4 | 5, 7 | read back a region (paged, or linear) | code; measured 27 Dec 2026 |
| P5 | 9, 0xA | verify a region by additive byte-sum (internal, external) | code; measured 27 Dec 2026 |
| P6 | 0xB, 0xC | verify a region by CRC-16 (CCITT polynomial 0x1021, computed over the region as little-endian words) | code; measured 27 Dec 2026 |
| P7 | 0xD | write a short status string to the front-panel LCD | code; measured 27 Dec 2026 |

The updater flashes each section by streaming its data with opcode 4, committing each chunk with opcode 6 or 8, then
verifying the section with a byte-sum and a CRC and re-writing it on a mismatch. On completion it writes "Update
Complete Pls Power Cycle" to the LCD. Because the boot loader lives below the application and is not part of the
update file, an interrupted application flash leaves the unit in the same "needs firmware" state — recoverable, not
bricked.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums and CRC |
| Q3 | Whether a full reflash over the USB-HID path succeeds end to end (write + commit + verify) |
