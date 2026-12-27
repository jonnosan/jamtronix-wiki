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
| H4 | Verified link | the boot loader was driven on a real unit over this port: the LCD-write opcode put a chosen string on the front panel; read-back returned the microcontroller's exception-vector table from memory; and an internal region's additive sum and CRC-16, computed on the host, matched the values the internal verify opcodes returned | measured 27 Dec 2026 |
| H5 | Full reflash confirmed | a unit that had lost its application flash was brought back by writing the maker's current image over this port — streaming each section with the write opcode, committing with the commit opcodes, with the internal application verified by sum, CRC and a byte-for-byte read-back. After a normal power-cycle the unit booted its application: a full write-commit-verify reflash and recovery over USB-HID, with no vendor driver, no vendor updater and no soldering | measured 27 Dec 2026 |

Protocol opcodes (first command word), read from the updater and partly confirmed on hardware:

| ID | Op | Meaning | Tag |
|---|---|---|---|
| P1 | 4 | write data (up to 48 bytes per report, at an offset within the current chunk) | code |
| P2 | 6 | commit/erase an external-flash region, addressed in 528-byte blocks | code |
| P3 | 8 | commit/erase an internal-flash region, addressed in bytes | code |
| P4 | 5, 7 | read back a region (paged, or linear) | code; measured 27 Dec 2026 |
| P5 | 9, 0xA | verify a region by additive byte-sum: 9 internal, 0xA external. Opcode 9 is confirmed on hardware; opcode 0xA (external) is **not implemented by the boot loader** (see P8) | code; measured 27 Dec 2026 |
| P6 | 0xB, 0xC | verify a region by CRC-16 (CCITT polynomial 0x1021, computed over the region as little-endian words): 0xB internal, 0xC external. 0xB is confirmed on hardware; 0xC (external) is not implemented (P8) | code; measured 27 Dec 2026 |
| P7 | 0xD | write a short status string to the front-panel LCD | code; measured 27 Dec 2026 |
| P8 | — | the external verify opcodes (0xA, 0xC) are present in the updater but **this boot loader does not answer them**, and sending any opcode it does not implement **wedges its command processor**: the next command gets no reply and only a power-cycle recovers it. The external sections are instead taken as written once each block's commit (opcode 6) is acknowledged — the same write path the maker's updater uses | measured 27 Dec 2026 |

The updater flashes each section by streaming its data with opcode 4 and committing each chunk with opcode 6 or 8.
The maker's updater then verifies each section with a byte-sum and a CRC; on this boot loader only the internal
verify opcodes answer, so a reflash verifies the internal application by sum, CRC and read-back and relies on the
per-block commit acknowledgements for the external sections (P8). On completion it writes "Update Complete Pls
Power Cycle" to the LCD. Because the boot loader lives below the application and is not part of the update file, an
interrupted application flash leaves the unit in the same "needs firmware" state — recoverable, not bricked. To
force the boot loader at power-on, or to recover its command processor after an interrupted flash, hold the PAGE
knob while powering on.

## How the application loads the FPGA and DSP (FireWire v1.06)

Read from code; not tried on a unit.

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | FPGA | at start the main task loads the configuration from serial-flash page `0x227`: it pulses PROG_B (PA27), then reads the flash without keeping the bytes, so the FPGA takes its configuration straight from the flash's output | code; inferred (the direct path) |
| L2 | Check | the stored byte sum is compared only after the whole stream has gone in. On a mismatch the load is tried again for ever, with interrupts masked, so the USB header does not answer. DONE is read but does not stop the start | code |
| L3 | The page is an argument | the loader takes the page number as a parameter; the start-up code passes `0x227` | code |
| L4 | DSP | loaded from page `0x44d` after the FPGA. Its stored sum is never checked. A load that fails offers "Press PAGE to skip"; the start also waits on FPGA register `0x0C` bit 0 with no timeout | code |
| L5 | Start-up order | clocks and pins; the kernel and five tasks; then the main task: display, a first PAGE read (held: the settings flash is not verified), the version for 2 s, a second PAGE read (held: settings are not restored), the FPGA load, the DSP load, and only then the USB task. A start that stops before that point has no USB | code |
| L6 | No way back from the application | no branch below `0x4000`, no software reset, no flash-controller access, the watchdog off; none of the debug port's commands reaches the boot loader | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums and CRC. No separate "finalise" step is needed: a valid application image clears the "CPU not valid" state by itself at the next boot |
| Q2 | Whether the boot loader itself reads the PAGE knob when the application is valid, and whether it gives up after a time. The knob's switch is a plain ARM pin (PIOA bit 7, low when held), so a loader can read it without the FPGA; the application cannot enter the loader, reset the processor or write its own flash (code), which suggests the loader does read it; the boot loader has only been seen on a unit with an invalid application |
