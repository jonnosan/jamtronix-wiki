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
| F8 | V2 application format | a length word (`0x56124`), a checksum word, then a standard **BF53x boot stream**: 1,214 blocks of 10-byte headers (address, count, flags), ending in a FINAL block exactly at the stated length. Its load addresses are the runtime map ([hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md)) | code |

## Boot sequence

The boot loader copies and decrypts the application, then runs it from `0xFFA0_8000` [reported; code]. The
application reads the front panel once at start and acts on the **exact** set of keys held [code, 2.5 `0xD164`]:

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | UTILITY | the boot loader's update mode (identifies as `DEQ2496V2 BOOTLOAD`) | reported |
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

K4 and K5 drive test signals to every output: not something to run with the unit in a signal chain [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | send the update file with RECEIVE SYSEX on, from the boot loader (hold UTILITY at power-on) or from the running application, which also accepts `34` | reported; code |
| U2 | Per 4 KB | the application gathers 16 blocks, erases and writes the 4 KB, shows "UPDATING BLOCK n" and answers `35` with the block number and a status (0 ok, 1 missing block, 2 erase failed, 3 write failed). **Status 0 doesn't prove that the 4 KB was written**: see U5 | code; documented (the status values) |
| U3 | Recovery | Behringer's V2 update files hold no boot-loader block, so a failed update can be redone from the boot loader | code (what the 2.5 file holds); reported (the recovery) |
| U4 | Custom firmware | feasible in principle: the format is fully known for V2, and owners already flash their own boot logos. Check every block number first: see U6 | inferred; reported |
| U5 | A false OK | if a message of a 4 KB block goes missing, the running application (2.5) doesn't write that block and the LCD shows "SYSEX SEQUENCE ERROR", **yet the answer is still `35` with status 0** (`0x2EA4A`–`0x2EA9E`). A sender that goes by the status alone can leave old and new code mixed in flash and report success. Watch the LCD, and send the file again **before switching off** if the error appeared | code |
| U6 | **The boot loader is not protected** | the running application (2.5) accepts `34` for any 4 KB block of the 512 KB, **`0x00000`–`0x03FFF` included**, and erases and writes it (`0x2E96E`, `0xB574`). A file with a block number of 0 to 3 would destroy the boot loader, and with it the UTILITY recovery; no update file holds a copy. Refuse those numbers in any tool that sends `34` | code |

## Open questions

- The boot loader itself (not in any update file).
