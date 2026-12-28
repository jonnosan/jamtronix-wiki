# Waldorf Microwave: undocumented MIDI

## Summary

For the Microwave II/XT/XTk, from a read of OS 2.33: an undocumented SysEx message opens the **Frontpanel Test**, and
the update file's packet format is decoded ([boot-and-firmware.md](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#update-file-format-microwave-ii)).
The remote panel itself is not undocumented: the button and encoder message and the display dump are in Waldorf's own
document, and the 2.33 code has handlers for both
([midi-documented.md](https://wiki.jamtronix.com/microwave/midi-documented/index.md#where-the-unit-differs-from-the-documents)). Nor is the sound load with the
Microwave I's header: it is the Microwave I's documented sound dump, which the II converts on arrival
([D9](https://wiki.jamtronix.com/microwave/midi-documented/index.md#D9)). Nothing here was tried on a unit. The Microwave I's EPROMs were not read.

## Hunts

| ID | What was looked for | Result | Tag |
|---|---|---|---|
| H1 | Factory or test mode | **present** on the II: the Frontpanel Test (button, LED, keyboard, DSP RAM, main and sub output, analogue input tests), opened by a key held at boot ([K2](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#K2)) or by SysEx ([X2](#X2)); a second boot-time diagnostic ([K3](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#K3)). The Microwave I's service mode is documented ([K1](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#K1)) | code (II); documented (I) |
| H2 | Remote panel: screen read and button inject | **present and documented** on the II: the display request `05` returns the whole 2 × 40 LCD and the LEDs, and the remote message `26` presses any button, the power button included, or turns any encoder ([R1](https://wiki.jamtronix.com/microwave/midi-documented/index.md#R1)–[R3](https://wiki.jamtronix.com/microwave/midi-documented/index.md#R3)); both are in 2.33's SysEx dispatcher. The I takes button presses but has no display read ([W16](https://wiki.jamtronix.com/microwave/midi-documented/index.md#W16)) | documented; code (II handlers) |
| H3 | Anything else undocumented | on the II: the Frontpanel Test entry [X2](#X2), the XOR encoding of the DSP program ([B4](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#B4)) and the RAM loader at the head of the update file ([F4](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#F4)). Not looked for on the I | code |

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | the Microwave II update file | SysEx in a MIDI file that carries a RAM loader and the 68331 OS; its packets and their 5-to-4 byte encoding are laid out in [boot-and-firmware.md](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#update-file-format-microwave-ii) | code |
| X2 | `F0 3E 0E dd 18 04 F7` | an information dump (operation `18`) of type `04`, which Waldorf does not document, with no checksum byte; its handler, at 0x11706A, opens the Frontpanel Test ([K2](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#K2)) | code |

## How it was found

Waldorf's 2.33 update file was decoded to the OS image ([boot-and-firmware.md](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#update-file-format-microwave-ii)) and the 68331 code read off line: the SysEx dispatcher at 0x1161A4 and its type jump table at 0x116232 give every class and operation the OS accepts, and the boot and key-scan code gives the test entries. The image's decoding was checked against the SHA-256 that [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) publishes. No unit was tried.

## Practical notes

- X2 starts a hardware test mode; read [Take care](https://wiki.jamtronix.com/microwave/menu-map/index.md#take-care) first. How the test is left is not known from the read.
- The display dump ([R1](https://wiki.jamtronix.com/microwave/midi-documented/index.md#R1), [R3](https://wiki.jamtronix.com/microwave/midi-documented/index.md#R3)) is the way to see from a script what the unit shows, including after X2 (untried).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the OS checks a whole-image checksum or signature on an update, beyond each packet's checksum |
| Q2 | Whether the Microwave I answers any SysEx beyond Waldorf's list (a version, memory or test message) |
| Q3 | Whether the Microwave II's remote control (R2) reaches every page, and how it behaves with the power button |
| Q4 | Whether the Microwave I answers a Universal Identity Request |
| Q5 | On a unit: what X2 shows, the order of its test pages, how it is left, and whether any test writes to the flash |
