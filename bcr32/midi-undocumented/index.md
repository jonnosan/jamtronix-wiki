# Behringer BCR32: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** The official firmware has not been read: no image of it was found. The maker's open-source demo
application ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)) was read in full, and
it answers nothing beyond the three documented hand-over commands
([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#U6)) (code, demo `App/sysex.c`). What is known about where something
could hide:

| ID | Point | Tag |
|---|---|---|
| X1 | The release notes name a **ZAQ host protocol** with at least commands `0x44`, `0x45` (per-step read and write), `0x47` (settings) and `0x7B` (boot loader version), and a SysEx dump built from typed blocks (`0x0F`, block type `05`). Nothing specifies them, so the rest of the command set, its frame and its replies are unpublished | documented (the numbers, D2); inferred (more commands exist) |
| X2 | The Control Tribe app edits "many functions" of the unit and installs firmware (D1 p.23), so it talks to the unit over USB in some protocol; capturing its traffic is the direct way to see the host protocol | documented (the app's role); inferred |
| X3 | The maker's demo firmware documents a mode query, a version query and a start-boot-loader command (`74`, `00`, `77` after `F0 00 20 32 7F 64`). Whether the official firmware answers them is not documented | documented (demo firmware, [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)); inferred (official firmware) |
| X4 | The unit enumerates as two USB-MIDI ports, `BCR-32 CTRL` and `BCR-32 ZAQ`. The manual never says which messages go to which port | documented (the ports, D3); inferred |
| X5 | Display text and LED-ring feedback from incoming messages are not documented, though the hardware can show both (a 128 × 32 display, 15 LEDs per ring) | documented (not stated); inferred |
| X6 | **Service or test mode:** none is documented. The demo carries flash self-tests (external NOR sector 127, internal sector 5) that run at each power-up, and the only other special state is the boot loader. A factory test, if there is one, would be in the closed official application or the boot loader | documented (demo README); code (demo `App/flash_test.c`, `App/iflash_test.c`); inferred |
| X7 | **Remote panel:** nothing in the documented protocol reads the display or presses a key; the hand-over commands are its whole surface | documented (update protocol); code (demo `App/sysex.c`) |

## Messages

None.

## How it was found

The maker's manual and release notes were read, and its open-source repository: the firmware-update protocol and MCU
interface documents, and every C source of the demo application. The official application could not be read: no
image of it was found as a file. No unit has been probed.

## Open questions

| ID | Question |
|---|---|
| Q1 | What are the frame, direction and replies of the host protocol commands `0x44`, `0x45`, `0x47`, `0x7B`, and which other commands does the official firmware accept? |
| Q2 | Which USB port carries which messages, and does DIN MIDI accept the host protocol? |
| Q3 | Can a host write text to the display or set the LED rings on the official firmware? |
| Q4 | Does the official firmware answer the demo firmware's `74`, `00` and `77` commands? |
| Q5 | What does a device ID above 127 look like in a SysEx header that carries 7-bit bytes? |
