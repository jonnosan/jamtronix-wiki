# E6400: boot and firmware

## Firmware images

**Where it lives.** All CPU code is in the 2 MB flash SIMM at address 0 and runs in place [code]:

All rows: code (EOS 4.62 and boot v2.0a), unless a row says otherwise.

| ID | Flash range | Contents | Written by |
|---|---|---|---|
| F1 | 0x000000–0x00FFFF | boot block ("E-mu boot v2.0a" on the unit studied) | never by an OS update; only by E-mu's own tools or a programmer |
| F2 | 0x010000–0x13FFFF | the OS (EOS) | the boot block's floppy update |
| F3 | 0x140000–0x1FFFFF | Resident Flash: user presets and sequences | EOS (Master → Bank → Flash) |

The flash is AMD-style (JEDEC 29F) on a 32-bit bus, commands on all four byte lanes: unlock `AAAAAAAA` to 0x15554
and `55555555` to 0xAAA8; autoselect `90`, reset `F0`, program `A0`, sector erase `80` then `30`. E-mu's Flash Prep
accepts device codes 0x58, 0x20, 0x52, 0xA4 and 0xAB; the 2 MB part (0x58) is bottom-boot: 32K, 16K, 16K, 64K, then
15 × 128K sectors [code: Flash Prep].

**How builds are distributed.** E-mu shipped each OS as a DOS program that writes a 1.44 MB floppy. The program is a
5,668-byte stub with the raw floppy image appended byte for byte; the floppy image is the OS image [code]. The
Classic image format:

| ID | Offset | Field | Tag |
|---|---|---|---|
| M1 | 0x00 | magic `0x12345678` (big-endian) | code |
| M2 | 0x04 | build name (text) | code |
| M3 | 0x1C | payload length in 512-byte blocks (4.62: 0x97E) | code |
| M4 | 0x20 | checksum: 32-bit sum of the payload's big-endian longs from 0x400 | code; checked against the 4.62 image |
| M5 | 0x400 | the 68020 vector table (1 KB), then code. **Uncompressed**; loads at 0x10000 (file offset = address − 0x10000) | code |

**Ultra builds are different** and don't run on a Classic: ColdFire code, magic `0x76543211`, LZ77-compressed (an
MSB-first bit stream: a flag bit, then an 8-bit literal or an 8-bit distance and 8-bit length into a 256-byte window)
[code: EOS 4.61 and the Ultra Flash Prep]. 4.6x is the newest Classic OS; 4.7 is Ultra-only [documented].

**At reset** the OS's vector (0x10404 → 0x12E408) sets the cache, copies 0x8000 bytes of initialised data from flash
0x138000 to RAM 0xF00400, and starts the OS at 0x104FDE [code].

**What EOS is built with** [code; inferred]: C++ of the cfront era (about 1,500 virtual calls through tables with
cfront's 8-byte entry layout: a 16-bit `this` adjustment then the function pointer) compiled with the GNU toolchain
for m68k: the double-precision soft-float is libgcc's `lb1sf68.S` instruction for instruction. The calling convention
is GCC's (arguments on the stack, result in d0, d0–d1/a0–a1 scratch), so modern `m68k-elf-gcc -m68020` code can call
EOS and be called by it.

## Interesting strings

From the full flash dump of boot v2.0a and EOS 4.62 ([R4](https://wiki.jamtronix.com/e6400/sources/index.md#R4)); curated, not every string. Addresses are
flash addresses, which are the CPU's (the boot block at 0, the OS from `0x10000`; in the OS floppy image
[R2](https://wiki.jamtronix.com/e6400/sources/index.md#R2) subtract `0x10000`). Texts are C strings; the credits screen draws its names through a table of
pointers, so which heading each name sits under is read from the storage order (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x217A | version, loader | E-mu boot v, 2.0a; Try to boot from FLASH?; Boot Failed | the boot block's name and its fallback prompts ([B1](#B1), [B7](#B7)) |
| W2 | 0x2714 | loader | [ENTER] = YES   [EXIT] = NO; Scanner, Serial, Jack Detect, Floppy; Error during startup: %s Test; Continue with boot? | the boot self-tests and their prompt ([B3](#B3)) |
| W3 | 0x2A93 | updater | Checking floppy...; Software found on floppy:; Update FLASH from floppy?; Erasing FLASH...; Updating FLASH...; Prog err %x at %x...; Erase error %x, aborting...; Floppy read err at sector %d | the floppy update ([B4](#B4), [U1](#U1), [U5](#U5)) |
| W4 | 0x3227 | loader | Checking FLASH...; Verifying checksum...; System found in FLASH...; Booting system from FLASH | the boot from flash ([B5](#B5)) |
| W5 | 0x23B3, 0x0FFC | debug | [debugging @%d.%1.1dkb...]; Valid monitor commands are: r REG [=value] … z addr1[..addr2] Display sound memory between addr1 and addr2 | the debug monitor's banner and help text ([K1](#K1), [D2](#D2)) |
| W6 | 0x16A0, 0x1BCA, 0x2EE7 | debug | E01-malformed read memory command, E02-malformed write memory command, E03-bus error; Updating label...; Inv magic code found in label! | the GDB stub's error replies ([D1](#D1)) and the download's header rebuild ([D4](#D4), inferred) |
| W7 | 0x10004 | version | EOS v4.62 | the OS image's build name ([M2](#M2)) |
| W8 | 0x688A8 | version, credit, date | Emulator Operating System; SW version: %s; © 2001 E-mu Systems, Inc.; Scotts Valley, California, USA | the About screen ([menu-map S24](https://wiki.jamtronix.com/e6400/menu-map/index.md#S24)) |
| W9 | 0x69138 | credit | SOFTWARE/DESIGN Bob Bliss, Rob Boyer; HARDWARE/DESIGN Dan Freeman; MECHANICAL/DESIGN Steve Thompson; VLSI Scott Fuller, Dave Rossum; ADDITIONAL SOFTWARE John Mirassou, Brian Clark, Kevin Monahan; MARKETING Rob Faulkner, Matt Ward; DOCUMENTATION Riley Smith; MANAGEMENT Penny Kleinhans, Mike Price; TESTING/QUALITY Ed Rudnick, Peter Block, Janis Chaffin, Lenny Collins, Terry Grame, Alan Grattan, Doug Hoss, Kevin Moore, Renee O'Regan, Mike Osterhoudt, Tim Prince; TECHNICAL Danny Gross, Brian Hess, Jim Lawton, Chuck Pagano, Dan Skweir, Steve Spirn; EXPANSION HARDWARE Tony Dean, Mike Irwin | the Credits screen, first part ([menu-map S27](https://wiki.jamtronix.com/e6400/menu-map/index.md#S27)) |
| W10 | 0x6948E | credit | MARKETING/DESIGN Dave Bristow; FINANCE Jeff Sumida; QUALITY Whitney Preston; SOUND DEVELOPMENT Tim Swartz, Michael Barnes, Ed Dickie, Mike Struble, Van Krueger; TECHNICAL STAFF Michael LaBauve; TESTING Robert Eckert, Geoff Stradling; DISTINGUISHED ALUMNI; SPECIAL THANKS Steve Hoge, Derick Joy, Sean Wilhelmsen; EXTRA SPECIAL THANKS Tom & Don, Everyone at E-mu; SOUNDS Peter Elsea, Conrad Praetzel (`0x6981C`) | the Credits screen, the rest |
| W11 | 0x63FE2, 0x453D9 | test mode | 1358, Diagnostics password:; Test Tones, Recalibrate, Diagnostics, Panel Test, Cpu/Sound RAM Test, Jack Detection Test, Auto Test, Serial Test, Test FX RAM, Initialize EEprom | the diagnostics password, stored as plain text, and the test names ([menu-map S54](https://wiki.jamtronix.com/e6400/menu-map/index.md#S54), [S56](https://wiki.jamtronix.com/e6400/menu-map/index.md#S56)) |
| W12 | 0x139E2C | other | E-mu    ESi-32  Sampler | in the initialised data copied to RAM at reset: 8- and 16-character fields after the bytes `03 00 02 02`, the layout of a SCSI INQUIRY reply for a processor device, so very likely the identity EOS gives as a SCSI target, under the name of the older ESi-32 (inferred); its revision is filled in by the code ([eos-4.63 V4](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#V4)) |

## Boot sequence

The boot block v2.0a was read in full: 305 functions, of which a conservative walk from reset reaches 190; the
unreached 133 are all accounted for (unused library code, unused floppy write and format routines, stubs, a dropped
self-test). Interrupts stay masked throughout boot. EOS 4.62 never calls into the boot block. The boot never writes
or formats a floppy [code].

| ID | Step | What happens | Tag |
|---|---|---|---|
| B1 | Power on | latches, MFP and LCD set up; "E-mu boot v2.0a" | code; measured 15 Dec 2026 (seen on the unit's power-on screen) |
| B2 | Keys held at power-on | read once from the scanner. Only the debug-monitor combinations below count; **anything else, ENTER included, is ignored** | code |
| B3 | Self-tests | Scanner (a K-chip register reads back), Serial (the MIDI SCC answers: reset, write and read back 0xAA), Jack Detect and Floppy (both always pass). Each pass lights another LED. A failure asks to continue: **ENTER continues, EXIT hangs**. In every boot prompt only ENTER and EXIT count | code |
| B4 | Floppy check | reads sector 0. Only magic `0x12345678` counts; no disk, or a DOS or bank floppy, is ignored. If found: shows the image's name and asks to update the flash (see [Firmware update](#firmware-update)) | code |
| B5 | Boot from flash | checks the magic at 0x10000, then the checksum (M3, M4). If good: copies the image's 1 KB vector table from 0x10400 to RAM 0xFFC000 and jumps to its reset address | code |
| B6 | Bad or missing OS | waits 8 s and goes back to B4 ("Checking floppy…"), forever | code |
| B7 | After a failed update | "Try to boot from FLASH?": ENTER → B5; EXIT → "Boot Failed", hang | code |

**Power-on keys for the debug monitor** [code]:

All rows: code; not tried on a unit, unless a row says otherwise.

| ID | Held | Monitor port speed | Crystal assumed |
|---|---|---|---|
| K1 | Previous Page + Next Page | 38.4 kbaud | 16 MHz |
| K2 | cursor left | 38.4 kbaud | 14.86 MHz |
| K3 | cursor up | 76.8 kbaud | 14.86 MHz |
| K4 | cursor down | 115.2 kbaud | 14.86 MHz |
| K5 | cursor right | 153.6 kbaud | 14.86 MHz |

The screen shows "[debugging @NN.Nkb...]" and, after the keys are released, waits for the monitor's serial chip.
**On a production unit it should hang there; power off to recover** [inferred from the code; not tried]. The monitor needs a Z8530-type SCC at
0x54FF00 on a development board plugged into the processor breakout connectors, which production boards don't carry
(on SK524 rev C the MFP's serial pins are tied off) [code; documented: schematic].

**The debug monitor** (unreachable on production units, read from the code): it programs that SCC (×16 clock, 8N1),
prints the clock and time constant, moves the vector base to 0xFFC000, and runs a command loop:

All rows: code (read from the image; the monitor is unreachable on production units), unless a row says otherwise.

| ID | Command | Function |
|---|---|---|
| D1 | `t1` | **GDB remote protocol**: `$…#cs` packets; `?` → `S05`; `g`/`G` registers; `m`/`M` memory; `c`/`s` continue/step; `k` |
| D2 | `t0` | standalone mode, `*` prompt: `r REG[=v]`, `m[bwla] addr[..addr]`, `m[bwl] addr=data`, `c`/`s [addr]`, `x n` / `y n` (H-chip / G-chip registers), `z a..b` (sound memory), `h` help |
| D3 | `i` | route bus/address errors, trace and other exceptions into the monitor |
| D4 | `b addr,len:` + raw bytes | binary download with a 16-bit sum reply. Into 0x10000–0x13FFFF it erases the OS region on the first segment, programs each segment, and rebuilds the image header on the header segment. So E-mu flashed development builds over this port |

**Once EOS is running** [code]:

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | Item | Detail |
|---|---|---|
| E1 | CPU RAM size | probed by writing patterns at 0xC4428A, 0xD4428A, 0xE4428A and 0xF4428A (1, 3 or 4 MB) |
| E2 | Sound chips | the second G-chip window answering means 128 voices ("128 Channel Card Installed"); the EMU8000 probe (ID 0x50) sets "Effects Installed" |
| E3 | **Disk held at power-on** | checked during OS start (0x105366): "Skipping mount step". EOS doesn't mount the SCSI drives and doesn't load the Auto Load bank, leaving the floppy current. An escape from a hanging SCSI device or a bad auto-load bank. Not in the EOS 4.0 manual |
| E4 | Auto Load bank | otherwise loaded after the mount (drive/folder/bank at 0xF06256/58/5A); with no bank loaded and flash sound memory fitted, the first flash preset not named "Empty" or "Untitled" is selected |

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | **floppy only** on the Classic: power on with the OS floppy in the drive; the boot block finds it (B4) and asks "Update FLASH from floppy?". EXIT skips, ENTER updates | code; documented (EOS manual) |
| U2 | What it writes | erases and programs **0x10000 up to min(flash size, 0x140000)** in 256 KB chunks through a buffer at RAM 0xE00000 ("Erasing FLASH…", "Updating FLASH…"). The boot sectors and Resident Flash are never touched | code |
| U3 | Checks | the update itself doesn't check the floppy image's checksum; B5 does, at the next boot, so a bad image is found only after the old OS is gone, and the unit then waits in B6 for a good disk | code |
| U4 | Recovery | because the boot block is never rewritten and loops on B4/B6, **any good OS floppy recovers a unit whose OS is broken**, as long as the boot block itself is intact | code; measured 17 Dec 2026 (after U10) |
| U5 | Errors | "Prog err", "Erase error", "Floppy read err" → B7 | code |
| U6 | Afterwards | initialise the EEPROM and recalibrate (Master → Utils → Tests) | documented (technical documents) |
| U7 | Flash Prep (Classic v1.0) | a separate floppy in the 4.62 package: offers to save the current system to floppy, prepares the auxiliary flash, then installs the new OS disk. May not leave Resident Flash alone: save anything stored there first | code; inferred |
| U8 | Backing up the installed OS | a stock soft key **CpySys** on a disk screen ("Saving System to Floppy") writes the flash from 0x10000 (header + payload) to a floppy **in the update-disk format**, offering to format it first. It gave no error on a disk with bad sectors, so read the disk back on a computer before relying on it | code; measured 17 Dec 2026 (the bad disk) |
| U9 | Over MIDI | **not on the Classic.** Boot v2.0a has no MIDI download, and EOS 4.62 drops MIDI File Dump. E-mu's E-Loader manual describes OS-over-MIDI for "EOS samplers" (hold ENTER at power-on, MIDI File Dump of a `.dli`), but the code for it ("Download OS from MIDI?", "Searching for OS…", File Dump of type `CEXE`/`EXE`) exists only in the **Ultra** loader that Ultra Flash Prep installs | code; documented (E-Loader manual) |
| U10 | **A disk with bad sectors** | leaves the unit without a working OS: the boot block found the OS on it, erased the flash, then hit a read error during "Updating FLASH…" and asked "Try to boot from FLASH?" (not taken). Updating again from a good 4.62 disk restored the unit. Use only a disk that reads back without errors, and have a second good one ready | measured 17 Dec 2026 |
| U11 | Size limit | the OS region ends where Resident Flash starts (0x140000); 4.62 is about 1.24 MB | code |
| U12 | Smaller flash | a third-party 2 MB flash board (two 29F800BB, programmed off the unit with the image split in two) is made for Classic units whose flash is too small for EOS 4.x | reported ([nkrypth/emuclassic_2MB_eos_flashrom_clone](https://github.com/nkrypth/emuclassic_2MB_eos_flashrom_clone)) |

## Ghidra quick start

For your own session on your own copy of the EOS 4.62 Classic OS floppy ([R2](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read)). The
labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/e6400/ghidra-labels.csv) (20 routines, RAM and I/O addresses of the OS), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The boot block v2.0a (the first 64 KB of
the full flash dump, [R4](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read)) is a separate program, loaded at 0, with no labels file.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `eos462update.img` ([R2](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read), 1,474,560 bytes, inside the R1 package): the raw floppy image is the OS image, uncompressed. From E-mu's DOS writer instead, skip its 5,668-byte stub. The OS is the first 0x130000 bytes: the header ([M1](#M1) to M4), then the 1 KB vector table and code from offset 0x400 | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:MC68020`, raw binary loader, big-endian | code |
| J3 | Memory blocks | the image's first 0x130000 bytes at `0x10000` (file offset = address − 0x10000; flash, run in place); CPU RAM `0xF00000`–`0xFFFFFF` (the labels' RAM addresses are here); at reset 0x8000 bytes of initialised data are copied from flash `0x138000` (file offset `0x128000`) to RAM `0xF00400`, so give that range those bytes; uninitialised blocks for the I/O in the [memory map](https://wiki.jamtronix.com/e6400/hardware/index.md#memory-map), at least the latches `0x400000`–`0x40FFFF`, the G-chips `0x43F000`–`0x440FFF`, SCSI `0x480000`, the MIDI SCC `0x4C0000`, the K-chip `0x500000`, the floppy controller `0x560000`, the LCD `0x580000` and the MFP `0x5A0000` | code |
| J4 | Entry points | the 68020 vector table at `0x10400` (256 longs; the boot block copies it to RAM `0xFFC000` and sets the vector base there); reset (the long at `0x10404`) `0x12E408`, which sets the cache, copies the initialised data and starts the OS at `0x104FDE`. MIDI comes in on the SCC through the MFP's GP7 interrupt | code |
| J5 | Where to start | the main idle loop `0x1010A2` and its SysEx dispatch `0x10FF64`; the SysEx queue in RAM `0xF46206`; the E-mu SysEx dispatcher `0x111BAE` with its handlers registered at boot by command byte (the queued one from `0xAEC40`: `0xAEC6A` queues, `0xAEE88` runs); the stock `55` handler `0xED7E4` and the parameter edit `0xEDBF8`; SysEx over SCSI `0xB16B8`; the LCD drawing code `0x3736A`; sampling: `0x11F2EC`, `0x11F4B8`, the take loop `0x1202EA` | code |
| J6 | Traps | the image is linked at `0x10000`, not 0: load it at file offset 0 → `0x10000`; the boot block (`0x0`–`0xFFFF`) is not in the OS image, but EOS never calls it; RAM statics start with flash copies (J3), so a RAM read before init shows the image's initial values only if that block is mapped; C++ virtual calls go through cfront-style tables (8-byte entries: a 16-bit `this` adjustment, then the function pointer), so many calls resolve only by hand ([what EOS is built with](#firmware-images)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The boot block was read from a community dump labelled v2.0a whose OS half is byte-identical to the official 4.62; the unit studied shows v2.0a at power-on (seen on the unit), but its own boot block hasn't been read out, so the two are known to share a version, not proven byte-identical |
| Q2 | Other boot block versions (earlier Classic units) haven't been compared |
| Q3 | What Flash Prep's "auxiliary flash" step writes, exactly |
| Q4 | The EOS 4.10a image studied ends about 84 KB short of its header's length |
