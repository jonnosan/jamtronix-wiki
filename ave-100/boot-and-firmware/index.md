# AVE-100: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| F1 | Updates come inside Audota's updater (macOS and Windows), a Mooer program (Qt, hidapi, libusb). The firmware is a file `AVE_100.mr` in the application bundle | code |
| F2 | **The `.mr` container**: a 0x80-byte header (`Mooer_TAG`, then a model name, here Mooer's `GE200Pro`; the byte at 0x2F is the number of sections, 1), then a 0x200-byte section header per section (`Mooer_TAG` again, total length at +0x0D, data length at +0x11, a type byte at +0x15 and a word at +0x1B sent to the loader), the data at 0x280 | code (updater) |
| F3 | The data is the application image, loaded at 0x60010000: a Cortex-M vector table, NXP start-up code, then an ARM-compiler scatter-load table at 0x60010614 that copies the code to ITCM, decompresses the DTCM data and zeroes the rest | code |
| F4 | **No checksum or signature**: the header holds names, lengths, a type and an address only; the updater checks only the `Mooer_TAG` text; the application never reads its own flash except to copy its vector table. A file with one byte changed installed like the stock one | code; measured 24 Dec 2026 |
| F5 | The image carries "Copyright 2016 Mooer Audio Corporation" and CmBacktrace fault reporting | code |

## Interesting strings

From the V1.2.0 application image ([B3](https://wiki.jamtronix.com/ave-100/sources/index.md#B3)); curated, not every string. Addresses are where the text
sits in flash, the image at `0x60010000` ([J2](#J2)), not the ITCM address the code runs from ([J6](#J6)). The
image holds little text: the panel has no display, and the initialised data is compressed ([J3](#J3)), so text kept
there reads only in pieces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x60034A19 | credit | Copyright 2016 Mooer Audio Corporation. All …s reserved | the copyright line ([F5](#F5)), inside the compressed data, so broken by the compression |
| W2 | 0x6002BF94, 0x6002F62C | status | test task, main task, audio task, scan task, Timer10ms; start task | the RTOS task names ([B1](#B1)); the test task is the test mode's ([B3](#B3)) |
| W3 | 0x600318AC | status | Tmr Svc | the name FreeRTOS gives its timer task, so the RTOS is very probably FreeRTOS (inferred) |
| W4 | 0x60033F99 | version | Firmware name: %s, hardware version: %s, software version: %s | the header of a fault report ([F5](#F5)); the values are filled at run time and were not found as plain text |
| W5 | 0x6002808C | debug | Fault on thread %s, Fault on interrupt or bare metal(no OS) environment, Hard fault is caused by failed vector fetch | CmBacktrace's fault report ([F5](#F5)); it very probably goes to the TX pin of the debug header ([hardware C4](https://wiki.jamtronix.com/ave-100/hardware/index.md#C4)) (inferred) |
| W6 | 0x6002B1AC | debug | Show more call stack info by run: addr2line -e %s%s -a -f %s | CmBacktrace's advice to a developer reading the report |
| W7 | 0x60033A62 | debug | (%s) has assert failed at %s. | an assertion message |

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

## Ghidra quick start

For your own session on your own copy of V1.2.0 ([B3](https://wiki.jamtronix.com/ave-100/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ave-100/ghidra-labels.csv) (8 routines and memory regions), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Most code runs from ITCM, so its labels
are ITCM addresses; create the J3 blocks first.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 466,432-byte application ([B3](https://wiki.jamtronix.com/ave-100/sources/index.md#firmware-builds-read)): `AVE_100.mr` V1.2.0 ([B2](https://wiki.jamtronix.com/ave-100/sources/index.md#firmware-builds-read)) from file offset 0x280, past the 0x80-byte container header and one 0x200-byte section header ([F2](#F2)). The boot loader is not in it | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Thumb-2; an i.MX RT1050-class Cortex-M7), raw binary loader, base `0x60010000` | code |
| J3 | Memory blocks | the image at `0x60010000`. ITCM `0x400`, length `0x23A28`: a byte copy of the image from `0x60010670` (stored uncompressed). DTCM `0x20000000`: initialised data, `0x2800` bytes, LZ-compressed in the image at `0x60034800` (decompress it yourself, or leave the block uninitialised), then zeroed RAM to `0x20040000`. SDRAM `0x80000000`: float tables from `0x60035800` (`0x13C5C` bytes), then about 26 MB zeroed. Flash above the image (settings, pad calibration) as an uninitialised block from `0x60100000` ([hardware.md](https://wiki.jamtronix.com/ave-100/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the Cortex-M vector table at `0x60010000`: reset `0x600104D1` (Thumb), NXP start-up code; the scatter-load table at `0x60010614` (rows: load address, run address, length, handler: copy `0x60010498`, LZ decompress `0x6001043C`, zero `0x600104B4`); then the RTOS tasks, the start task at `0x1BB90` | code |
| J5 | Where to start | the start task `0x1BB90` and its start-up panel handler `0x1AAB0` (test mode, `0x1BD60`); the panel events `0x1E478`; the USB device callback `0x12528`; the SAI1 audio interrupt `0xE808` and the audio callback `0x153C8`; the pitch snapper `0x98B0` and its scale table `0x200021B0`; the flash routines `0x1A120` (read), `0x19E20` and `0x19D90` (erase), `0x1A1A0` (write) | code |
| J6 | Traps | the code is linked to run in ITCM, not where it sits in flash: read in place at `0x60010670`, its absolute addresses point into ITCM; the flash routines take an offset into the flash (`0x111000`), not its mapped address (`0x60111000`); the DTCM data is compressed, so the USB descriptors and the scale table are unreadable until it is unpacked | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the record at 0x60121000 holds |
| Q2 | Whether the chip is read-protected, and whether the debug header can recover a damaged loader |
