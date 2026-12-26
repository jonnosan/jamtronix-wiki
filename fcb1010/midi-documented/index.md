# Behringer FCB1010: documented MIDI implementation

What the maker documents, restated in our own words. No unit was examined, so nothing here is marked as differing
from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Behringer, *MIDI Foot Controller FCB1010 User Manual* (16 pages, PDF dated March 2013) | functions, implementation chart, global configuration, dump procedure |
| R2 | Behringer, *FCB1010 SysEx File Structure* (3 pages, 2003) | the dump header, packing and memory layout |

Details and links in [sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md).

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

Relays and MIDI IN in the replacement firmwares:

| ID | Firmware | Behaviour | Tag |
|---|---|---|---|
| U1 | UnO 1.0.4 | one global mode per relay: **latched** (follows the selected preset's switch setting) or **momentary** (closed only while that preset's footswitch is held), and each relay can be inverted. With DIRECT SELECT on, the preset's settings are ignored and UP and DOWN toggle the relays | documented (UnO 1.0.4 guide) |
| U2 | UnO 1.0.4 | no remote control: MIDI IN is merged into OUT with MERGE on, and channel messages are ignored with it off | documented (UnO 1.0.4 guide) |
| U3 | UnO2 1.3 or later | with a remote-control channel defined in the setup: program change 0–9 presses footswitches 1–10, 14 and 15 press DOWN and UP, controller 0 goes to a bank, controllers 4 and 7 move the left and right pedals | documented (UnO2 manual) |
| U4 | UnO2 1.3 or later | a preset can hold commands that close or open either relay, with waits of 1–127 × 100 ms between them, so one preset can send a timed pulse | documented (UnO2 manual) |
