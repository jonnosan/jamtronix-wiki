# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader; the FPGA's configuration(s) and the DSP's program in the 2 MB serial flash | code; reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html), the chips) |
| B2 | Latest release | v1.01 (29 Nov 2012) is the Hybrid's, per owners' posts; the FireWire 828mk3's last release is v1.06, offered by MOTU | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)); documented ([MOTU download](https://motu.com/en-us/download-center/download/149)) |
| B3 | Images read | the Hybrid's v1.01 (`828mk3Hybrid.bin`, 998,296 bytes) and the FireWire 828mk3's v1.06 (`828mk3.bin`, 693,612 bytes) — see [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md) | code |
| B4 | FireWire v1.06 layout | three sections, all byte-sum checks matching: the ARM application (245,760 bytes, to internal flash from `0x4000`); the FireWire FPGA bitstream (283,776 bytes, an XC3S500E configuration, to the serial flash); the DSP program (163,680 bytes, to the serial flash). **No USB FPGA section** — the FireWire-only model carries a single FPGA configuration, where the Hybrid carries two | code |

## Interesting strings

From the FireWire 828mk3's v1.06 file ([B2](https://wiki.jamtronix.com/motu-828mk3/sources/index.md#B2)), its ARM application only; curated, not every string.
Addresses are the application's CPU addresses, file offset − `0x34` + `0x4000` ([J1](#J1)). The boot loader's own
messages ([K3](#K3), [K4](#K4)) are not in the file. Display texts are 16-character fields, one line of the panel's
two-line display, padded with spaces and four zero bytes between them. No version or date text was found: the
version is held as numbers in the file header ([U3](#U3)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x32614 | version | MOTU 828mk3 | the product name, centred in a 16-character field (inferred: the start-up screen) |
| W2 | 0x32358 | menu | 828mk3 SETUP; Load Preset; LCD Contrast:; All Notes Off; Factory Defaults; Are you sure? | the SETUP menu; Factory Defaults is also where the debug menu is opened ([menu-map S3](https://wiki.jamtronix.com/motu-828mk3/menu-map/index.md#S3)) |
| W3 | 0x31E1C | test mode | DEBUG MENU; [RESET]; Front Panel Test; Reset DSP; Reset LCD PWM; Reset DCM; Reload DSP; Bus Reset | the debug menu's first pages ([midi-undocumented G1](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#G1), [G2](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#G2)) |
| W4 | 0x31FA0 | test mode | Start Up with; TEST PANEL; Normal; Bypass (Manual); Anl 1-8->Adat A; Adat A->Dac 1-8; Mic -> Adat A … FW Anl <-> Anl | the start-up choice and the fixed audio routings for testing ([midi-undocumented G3](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#G3)) |
| W5 | 0x3229C | debug | VerifyCrawlFlash; Save Test; Format CrlFlash; Bypass DSP; Load DSP; Preset Info:; Sample Rate Test | debug pages, among them the two that write the saved settings ([midi-undocumented G3](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#G3)) |
| W6 | 0x32180 | debug | FW PB Fifo Stat; Trigger PB Buf; PLL Rate; DDS FS DSP Timer; DCM Status [VAL]; Meter Debug:; Phy Read Reg:; FW Enumerate: | status and probe pages of the debug menu (inferred, from their place beside W3–W5) |
| W7 | 0x32444 | menu | Allow Debug Menu; Enabled; Disabled | a setting of that name; where it is shown and what it gates: entry not found (inferred) |
| W8 | 0x32628 | status | Skipping Restore from Flash...; Machine Info not present; Using Special Test GUID 10001 | start-up messages: PAGE held, missing machine information, and the test FireWire GUID (PAGE and VALUE held) ([midi-undocumented G4](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#G4)) |
| W9 | 0x327A8 | loader | Bad load DSP; Press PAGE; to skip; DSPLoaded | the DSP load ([L4](#L4), [hardware DS16](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#DS16)) |
| W10 | 0x328B8 | loader | No Flash; Bad Spartan File; Please Update Firmware; Cnfg NOT done; Error: Bad CS; Bad Spartan CS 0x%x should be 0x%x | the FPGA load and its failures ([L1](#L1), [L2](#L2)) |
| W11 | 0x31B64 | debug | UNKNOWN DEBUG CMD; ERROR | replies of the USB debug port ([midi-undocumented D2](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#D2)) |
| W12 | 0x325C4, 0x32E28 | debug | TV1HD::TV1HD; TV1HD::Init; Start of V1HD task; Start of FirewireTask task; Start of USB task; Start of TIMECODETask task; Start of AUDIOTask task | the main task's class name, V1HD, which the debug port's handshake answers with ([midi-undocumented D3](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#D3)), and the kernel's tasks ([hardware AP1](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#AP1)) |

## Boot sequence

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | Normal | the boot loader reads the PAGE knob's switch (a processor pin, PIOA bit 7, low when held), then compares the byte sum of the application (`0x4000`–`0x3BFFB`) with the word stored at `0x3FFFC`. Knob up and sum right: it jumps to the application at once, touching neither the display, the serial flash nor the FPGA | code |
| S2 | Invalid application | if the application fails its check the unit shows **"CPU not valid, update firmware"** and stops in the boot loader (its screen reads "828 BootLoader v1.01"). An application whose flash has lost retention after years unpowered lands here | measured 27 Dec 2026 |
| S3 | Forced update mode | holding the front-panel **Page** knob at power-on enters the boot loader, with a valid application too | measured 28 Dec 2026; code; documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware)) |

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
| H3 | Report framing | report id 0, fixed 64-byte reports. A command is four 32-bit little-endian words (opcode with a sequence number in its second byte, arg1, arg2, arg3) followed by up to 48 data bytes. A reply is a 64-byte report: byte 0 report id, byte 1 `0x10 \| opcode`, bytes 2–4 zero, **payload from byte 5** (read-back data, or the verify value). Every command returns one reply, the LCD write included | code; measured 27 Dec 2026 |
| H4 | Verified link | the boot loader was driven on a real unit over this port: the LCD-write opcode put a chosen string on the front panel; read-back returned the microcontroller's exception-vector table from memory; and an internal region's additive sum and CRC-16, computed on the host, matched the values the internal verify opcodes returned | measured 27 Dec 2026 |
| H5 | Full reflash confirmed | a unit that had lost its application flash was brought back by writing the maker's current image over this port — streaming each section with the write opcode, committing with the commit opcodes, with the internal application verified by sum, CRC and a byte-for-byte read-back. After a normal power-cycle the unit booted its application: a full write-commit-verify reflash and recovery over USB-HID, with no vendor driver, no vendor updater and no soldering | measured 27 Dec 2026 |

Protocol opcodes (first command word), read from the updater and partly confirmed on hardware:

| ID | Op | Meaning | Tag |
|---|---|---|---|
| P0 | 1, 2, 3 | 1: ping. 2: read serial-flash pages (first page, count, at most 15) into the loader's 8 KB buffer. 3: copy processor memory into the buffer | code |
| P1 | 4 | write data into the loader's 8 KB buffer (up to 48 bytes per report, at a buffer offset) | code; measured 27 Dec 2026 |
| P2 | 6 | program serial-flash pages from the buffer (first page, page count), each with the chip's erase-and-program command. The loader puts no bound on the count: more than 15 pages programs whatever lies after the buffer | code; measured 27 Dec 2026 |
| P3 | 8 | program an internal-flash region from the buffer, addressed in bytes | code; measured 27 Dec 2026 |
| P4 | 5, 7 | read back. 7: processor memory (address, length). 5: the serial flash straight into the reply (page, length, and the offset within the page as the third argument). The loader accepts a length up to 60 but a reply has room for 59 data bytes. A whole FPGA section was read back and compared byte for byte with opcode 5 | code; measured 27 and 28 Dec 2026 |
| P5 | 9, 0xA | additive byte sum: 9 over processor memory (address, length), 0xA over whole serial-flash pages (first page, **page count**). Opcode 9 is confirmed on hardware; 0xA see P8 | code; measured 27 Dec 2026 |
| P6 | 0xB, 0xC | verify a region by CRC-16 (CCITT polynomial 0x1021, computed over the region as little-endian words): 0xB over processor memory, 0xC over whole serial-flash pages (first page, page count). 0xB is confirmed on hardware; 0xC see P8 | code; measured 27 Dec 2026 |
| P7 | 0xD | write a short status string to the front-panel LCD | code; measured 27 Dec 2026 |
| P8 | — | opcodes 0xA and 0xC take a page count, not a byte length. Sent with a byte length they left the boot loader silent: the next command got no reply and only a power-cycle recovered it (the loader runs one command at a time, and a count of some 280,000 pages is many minutes of reading). With a page count they have not been tried. An opcode outside 1–0xD gets an empty reply | measured 27 Dec 2026; code; inferred (the cause) |

The updater flashes each section by streaming its data with opcode 4 and committing each chunk with opcode 6 or 8.
The internal application can be verified by sum, CRC and read-back (opcodes 9, 0xB, 7); a serial-flash section can
be read back with opcode 5. On completion the updater writes "Update Complete Pls Power Cycle" to the LCD. Because
the boot loader lives below the application and is not part of the update file, an interrupted application flash
leaves the unit in the same "needs firmware" state — recoverable, not bricked. To force the boot loader at
power-on, or to recover its command processor after an interrupted flash, hold the PAGE knob while powering on.

## Inside the boot loader

Read from a dump of the loader (16 KB, taken over its own read-back opcode); the PAGE and FPGA-image rows are also measured.

| ID | Item | Value | Tag |
|---|---|---|---|
| K1 | Its own FPGA image | when it stays (PAGE held, or a bad application sum) the loader configures the FPGA from **serial-flash page 1**: a second complete configuration, the same length as the application's at page `0x227` but different in content, in pages `0x001`–`0x21a` | code; measured 28 Dec 2026 |
| K2 | What that image is for | a second update path over FireWire: the loader builds a configuration ROM and takes the same command words through FireWire registers that the USB port takes in a report. USB needs nothing from the FPGA | code |
| K3 | A failed FPGA load | each failure shows a message ("No Flash", "Bad Spartan file", "NOT CfgDone", "Error: Bad CS", "FPGA Error"), waits, and goes on to bring up USB: none stops the loader. A length word that is neither 0 nor all ones is clocked out in full first | code |
| K4 | Machine information | 28 bytes from page 0, which must start `01 01`; otherwise "ALERT! Machine Info not present" for a few seconds, then on as usual | code |
| K5 | Order | clocks, pins, display; PAGE and the application sum; then either the application, or: title and version, FPGA from page 1, an FPGA register test, machine information, USB on, the command loop for ever | code |
| K6 | What it never does | it never starts the application once it has stayed, never writes the serial flash unasked, never reads the application's FPGA image or the DSP program | code |
| K7 | Exception vectors | the reset vector is the loader's; the other vectors branch to the application's table at `0x4004`–`0x401c` | code |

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

## Ghidra quick start

For your own session on your own copy of the FireWire v1.06 file ([B2](https://wiki.jamtronix.com/motu-828mk3/sources/index.md#firmware-builds-read)); the labels
are for its ARM application. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/motu-828mk3/ghidra-labels.csv) (7 addresses: the
application's base and checksum word, its RAM layout and two task stacks, and two FPGA register groups in a space of
their own, `FPGA::`), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `828mk3.bin` v1.06, 693,612 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md#firmware-builds-read). Past the 24-byte file header ([U3](#U3)) comes the first section's `0x1c`-byte record header, so the ARM application is file offset `0x34`, 245,760 bytes (`0x3C000`), loaded at `0x4000`. The other two sections (FPGA bitstream, DSP program) are not ARM code | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:v4t` (the AT91SAM7S256's ARM7TDMI), compiler spec `default`, raw binary loader | code; reported (the chip, from the [teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) |
| J3 | Memory blocks | flash: the application at `0x4000`–`0x3FFFF`; RAM `0x200000`–`0x20FFFF` (data, zeroed data, heap, stacks, [AP7](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#AP7)); the boot loader below `0x4000` is not in the file. The FPGA registers are not memory-mapped (they are reached over SPI, [FP1](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#FP1)): make an uninitialised overlay block named `FPGA`, `0x000`–`0x7FF`, so the two `FPGA::` labels have somewhere to go | code |
| J4 | Entry points | the application's ARM exception vectors at `0x4000`; the boot loader keeps the reset vector and branches the other vectors to `0x4004`–`0x401C` ([K7](#K7)) | code |
| J5 | Where to start | the HID debug-port command dispatcher `0x227D8` ([debug port](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#debug-port-on-the-internal-usb-header-not-midi)); the mixer-parameter setter `0x14F44` ([AP5](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#AP5)); the FPGA loader `0x27EEC`, called with page `0x227` ([L1](#L1)); the DSP loader `0x2824C`, called with page `0x44D` ([L4](#L4)) | code |
| J6 | Traps | the FPGA's registers and the display are on SPI chip selects, not in the address map, so there is no I/O address to look for: follow the SPI helpers; the zero fill `0x32FA4`–`0x3FFFB` and the checksum word are not code; these addresses are for the FireWire v1.06 build only; the Hybrid's v1.01 file ([B1](https://wiki.jamtronix.com/motu-828mk3/sources/index.md#firmware-builds-read)) is a different build | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums and CRC. No separate "finalise" step is needed: a valid application image clears the "CPU not valid" state by itself at the next boot |
| Q2 | Whether opcodes 0xA and 0xC answer when given a page count |
