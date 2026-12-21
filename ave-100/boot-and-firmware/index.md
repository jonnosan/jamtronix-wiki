# AVE-100: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| F1 | Updates come inside Audota's updater (macOS and Windows), a Mooer program (Qt, hidapi, libusb). The firmware is a file `AVE_100.mr` in the application bundle | code |
| F2 | **The `.mr` container**: a 0x80-byte header (`Mooer_TAG`, then a model name, here Mooer's `GE200Pro`; the byte at 0x2F is the number of sections, 1), then a 0x200-byte section header per section (`Mooer_TAG` again, total length at +0x0D, data length at +0x11, a type byte at +0x15 and a word at +0x1B sent to the loader), the data at 0x280 | code (updater) |
| F3 | The data is the application image, loaded at 0x60010000: a Cortex-M vector table, NXP start-up code, then an ARM-compiler scatter-load table at 0x60010614 that copies the code to ITCM, decompresses the DTCM data and zeroes the rest | code |
| F4 | **No checksum or signature**: the header holds names, lengths, a type and an address only; the updater checks only the `Mooer_TAG` text; the application never reads its own flash except to copy its vector table | code |
| F5 | The image carries "Copyright 2016 Mooer Audio Corporation" and CmBacktrace fault reporting | code |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| B1 | The boot loader (0x60000000, not in the update file) starts the application at 0x60010000, which copies its code to ITCM and starts an RTOS with the tasks `start`, `main`, `audio`, `scan` and `test` | code; inferred (the loader) |
| B2 | For the first 500 ms the `start` task scans the panel and checks for held buttons (0x1AAB0) | code |
| B3 | **C + B held at power-on: test mode** (`test task`, 0x1BD60). Not in the manual. It lights all 28 RGB LEDs in one colour, stepping red, green, blue on each button press or switch change; any knob or pad sets the brightness. Audio passes straight through, unprocessed. Power off to leave | code |
| B4 | **Test mode rewrites the pad calibration**: it tracks the highest reading of each of the two pressure pads and, about 2 s after the last new maximum, saves that minus 100 to flash 0x111000. It should do so even when the pads aren't touched, saving a resting value; so in test mode, press both pads firmly, then wait over 2 s | code |
| B5 | At a normal start those two values are the pads' full-press thresholds; blank or out-of-range values fall back to 3500 of 4095. A pad past its threshold at power-on toggles the pads between latching and momentary (the documented combination) | code; documented (the combination) |
| B6 | The application has no other power-on combination. The update mode's combination (Anti-Feedback + Recorder) belongs to the boot loader | code; documented (the combination) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Hold Anti-Feedback and Recorder while powering on: update mode, red LED flashing | documented |
| U2 | In update mode the unit is a USB HID device, 0x34DB:F000 (from the updater's configuration) | code (updater) |
| U3 | Messages are Mooer frames: `AA 55`, a 16-bit little-endian length, a command, the payload, then a CRC-16 (table-driven, inverted, sent big-endian) that the updater computes for each message | code (updater) |
| U4 | The data goes in 512-byte packets with their address; the update ends with a 9-byte record per section (a byte and two 32-bit words from the section header) | code (updater) |
| U5 | The boot loader is not overwritten by an update, so update mode should stay reachable after a failed one | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the boot loader check the image it receives in any way of its own? |
| Q2 | The exact CPU part and its clock |
