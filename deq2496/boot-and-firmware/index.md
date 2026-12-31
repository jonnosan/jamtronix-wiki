# Behringer DEQ2496: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Distribution | SysEx files sent over MIDI; Behringer support supplies them on request (2.5 for V2, 1.4 for V1); the product page has none | reported |
| F2 | V2 flash layout | boot loader `0x00000`–`0x03FFF` (in no update file), application `0x04000`–`0x73FFF` (2.5 fills to `0x5AFFF`), presets `0x74000`–`0x7BFFF`, settings `0x7C000`–`0x7DFFF`, boot logo `0x7E000`–`0x7FFFF` (320 × 80, 1 bit per pixel, 3,200 bytes) | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code |
| F3 | V1 application | flash `0x02000`–`0x51FFF` in the 1.4 file | code |
| F4 | Update file | one `34` message per 256 bytes; the first and last are LCD text (block number `FF00`): "UPDATING FIRMWARE", "READY... PLEASE CYCLE POWER" | code |
| F5 | Layers, outermost first | 7/8 coding (seven data bytes, then a byte of their high bits, first byte's in bit 6); XOR with `TZ'04` (V2) or `TZ'02` (V1), whose key text shows through the zero padding of the LCD messages; then block number (16-bit), checksum, 256 data bytes; then a 16-bit LFSR XOR per 4 KB keyed by the 4 KB block number | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code (all 1,394 V2 checksums hold) |
| F6 | What reaches flash | the application is still XOR'd with a 56-byte ASCII key the boot loader removes when it loads it: `- ORIGINAL BEHRINGER CODE - COPYRIGHT 2004 - BGER/TZ - ` and a NUL on V2, **the same with 2002 on V1** | reported (V2); code (V1: only that key at that alignment leaves the image's zero runs) |
| F7 | V1 block checksum | the V2 checksum over the 256 data bytes **without its final XOR with `0xBF`**: all 1,282 blocks of 1.4 pass. The [REV2496](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md) update uses the same form | code |
| F8 | V2 application format | a length word (`0x56124`), a checksum word ([F9](#F9)), then a standard **BF53x boot stream**: 1,214 blocks of 10-byte headers (address, count, flags), ending in a FINAL block exactly at the stated length. Its load addresses are the runtime map ([hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md)) | code |
| F9 | Application checksum | taken after the text key of F6 is removed, over the 32-bit words that follow the 8-byte header, as many as the length word covers (rounded up): the sum, modulo 2^32, of each word XOR'd with a running value. That value starts as the letters `REGB` (a little-endian word, `0x42474552`) and is rotated right by one bit before each word. The stored word of both 2.5 and 1.4 agrees with it, and the boot loader refuses an application whose sum is wrong ([L3](#L3)) | code |

## Interesting strings

From the 2.5 application, decoded ([B2](https://wiki.jamtronix.com/deq2496/sources/index.md#B2)), and the V2.2 boot loader ([B5](https://wiki.jamtronix.com/deq2496/sources/index.md#B5)); curated,
not every string. Application addresses are the running ones, the folder's convention: its boot stream loaded
block by block as the Ghidra quick start says ([J1](#J1), [J3](#J3)). Rows marked "boot loader" give offsets in the
boot loader's 16 KB flash image instead. Text is zero-terminated, some of it as `printf` formats.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x6AB18 | credit | \*ORIGINAL BEHRINGER DEQ2496 STUFF\*TZ'02\* | a maker's marker in the application, with the `TZ` initials of the update keys ([F5](#F5), [F6](#F6)); its use was not traced |
| W2 | 0x2C94 (boot loader) | version | DEQ2496V2 BOOTLOADER V2.2 | the boot loader's name, shown in update mode ([K1](#K1)) |
| W3 | 0x30A6, 0x310E (boot loader) | loader | WAITING FOR UPDATE...; FIRMWARE DATA NOT FOUND, PLEASE UPDATE! | update mode, and the start with no good application ([K1](#K1), [L4](#L4)) |
| W4 | 0x30BE (boot loader) | errors | UNSUPPORTED FLASH MEMORY TYPE!, WRITE MAY NOT WORK!, PRESS ANY KEY TO CONTINUE | the flash chip check ([L8](#L8)) |
| W5 | 0x3002 (boot loader) | loader | asiudf8we7634iu jh iduftz87tr3ouz4oaiuzfg oa87 t87zt iu | one of the two 56-byte strings behind the text key: XOR'd with the 56 bytes that follow it, at `0x303A`, it gives the key of [F6](#F6) ([L11](#L11)) |
| W6 | 0x6AAC0 | updater | SYSEX SEQUENCE ERROR, UPDATING BLOCK %i %c, FLASH ERASE FAILED, FLASH WRITE FAILED | the running application's update messages ([U2](#U2), [U5](#U5)) |
| W7 | 0x64D74 | test mode | ADJUST VR1 FOR BEST READABILITY, CHECK ALL BUTTONS/KNOBS, TURN CONTROLS LEFT / RIGHT, ALL HW TESTS PASSED, PRESS OK TO START AUDIO TESTS | the factory test's first steps ([K4](#K4), [menu-map S45](https://wiki.jamtronix.com/deq2496/menu-map/index.md#S45)); CHECK THE LEDS is at `0x61E84` |
| W8 | 0x61D58 | test mode | MIDI I/O, DSP ACCESS, DSP MEMORY, DSP DMA, CLOCK 48k/96k, WORD CLOCK 96k; CLOCK 44.1k/88.2k (`0x64B94`) | the factory test's self-tests ([K4](#K4)) |
| W9 | 0x64BCC | test mode | NO. AUDIOTEST (ALL OUTS), # 1 DIGITAL ZERO NOISE FLOOR … # 4 SINE@1kHz RELAY BYPASS OUT … # 9 PHANTOM POWER -> USE TEST ADAPTER | the audio tests ([K5](#K5)) |
| W10 | 0x64BA8 | test mode | CLEAR ALL PRESETS, ARE YOU SURE? | the question after the audio tests, and of COMPARE + MEMORY ([K5](#K5), [K3](#K3)) |
| W11 | 0x695AC | menu | PASSWORD:, MODULE LOCK (`0x6963C`), ENTER PASSWORD, ENTER NEW PASSWORD, WRONG PASSWORD! | the module lock, on a UTILITY page the manual does not show ([menu-map S22](https://wiki.jamtronix.com/deq2496/menu-map/index.md#S22), [S23](https://wiki.jamtronix.com/deq2496/menu-map/index.md#S23)) |
| W12 | 0x61D3C | errors | STACK FAULT, SYSTEM HALTED!; START TASK #0 FAILED (`0x41540`); FATAL ERROR -> RESET DEVICE! (`0x64E58`); DSP ERROR! CHECK WDCLK SIGNAL (`0x64E78`) | fatal errors; the boot loader has the first two as well |

## Boot sequence

The boot loader copies and decrypts the application, then runs it from `0xFFA0_8000` [reported; code]. The
application reads the front panel once at start and acts on the **exact** set of keys held [code, 2.5 `0xD164`]:

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | UTILITY | the boot loader's update mode (identifies as `DEQ2496V2 BOOTLOADER V2.2`): the LCD shows that name, `WAITING FOR UPDATE...` and a map of the flash's 128 blocks. The boot loader looks at this one key only, whatever else is held | code; measured 28 Dec 2026 |
| K2 | MEMORY | erases the settings (flash `0x7C000`–`0x7DFFF`); presets kept | code; reported |
| K3 | COMPARE + MEMORY | asks to clear all presets; yes rewrites the boot logo to Behringer's own, erases all presets, then the settings | code |
| K4 | GEQ + PEQ + DEQ | **factory test**: LCD contrast trimmer adjustment, LED check, every button and knob, then self-tests (MIDI I/O, DSP access, DSP memory, DSP DMA, the 44.1/88.2 and 48/96 kHz clocks, word clock), then the audio tests. A failed self-test stops there until the power is switched off | code |
| K5 | WIDTH + FBD + DYN | the **audio tests** alone: digital-zero noise floor, 1 kHz level and THD+N, analog mute on the aux output, relay bypass, main and RTA inputs at 96 kHz, both digital inputs, phantom power (with a test adapter). **After the last one it asks whether to clear all presets: A = no, B = yes** | code |
| K6 | PAGE | a **boot-logo editor**: a rectangular brush sized by the data wheels, moved by the eight module keys; A draws, B erases, PAGE as well fills or clears the picture; MEMORY **sends the logo out over MIDI as a ready-to-send `34` file**; hold COMPARE for Behringer's logo; hold MEMORY to save it and exit. The dump: 16 `34` messages (device byte `7F`, the V2 key, valid checksums) for flash block `0x7E000`, the logo first (80 rows of 40 bytes, high bit leftmost) and the text `*ORIGINAL BEHRINGER DEQ2496 STUFF*TZ'02*` after it | code; measured 15 Dec 2026 (editor opened, dump received and decoded) |
| K7 | METER | turns off the front-panel LED level meter until the next power-on | code; the effect inferred from the one flag it clears |

**Settings are saved by themselves** [code]: the panel task runs about every 16 ms and, roughly every 300 passes
(5–6 s, the count restarting at each key press), journals the live settings to flash if any module or the menu has
changed: the next free 512-byte slot of `0x7C000`–`0x7DFFF`, stamped `CC 54` at its end, a 4 KB half erased when
full (2.5 `0xBA1C`). Every edit-buffer request saves too; COMPARE and auto-EQ pause it. At power-on the newest
stamped slot is read back (2.5 `0xB848`). So settings changed over MIDI survive power-off without a preset
[code; measured 15 Dec 2026: settings intact after a power cycle].

**Power cycling in a signal chain** [measured 15 Dec 2026 (a steady 1 kHz tone through the unit)]: switching off leaves a **3 ms
gap** (the signal falls by about 50 dB) while the relays change over to the hard bypass, which then passes the
signal 0.2 dB louder than the processed path; switching on leaves a **2.5 ms gap** as processing takes over again.
No click either way.

**A power cut during that save** can stop all later saving [code; never seen on a unit]: the slot then holds data
but no `CC 54`, so every later save picks it again, can't write over it, and reports nothing. Erasing the settings
(K2) puts it right.

K4 and K5 drive test signals to every output: not something to run with the unit in a signal chain [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | send the update file to the boot loader (hold UTILITY at power-on; it needs no setting), or to the running application with RECEIVE SYSEX on, which also accepts `34` | reported; code |
| U2 | Per 4 KB | the application gathers 16 blocks, erases and writes the 4 KB, shows "UPDATING BLOCK n" and answers `35` with the block number and a status (0 ok, 1 missing block, 2 erase failed, 3 write failed). **From the running application, status 0 doesn't prove that the 4 KB was written**: see U5. The answer to a block really written came 191 to 199 ms after its last message | code; documented (the status values); measured 28 Dec 2026 (the time) |
| U3 | Recovery | Behringer's V2 update files hold no boot-loader block, so a failed update can be redone from the boot loader. Sending the 2.5 file to a unit held in update mode (K1) worked: every block confirmed, a normal start afterwards, settings and presets unchanged. With a half-written application the boot loader should go into update mode without any key ([L4](#L4)) | code; measured 28 Dec 2026 (the file sent again; not after a real failure) |
| U4 | Custom firmware | works: a changed application, packed as F5 to F9 say, was taken by the running 2.5 and started normally. Owners also flash their own boot logos. Check every block number first: see U6 | measured 28 Dec 2026; reported (the logos) |
| U5 | A false OK | if a message of a 4 KB block goes missing, the running application (2.5) doesn't write that block and the LCD shows "SYSEX SEQUENCE ERROR", **yet the answer is still `35` with status 0** (`0x2EA4A`–`0x2EA9E`). A sender that goes by the status alone can leave old and new code mixed in flash and report success. Watch the LCD, and send the file again **before switching off** if the error appeared. After a power cut in that state the boot loader's check ([L3](#L3)) should refuse the mixture and go into update mode | code |
| U6 | **The boot loader is not protected** | the running application (2.5) accepts `34` for any 4 KB block of the 512 KB, **`0x00000`–`0x03FFF` included**, and erases and writes it (`0x2E96E`, `0xB574`). A file with a block number of 0 to 3 would destroy the boot loader, and with it the UTILITY recovery; no update file holds a copy. Refuse those numbers in any tool that sends `34`. **The boot loader doesn't protect itself either** ([L7](#L7)) | code |

## The boot loader

V2.2, read from the flash of one V2 unit (16 KB, [B5](https://wiki.jamtronix.com/deq2496/sources/index.md#B5)). Other units may hold another version. Everything
here is from its code unless marked.

| ID | Item | What it does | Tag |
|---|---|---|---|
| L1 | Where it runs | itself a BF53x boot stream at flash `0x00000` (13,834 bytes used). The processor's boot ROM loads it to SDRAM from `0x408000` and to instruction memory at `0xFFA0_8000`, so it can erase any flash block while it runs | code; inferred (the boot ROM's part) |
| L2 | At power-on | UTILITY held: update mode. Otherwise it checks the application and starts it | code; measured 28 Dec 2026 (both ways) |
| L3 | The check | the length word must not be 0 and must end inside the 512 KB; then the checksum of F9 must match | code |
| L4 | **No good application** | the LCD says `FIRMWARE DATA NOT FOUND, PLEASE UPDATE!` and **update mode starts by itself, with no key held** | code |
| L5 | Messages it takes | two: `01` (identify) and `34`. Device byte `00` or `7F`, model `12` or `7F`. A `34` of any other length than the usual 304 bytes, or with a wrong checksum, is dropped without an answer. One for block number `FF00` is shown as text, and any other from `0800` up is dropped, both without an answer | code; measured 28 Dec 2026 (`01`) |
| L6 | **Its answers are honest** | the `35` sent on a block's last message (number ending in `F`) has status 1 if any of the others is missing (nothing is written), 2 if the erase failed, 3 if a byte doesn't read back; 0 only after the 4 KB has been written and compared. **If that last message is itself lost, no answer comes** and nothing is written; the running application is the same in this. The running application differs: U5 | code |
| L7 | **It doesn't protect itself** | it accepts blocks `0x00` to `0x7F`, the whole 512 KB, its own four included | code |
| L8 | The flash chip | at every power-on, before anything else, it asks for the chip's ID and knows only SST's 39SF040 (`BF`, `B7`). For any other: `UNSUPPORTED FLASH MEMORY TYPE!`, `WRITE MAY NOT WORK!`, and any key goes on | code |
| L9 | The block map | 4 rows of 32 on the LCD, one mark for each 4 KB; a written block becomes a filled square | code; measured 28 Dec 2026 |
| L10 | Leaving | only by switching off. It doesn't start the application after an update | code |
| L11 | The text key of F6 | not stored as text: it is the XOR of two 56-byte strings in the boot loader | code |

## An unofficial firmware: deqonstruct0r

[deqonstruct0r](https://deqonstruct0r.jamtronix.com) ([source](https://github.com/jonnosan/deqonstruct0r)), by the author of these pages, is a web page for the V2 hardware. It shows
the screen and meters of a unit with Behringer's 2.5, and puts an addition to that firmware on, 2.5-M8. That is a **patch for the owner's own copy of Behringer's file,
never an image**: the page makes the firmware in the browser and sends it with `34`.

| ID | What | Tag |
|---|---|---|
| D1 | meters for mastering: loudness (LUFS), true peak, correlation, average spectrum, on the page and on METER page 4 | measured 29 Dec 2026 (loudness, true peak); code (the others) |
| D2 | a true-peak limiter and a filter that keeps the bass from the compressor's detector (METER page 5), new code for DSP B and DSP A | measured 30 Dec 2026 |
| D3 | the equalizers on middle and sides in place of left and right (METER page 6) | measured 30 Dec 2026 |
| D4 | it answers SysEx that reads memory, writes RAM, calls routines, presses keys and turns wheels ([messages](https://github.com/jonnosan/deqonstruct0r/blob/main/firmware/monitor.S)); the stock firmware has nothing like it | measured 31 Dec 2026 |
| D5 | it can start the unit again by SysEx; with Behringer's 2.5 an update needs the power switch | measured 31 Dec 2026 |
| D6 | its `34` refuses the blocks of the boot loader ([U6](#U6)) | code |
| D7 | from 2.5 to 2.5-M8 in six minutes, and back to 2.5 in 33 seconds, over MIDI; the presets and the boot loader were the same afterwards | measured 31 Dec 2026 |
| D8 | with everything new switched off, as at first, the sound path is Behringer's; the page has a demo unit that needs no hardware | code |

Tried on one unit, from a Mac.

## Ghidra quick start

For your own session on your own copy of the 2.5 update ([B1](https://wiki.jamtronix.com/deq2496/sources/index.md#B1)). The labels are in
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/deq2496/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Item | What to do | Tag |
|---|---|---|---|
| J1 | Image | undo the layers of F5 and F6 to get the decoded application ([B2](https://wiki.jamtronix.com/deq2496/sources/index.md#B2)): two header words, then the boot stream (F8). Walk its 10-byte block headers (address, count, flags) and put each block's data at its address, zero-fill blocks as zeros | code |
| J2 | Language | the Blackfin module [sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin) (not built in), little-endian, 32-bit; raw binary loader | code |
| J3 | Memory blocks | SDRAM `0x0000`–`0x6BFFF` (loaded from `0x8000`), L1 instruction `0xFFA08000` (`0x212` bytes); then uninitialised: the rest of SDRAM, L1 data `0xFF800000`–`0xFF807FFF`, scratchpad `0xFFB00000`, the external banks from `0x20000000`, the registers from `0xFFC00000` ([M1](https://wiki.jamtronix.com/deq2496/hardware/index.md#M1)–[M11](https://wiki.jamtronix.com/deq2496/hardware/index.md#M11)) | code |
| J4 | Entry points | `0xFFA08000` (the start) and `0xFFA08160` (the audio interrupt, reached only through its vector). Import the labels first, then seed at the `LINK` words (`00 E8`) from `0x8000` up that lie in no function yet: in some functions `LINK` is not the first instruction | code |
| J5 | Where to start | the SysEx dispatcher `0x2EC56`, the writer of one value `0x2D41E`, the main loop `0x8834`, the power-on keys `0xD164`, the scheduler `0xB0CC` to `0xB40A`, the DSP loader `0xA180` | code |
| J6 | Traps | the two SHARC programs lie in the data as blobs ([P1](https://wiki.jamtronix.com/deq2496/hardware/index.md#P1), [P2](https://wiki.jamtronix.com/deq2496/hardware/index.md#P2)) and are another instruction set; the flash is on a 16-bit bus, one byte to a word, so the CPU sees flash offset `n` at `0x20000000 + 2n`; the boot loader uses the same entry address, so give it a program of its own | code |

## Open questions

- Whether older V2 units hold another boot loader than V2.2.
- Update mode after a really failed update (L4 is from the code).
