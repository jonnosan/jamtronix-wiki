# Roland U-220 and U-110: boot and firmware

## Firmware images

| ID | Version | Unit | Chip | Tag |
|---|---|---|---|---|
| V1 | 1.00, 1.01, 1.02 (1.02 dated 16 Feb 1990) | U-220 | IC8, 128 KB: 1.01 on an HN27C101 EPROM, 1.02 on an LH530847 mask ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp), [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| V2 | 2.00, 2.03 | U-110 | IC9, 64 KB; 2.03 seen as an LH531467 mask ROM on a footprint marked 27C512 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp), [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/SYSTEM-DESIGN.md)) |
| V3 | 1.03, 3.03 | U-20 keyboard (sibling) | 128 KB (M5M27C100P for 1.03) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |

Each image holds one factory patch and the tables that descramble cards; the U-220's factory patches came on a card and
come back by SysEx (reported: [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)).
The U-110's program EPROM also holds its factory patch set in its top 8 KB (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | U-220: reset at `0x2100`, start-up at `0x25BC`; tests the data-card window with patterns; reads both card slots' headers | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| B2 | U-110: reset at `0x2080` | reported |
| B3 | either unit rereads a card when its detect line changes, while running | reported |

### Power-on keys and test modes

As [llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html) gives them (reported); it takes the U-220's initialise steps (K3) from Roland's service notes:

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | U-110: DEC + INC held at power-on | test mode; shows the ROM version; DEC + INC together step through the tests (battery check the fourth) | not stated for the U-110 | reported |
| K2 | U-220: JUMP + VALUE ▲ for ROM Play mode, then MARK + JUMP + ENTER | test mode; shows the ROM version; MARK + JUMP + EXIT leaves | test mode does a soft reset | reported |
| K3 | U-220 test mode: MARK + PART ◀◀ to 11, Memory Initialize, ENTER, VALUE ▲ | clears memory | yes | reported |
| K4 | U-110: PART + EDIT held at power-on | reloads the factory sounds | yes | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/roland-u-110-initializing-restoring-factory-settings/)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | a chip change: no loader or update file is documented | inferred |
| U2 | a custom build goes in the same socket; the emulators ([Ostrich 220](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-220), [U220-Emulator](https://github.com/rjburrows/U220-Emulator), [U110-Emulator](https://github.com/rjburrows/U110-Emulator)) run a stock image unmodified and are the place to try one | inferred |
| U3 | back up with a bulk dump first; on the U-220 the factory patches exist only as SysEx once memory is cleared | reported ([llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between the versions |
| Q2 | Whether IC8 and IC9 are socketed on every board |
| Q3 | The full list of test-mode items on each unit |
