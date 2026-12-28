# Roland D-110: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 32 KB | IC19, a µPD27C256 EPROM (some units an M5M27C256K) in a socket on the main board; the version string is at `2206` | 1.01 to 1.07 (service notes), 1.10 | documented (part, versions to 1.07); 1.10 and the string reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)); socket reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| V2 | Tone ROM, 128 KB | IC15, LH5310 mask ROM: preset timbres, the PCM wave table and names, demo data; the CPU reads it as data through the bank window, and the Rosetta project also runs code from a reflashed copy | LH5310-97, then LH5310-DJ from serial 927900 | documented (parts, change); contents reported ([yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom)) |
| V3 | PCM wave ROMs | IC7 and IC8, 512 KB mask ROMs each, read by the LA32 | one set, shared with the D-10 | documented; shared set reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| V4 | Reverb program | IC6, 32 KB mask ROM, read by the reverb chip only | one | documented |

The program is plain MCS-96 code with no checksum over the ROM; a patched IC19 boots without a fix-up (reported:
[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md), tried on a unit by
its author). Roland never published an image.

### Version history

| ID | Version | Date | Change | Tag |
|---|---|---|---|---|
| H1 | 1.01 | 22 Mar 1988 | first build, units from serial 870100 to 870799 | documented (service notes); date reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| H2 | 1.02, 1.03 | — | 100 V version only | documented (service notes) |
| H3 | 1.04 | — | not released | documented (service notes) |
| H4 | 1.06 | 5 Apr 1988 | many SysEx and bulk-dump faults fixed (handshake ACK after EOD, patch-area part data, rhythm keys above 88, the last 64 bytes of patch dumps, WSD checksum, lock-ups in handshake dumps); an asterisk now marks values changed by SysEx | documented (service notes, units from serial 880800) |
| H5 | 1.07 | — | matches the 1M-type mask ROM; 1.07 or later is needed with the LH5310-DJ tone ROM | documented (service notes) |
| H6 | 1.10 | 30 Aug 1988 | the last build found | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `2080` jumps to the set-up code: stack, I/O, serial port, both reverb latches cleared twice | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| B2 | the code at `2264` reads key row SC1 once: one pattern shows the version screen, another enters test mode (K1, K2) | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| B3 | play mode, with Memory Protect on | documented |
| B4 | a low battery replaces the first display with a warning | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **the two lowest right-hand keys** (Enter and Number −) held at switch-on | factory test mode: key test, a piano tone on each output, reverb, Multi outs, D/A adjust (Enter + Write/Copy), MIDI loop-back, RAM card test, internal RAM test | the RAM card test and the internal RAM test each erase what they test | documented (service notes); key names reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| K2 | **three keys** (Enter, Part − and Bank −) held at switch-on | shows the program version and date, then plays | no | documented (service notes); key names reported, tried on a unit by [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) |
| K3 | **Write/Copy** held at switch-on, then Enter | restores the factory data | yes: every user patch, timbre, tone and rhythm setup | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/roland-d-110-initializing-restoring-factory-settings/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |

### Hidden monitor

| ID | What | Tag |
|---|---|---|
| M1 | IC19 `1820`–`1FA8` holds a serial debug monitor with load, checksum and hex-error messages; the TRAP handler at `19D5` prints a break address and enters it | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| M2 | SysEx that starts `F0 00` goes to a separate ring the monitor reads, so the monitor may talk over MIDI; not confirmed | reported (a hypothesis of the same map) |
| M3 | the test mode is IC19 bank page 0, `0A00`–`0FB3`, run through the window at `8A00` | reported |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | An update is a new IC19 from a service centre; no loader that an owner can use is documented | documented (service notes); no loader inferred |
| U2 | A unit fitted with the LH5310-DJ tone ROM needs version 1.07 or later in IC19 | documented |
| U3 | A replacement can be any 27C256; a 27C512 works with the image twice over | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| U4 | IC15 has no programmable part with its pinout; flash or a 27C301-type EPROM goes on an adapter | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| U5 | Save to a card or by bulk dump first: a new tone ROM with new wave names needs a RAM reset | reported ([yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the serial monitor (M1) is reachable over MIDI, and how |
| Q2 | What changed in 1.10, and which builds came between 1.07 and 1.10 |
| Q3 | Whether the D-10's 1.02 and 1.06 builds differ from the D-110's only in panel and bus code |
