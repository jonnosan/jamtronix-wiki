# Waldorf Microwave: boot and firmware

Microwave II/XT/XTk rows tagged code are from a read of OS 2.33, decoded from Waldorf's update file; addresses are for that build. The Microwave I rows are from Waldorf's documents only.

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Microwave I OS | two socketed 27512 EPROMs, low and high byte; on later digital boards (after a redesign) the low and high positions are swapped | 1.0, 1.25 (SysEx addenda), 2.00 of 1 March 1994, the last; issued as EPROM sets | documented (service documentation, SysEx 2.00); last reported ([Wikipedia](https://en.wikipedia.org/wiki/Waldorf_Music)) |
| V2 | Microwave I with OS 2.0 | some digital boards crash with 2.0 (a black bar on the display) until address lines A1–A4 of the 68000 are terminated with two resistor networks | | documented (service documentation) |
| V3 | Microwave II/XT/XTk OS | flash, MX29F400, 512 KB; one OS for all three, the hardware detected. The 256 KB image the unit boots, at 0x100000–0x13FFFF, is two 128 KB halves: the OS bank (0x100000–0x11FFFF) and a factory region of waves and sounds (0x120000–0x13FFFF, flash signature at 0x120010); the update file carries only the OS bank | 2.0x to 2.16 (SysEx document), 2.18 (manual, August 1999), 2.33 the last | documented (one OS, versions); flash part reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)); layout code; 2.33 reported ([altstrument](https://altstrument.org/devices/waldorf-microwave-xt/)) |
| V4 | Waldorf's distribution | the Microwave II update is a MIDI file on Waldorf's legacy page ([waldorfmusic.com](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/)); not linked from here | | documented |
| V5 | OS 2.33 as read | a 128,600-byte overlay for 0x100000 (to 0x11F658); its banner names Microwave 2 version 2.33, compiled on Friday 28 January 2000; size and SHA-256 in [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read) | 2.33 | code |
| V6 | Microwave I OS 2.0 as read | 128 KiB: the two 64 KiB EPROMs ([B4](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read), [B5](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)) are the two byte lanes of one 16-bit program, the high-byte chip on the even addresses; that order alone gives sane 68000 vectors (stack 0x0004FFFE, reset 0x00000400). The banner reads ` MicroWave V2.0 `; size and SHA-256 in [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read) | 2.0 | code |

## Update file format (Microwave II)

The packet layout Waldorf never described, as decoded from the 2.33 file. The decoding was checked by its result: the decoded OS has the SHA-256 that [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) publishes for stock 2.33, and the algorithm follows that project's browser patcher.

| ID | Part | Layout | Tag |
|---|---|---|---|
| F1 | Container | a format-0 standard MIDI file holding 649 Waldorf SysEx messages `F0 3E 0E 7F <cmd> … F7`: one header (cmd 0x70), then 648 data packets (cmd 0x71). The header is the System-Update header that starts the flash update (its handler at 0x109B64) | code |
| F2 | Data packet | `71`, a group count (0x32: 50 groups of five wire bytes), a two-byte packet counter, a two-byte tag (the block index), 250 encoded bytes, and a checksum: the sum of the 250 encoded bytes AND 0x7F | code |
| F3 | Encoding | five wire bytes carry four image bytes: the first wire byte holds bit 0 of each of the four image bytes (bit n for byte n) and a 3-bit rolling sequence number in bits 4–6; the next four hold the high seven bits of each image byte. Image byte n = (wire byte 1+n shifted left by one) OR (bit n of wire byte 0). 250 wire bytes give 200 image bytes | code |
| F4 | Groups | two groups. Group A (tag 5), sent first: exactly 5 packets of 200 bytes, 1,000 bytes, a 68k download and flash-loader stub that runs from RAM; it begins `c0 de 31 fc`. Group B: 643 packets of 200 bytes, the 128,600-byte OS overlay for 0x100000; it begins `c0 de 00 00`. Each group's first decoded bytes are a `c0 de` magic, with an entry pointer at bytes 8–11 | code |
| F5 | Entry | the OS group's `c0 de` header, near 0x100100 in the OS bank, gives the entry point 0x1001A8 | code |

## Interesting strings

From two images: the Microwave II/XT/XTk OS 2.33 overlay ([B2](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)), rows W1–W7, at
its CPU addresses (file offset + 0x100000); and the Microwave I OS 2.0, the two EPROMs interleaved
([B6](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)), rows W8–W12, at its own addresses (it runs at 0). Curated, not every string.
In the 2.33 demo song the text lines are events inside the song data, each led by an 0xF0 byte and a position
byte; the umlauts are the display's character codes 0xF5 and 0xEF, shown here as ü and ö (inferred, from the names).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x100012, 0x100036 | version | Waldorf Microwave 2 Version  2.33; compiled  Fri Jan 28 19:03:03 GMT 2000 | the banner at the start of the OS bank ([V5](#V5)); a second copy at 0x119422 gives 19:17:37 |
| W2 | 0x100082 | credit | Don't disassemble, mail questions to stenz@waldorf-gmbh.de | a note to anyone reading the image, after the banner |
| W3 | 0x100ECB | errors | CRASH! V:__ SR:____ PC:________-> Please report to bugs@waldorf-gmbh.de | a crash screen; the blanks are filled with the vector, status register and program counter (inferred) |
| W4 | 0x103FE8 | updater | * Check our Website for System Updates ** www.waldorf-gmbh.de/mw2/system.html  * | the text of a `[System]` page |
| W5 | 0x104C5F | test mode | Waldorf XT Frontpanel Test, please / turn all dials one by one. … Test LEDs one by one … Thank you, there have been --- Errors | the Frontpanel Test's prompts ([K2](#K2), [X2](https://wiki.jamtronix.com/microwave/midi-undocumented/index.md#X2)) |
| W6 | 0x10609A | test mode | --Main out Test--, --Sub out Test--, --Analog in Test-- | the Frontpanel Test's audio pages ([K2](#K2)) |
| W7 | 0x11864C, 0x118897 | credit | Waldorf Microwave 2/XT/XTk Demo Song    by Holger "Dzingh" Steinbrink; ( Special Thanks to ... Wolfram Franke, Thomas Kircher, Niels A. Moseley, Dr. Georg Müller, Wolfgang Düren, Palm, Stefan Stenzel, Oliver Rockstedt, Geoff Farr, Frank Schneider, Jonathan Carroll, Philipp Dahlhausen, Martin Neideck, Jürgen Fornoff, Birger Degen, Kurt "Lu" Wangard, Hubi,Evi,Sigi,Beate, Bonni Bonneberg, Achim Lenzgen, Holger Bahr, Jörg Hüttner; Have I forgot to mention someone ? | the demo song's title and its scrolling thanks list, shown while it plays (inferred); how the demo is started: entry not found |
| W8 | 0x1092D | version | Welcome to the  MicroWave V2.0 | Microwave I: the welcome message at power-on ([B1](#B1), [V6](#V6)) |
| W9 | 0x11836 | test mode | ----WARNING!---- Entering this mode will destroy all stored data! … To enter Service mode, press the -OK- button. | Microwave I: the service mode's warning ([K1](#K1), [K4](#K4)) |
| W10 | 0x11918 | test mode | Memory Init&Test, Keyboard Test, Led Test, Midi Test, Voice Test, Filter Freq. Adj, System Runtime: | Microwave I: the service mode's items, each padded to 16 characters ([K1](#K1), [K4](#K4)) |
| W11 | 0x12A1E, 0x126FD | debug | MicroWave System Monitor V ; List of available commands: load / lo … go … gsub / gs … dump / du … help / he | Microwave I: the serial System Monitor's banner and help ([CF4](#CF4)) |
| W12 | 0x120E1 | loader | Ready for code transfer...; Kermit protocol not supported yet.; Transfer complete. | Microwave I: the monitor's code-transfer loader ([CF4](#CF4), [Q7](#Q7)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Microwave I: the display shows a welcome message, then plays | documented (service documentation) |
| B2 | Microwave II: the adapter puts it in standby; the Power button starts it; the display shows the OS version and its build date, then the sound | documented |
| B3 | Microwave II: the 68331 starts the OS at 0x1001A8; the OS runs in place from flash, and only its exception vector table is copied to RAM at 0 | code |
| B4 | Microwave II: the DSP program is inside the OS image, XOR-encoded with the fixed three-byte key 0xF2, 0x42, 0x39 (the encoded stream at 0x11C000–0x11E11E); the 68331 decodes it (routine at 0x11EA80) and streams it to the DSPs over their HDI08 host ports, with a handshake of host-command vectors 0xC0 then 0xC9. Where each segment lands in DSP memory is set by the 68331's host commands, not by the stream itself | code |
| B5 | Microwave II: the DSP's bootstrap takes a 256-word loader at P:`0100`, which takes chunks (P, X, Y, X and Y interleaved, jump) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| B6 | Microwave II: with the voice expansion, all three DSPs get the same program; a test value sent round their ring at boot tells them apart | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| B7 | Microwave II: switching off is holding Power through a ten-second countdown | documented |
| B8 | Microwave I: the 68000 starts at 0x400 with its stack at 0x4FFFE; the program runs in place from the EPROMs at 0x00000–0x1FFFF | code |
| B9 | Microwave I: early in boot (0x45A) the code reads the panel input at 0x1C0090; with bit 0x40 low it jumps to the service-mode handler at 0x10950 ([K4](#K4)), otherwise it starts normally | code |
| B10 | Microwave I: two interrupts run the unit: IRQ1 (0x10C8) is the MIDI ACIA, which handles clock, start and stop at once and fills a 1 KiB receive ring; IRQ2 (0xEBC) is a timer tick that keeps the clock and scans the value wheel | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Mode** held at power-on (Microwave I), released at the welcome message | service mode, after a warning that it will destroy stored data and OK: software version, run-time hours, memory init and test, key test, LED test, MIDI loop test, voice test, filter tuning | the memory test re-initialises sound RAM; it needs a card in the slot or the OS crashes; back up to a card first | documented (service documentation) |
| K2 | Microwave II: the key with scan code 0x14 held at boot (which panel button gives that code is not resolved off line: it needs the key-matrix table) | the **Frontpanel Test** (routine at 0x104DC8): button, LED, keyboard, DSP RAM, main and sub output, and analogue input tests. The key dispatcher (near 0x105D5A) reads the scanned key code at RAM 0x7DA | not stated | code |
| K3 | Microwave II: the key with scan code 0x18 held at boot (button not resolved off line) | a second diagnostic, at 0x11758C | not stated | code |
| K4 | Microwave I, OS 2.0 as read: the panel bit that B9 tests, low at power-on (the documented Mode key of K1; which key gives the bit is not resolved off line) | the warning of K1, then the OK key (key code 06) goes on and Recall (04) restarts the unit. Of the items, memory init and test rewrites the battery-backed patch RAM at 0x80000; the key, LED, MIDI and voice tests and the filter adjustment only read. No SysEx message opens it | memory init and test, as K1 | code |

The same dispatcher sends scan code 0x0C down another path. The Frontpanel Test also opens on an undocumented SysEx message ([X2](https://wiki.jamtronix.com/microwave/midi-undocumented/index.md#X2)). The order of its test pages, how it is left, and whether any test writes to the flash were not characterised. [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) reports that the stock OS has a power-up front-panel test, which it removes.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Microwave I: replace both EPROMs, notches toward the inside; a blank display afterwards means swapped or bent chips | documented (service documentation) |
| U2 | Microwave II: play the update MIDI file into MIDI In, MIDI clock and time code off; no receive mode. The display reads Receiving System Update, then Updating System | documented |
| U3 | Microwave II: the unit must stay on while it writes: losing power then can leave it beyond repair | documented |
| U4 | XTk: only OS 2.18 or later; an older file can ruin it for good | documented |
| U5 | Microwave II: the Dump menu's System item sends the running OS out of MIDI Out, to update another unit or to record | documented |
| U6 | An update replaces the OS only: sounds, multis, wavetables and globals stay; the file carries the OS bank and not the factory region | reported ([altstrument](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition)); the file's contents code |
| U7 | Custom OS: [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) patches Waldorf's 2.33 file in a browser page; the result is played in as U2, and Waldorf's file played again restores the stock OS | reported ([altstrument](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition)) |
| U8 | The update file sends its own RAM loader, group A, ahead of the OS ([F4](#F4)) | code |
| U9 | Recovery from a failed update was not examined: whether a failed flash write leaves a boot path (the MX29F400 is a top-boot-block part), whether group A's RAM loader is what writes the flash, and whether a whole-image checksum is verified are all open ([Q1](#Q1)); nothing here shows that a Microwave II can be recovered | reported, for the boot-block part ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)); the rest is open |

## Custom firmware

| ID | Point | Tag |
|---|---|---|
| CF1 | [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) is a working 68k-assembly patch on stock 2.33 | reported ([Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition)) |
| CF2 | What it relies on was reproduced independently from the 2.33 image: the MC68331, the base 0x100000, the 68331-to-DSP interface, and the update packing ([F1](#F1)–[F4](#F4)) | code |
| CF4 | Microwave I: a **serial System Monitor** (`MicroWave System Monitor V 2.000`, routine 0x11BF2) on a second ACIA (0x1C0104, data 0x1C0106), started from the main loop when a front-panel key sets a flag (which key is not resolved off line). Its commands, `load`, `go`, `gsub`, `dump`, `dreg`, `sreg`, `fill`, `open`, `exit`, `midi` and `help`, read and write any memory, run code at any address, and take code over the serial line with a transfer loader (length, address and checksum errors reported). It is in no Waldorf document | code |
| CF5 | Microwave I: the EPROM image is plain 68000 code with no checksum or signature to check | code |
| CF6 | Microwave I: custom firmware is feasible, and the monitor offers a way to develop it: load a program into RAM and run it over the serial line, with no EPROM burned until it works; the monitor's serial port and the transfer format still need tracing on a unit ([Q7](#Q7)) | inferred (from CF4, CF5) |
| CF3 | Custom 68331 firmware is feasible. A custom DSP program is feasible too, but first needs the per-segment placement into DSP memory read from the boot loader ([B4](#B4)) | inferred (from CF1, CF2) |

For the Microwave I, the read of OS 2.0 stopped at feasibility too. For the II, the read stopped at feasibility: whether the OS checks a whole-image checksum or signature beyond each packet's checksum, and how a new image would be built and packed, were not examined.

## Ghidra quick start

For your own session on your own copy of the Microwave II/XT/XTk OS 2.33 ([B2](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)). The
labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/microwave/ghidra-labels.csv) (20 routines, tables, RAM and I/O addresses of the 68331 code),
loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). It is for the 68331's program
only: the DSP56303 program has no loadable image yet ([Q4](#Q4)). The Microwave I's OS 2.0 has its own labels file, [ghidra-labels-mw1.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/microwave/ghidra-labels-mw1.csv), and its own rows, JM1–JM6, [below](#microwave-i-os-20).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 128,600-byte OS overlay of 2.33 ([B2](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)), decoded from Waldorf's update file ([B1](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)): take group B's 643 data packets in order and unpack each one's 250 wire bytes five to four ([F1](#F1)–[F4](#F4)); check the SHA-256 against [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read). Group A, the 1,000-byte RAM loader, is a program of its own and is not covered here | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:CPU32` (the 68331's CPU32 core), raw binary loader, base `0x100000` | code |
| J3 | Memory blocks | the overlay at `0x100000` (to `0x11F658`). Add uninitialised blocks: RAM `0x000000`–`0x01FFFF`; the factory region `0x120000`–`0x13FFFF` (in the flash, not in the file); and the I/O at `0xFFFFC000`–`0xFFFFFFFF`, which holds the three DSP HDI08 ports (`0xFFFFC000`, `0xFFFFD000`, `0xFFFFE000`), the 68331 ports `0xFFFFF900`, SIM `0xFFFFFA00` and QSM `0xFFFFFC00` ([A1](https://wiki.jamtronix.com/microwave/hardware/index.md#A1)–[A8](https://wiki.jamtronix.com/microwave/hardware/index.md#A8)) | code |
| J4 | Entry points | the OS entry `0x1001A8`, given by the `c0de` header near `0x100100` ([F5](#F5)); set it by hand. The exception vectors are built in RAM at boot, so there is no vector table at the image's start to follow | code |
| J5 | Where to start | the SysEx dispatcher `0x1161A4` and its data-type jump table `0x116232`; the Frontpanel Test's SysEx entry `0x11706A` ([X2](https://wiki.jamtronix.com/microwave/midi-undocumented/index.md#X2)) and the test itself `0x104DC8`; the boot key dispatcher `0x105D5A` (scanned key code at RAM `0x7DA`) and the second diagnostic `0x11758C`; the System-Update handler `0x109B64`; the DSP program decoder `0x11EA80` | code |
| J6 | Traps | the update file is not the image: decode it first (J1); the image starts with the `c0de` header, not vectors; the encoded DSP stream at `0x11C000`–`0x11E11E` is data, and decoded it is DSP coefficient data rather than 68331 code or DSP program code, so it disassembles to noise in either language; where each DSP segment lands is set by the 68331's host commands, not by the stream ([B4](#B4)), so a DSP program image needs that placement worked out first | code |


### Microwave I, OS 2.0

For your own copy of the two EPROMs ([B3](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)–[B5](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read)); we publish no image. Labels: [ghidra-labels-mw1.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/microwave/ghidra-labels-mw1.csv), 31 vectors, routines, RAM and I/O addresses.

| ID | Step | Detail | Tag |
|---|---|---|---|
| JM1 | Image | interleave the two 64 KiB halves into 131,072 bytes, high-byte chip first (`out[2i]` from the H chip, `out[2i+1]` from the L chip), and check the SHA-256 of [B6](https://wiki.jamtronix.com/microwave/sources/index.md#firmware-builds-read). The other order gives an odd stack pointer and a reset address inside the vector table ([V6](#V6)) | code |
| JM2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader, base 0 | code |
| JM3 | Memory blocks | the image at `0x00000`–`0x1FFFF`; add uninitialised blocks: work RAM `0x40000`–`0x4FFFF`, battery-backed patch RAM `0x80000`–`0x8FFFF`, the wave ASIC window at `0x100000`, and the I/O at `0x1C0000`–`0x1C01FF` ([MA1](https://wiki.jamtronix.com/microwave/hardware/index.md#MA1)–[MA5](https://wiki.jamtronix.com/microwave/hardware/index.md#MA5)) | code |
| JM4 | Entry points | a real 68000 vector table at 0: stack `0x0004FFFE`, reset `0x400`; IRQ1 `0x10C8` (MIDI), IRQ2 `0xEBC` (timer); most other vectors share catch-alls at `0x852` and `0x894` | code |
| JM5 | Where to start | the SysEx parser `0x1204` and dispatch `0x1670` with the request table at `0x2C00`; the boot service check `0x45A` and service mode `0x10950`; the System Monitor `0x11BF2`; the wave upload `0x5038` | code |
| JM6 | Traps | the I/O chips are not identified (no schematic was used), so the ACIA and ASIC names are by behaviour; the monitor and service routines are reached by flags, not calls, so follow the flag addresses (`0x43AB1`, `0x43C19`) | code |
## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a Microwave II recovers from a failed update: a boot block that survives the write (the part is a top-boot-block type), which code writes the flash, and whether a whole-image checksum is verified |
| Q2 | The Microwave I's wave ASIC: which chip it is, and its registers beyond the write window and the bank latch ([MA4](https://wiki.jamtronix.com/microwave/hardware/index.md#MA4)) |
| Q3 | Which panel buttons give the Microwave II's scan codes 0x14 and 0x18 at boot, and what the second diagnostic does |
| Q4 | A byte-accurate image of the DSP program memory: the segment placement from the boot loader, or a lift from a running emulator |
| Q5 | The Frontpanel Test's pages in order, how it is left, and whether any test writes to the flash |
| Q6 | Which Microwave I front-panel keys give the service gate bit (K4) and the System Monitor's flag (CF4) |
| Q7 | Where the Microwave I's second ACIA is wired (a connector, or test points only), and the monitor's code-transfer format |
