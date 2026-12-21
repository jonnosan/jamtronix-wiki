# Behringer FCB1010 (MIDI foot controller)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer |
| I2 | Model(s) covered | FCB1010: 10 numbered footswitches, UP and DOWN, two expression pedals, a 3-digit LED display, MIDI IN and OUT, and two relay jacks (SWITCH 1 and 2) |
| I3 | Firmware studied | **none read.** The facts here come from Behringer's manual and SysEx-structure document, from a from-scratch firmware project, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib), and from the documents of the replacement firmwares. This folder has no firmware addresses; the addresses given are the 8051's external data space and the dump's memory image |
| I4 | Units examined | none |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the manual's chart and functions, and Behringer's SysEx dump format, restated | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not yet studied (no firmware read); what to look for is listed | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the 8051 board's peripheral map, as reported by [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); no schematic | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | firmware on a one-time PROM; every documented power-on key combination, including a self-test; the replacement firmwares | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the stored memory image (presets, channels) from Behringer's document | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the stock firmware, from the manual; no script can navigate it on stock firmware | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Behringer documented the SysEx dump**: `F0 00 20 32 <global channel> 0C …`, device ID `0x0C` = FCB1010, then 8-byte packets (seven data bytes with their top bits cleared, then one byte carrying those seven top bits). Decoded, it is an image of the unit's memory: 100 presets × 16 bytes from `0x000`, the per-function channels at `0x7E0`–`0x7E9` | documented |
| F2 | **The two relay states live in the top bits of the two controller-value bytes** of each preset, which a 7-bit MIDI value can't reach; that is why the dump needs the 8th-byte packing | documented |
| F3 | **A factory self-test is documented**: hold 1+3 at power-on; it lights every LED, waits for every switch, clicks the relays, and checks a MIDI OUT→IN loop (`A1` if looped, `F1` if not), then runs the pedal calibration | documented |
| F4 | The board is an 8051 with external program PROM, a 2 KB I²C EEPROM (24C16), an ADC0832 for the pedals, and six latches in external data space at `0x1FF8`–`0x1FFF` that drive the display, the LEDs, the key-matrix columns and the relays | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| F5 | The dump's 2 KB image is the whole 24C16 | inferred (the document's addresses reach `0x7E9`; the EEPROM holds 2 KB) |
| F6 | **Four replacement firmwares** exist for this board ([UnO, UnO2, UnO4Kemper, FCB-505](https://www.fcb1010.eu/uno.html) and [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom)), plus the unfinished [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); UnO2 adds remote footswitch presses over MIDI | reported; documented (UnO2 manual) |
| F7 | No stock firmware image, schematic or service manual is public that we could find; Behringer's own firmware version numbers are mentioned only in its manual (calibration by 1+5 from version 1.4) | documented (1.4); inferred (searched 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer FCB1010: documented MIDI implementation

What the maker documents, restated in our own words. No unit was examined, so nothing here is marked as differing
from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Behringer, *MIDI Foot Controller FCB1010 User Manual* (16 pages, PDF dated March 2013) | functions, implementation chart, global configuration, dump procedure |
| R2 | Behringer, *FCB1010 SysEx File Structure* (3 pages, 2003) | the dump header, packing and memory layout |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | SysEx header | `F0 00 20 32 gg 0C`: Behringer's manufacturer ID, `gg` = the global channel byte, `0C` = the FCB1010's device ID | documented (R2) |
| C2 | Packing | packets of 8 bytes: bytes 0–6 carry the low seven bits of seven memory bytes, byte 7 carries their top bits (memory byte 0's top bit in bit 0, byte 6's in bit 6) | documented (R2) |
| C3 | Result | unpacked, the data is an image of the unit's memory, starting at address `0x000` | documented (R2) |
| C4 | Channels | every MIDI function has its own channel (1–16), set globally, not per preset; all default to channel 1 | documented (R1) |
| C5 | Running status | switchable in global configuration; when on, the pedals' status byte is left out while it repeats | documented (R1) |

## Messages

### Sent when a preset is chosen

Each of the 100 presets (10 banks × 10 switches) can send any of these; each function is switched on or off per
preset.

| ID | Function | Message | Range | Tag |
|---|---|---|---|---|
| M1 | PRG CHG 1–5 | up to five program changes, each on its own channel | 1–128 as shown (0–127 sent) | documented (R1) |
| M2 | CNT 1, CNT 2 | two control changes, each a number and a value | 0–127 | documented (R1) |
| M3 | EXP A, EXP B | each pedal sends one controller between a lower (pedal up) and an upper (pedal down) value, continuously | 0–127; lower must be below upper | documented (R1) |
| M4 | NOTE | Note On when the preset's switch is pressed, Note Off when released | note 0–127 | documented (R1) |
| M5 | Bank select | CNT 1 = controller 0 (MSB) and CNT 2 = controller 32 (LSB), followed by PRG CHG 5 | 128 × 128 banks | documented (R1) |
| M6 | Controller toggle | with CNT 1 and CNT 2 on the same channel and controller number, repeated presses of a preset alternate between the two values | — | documented (R1) |
| M7 | Tap tempo | pressing a preset's switch twice sends the interval as a controller value (10 ms per step, halved until it fits the maximum set as the NOTE number); not available with DIRECT SELECT on | up to 1,270 ms | documented (R1) |
| M8 | SWITCH 1, 2 | the relay states set per preset (not a MIDI message) | open/closed | documented (R1) |

### Implementation chart

| ID | Message | Sent | Received | Tag |
|---|---|---|---|---|
| H1 | Channel | 1–16, per function | — | documented (R1) |
| H2 | Note On / Off | notes 0–127 | no | documented (R1) |
| H3 | Control change | 0–127 | no | documented (R1) |
| H4 | Program change | yes, 1–128 programmable | no | documented (R1) |
| H5 | System exclusive | yes | yes | documented (R1) |
| H6 | System common, real time, aux | no | no | documented (R1) |
| H7 | MIDI IN merged to OUT | with MERGE on (no THRU socket) | — | documented (R1) |

### System exclusive

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | Dump out | the whole memory as one dump, started from the panel (CONFIG page, switch 6) | documented (R1, R2) |
| X2 | Dump in | the unit waits for a dump after CONFIG page switch 7 is pressed; its LED goes out when the dump has been taken | documented (R1) |

No dump request message is documented: a dump is only sent from the panel (documented, by absence in R1 and R2).

## Where the unit differs from the documents

Not studied: no unit was examined and no firmware read.

The replacement firmware UnO changes the dump handling, per its
[changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt): from UnO 1.0.3 a full dump is 2,352 bytes, or 16
chunks of 160 bytes; it is written to EEPROM only after the last chunk; the unit answers each received dump with
an acknowledge; and receiving needs no panel action (reported). Whether that dump keeps Behringer's packing is not
stated.


# Behringer FCB1010: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**Not yet studied: no firmware image has been read**, stock or replacement. Behringer's documents already cover
the dump format in detail ([midi-documented.md](midi-documented.md)); what the stock firmware might do beyond them
is unknown.

## Messages

None found yet.

## How it was found

Nothing was looked for in code. The program sits in a socketed one-time PROM (an EPROM-type part,
[boot-and-firmware.md](boot-and-firmware.md)), so the stock image could be read with an ordinary programmer from a
unit that still has its Behringer chip (inferred).

## Open questions

What to look for once an image is in hand:

| ID | Question |
|---|---|
| Q1 | Is there a dump request, or any other received SysEx besides a dump? The documents name none |
| Q2 | Does the received-SysEx parser check the device ID `0C` and the channel byte, and does it accept a part dump? |
| Q3 | Can the self-test (1+3 at power-on) be entered, or report, over MIDI? It already uses MIDI OUT→IN in its loop test |
| Q4 | Remote panel: can a received message press a switch or set the display? The stock chart says nothing but SysEx is received; the replacement firmware UnO2 does offer remote switch presses ([fcb1010.eu](https://www.fcb1010.eu/uno.html)), so the hardware allows it |
| Q5 | Which Behringer firmware versions exist (the manual mentions 1.4 as a threshold), and how they differ |
| Q6 | What is stored beyond the documented presets and channels in the 2 KB image (global settings, calibration values) |


# Behringer FCB1010: hardware

No unit was opened for this write-up and no schematic was found. The board facts below come from the code of
[jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib), a from-scratch firmware whose author ran it on a real
FCB1010, and from Behringer's manual.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controls | 10 numbered footswitches with LEDs, UP and DOWN, two expression pedals | documented |
| P2 | Display | 3-digit LED display, plus status LEDs (DIRECT SELECT, MIDI FUNCTION, CONFIG, SWITCH 1/2, SELECT, NUMBER, VALUE 1, VALUE 2, MIDI CHAN) | documented |
| P3 | MIDI | 5-pin DIN IN and OUT; no THRU, but IN can be merged into OUT | documented |
| P4 | Switching outputs | two 1/4" jacks (SWITCH 1, SWITCH 2), relay contacts | documented |
| P5 | Power | internal supply, IEC mains inlet, 10 W | documented |
| P6 | Size, weight | about 60 × 221 × 687 mm, 4.34 kg | documented |
| P7 | Expression pedals | optical: a strip graded from dark to clear, read by an infrared LED and sensor, not a potentiometer | reported ([el34world](https://el34world.com/Misc/Music/FCB_1.htm)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-family MCU | main processor; MIDI on its own UART | — | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H2 | Winbond W78C032 | the stock MCU | — | inferred (its datasheet is in [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); the author replaced the stock MCU with an AT89C51RD2 for development) |
| H3 | PROM (EPROM-type, one-time programmable) | program memory, socketed | MCU code space | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); [fcb1010.eu](https://www.fcb1010.eu/uno.html)) |
| H4 | 24C16 | 2 KB I²C EEPROM: presets and settings | bit-banged on P3.5 (SDA), P3.4 (SCL) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H5 | ADC0832 | 2-channel 8-bit ADC for the two pedals | CS P1.0, data P1.1/P1.2, clock P3.4 (shared with the EEPROM's clock) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H6 | latches | display, LEDs, key columns, relays | external data `0x1FF8`–`0x1FFF` (see the memory map) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H7 | two relays | SWITCH 1 and 2 | latch at `0x1FFD`, bits 0 and 1 | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |

## Memory map

From [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)'s `hardware.h` and timer code (reported). Its
writes to a latch are bracketed by writes to the dummy-mux address.

| ID | Address (external data) | Contents | Tag |
|---|---|---|---|
| A1 | `0x1FF8` | display/LED common (column) latch | reported |
| A2 | `0x1FF9` | segment latch: the bits of the selected column; six columns cover the three digits and the LEDs | reported |
| A3 | `0x1FFA` | dummy mux (written before and after each latch write) | reported |
| A4 | `0x1FFD` | relays (bits 0–1) and the key-matrix column select (bits 2–7, one bit per column); the keys of the selected column are read on P1.6 and P1.5, so 6 columns × 2 rows = the 12 switches | reported |
| A5 | `0x1FFE` | resets the common and segment latches | reported |
| A6 | `0x1FFF` | resets the relay/key-column latch | reported |

The UART runs from timer 1 with the 8051's double-speed bit set (reported). Program-space layout: unknown (no image
read).

## Sources

Behringer's user manual and [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); details in
[sources.md](sources.md).


# Behringer FCB1010: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | The firmware is in a one-time-programmable PROM in a socket, outside the MCU; an update means fitting a new chip | reported ([fcb1010.eu FAQ](https://www.fcb1010.eu/)); documented (Behringer's chip-upgrade instructions for UnO) |
| B2 | Behringer's own versions: the manual says versions **1.4 and later** calibrate the pedals directly by 1+5 at power-on, so older versions exist. No list of versions was found | documented |
| B3 | No stock image is published that we could find (searched 20 Dec 2026) | inferred |
| B4 | **Replacement firmwares**, each sold as a programmed PROM: [UnO, UnO2, UnO4Kemper and FCB-505](https://www.fcb1010.eu/uno.html) (UnO since 2006; UnO2 is registered online to one unit and shows `-lic` until then) and [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom) (revisions 1.1–3.2, 2011–2016) | reported; documented (UnO2 manual) |
| B5 | A from-scratch firmware project, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) (2019, public domain, unfinished), builds with SDCC. For development its author replaced the MCU with an AT89C51RD2 programmed over its serial bootloader, after an EPROM emulator proved less reliable | reported |

## Boot sequence

Power-on key combinations, stock firmware (all documented in Behringer's manual unless tagged otherwise). The
switches are held while switching on, for about 2.5 s where stated.

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | none | normal start: the last bank and preset | documented |
| K2 | DOWN (about 2.5 s) | global configuration (DIRECT SELECT, MIDI FUNCTION and CONFIG pages) | documented |
| K3 | 1+3 | **self-test**: all LEDs light; each switch, UP and DOWN included, is pressed to turn its LED off; the relays click four times; the display shows `A1` if MIDI OUT is looped to MIDI IN, `F1` if not; DOWN then leads into pedal calibration | documented |
| K4 | 1+5 | pedal calibration directly (versions 1.4 and later): pedal A up, down, then pedal B up, down, each confirmed with UP | documented |
| K5 | 1+6, 1+7 or 1+8 (about 2.5 s) | **factory reset**: all presets overwritten with one of three default sets (1+6 for V-AMP products, 1+7 for Behringer guitar amps, 1+8 for BASS V-AMP); the display counts down `09` to `00` with flashing points | documented |
| K6 | 1+9 (UnO only) | initialises UnO's extended memory, needed once after fitting the UnO chip; countdown 9 to 0 | documented (UnO 1.0.4 guide) |

Pedal calibration by 1+5 also cleared the global settings on every Behringer firmware and on UnO up to 1.0.2.f;
UnO 1.0.3 stopped that (reported, [UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)). A forum
post mentions a "factory mode" entered by held switches without naming them
([Cantabile forum](https://community.cantabilesoftware.com/t/behringer-fcb1010-improved-rom/4185)); it is probably
one of K3–K5 (inferred).

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | No update over MIDI: the program is in a one-time PROM; an update is a chip swap with the unit open (note the chip's orientation) | reported ([fcb1010.eu](https://www.fcb1010.eu/); [el34world](https://el34world.com/Misc/Music/FCB_1.htm)) |
| U2 | Recovery from a bad chip is fitting another chip; there is nothing to brick in the MCU (its program is external) | inferred |
| U3 | Presets are kept across a chip swap (they are in the EEPROM), but UnO asks for a dump first and then needs K6 | documented (UnO 1.0.4 guide) |
| U4 | A custom firmware is plainly possible: five independent ones exist (B4, B5). Each build costs a PROM, unless the MCU is swapped for a flash-based 8051 as [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) did | reported; inferred (the cost) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The stock PROM's part number and size (an online listing for a "2.50.1E" chip names a 27C256 or 27C512; unchecked), and how much of it is used |
| Q2 | Behringer's version history: which versions exist, and what 1.4 changed besides direct calibration |
| Q3 | Where the version is shown, if anywhere (the manual describes no version display) |


# Behringer FCB1010: file and filesystem formats

What user data the device stores and how. The firmware's location is in [boot-and-firmware.md](boot-and-firmware.md);
how the dump travels over MIDI (header and packing) is in [midi-documented.md](midi-documented.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 24C16 I²C EEPROM, 2 KB | the 100 presets, the per-function MIDI channels, the global settings | the panel; a SysEx dump out and in (CONFIG page) | documented (contents, dump); reported (the chip, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |

A decoded dump is a byte-for-byte image of this memory (documented: Behringer's SysEx document calls it an exact
image of the unit's memory; inferred: that the image is the whole EEPROM).

## Formats

### Preset (16 bytes)

Preset *n* (0–99; bank *n* div 10, switch *n* mod 10 + 1) starts at `n × 0x10`, so presets fill `0x000`–`0x63F`
(documented).

| ID | Offset | Contents | Tag |
|---|---|---|---|
| P1 | `0x0`–`0x4` | program change 1–5 | documented |
| P2 | `0x5` | control change 1: controller number | documented |
| P3 | `0x6` | control change 1: value; **top bit = SWITCH 1 relay** | documented |
| P4 | `0x7` | control change 2: controller number | documented |
| P5 | `0x8` | control change 2: value; **top bit = SWITCH 2 relay** | documented |
| P6 | `0x9`–`0xB` | expression pedal A: controller, lower value, upper value | documented |
| P7 | `0xC`–`0xE` | expression pedal B: controller, lower value, upper value | documented |
| P8 | `0xF` | note | documented |

How a preset marks which of its functions are switched on is not in the document (not decoded).

### Global area

| ID | Address | Contents | Tag |
|---|---|---|---|
| G1 | `0x640`–`0x7DF` | not described | — |
| G2 | `0x7E0`–`0x7E9` | the MIDI channel of each function, in footswitch order: PRG CHG 1–5, CNT 1, CNT 2, EXP A, EXP B, NOTE | documented (the range); inferred (the order, from the manual's MIDI FUNCTION page) |
| G3 | `0x7EA`–`0x7FF` | not described (likely the global switches and pedal calibration) | inferred |

The UnO firmwares use memory the stock firmware leaves unused and keep their own dump format (reported,
[UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)); not decoded here.


# Behringer FCB1010: menu map

The panel's modes for the **stock Behringer firmware**, from Behringer's user manual (March 2013 edition). No
firmware was read and nothing was watched on a unit. Complete at the level of the manual's pages: normal play,
global configuration (three pages), preset programming, and the power-on modes. There is no screen: the state shows
as the 3-digit display and which status LEDs are lit or flashing. A "long press" is about 2.5 s.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route fcb1010 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (rear) | power | none | documented |
| C2 | footswitches 1–10 (10 is marked 10/0) | choose a preset; in the setup pages, choose a function or enter digits | none | documented |
| C3 | UP (UP/ENTER) | next bank; in setup, next page or confirm; with DIRECT SELECT on, may toggle SWITCH 1 | none | documented |
| C4 | DOWN (DOWN/ESCAPE) | previous bank; in setup, previous page or cancel; a long press enters preset programming, or saves and leaves setup; with DIRECT SELECT on, may toggle SWITCH 2 | none | documented |
| C5 | EXPRESSION PEDAL A, B | send their controllers; in setup, pedal A enters values | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: POWER
    off --> global: DOWN held
    off --> selftest: 1+3 held
    off --> calibrate: 1+5 held
    off --> reset: 1+6, 1+7 or 1+8 held
    global --> play: long DOWN
    play --> program: long DOWN
    program --> play: long DOWN
    selftest --> calibrate: DOWN
    calibrate --> play
    reset --> play
```

## States

### Play and power-on

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank and preset number (e.g. `31` = bank 3, preset 1); with DIRECT SELECT on, `00` at first | (home) | nothing: footswitches choose presets, UP/DOWN banks | documented |
| S2 | `selftest` | every LED lit, then `A1` (MIDI OUT looped to IN) or `F1` (not) | power-on: 1+3 | nothing: press every switch to clear its LED; the relays click four times | documented |
| S3 | `calibrate` | VALUE 1, then VALUE 2 LEDs, per pedal | power-on: 1+5 | the end points of pedal A, then pedal B | documented (versions 1.4 and later) |
| S4 | `reset` | `09` counting to `00`, points flashing | power-on: 1+6 | nothing: all presets overwritten with a factory set | documented |

### Global configuration

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `global.direct-select` | DIRECT SELECT LED | power-on: DOWN | DIRECT SELECT on or off (switch 10) | documented |
| S6 | `global.midi-function` | MIDI FUNCTION LED | power-on: DOWN, UP | the function to set a channel for (switches 1–10: PRG CHG 1–5, CNT 1, CNT 2, EXP A, EXP B, NOTE) | documented |
| S6a | `global.function-chosen` | MIDI FUNCTION LED; the chosen footswitch's LED flashing | power-on: DOWN, UP, 1 | nothing: UP confirms the function | documented |
| S7 | `global.midi-channel` | MIDI CHAN LED and the channel | power-on: DOWN, UP, 1, UP | that function's channel (switches or pedal A) | documented |
| S8 | `global.config` | CONFIG LED | power-on: DOWN, UP, UP | switch 1/2: UP/DOWN toggle the relays with DIRECT SELECT on; 8 MERGE; 9 RUNNING STATUS; 5, 6, 7 are actions | documented |
| S9 | `global.copy-from` | VALUE 1 LED, the number flashing | power-on: DOWN, UP, UP, 5 | the preset to copy | documented |
| S10 | `global.copy-to` | VALUE 2 LED, the number flashing | power-on: DOWN, UP, UP, 5, UP | the preset to copy it to | documented |
| S11 | `global.sysex-wait` | switch 7 LED lit, flashing while data arrives | power-on: DOWN, UP, UP, 7 | nothing: waits for a dump | documented |

### Preset programming

Entered from `play` with the preset to edit chosen. Functions are switched on and off by a long press on their
footswitch (1–5 PRG CHG 1–5, 6 CNT 1, 7 CNT 2, 8 EXP A, 9 EXP B, 10 NOTE) and chosen for editing by a short press.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `program.switch` | number gone, SWITCH 1/2 LEDs flashing | hold DOWN | the two relays for this preset (switches 1, 2) | documented |
| S13 | `program.select` | SELECT LED | hold DOWN, UP | which functions are on (long press), which to edit (short press) | documented |
| S13c | `program.chosen-pc` | SELECT LED; the chosen footswitch's LED flashing | hold DOWN, UP, 1 | nothing: UP starts editing it | documented |
| S13d | `program.chosen-note` | SELECT LED; footswitch 10's LED flashing | hold DOWN, UP, 10 | nothing | documented |
| S13e | `program.chosen-cc` | SELECT LED; footswitch 6 or 7 flashing | hold DOWN, UP, 6 | nothing | documented |
| S13f | `program.chosen-exp` | SELECT LED; footswitch 8 or 9 flashing | hold DOWN, UP, 8 | nothing | documented |
| S13a | `program.pc` | NUMBER LED | hold DOWN, UP, 1, UP | a program change number, 1–128 (switches 1–5 = PRG CHG 1–5) | documented |
| S13b | `program.note` | NUMBER LED | hold DOWN, UP, 10, UP | the note, 0–127 | documented |
| S14 | `program.cc-number` | NUMBER LED | hold DOWN, UP, 6, UP | the controller number (6 = CNT 1, 7 = CNT 2) | documented |
| S15 | `program.cc-value` | VALUE 1 LED | hold DOWN, UP, 6, UP, UP | the controller value | documented |
| S16 | `program.exp-number` | NUMBER LED | hold DOWN, UP, 8, UP | the pedal's controller number (8 = EXP A, 9 = EXP B) | documented |
| S17 | `program.exp-low` | VALUE 1 LED | hold DOWN, UP, 8, UP, UP | the value with the pedal up | documented |
| S18 | `program.exp-high` | VALUE 2 LED | hold DOWN, UP, 8, UP, UP, UP | the value with the pedal down; must be above the low value | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `play` | | none | documented |
| M2 | `off` | power-on: DOWN | `global.direct-select` | held about 2.5 s | none | documented |
| M3 | `off` | power-on: 1+3 | `selftest` | | none | documented |
| M4 | `off` | power-on: 1+5 | `calibrate` | versions 1.4 and later; earlier ones start normally | none | documented |
| M5 | `off` | power-on: 1+6 | `reset` | 1+7 and 1+8 load the other two factory sets | none | documented |
| M6 | `play` | 1 | same | chooses a preset (or, with DIRECT SELECT on, the bank digit then the preset digit) | none | documented |
| M7 | `play` | UP | same | next bank (DIRECT SELECT off) | none | documented |
| M8 | `play` | DOWN | same | previous bank (DIRECT SELECT off) | none | documented |
| M9 | `play` | hold DOWN | `program.switch` | edits the preset last chosen | none | documented |
| M10 | `selftest` | DOWN | `calibrate` | after every switch has been pressed and the MIDI test shown | none | documented |
| M11 | `calibrate` | UP x4 | `play` | each press confirms one end point | none | documented; inferred (where it ends) |
| M12 | `reset` | wait | `play` | | none | documented |
| M13 | `global.direct-select` | UP | `global.midi-function` | | none | documented |
| M14 | `global.midi-function` | UP | `global.config` | without a function chosen | none | documented |
| M15 | `global.midi-function` | DOWN | `global.direct-select` | | none | documented |
| M16 | `global.config` | DOWN | `global.midi-function` | | none | documented |
| M17 | `global.midi-function` | 1 | `global.function-chosen` | 1–10 choose the function | none | documented |
| M18 | `global.function-chosen` | UP | `global.midi-channel` | | none | documented |
| M19 | `global.midi-channel` | UP | `global.midi-function` | confirms | none | documented; inferred (where it returns) |
| M20 | `global.config` | 5 | `global.copy-from` | | none | documented |
| M21 | `global.copy-from` | UP | `global.copy-to` | | none | documented |
| M22 | `global.copy-to` | UP | `global.config` | copies the preset | none | documented; inferred (where it returns) |
| M23 | `global.copy-from`, `global.copy-to` | DOWN | `global.config` | cancels | none | documented |
| M24 | `global.config` | 6 | same | sends the whole memory as a SysEx dump; its LED goes out when done | none | documented |
| M25 | `global.config` | 7 | `global.sysex-wait` | | none | documented |
| M26 | `global.sysex-wait` | a SysEx dump arriving | `global.config` | the LED goes out when it has been taken | a dump (`F0 00 20 32 … 0C …`) | documented |
| M27 | `global.*` | hold DOWN | `play` | **saves** the settings; the only way to keep them | none | documented |
| M28 | `program.switch` | UP | `program.select` | | none | documented |
| M29 | `program.select` | 1 | `program.chosen-pc` | 1–5 choose a program change (its LED flashes); held instead, they switch it on or off | none | documented |
| M30 | `program.select` | 10 | `program.chosen-note` | | none | documented |
| M31 | `program.select` | 6 | `program.chosen-cc` | 7 for CNT 2 | none | documented |
| M32 | `program.select` | 8 | `program.chosen-exp` | 9 for EXP B | none | documented |
| M33 | `program.chosen-pc` | UP | `program.pc` | | none | documented |
| M34 | `program.chosen-note` | UP | `program.note` | | none | documented |
| M35 | `program.chosen-cc` | UP | `program.cc-number` | | none | documented |
| M36 | `program.chosen-exp` | UP | `program.exp-number` | | none | documented |
| M37 | `program.pc`, `program.note`, `program.cc-value`, `program.exp-high` | UP | `program.select` | confirms | none | documented |
| M38 | `program.cc-number` | UP | `program.cc-value` | | none | documented |
| M39 | `program.exp-number` | UP | `program.exp-low` | | none | documented |
| M40 | `program.exp-low` | UP | `program.exp-high` | | none | documented |
| M41 | `program.cc-value` | DOWN | `program.cc-number` | one step back, the entry not kept | none | documented |
| M42 | `program.exp-low` | DOWN | `program.exp-number` | | none | documented |
| M43 | `program.exp-high` | DOWN | `program.exp-low` | | none | documented |
| M44 | `program.pc`, `program.note`, `program.cc-number`, `program.exp-number` | DOWN | `program.select` | cancels | none | documented |
| M45 | `program.*` | hold DOWN | `play` | confirmed entries are kept with the preset | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `global.config` | start recording on the computer, press 6; hold DOWN to leave | documented |
| T2 | Restore a backup | `global.sysex-wait` | play the dump into MIDI IN; hold DOWN to leave | documented |
| T3 | Set a function's MIDI channel | `global.midi-channel` | enter the channel, UP; hold DOWN to save | documented |
| T4 | Turn DIRECT SELECT on | `global.direct-select` | press 10; hold DOWN to save | documented |
| T5 | Program a preset's program change | `program.pc` | enter 1–128, UP; hold DOWN | documented |
| T6 | Copy a preset | `global.copy-from` | source, UP, target, UP; hold DOWN | documented |
| T7 | Recalibrate the pedals | `calibrate` | each end point, UP | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `reset` | every preset is overwritten with a factory set | documented |
| K2 | `global.sysex-wait`, M26 | the received dump replaces the whole memory | documented; inferred (the whole) |
| K3 | `calibrate` | on Behringer firmware it also clears the global settings | reported ([UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)) |
| K4 | power-off during global configuration | settings changed in global configuration are lost unless DOWN is held to leave | documented |

## Remote navigation

No, on the stock firmware: the only message it receives is a SysEx dump (M26), and it sends nothing that says what
page it is on. A dump can still set every preset and channel without the panel, once the unit is waiting for it.
The replacement firmware UnO2 adds remote presses: program changes 0–9 press footswitches 1–10, 14 and 15 press
DOWN and UP, a controller selects a bank and two more move the pedals, all on a chosen channel (documented, UnO2
manual; [fcb1010.eu](https://www.fcb1010.eu/uno.html)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The display during global configuration and programming: what digits it shows on each page (the manual shows LEDs, not digits) |
| Q2 | Whether UP on the last global page wraps to the first |
| Q3 | Where `global.midi-channel` and the copy pages return after UP |
| Q4 | Whether the SWITCH relay toggling by UP/DOWN (with DIRECT SELECT on) works in `play` only |


# Behringer FCB1010: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Behringer, *MIDI Foot Controller FCB1010 User Manual* | 16 pages, PDF created March 2013; 1,736,985 bytes, SHA-256 `6b80a4d7a61799b231721b4d149c27ddac2845bb5d7794d928a3761979353cfc` | the copy in [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib/blob/master/doc/fcb1010_p0089_m_en.pdf) (`doc/fcb1010_p0089_m_en.pdf`) | controls, functions, global configuration, power-on keys, self-test, calibration, factory reset, chart, specifications |
| D2 | Behringer, *FCB1010 SysEx File Structure* | 3 pages, 2003; 18,188 bytes, SHA-256 `f8b5008513c39ef7cc44e93eab28d70e8eb0bc435c68fe309954a8dde2320b37` | [a retailer's copy](https://cachepe2.samedaymusic.com/media/FCB1010_SysEx_Structure-2c6634e4d8b813c58d175d05a0def4d2.pdf) | dump header, packing, preset layout, channel addresses |
| D3 | *FCB1010 UnO v.1.0.4 User Guide* | UnO 1.0.4 | [fcb1010.eu](https://www.fcb1010.eu/downloads/FCB_UnO_v1_0_4_UserGuide.pdf) | UnO's power-on memory initialise and global settings |
| D4 | *UnO2* firmware and ControlCenter manual | — | [fcb1010.eu](https://www.fcb1010.eu/) | UnO2's remote control and licensing |
| D5 | UnO changelog | to v1.0.4 (10 Dec 2013) | [uno_changelog.txt](https://www.fcb1010.eu/downloads/uno_changelog.txt) | dump sizes and acknowledge, the calibration side effect |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | `pdftotext` | reading D1 and D2 |
| T2 | [SDCC](https://sdcc.sourceforge.net/) | the compiler [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) builds with (not run here) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) | from-scratch 8051 firmware APIs for the FCB1010 (display, LEDs, keys, relays, pedals, EEPROM, MIDI) with the peripheral map; public domain, unfinished (2019) |
| A2 | [fcb1010.eu: UnO firmwares](https://www.fcb1010.eu/uno.html) | the UnO, UnO2, UnO4Kemper and FCB-505 replacement firmwares; FAQ on the OTP PROM |
| A3 | [UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt) | UnO's changes to dumps and calibration |
| A4 | [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom) | another replacement firmware, revisions 1.1–3.2 |
| A5 | [el34world: FCB1010 UnO chip mod](https://el34world.com/Misc/Music/FCB_1.htm) | photos of the PROM swap; the optical pedals |
| A6 | [Cantabile forum: improved ROM thread](https://community.cantabilesoftware.com/t/behringer-fcb1010-improved-rom/4185) | owners on the replacement firmwares; a "factory mode" by held switches |
| A7 | [linuxaudio.org wiki: FCB1010](https://wiki.linuxaudio.org/hw/behringer_fcb1010) | editors and links (2013) |

We found no published stock firmware image, disassembly, schematic or service manual.
