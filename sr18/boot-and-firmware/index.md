# SR18: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | units shipped with V1.01 or V1.02; **V1.02 (1 Oct 2008) is the only update ever released**: SysEx data exchange between two SR18s, and stability | reported |
| F2 | Distribution | a 223 KB zip holding one file, `ld32-app-1.02.syx`, offered by Alesis behind a name-and-email form; the file itself was never archived publicly | reported |
| F3 | The file | **1,707 SysEx messages**, each `F0 00 00 0E 2D 03 <232 bytes> F7`. `2D` and `03` are constant throughout (product and message type, presumably) | code |
| F4 | **Packing** | each payload byte contributes its **low 7 bits, most significant first, to one continuous big-endian bitstream**, which is cut into 8-bit bytes: 232 × 7 / 8 = 203 bytes per message. Neither common group-of-eight scheme (high bits first or last) decodes: they give plausible-looking noise with no strings | code |
| F5 | Block | 192 bytes of image, a **little-endian load address**, five zero bytes, a constant `05`, one checksum byte. The checksum is the **XOR of every decoded byte before it** — the 192 image bytes, the 4 address bytes, the 5 zeros and the `05` (the trailing `05` must be included, which is why image-only and image+address spans fail). With it the format is closed: the stock `.syx` rebuilds **byte for byte**, so a patched update can be built ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) | code |
| F6 | Image | addresses run 0x00020000 to 0x0006FFD0 in steps of 0xC0, no gaps or overlaps; the last message carries 80 bytes. So **327,632 bytes loaded at 0x20000**, a staging area. The boot loader below 0x20000 is **not** in the file (but has since been read off the unit's flash — see [The flash and the boot loader](#the-flash-and-the-boot-loader-read-off-the-unit)) | code |
| F7 | **Image format** | a **Blackfin BF53x boot stream** of 260 blocks, each with a 10-byte header giving its runtime address, byte count and flags; the boot loader scatters them into SDRAM and L1 SRAM. The runtime map is in [hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md) | code |
| F8 | Build | a **debug build**: asserts with `__FILE__`, line and expression, `__func__` names, about 70 source files (`midi/`, `sequence/`, `song/`, `pattern/`, `program/`, `property/`, `page/`, `ui/`, `voices/`, `effects/`, `drivers/`, `file/`, `panel/`, `message/`, `tables/`, `utils/`) | code |
| F9 | Hidden modes | the **application** has no test/factory/diagnostic mode (no such strings in the app image), but the **boot loader has a factory Diagnostics self-test menu** — hold `[2]+[3]` at power-up (see "Boot-loader diagnostics" below). The app's own hidden things are the power-on version page (B3) and three effect-edit pages no code can reach ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) | code; reported ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0)) |

## Interesting strings

From V1.02, the unpacked application image ([R3](https://wiki.jamtronix.com/sr18/sources/index.md#R3)); curated, not every string. Addresses are runtime
addresses, found by mapping each boot-stream block to its runtime address ([J3](#J3)). Most texts are NUL-padded to
4- or 8-byte slots; the LCD labels are 8 characters. The boot loader's own texts (diagnostics, download) are in the
flash read, not in this image ([M1](#M1)–[M3](#M3), [T1](#T1)–[T12](#T12)). The page's other tables already use W
and X, so rows here are Y.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| Y1 | 0x429DA0 | version | V1.02 | the application version, shown on the version page ([B3](#B3)) |
| Y2 | 0x42527C | version | Akai, XR20, Alesis, SR18 | the two maker and product names, picked by the board's product strap ([hardware C5](https://wiki.jamtronix.com/sr18/hardware/index.md#C5)) |
| Y3 | 0x425270 | debug | Assert | the halt screen's title when an assert fails ([F8](#F8)) |
| Y4 | 0x403E24 | debug | effects\eqcomp.c:127 !p->UpdateBatch … about 800 such | assert texts: source file, line and expression of a debug build ([F8](#F8)) |
| Y5 | 0x42529C | status | Initial heaps, SYSTEM, REINIT, Final heaps | the factory-reset screen ([B2](#B2)) beside two heap words, very likely debug output (inferred) |
| Y6 | 0x42B124 | menu | VERSION, SOUNDROM; HIDDEN (0x426DB4) | the version page that SYSTEM SETUP at power-on opens ([B3](#B3)) |
| Y7 | 0x426314 | controls | Pad1 … Pad12, Stop, Play, Rec, A, B, Fill, Mute, NotRep, Roll, TapTem, Copy, Erase, RecSet, SysSet, 0 … 9, <Page, Page>, Dec, Inc … Count, Start | names of every panel key and the two footswitches; what shows them is not traced |
| Y8 | 0x42B524 | menu | MIDI CH, DRUM IN, DRUM OUT, CLOCK IN, CLOCKOUT, MIDITHRU, PRG CHNG, BACKLITE, BATT LVL, LO BATT, MEM FREE, SEND OUT, SYSTEM SETUP | the System Setup pages ([menu-map S75](https://wiki.jamtronix.com/sr18/menu-map/index.md#S75)) |
| Y9 | 0x42B6E0 | parameters | REVERB, RVB LVL, RVB HPF, RVB LPF, RVB TIME, RVB DAMP, RVB WDTH, RVBNERLY, RVBNCOMB, RVBNAPF, RVB GATE … COMPRESS, CMP THR … EQ1 FRQ … EQ4 GAIN | the effect-edit labels, among them those of the hidden reverb, compressor and EQ pages ([midi-undocumented X11](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md#X11)) |
| Y10 | 0x42B258 | parameters | FIXED1 … FIXED8, MEDIUM | pad velocity choices ([file-formats T15](https://wiki.jamtronix.com/sr18/file-formats/index.md#T15)) |
| Y11 | 0x403F38 | errors | FAILED, ABORTED, TIMEOUT, BAD DATA, NOT SUPP, TOO MANY, MEMORY … SONG TOO, VERSION, CANNOT | 8-character error words |
| Y12 | 0x427FB4 | debug | OnPropetySysEx | a SysEx handler's name, in the maker's spelling ([midi-undocumented](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) |

## Boot sequence

The boot loader isn't in the update file; the application's own start-up was read from the code (runtime
addresses: main start-up 0x38AC, first page 0x15E2A). Key codes are the scanner's bit index + 1; their names come from
the manual's key combinations and from the page each code opens elsewhere in the firmware [code; inferred for
ERASE and REC].

| ID | Held at power-on | What it does | Tag |
|---|---|---|---|
| B1 | SAVE/COPY (key 0x18) | mounts the filesystem in **RESTORE** mode and shows `RESTORE MIDI`: the only mode in which `04`/`05`/`06` are accepted | code; documented |
| B2 | SAVE/COPY + ERASE (0x18 + 0x12) | LCD `SYSTEM` / `REINIT`, then the serial-flash filesystem is wiped (0x105F2) and mounts empty: the **factory reset** | code; documented |
| B3 | **SYSTEM SETUP** (0x19) | a read-only two-page list, `HIDDEN` in the code (a name it isn't seen to draw): `VERSION`, the application version (`V1.02`), and **`SOUNDROM`**, the version string from the sample flash's table header (`V1.06d` on the unit seen). The `SOUNDROM` page is undocumented. Seen on a unit: holding SYSTEM SETUP at power-on opened it on `VERSION`, and a panel control stepped to `SOUNDROM V1.06d` | code; measured 21 Dec 2026 |
| B4 | REC | the boot loader's download mode ("Download Ready"); a blank screen instead means a hardware fault. Not in this image | code (boot loader); reported |
| B5 | Footswitch | two inputs are sampled into the key state at boot and on every scan; that they are the footswitch jacks, and how the polarity the manual mentions is learned, is not traced | inferred |

No other key is tested during start-up: every call of the key-held test (0x1305E) outside these two routines is in a
page handler at run time [code].

**A failed assert halts the unit** (0x37E0): it loops forever, scrolling `Assert` and the failing `file.c:line
expression` on the LCD. A power cycle is the only way out [code].

## The whole-memory backup and restore

The manual documents only that Setup page 17 "SEND OUT MIDI?" dumps patterns and songs, and that powering on with
SAVE/COPY held restores them. The format below was worked out from captures and the firmware, and **used to build a
configuration off line and write it into a unit**. Code addresses in this section are **runtime**.

### On the wire

A dump is one `04` header, then one `05` message per occupied flash block, then one `06` end. **Only the panel starts
a dump** (System Setup page 17); there is no MIDI trigger ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md), N4) [code].

| ID | Message | Detail | Tag |
|---|---|---|---|
| W1 | `F0 00 00 0E 2D 04 … F7` | 21 bytes: two NUL-terminated strings, the **firmware and sound ROM versions** (`V1.02`, `V1.06d` on the unit read) | measured 15 Dec 2026; inferred (that the second is the sound ROM's) |
| W2 | `F0 00 00 0E 2D 05 <80 packed bytes> F7` | 87 bytes: **70 data bytes** 7-bit packed | measured 15 Dec 2026 |
| W3 | `F0 00 00 0E 2D 06 <3 packed bytes> F7` | 10 bytes: a packed u16, the number of `05` packets, checked against the packets received | measured 15 Dec 2026; code |

### The 7-bit packing: groups of eight, first byte carries

| ID | Fact | Tag |
|---|---|---|
| K1 | Each group of 8 bytes on the wire is **one high-bit carrier followed by seven payload bytes**, the carrier holding bit 7 of each of the next seven, **most significant first**: carrier bit 6 belongs to the first payload byte, bit 0 to the seventh. 80 packed bytes → 70 data bytes | measured 15 Dec 2026 |
| K2 | This is **not** the eighth-byte-carries scheme used by several other makers. The firmware file itself (F4 above) uses a third scheme again — a continuous MSB-first bitstream — so this device uses two different packings in two places | measured 15 Dec 2026 |

**How the packing was settled**: by a test the data could fail. Under the eighth-byte scheme **no** checksum form
held for a single packet; under the first-byte scheme a complemented sum held for **all twelve** packets across two
captures.

**A sum cannot settle the carrier's bit order**, because moving high bits between the bytes of one group leaves
their sum unchanged. Three tests that can, all from captures of a unit holding drum kits, patterns and a setup:

- **Text** never carries bit 7. Of 1,110 letters in runs of letters, MSB-first gives **0** a high bit; LSB-first
  gives 177.
- **Packet numbers** run 0 to 80 in order under MSB-first, against 0–11, then 140, 141, 158, 42… under LSB-first.
- **Block indices** form clean runs (0–5, 228–233, 700–731…).

### Inside a 70-byte packet

| ID | Byte | Field | Tag |
|---|---|---|---|
| S1 | 0–1 | **packet number**, u16 little-endian, from 0. The restore refuses a packet whose number isn't its own count of packets so far, so byte 1 is non-zero only from the 257th packet on | code; measured 15 Dec 2026 (byte 1 zero in all 93 packets seen) |
| S2 | **2** | **checksum**: chosen so all 70 bytes sum to **0xFF** (mod 256) | measured 15 Dec 2026; code |
| S3 | 3 | zero in all 93 packets seen | measured 15 Dec 2026 |
| S4 | 4–5 | **flash block index** the dump read the block from, little-endian. **The restore ignores it** and writes packet *n* to flash block *n*, so a restored filesystem is packed into blocks 0 upward wherever the dump found it | measured 15 Dec 2026; code |
| S5 | 6–69 | the **64 bytes** of that flash block | measured 15 Dec 2026 |

**Which byte is the checksum could not be decided arithmetically.** "Byte 2 is the complement of the sum of the
rest" and "byte 69 is the complement of the sum of bytes 0–68" are **the same statement** — both reduce to "all 70
sum to 0xFF" — so the data cannot choose between them. Behaviour does: byte 69 holds steady per packet number across
every dump, while byte 2 moves to absorb any change; and the restore's check (0xD59C) is on the sum of all 70.

### The restore path

| ID | Step | What the firmware does | Tag |
|---|---|---|---|
| P1 | `04` | starts the restore (only in RESTORE mode) and zeroes its two counters (0xD716); reads none of the message's bytes | code |
| P2 | each `05` | K1-decodes 70 bytes (0xD850); requires all 70 to sum to 0xFF and bytes 0–1 to equal the packets received so far (0xD59C); requires that count to be below the filesystem's block count and writes bytes 6–69 to flash block *count* (0xD7CA) | code |
| P3 | `06` | K1-decodes a u16 and fails (error 5) unless it equals the packets received (0xD77C) | code |
| P4 | next power-on | the mount checks every block and file and frees what breaks the rules below (H1–H6, F1–F2) | code |

The **decoded byte layouts** — the filesystem's 64-byte block header, the five file types and each file's fields (setup, pattern, song, drum kit, bass program) — are in [file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md). The restore writes each packet's 64 data bytes straight into one flash block.

### Restoring, and the trap in it

Power on holding SAVE/COPY; the display reads `RESTORE MIDI`. Send the header, the packets and the end.

| ID | Fact | Tag |
|---|---|---|
| R1 | The display **counts each packet** (`restore 1`, `restore 2`, …) and then shows `CLEANUP` with a rising counter before returning to `RESTORE MIDI` | measured 15 Dec 2026 |
| R2 | Replaying a unit's own dump restores it correctly, verified by reading the value back from the panel after a power cycle | measured 15 Dec 2026 |
| R3 | **A packet count on the display does not mean the configuration was kept.** A restored file whose checksum (F2) is wrong is counted and cleaned up, and then **silently freed at the next boot** by the mount (F3), leaving the unit with nothing saved | measured 15 Dec 2026; code |
| R4 | With the file checksum recomputed, an edited setup is accepted **and kept**: a MIDI channel set to a value the unit had never held read back from the panel after a power cycle | measured 15 Dec 2026 |
| R5 | A restore replaces all user memory: patterns and songs by the manual, and with them the kits and setup, which are files in the same filesystem | documented; inferred (kits, setup) |

**So a configuration can be built off line and written to a unit.** The chain: capture a dump (or start from
nothing), unpack the packets, reassemble the files, edit or add fields, recompute each file's checksum, put the bytes
into blocks with valid headers, number the packets from 0, recompute each packet's checksum, repack, and send in
RESTORE mode with an `06` count that matches. A setup built this way is proven on a unit; a built pattern, song or
kit has not yet been restored.

**If you try this**: always power cycle and read the result back. Nothing on the wire reports failure — the device
never replies to any of these three commands — and the display's packet count looks identical either way.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | hold REC at power-on (B4), then send the `.syx` from a computer (Alesis named MIDI-OX and SysEx Librarian). The counter ends at 447k for a whole V1.02-size file | reported; measured 25 Dec 2026 |
| U2 | What it writes | the application region of bank 0 only. User memory (another chip) is unchanged: backups taken before and after sending stock 1.02 and V2.07 matched, apart from the version string | code; measured 25 Dec 2026 |
| U3 | Safety | the running application ignores command `03`, so only the boot loader can take update blocks | code |
| U4 | **Risk** | owners on three separate forums (among them [talkbass.com](https://www.talkbass.com/threads/alesis-sr-18-firmware-update-1-02-problem.973524/), [homerecording.com](https://homerecording.com/bbs/threads/sr-18-firmware-update-unit-is-dead.360106/)) report units left stuck or dead after this update, including one who sent it as a rescue to a blank-screen unit, saw every expected message, and stayed bricked | reported |
| U5 | **Reflash from running mode** | the stock application has no update path, but an **unofficial build with a SysEx monitor can reprogram the application flash over MIDI from normal running mode, and reboot itself** by the watchdog — proven on a unit, writing the app region only ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) | measured 18 Dec 2026 |
| U6 | **Akai XR20** | **no XR20-specific update file was ever released**: the only image is the SR18's `ld32-app-1.02.syx`, and since the XR20 is the same board running the same image, that file is also an XR20's update. An XR20 owner reports the same power-on key combos as the SR18 — hold REC → download, hold the version key → version number ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=1196324)) | reported ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=1196324)) |
| U7 | **A send can lose part of a block and still finish** | the loader erases a 128 KB sector when it reaches the block at its start. Its erase poll judges the first status read, so it can take a finished erase for a failure; it then skips the rest of that block, shows `Failed` for about 0.1 s and carries on. Seen once: 64 bytes left erased, and the unit froze on one menu page until the whole file was sent again | code; measured 25 Dec 2026 |
| U8 | **Pace and check** | the loader's receive ring is 2,047 bytes with no flow control, so an erase longer than about 0.65–1 s at MIDI line rate drops bytes and ends in a `Csum!` hang: wait 4 s after each sector-start block (in this file, messages 0, 682 and 1365). Check the flash afterwards where you can. **Never resend part of an update**: a sector-start block erases its whole sector | code; measured 25 Dec 2026 |

## The flash and the boot loader (read off the unit)

A stock SR-18 has no read command, so this was blank until an unofficial firmware with a SysEx monitor was built
([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)); with its **peek** the flash and the boot loader were read directly off
the unit. All of the following is our own reverse engineering of the device, not a service manual.

| ID | Item | Detail | Tag |
|---|---|---|---|
| D1 | **Two flash devices** | the app and boot loader are on a **banked parallel NOR** mapped into the Blackfin async bank at `0x20000000` (offset *N* reads at `0x20000000 + N`); the user filesystem (setup, patterns, songs, kits) is a **separate serial SPI flash** on chip-select SSEL2 | code; app region proven by peek, measured 18 Dec 2026 |
| D2 | **The NOR** | AMD/Spansion command set, **32 MB** (`FLASH_BYTES = 0x2000000`) in **32 × 1 MB banks** (`FLASH_NUM_BANKS = 0x20`), active bank selected by a register at `0x20100000`. The boot loader (`0x0`–`0x1FFFF`) and the app (`0x20000`–`0x6FFD0`) are in bank 0; the **factory samples live in the other banks** | code |
| D3 | **The boot loader** | flash `0x0`–`0x1FFFF` (used to ~`0xADEE`, ~44 KB), the part the update file doesn't carry. Four chained Blackfin programs (DXEs, below): a power-on selector, a RAM test, the **updater** (code to L1 `0xFFA08000`–`0xFFA0B752`) and Diagnostics. Holds a **baud menu** (MIDI 31250 up through ~2 Mbaud), the SysEx download and the flash writer | code |
| D4 | **No firmware-version gate** | the updater asserts a **SysEx update *format* version** (0 or 1) and parses the payload accordingly; there is **no comparison against the installed firmware version**, so the loader does not reject a same-version or modified image | code |
| D5 | **Flash-write protocol** | **sector erase** `AA→0x555, 55→0x2AA, 80→0x555, AA→0x555, 55→0x2AA, 30→sector` then poll; **page program** (32-byte / 16-word) `AA→0x555, 55→0x2AA, 25→page, (nwords−1)→page, <16 words>, 29→page` then poll. Command cycles go to word offsets `0x555`/`0x2AA` (byte `0x20000AAA`/`0x20000554`). This is the path a reflash drives ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) | code |

Because the NOR is memory-mapped, the monitor reads any of it — app, boot loader and sample banks — with plain
peek. **Recovery is unaffected**: an unofficial build writes only the app region, never the boot loader, so the
hold-REC → `Download Ready` path (U1) always brings a unit back with stock `ld32-app-1.02.syx`.

## Boot-loader diagnostics and power-up modes

The boot loader is **four DXEs in a chain** (D3). The last three load to the same L1 address, so only one is resident.

| ID | Flash | What it is | Tag |
|---|---|---|---|
| X1 | `0x00000`–`0x0016A` | the power-on selector: an INIT block of code that reads the key matrix and returns the flash address of the program to boot | code |
| X2 | `0x0016A`–`0x0161A` | RAM test | code |
| X3 | `0x0161A`–`0x05B1C` | updater (`Download` / `Baud`) | code |
| X4 | `0x05B1C`–`0x0ADEE` | Diagnostics | code |

The application has its own boot stream at flash `0x20000`; `0x0ADEE`–`0x1FFFF` is erased. The selector writes a row
select to `0x2030A000` and tests column bits of `0x2030C000` ([hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md), the key codes), so these are
plain key combinations. Diagnostics wins over REC, and REC over PLAY. SYSTEM SETUP and the SAVE/COPY combinations are
the application's own checks.

| ID | Hold at power-up | Mode | Tag |
|---|---|---|---|
| M1 | `[2]` + `[3]` | **Diagnostics** self-test menu (`Diags LCD`). `[1]` is not tested: the reported `[1]+[2]+[3]` works because it holds both | code (two keys alone untested on a unit); reported ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0)) |
| M2 | `[REC]` | firmware **download** (`DOWNLOAD READY` → `MIDI Baud`; `[INC]` steps the baud rate, a manufacturing option) | reported; code |
| M3 | `[PLAY]` | **RAM test** (`RAM Test Wait..` → `Passed`/`Failed`), then idles until power-off | reported; code |
| M4 | `[SYSTEM SETUP]` | application **version** page (`VERSION Vn.nn`, then `SOUNDROM`: `V1.04` reported, `V1.06d` on the unit seen) — the `HIDDEN` page (B3) | reported; code; measured 21 Dec 2026 |
| M5 | `[SAVE/COPY]` + `[ERASE]` | factory reset (`SYSTEM REINIT`) — (B2) | reported; code |
| M6 | `[SAVE/COPY]` | MIDI restore (`RESTORE MIDI`) — (B1) | reported; code |

In the Diagnostics menu, `[PLAY]` runs the selected test, `[STOP]` exits it, and `[PAGE UP]`/`[PAGE DOWN]` select
the next/previous test; exit by power-cycling. The twelve tests — **read independently from the boot-loader image
(the menu table and each handler) and matching the reported list exactly**:

All rows: code (the boot loader's menu table and handlers), matching the owners' reported list, unless a row says otherwise.

| ID | Test | What it does |
|---|---|---|
| T1 | `LCD` | all LCD segments on |
| T2 | `LED` | both LEDs on |
| T3 | `Switch` | press each upper-panel button; names it, `Passed` when all seen |
| T4 | `Pads` | press each pad; shows pad number + velocity, `Passed` when all seen |
| T5 | `Footsw` | operate both footswitches (`Count`/`Start`) |
| T6 | `Jog` | rotate the data dial both ways |
| T7 | `Audio` | output a tone; `[PAGE]` selects All / MainL / MainR / AuxL / AuxR |
| T8 | `MIDI` | loop MIDI OUT→IN; `Passed`/`Failed` |
| T9 | `Flash` | `FLASH Write 100% Passed` (no user data overwritten) |
| T10 | `EEPROM` | `EEPROM Passed` (no user data overwritten) |
| T11 | `Board` | `BOARD ID Passed`: reads port-F lines PF8 and PF9 and passes when the two are equal |
| T12 | `Vers.` | `BootVers 1.00` (the boot-loader version) |

Our firmware read gave the same twelve tests, in this order, and the same `BootVers 1.00`; the diagnostics menu
code is the renderer at runtime `0xFFA0B304`, its table at `0xFF80412C`, and the key-index→name table at
`0xFFA097C4` [code].

## Recovering a sound-ROM sector

The download mode (hold `[REC]` at power-on → `Download Ready`, M2) is **bank-aware**, so it can rewrite any sector
of the 32 MB flash, not only the application. This is the way back from a **sound-ROM sector write that is
interrupted**: an unfinished write leaves the sector erased, and the application then asserts at boot on the blank
sample's header and never reaches its command loop — so an in-application monitor cannot repair it, but the boot
loader, which runs first, still can.

Send a firmware-update `.syx` (F3–F5) whose blocks carry the sector's correct bytes, each block's **load address
being that byte's physical NOR offset**. What the updater does with a block (read from the updater code, confirmed
on a unit):

| ID | Step | Detail | Provenance |
|---|---|---|---|
| C1 | Bank select | the updater reads the bank from the load address and writes the bank latch at `0x20100000`, then addresses within the 1 MB window — so a sound-ROM address is written to its own bank, not bank 0 | code |
| C2 | Sector erase | the per-page writer is called with a **word** address, so its `address & 0xFFFF == 0` erase test is a **128 KB** byte boundary: the 128 KB sector is erased once, by the block at the sector base, and later blocks only program | code; measured 19 Dec 2026 |
| C3 | Page program | 32-byte pages, `0xFF`-padding a short final page; the write length is the block's own | code |
| C4 | Checksum | each block's XOR (F5) is re-checked, and on a mismatch the loader prints `download csum!` and **stops** — it never writes a bad block | code; measured 19 Dec 2026 |

Three constraints on the `.syx` follow, each of which shows on the unit if broken:

| ID | Rule | Symptom if broken | Provenance |
|---|---|---|---|
| C5 | Use the stock **192-image-byte** block size only | a larger block overflows the receive buffer and the counter stays at `Download 0k` | measured 19 Dec 2026 |
| C6 | No short final block with a zero-padded 7-bit tail | it mis-decodes and fails the checksum (`download csum!`) | measured 19 Dec 2026 |
| C7 | The checksum is the full **8-bit** XOR (F5), not masked to 7 bits | every block fails the checksum | code |
| C8 | The loader's counter shows the **address reached**, in KB, not the bytes received: one sector sent to 0x480000 ends at `download 4735k` | — | measured 24 Dec 2026 |

Because 192 bytes does not divide a 128 KB sector, tile the sector with 192-byte blocks and let the **final block
overlap** its neighbour so it ends exactly on the sector boundary; the overlap reprograms identical bytes, which is
idempotent on this NOR. On the unit the write-address counter then climbs to the sector end with no `csum!`;
power-cycle normally afterwards, and the rebuilt sector reads back byte-identical to its source. **The source must
be that unit's own bytes** for the sector (from a prior read-back of the same unit) — banks differ between units
and firmware builds.

## Ghidra quick start

For your own session on your own copy of V1.02 ([R2](https://wiki.jamtronix.com/sr18/sources/index.md#R2), unpacked to [R3](https://wiki.jamtronix.com/sr18/sources/index.md#R3)). The labels
file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sr18/ghidra-labels.csv) (30 routines, tables, RAM and I/O addresses of the application, all
runtime addresses), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). It is for
the application only; the boot loader read off a unit is another program, with no labels file.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | unpack `ld32-app-1.02.syx` ([R2](https://wiki.jamtronix.com/sr18/sources/index.md#R2)): undo the bitstream packing of each message ([F4](#F4)), check each block's XOR and take its 192 bytes to its load address ([F5](#F5)); the result is the 327,632-byte image for `0x20000`–`0x6FFD0` ([F6](#F6)), SHA-256 in [R3](https://wiki.jamtronix.com/sr18/sources/index.md#R3). That image is a Blackfin boot stream of 260 blocks, each a 10-byte header (runtime address, byte count, flags) and its data ([F7](#F7)) | code |
| J2 | Language | `Blackfin:LE:32:default`, compiler spec `default`, from the Blackfin module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (not built in); raw binary loader | code |
| J3 | Memory blocks | import the image at a spare base, then walk the block headers and map each block's data at its runtime address (byte-mapped, or copied), the zero-fill blocks as uninitialised: SDRAM code `0x00004`–`0x10001` and `0x10002`–`0x1E9B5`, SDRAM data and `.bss` `0x400000`–`0x42F893`, L1 data `0xFF804000`–`0xFF807FB3`, L1 instruction `0xFFA08000`–`0xFFA0BFB3` and `0xFFA10000`–`0xFFA13FB3` ([A0](https://wiki.jamtronix.com/sr18/hardware/index.md#A0)–[A6](https://wiki.jamtronix.com/sr18/hardware/index.md#A6)); then uninitialised blocks for the rest of SDRAM, the LEDs and key matrix `0x20306000`, `0x2030A000`, `0x2030C000` ([C4](https://wiki.jamtronix.com/sr18/hardware/index.md#C4)) and the Blackfin registers from `0xFFC00000` (the UART at `0xFFC00400`, [C1](https://wiki.jamtronix.com/sr18/hardware/index.md#C1)) | code |
| J4 | Entry points | the boot stream has no vector table of its own: start from the application's main start-up `0x38AC` and the key-scan interrupt `0xFFA0B388`; the main loop drains the MIDI receive ring at `0x4354` | code |
| J5 | Where to start | the MIDI parser's tables `0x401008` and `0x401070` and its state switch `0x42540C`, the receive ring `0x42F1C0` ([R2](https://wiki.jamtronix.com/sr18/hardware/index.md#R2)–[R5](https://wiki.jamtronix.com/sr18/hardware/index.md#R5)); the property dispatcher `0xFFA097BE`; the restore path `0xD716`, `0xD850`, `0xD59C`, `0xD7CA`, `0xD77C` ([P1](#P1)–[P3](#P3)); the file-block code `0x1970` and the FileNode lookup `0x175C`; the message bus `0xFF804174`. It is a debug build: the assert strings name each source file and function ([F8](#F8)) | code |
| J6 | Traps | the image loaded as it is puts nothing at its runtime address: map every block first (J3); the two SDRAM code blocks sit at different offsets in the image (runtime + `0x14` and runtime + `0x1E`), so one delta for both mislabels half the code; the property structs are uniform, so a wrong delta over the L1 data still lands on a plausible struct; SDRAM repeats every 2 MB within each 4 MB bank, so `0x62EB30` is `0x42EB30`; some switch tables are not recovered by auto-analysis, and their cases need disassembling by hand; the boot loader uses the same L1 addresses, so keep its program separate | code; measured 21 Dec 2026 (the SDRAM mirror) |

## Open questions

| ID | Question |
|---|---|
| Q3 | Whether the XR20's release is the same image (no second image is known to exist). An XR20 owner reports the same power-on combos and a version of V1.02 ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=1196324)), but that version is extrapolated from the SR18, not read off an XR20; a reading taken off an XR20's own version page would settle it |
| Q4 | Whether a pattern, song or kit built off line survives the **stock** restore (written directly to the serial flash under V2.07 they mount and play) |
| Q5 | The range of bass notes the pattern player accepts: the firmware checks a bass note plus transpose against bounds not yet read |
| Q7 | The effect of a song tempo above 255 BPM, read from code only |
