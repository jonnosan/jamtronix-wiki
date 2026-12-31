# A-Station: boot and firmware

Read from OS 2.1.02's code unless tagged otherwise; **what is tagged *code* only has not been tried on a unit.**
Addresses are for OS 2.1.02.

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | the manual covers OS 1.1; **2.1.02** (2005) is the last. The unit examined was on 1.0.06, and its **factory image is 1.0.06 too** (sent by U9: version bytes `08 06`, read beside 2.1.02's `11 02`) | documented; measured 5 and 24 Dec 2026; inferred (the version encoding) |
| F2 | Distribution | Novation's legacy download `a-station-os2.zip`: the OS as `astat2102.syx`, upgrade notes, an updater app | documented |
| F3 | Where the OS lives | **two images in flash**: the **factory OS** at `0x200000` and the **updated OS** at `0x210000` (see [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), memory map). The OS **runs from RAM**: the boot copies one of the two there | code |
| F4 | Image | 96 × 448 = **43,008 bytes (0xA800)** of H8/300H code, linked to run at address 0, big-endian. The loader refuses length + 4 over 0xFD00, but the sum stored after the image must stay off the page at 0x21FC00, so a working image ends by 0x21FBFB: **at most 143 blocks (0xFA40)** ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), M5) | code |
| F5 | Descriptor at 0x100 | `jmp 0x1AE` (the image's entry), the length (`0xA800`), the block count (96); the name `NOVATION A STATION` at 0x110; the SysEx header template at 0x130; a 16-bit version word at 0x138 (`11 02`) | code |
| F6 | Sum | an image is checked by the **32-bit total of its big-endian 16-bit words**; the boot keeps that total in the long after the image | code |

### The update file

Every message is `F0 00 20 29 01 40 7F <type> 00 <version hi> <version lo> <14-bit 0> ... F7`. 14-bit values are
two 7-bit bytes, low first; 32-bit values are five bytes (14 + 14 + 4 bits). The OS's own receiver and sender agree
on this layout, and every block of `astat2102.syx` passes every check below [code; checked against the file].

| ID | Type | Body after the common header | Tag |
|---|---|---|---|
| U1 | `7F` start | block count (96), image length (`0xA800`), 10 zeros | code |
| U2 | `7E` data | block number, 32 (groups), **32 groups of eight 14-bit pieces**, the **block's sum**, 5 zeros | code |
| U3 | `7D` end | the **sum of the whole image** (`0x1A6F0AAB` for 2.1.02), 10 zeros | code |

A group carries 7 image words as a 112-bit stream of 14-bit pieces, least significant first. Read byte by byte, that
is the same as a continuous LSB-first stream of 7-bit groups with each decoded 16-bit word stored low byte first
[code]. The receiver checks the version bytes and the block number on every message, each block's sum, and the
total at the end [code].

## Interesting strings

From OS 2.1.02 ([R3](https://wiki.jamtronix.com/a-station/sources/index.md#R3)); curated, not every string. Addresses are the image's own (it runs at 0). The
display has two 7-segment digits, so apart from W1 the words are two-letter immediates in the code, one per digit
pair; the address is the instruction that loads the first one. The display draws some letters as lower case (`nu`,
`tn`, `oF`).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x110 | version | NOVATION A STATION | the image's name in its descriptor, checked at boot before an updated OS is used ([F5](#F5), [B3](#B3)) |
| W2 | 0x396 | loader | FA OS | shown when the boot falls back to the factory OS ([B3](#B3)) |
| W3 | 0x1372, 0x139C, 0x21E | updater | NU OS, SE ND, TN OF | receive a new OS, send the file, done ([K1](#K1)) |
| W4 | 0x1348 | updater | SU RE | the factory-restore prompt ([K2](#K2)) |
| W5 | 0x1794 | errors | PA ER, CS ER | an update's bad block and bad total ([menu-map S116, S117](https://wiki.jamtronix.com/a-station/menu-map/index.md#S116)) |
| W6 | 0x4E6C | updater | UP, UD | shown while programs are converted on the first start of a new OS ([hardware M8](https://wiki.jamtronix.com/a-station/hardware/index.md#M8)) |
| W7 | 0x2A48 | status | RS, RG | a sound, or the globals, arrived over MIDI ([menu-map N11](https://wiki.jamtronix.com/a-station/menu-map/index.md#N11)) |

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Reset | vector 0 → 0x142: clear on-chip RAM, stack at 0xFFFF10, set up ports and display; every other vector points at a bare interrupt return (0x140) | code |
| B2 | Power-on keys | read 1 ms after start (0x12F8): see the next table | code |
| B3 | Choose an image | the update at `0x210000` is used if its name matches, its **version word is no lower** than the factory image's, and its **sum matches**; otherwise the factory image, and the display shows **`FA` `OS`** for about half a second | code |
| B4 | Copy to RAM | the chosen image is copied to `0x400000` with its sum | code |
| B5 | Switch to RAM | a 12-byte stub copied into on-chip RAM clears a port bit (0xFFFFCF) and writes 0xFA to 0xFFFFED, then jumps to 0x100. After it, the RAM copy runs at address 0 and flash is reached at `0x200000` | code (the stub); inferred (the remapping) |
| B6 | Run | 0x100 → 0x1AE: a normal start returns into the copy's initialisation (0x230) and main loop (0x3332); an update or a restore runs the flash writer instead | code |

### Power-on keys

Read from port 0xFFFFD3 bits 0–4; bit 3 low is MODE SELECT and bit 4 low is DEMO (the two keys the documented
update uses) [code; inferred from the documented procedure]. Key 3 for the OS version is read later, from the key
matrix (code 0x17D2; see [menu-map.md](https://wiki.jamtronix.com/a-station/menu-map/index.md)).

| ID | Hold at power-on | Then | Display | Result | Tag |
|---|---|---|---|---|---|
| K1 | MODE SELECT | release, press DEMO | `nu` `OS`, then `SE` `nd` | receive an OS over MIDI (U1–U3) into RAM, check it, write it to `0x210000`; `tn` `oF` when done | documented; code |
| K2 | **DEMO** | add MODE SELECT (both held), release both, press MODE SELECT | `FA` `OS`, then `SU` `RE` | **restore the factory OS**: the image at `0x200000` is copied over `0x210000`; `tn` `oF` when done | **code (undocumented)** |

Any other key at either step of K1 or K2 just starts normally [code].

**K2 replaces whatever OS is installed with the one the unit was made with**, which may be older than 2.1.02 and
may read stored sounds and settings differently. It matters mainly as a recovery path: the factory image can't be
overwritten (F7 below), and B3 falls back to it by itself when an update fails its sum [code].

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U4 | Procedure | K1, then send the `.syx` over MIDI IN | documented |
| U5 | In practice | 1.0.06 → 2.1.02 worked sent as 98 messages with **250 ms gaps** from a computer through a MIDI interface; the display ended on "Tn oF"; the stored settings (channels, clock source) survived | measured 5 Dec 2026 |
| U6 | What changes | 2.1.02 answers dump requests (1.0.06 didn't), adds clock sources `A`, `IS`, `ES` and changes how the clock source is coded | measured 5 and 10 Dec 2026; documented |
| U7 | Where the loader is | **in the OS image itself**: the boot code (0x142–0x3DE), the receiver (0x12F8–0x143E) and the flash writer (0xFDC, 0x1440) | code |
| U8 | What it writes | the received image, page by page, to `0x210000`; pages that already hold the same bytes are skipped. A bad block or sum stops on an error screen without writing | code |
| F7 | **Factory image protected** | the flash writer skips every page in `0x200000`–`0x20FFFF`, so neither an update nor anything else in the OS can overwrite the factory image | code |
| U9 | Sending an OS out | the OS can send the factory image as an update file in the U1–U3 format, from a panel combination: [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md), X6. Done on one unit: 98 messages (start, 96 blocks, end), 51,900 bytes in 16 s, every block sum and the total (`0x19654F2F`) valid | code; measured 24 Dec 2026 |
| U10 | Which code takes an update | the receiver and writer that run after K1 are the **factory image's** (1.0.06 here), not the updated OS's; the logic, the limit and where the sum goes are the same in both | code (both images) |
| U11 | Recording an update in progress | after `nu` `OS`, the loader waits for DEMO before it listens: an update sent before that press is lost, and nothing is written | measured 24 Dec 2026 |

## Ghidra quick start

For your own session on your own copy of OS 2.1.02 ([R3](https://wiki.jamtronix.com/a-station/sources/index.md#R3), decoded from [R2](https://wiki.jamtronix.com/a-station/sources/index.md#R2)). The
labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/a-station/ghidra-labels.csv) (14 routines, tables and RAM addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its addresses are the running OS's,
with the image at 0.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | OS 2.1.02 decoded from the update file `astat2102.syx` ([R2](https://wiki.jamtronix.com/a-station/sources/index.md#R2)) into the 43,008-byte image ([R3](https://wiki.jamtronix.com/a-station/sources/index.md#R3), SHA-256 there): undo the 14-bit packing of each `7E` block and join the 96 blocks in order ([the update file](#the-update-file)); the result checks against the U3 total | code |
| J2 | Language | `h8_300h:BE:32:advanced`, the H8 module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (not built into Ghidra), raw binary loader, base 0; the H8/3003 in advanced mode, 32-bit stack pointer | code |
| J3 | Memory blocks | the image at `0x0000`–`0xA7FF` (it runs from RAM, mapped to 0: B4–B5); RAM above it, `0xA800`–`0xEFFF` (the OS uses up to `0xB3EE`); the DSP host port `0x800000`–`0x80000F`; flash `0x200000`–`0x23FFFF` if you want the flash references to resolve (uninitialised: the OS images, banks and demo song are not in R3); on-chip RAM and I/O `0xFFFD10`–`0xFFFFFF` ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset → `0x142` (vector 0); the descriptor at `0x100` jumps to `0x1AE`, then initialisation `0x230` and the main loop `0x3332`. The interrupt code in use: SCI0 receive `0xE7E` and transmit `0xF6C`, and the clock generator `0x1CD6` on a 1 kHz timer; the image's own vector table sends every vector but reset to `0x140`, so mark these by hand | code |
| J5 | Where to start | the MIDI parser `0x225E` and its status tables `0x9C9A` (8x–Ex) and `0x9CC4` (F0–FF); the product-ID check `0x293E`; the CC/NRPN map `0xA4AE`; the panel scan from the main loop (`0x33F8`); the DSP boot `0x1854` and the DSP's program `0x7952`; the OS receiver `0x12F8` and flash writer `0xFDC` | code |
| J6 | Traps | much panel code is reached only through jump tables (from `0x9C00`): seed every call target and table pointer, or analysis misses about 5 KB of it; `0x786C`–`0x9655` is data (the key-matrix table and the DSP's program), not H8 code; the boot's word-array copies to RAM decompile badly: read `0x142`–`0x3DE` and `0xFDC`–`0x1600` as disassembly | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether units made later hold a later factory OS than 1.0.06, and whether a unit's factory image is byte-identical to a file Novation once distributed (none found) |
