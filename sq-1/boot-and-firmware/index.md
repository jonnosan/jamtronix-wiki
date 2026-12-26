# Korg SQ-1: boot and firmware

## Firmware images

None published. Korg's SQ-1 download page lists the owner's manual, the MIDI implementation, the chart, the FAQ and
a Windows USB-MIDI driver, and no updater (checked 22 Dec 2026) (documented). The "System Updater 1.01"
(10 Mar 2016) on the page of the *MS-20M Kit + SQ-1* bundle is for the MS-20M module: its page says so, and its image
header names the MS-20 kit ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) opened it)
(documented; reported). A unit's version can be read over USB with the Identity Request
([midi-documented.md](https://wiki.jamtronix.com/sq-1/midi-documented/index.md), T5) (documented). One unit reports 1.03 (measured 24 Dec 2026).

## Boot sequence

| ID | At power-on | Result | Tag |
|---|---|---|---|
| B1 | power button | normal start; settings from the last save | documented |
| B2 | START/STOP held, then power | global settings ([menu-map.md](https://wiki.jamtronix.com/sq-1/menu-map/index.md), `global`); the power button saves them and restarts | documented |
| B3 | anything else | no other combination is documented or reported | inferred |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | The manual names the USB port as the way the operating system is updated | documented |
| U2 | How an update is started on the unit is not documented, and no update was ever released to show it | documented; inferred |
| U3 | The firmware is in the FM3's on-chip flash. Two hardware routes reach it, both with the case open: the **SWD** debug port (perhaps the 6-pad header) and the chip's **serial boot ROM**, chosen by mode pins at reset (MD0 high, MD1 low; on parts that have it, P60 low for UART) | inferred (the board); documented (the FM3 family, [Infineon AN204877](https://www.infineon.com/assets/row/public/documents/30/42/infineon-an204877-fm3-mb9bfxxx-series-hardware-set-up-applicationnotes-en.pdf)) |
| U4 | FM3 parts have a **flash security** setting. With it on, SWD access is refused and the way out is a chip erase through the boot ROM, which destroys the firmware ([Infineon developer forum](https://community.infineon.com/t5/Legacy-microcontrollers/Unlocking-flash-after-security-is-enabled/td-p/239518)) | reported |
| U5 | Korg's volca fm, on an FM4 part of the same vendor and period, was read out whole over a J-Link, so Korg left security off on that model ([Emil's Projects](https://uglyduck.vajn.icu/ep/archive/2018/01/)). Whether the SQ-1 is the same is unknown | reported; inferred |
| U6 | With no published image, a failed write has no official way back to stock firmware | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which FM3 part is it, and is the 6-pad header SWD? |
| Q2 | Is flash security set? (A read-only SWD connection answers this without writing anything.) |
| Q3 | Is there an update mode reachable from the panel, and what protocol does it speak over USB? |
