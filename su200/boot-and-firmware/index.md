# Yamaha SU200: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| W1 | Where the firmware lives | the on-chip flash of the CPU, a Hitachi HD64F2357F20 (H8S/2357 F-ZTAT). The board has no other program memory: its two other memories are a 1 MB data flash and a 2 MB DRAM ([hardware.md](https://wiki.jamtronix.com/su200/hardware/index.md)) | measured 20 Dec 2026 (the chips); inferred (that the code is in the CPU) |
| W2 | Builds | no version is shown anywhere in the owner's manual, and we found no update, release note or image published by Yamaha or by owners | inferred (searched 20 Dec 2026) |
| W3 | Image format | not known: no image read | — |

The Yamaha label on the CPU (`XY095E`) and on the data flash (`XY321C0`) are Yamaha's numbers for a chip it
programmed at the factory (inferred, from Yamaha's practice of labelling programmed parts).

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Power on | the display shows `YAMAHA SU200`, then Pad-Play mode | documented |
| B2 | Data check | if the stored samples are found damaged (for example after power was cut during a write), the unit shows `Illgal Data!` and tries to repair them | documented |
| B3 | Memory initialise | the three BANK buttons (A, B, C) held at power-on: the display shows `Init`, then Pad-Play mode. This erases the internal memory back to its initial state | documented (a diagram only in the manual); inferred (what it erases) |

No other power-on key combination, test mode or version display is documented, and none was tried.

## Firmware update

**There is no update path for owners.**

| ID | Route | Why not | Tag |
|---|---|---|---|
| U1 | MIDI | the unit transmits nothing and ignores SysEx (the chart marks both ✕), so there is no carrier for an update and no reply channel | documented |
| U2 | SmartMedia | the card functions are volume save and load, WAV export and import, delete and format; no system or update file is listed | documented |
| U3 | The CPU's own updater | an H8S F-ZTAT chip rewrites its flash either from code already in its firmware (user program mode) or from its built-in serial **boot mode**, selected by mode pins at reset. Nothing in the documents suggests the firmware carries an updater | inferred |
| U4 | Boot mode | needs the mode pins set and a two-way serial link to one of the CPU's serial ports. On Hitachi's F-ZTAT parts the boot program **erases the whole flash before it accepts a new program**, so it can rewrite the firmware but never read it out. Yamaha could have used it at the factory or in service | inferred (documented for Hitachi's other F-ZTAT parts, e.g. the [H8/3039 series hardware manual](https://manualslib.com/manual/3371033/Hitachi-F-Ztat-H8-3039-Series.html?page=464); the H8S/2357 manual was not read) |
| U5 | Reading the firmware | only through Hitachi's programmer (writer) mode, which needs the chip off the board in an adaptor. The board has no unpopulated header that looks like a programming port on either side | inferred; measured 20 Dec 2026 (no header seen) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware contain a user-program-mode updater, reached by some key combination or card file? Only a firmware read would say |
| Q2 | Which serial port of the CPU carries MIDI IN, and are the mode pins and the boot-mode port brought out to test points? |
| Q3 | What exactly does the BANK A+B+C initialise erase: the samples, the settings, or both? |
