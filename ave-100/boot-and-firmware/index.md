# AVE-100: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| F1 | Updates come inside Audota's updater (macOS and Windows), a Mooer program (Qt, hidapi, libusb). The firmware is a file `AVE_100.mr` in the application bundle | code |
| F2 | **The `.mr` container**: a 0x80-byte header (`Mooer_TAG`, then a model name, here Mooer's `GE200Pro`; the byte at 0x2F is the number of sections, 1), then a 0x200-byte section header per section (`Mooer_TAG` again, total length at +0x0D, data length at +0x11, a type byte at +0x15 and a word at +0x1B sent to the loader), the data at 0x280 | code (updater) |
| F3 | The data is the application image, loaded at 0x60010000: a Cortex-M vector table, NXP start-up code, then an ARM-compiler scatter-load table at 0x60010614 that copies the code to ITCM, decompresses the DTCM data and zeroes the rest | code |
| F4 | **No checksum or signature**: the header holds names, lengths, a type and an address only; the updater checks only the `Mooer_TAG` text; the application never reads its own flash except to copy its vector table. A file with one byte changed installed like the stock one | code; measured 24 Dec 2026 |
| F5 | The image carries "Copyright 2016 Mooer Audio Corporation" and CmBacktrace fault reporting | code |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| B1 | The boot loader (0x60000000, not in the update file) starts the application at 0x60010000, which copies its code to ITCM and starts an RTOS with the tasks `start`, `main`, `audio`, `scan` and `test`. USB starts before the button check | code |
| B2 | For the first 500 ms the `start` task scans the panel and checks for held buttons (0x1AAB0) | code |
| B3 | **C + B held at power-on: test mode** (`test task`, 0x1BD60). Not in the manual. It lights all 28 RGB LEDs in one colour, stepping red, green, blue on each button press or switch change; any knob or pad sets the brightness. Audio passes straight through, unprocessed. Power off to leave | code |
| B4 | **Test mode rewrites the pad calibration**: it tracks the highest reading of each of the two pressure pads and, about 2 s after the last new maximum, saves that minus 100 to flash 0x111000. It should do so even when the pads aren't touched, saving a resting value; so in test mode, press both pads firmly, then wait over 2 s | code |
| B5 | At a normal start those two values are the pads' full-press thresholds; blank or out-of-range values fall back to 3500 of 4095. A pad past its threshold at power-on toggles the pads between latching and momentary (the documented combination) | code; documented (the combination) |
| B6 | The application has no other power-on combination. The update mode's combination (Anti-Feedback + Recorder) belongs to the boot loader | code; documented (the combination) |
| B7 | The loader tests the keys itself before it starts the application, so update mode can be entered whatever the application does. It also stays in update mode if the application's first word (stack pointer) is implausible or the record at 0x60121000 fails its check. **It checks nothing else of the application**: a half-written image with a plausible first word is started | code (loader); key loop run in an emulator, 24 Dec 2026 |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Hold Anti-Feedback and Recorder while powering on: update mode, both buttons' red lights flashing. The unit has a power switch on the back | documented; measured 24 Dec 2026 |
| U2 | In update mode the unit is a USB HID device, 0x34DB:F000 ("Mooer Corporation" / "Bootloader"), with a 64-byte and a 1024-byte channel (usage page 1, usage 0, no report IDs). The 64-byte one answers; the 1024-byte one stayed silent in one try | code (updater); measured 24 Dec 2026 |
| U3 | Each 64-byte report is a count (1 to 63) then that many bytes of the stream. Messages are Mooer frames: `AA 55`, a 16-bit little-endian payload length, the payload (command first), then CRC-16 (polynomial 0x1021, start 0, inverted, over length and payload, sent big-endian) | code (updater); measured 24 Dec 2026 |
| U4 | The order is: wake-up `00 00 00 00 FF FF`; version request `AA 55 02 00 00 00 12 97`; start (command 02, carrying the section's 9-byte record: a byte and two 32-bit words from the section header); the 512-byte blocks (command 04, a little-endian block number from 0x00800080); finish `AA 55 02 00 FF 00 11 68`, after which the unit restarts. The stock V1.2.0 start is `AA 55 0A 00 02 00 80 00 80 00 00 1E 07 00 D4 63` | code (updater); measured 24 Dec 2026 |
| U5 | The boot loader is not overwritten by an update. An install cut off by switching off part-way through the blocks was recovered by entering update mode and installing again (tried once; a cut during the erase is untried) | measured 24 Dec 2026 |
| U6 | The version answer holds the name (`AVE-100`), three 7-byte version fields and a mode, `A` or `B` (`B` = update mode). All three fields read `B1.0.0`, probably the loader's own: it does not tell the installed application's version | measured 24 Dec 2026; inferred |
| U7 | Start is answered `AA 55 02 00 03 01 57 E5` after about 2 s, each block `AA 55 02 00 05 01 FD 43`. A block answer carries no block number, so send one at a time. Audota's updater never resends or resumes | measured 24 Dec 2026; code (updater) |
| U8 | The loader erases `(length >> 16) + 1` blocks of 64 KB from 0x60010000, with no limit check. A 4 KB longer image was accepted; 57,856 bytes more than stock fit in the stock erase. Keep below 0x100000 (settings) | code (loader); measured 24 Dec 2026 |
| U9 | **A wrong sender can overwrite the loader itself**: any block address from 0x200 up is taken, and the address wraps. There is no recovery over USB from that | code (loader) |
| U10 | The stock protocol works from a web page (WebHID in Chrome on Windows): stock and patched images have been installed that way, at [ave100.jamtronix.com](https://ave100.jamtronix.com) | measured 24 Dec 2026 |
| U11 | Audota's Mac updater can't find HID devices on macOS 26.7.3, so it should not find the unit there; its Windows updater installs stock V1.2.0 | measured 24 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the record at 0x60121000 holds |
| Q2 | Whether the chip is read-protected, and whether the debug header can recover a damaged loader |
