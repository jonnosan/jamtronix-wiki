# Lexicon LXP-15 and LXP-15 II: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM | one 64 KB EPROM (U45, reported) with two 32 KB banks run at 0x0000 ([M1](https://wiki.jamtronix.com/lxp-15/hardware/index.md#memory-map), code); the diagnostics test a base ROM and banks A and B (documented); socket not known | 1.31 (Copyright 1991, the LXP-15's MIDI chart) and 2.00 (Copyright 1994; very likely the II's, inferred) | documented; code |

Lexicon published no image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-up message, then the state the unit was in at power-off returns | documented |
| B2 | after a brown-out the unit freezes, then resets itself as at power-on; if not, switch it off and on | documented |
| B3 | reset jumps to 0x00C6, which sets the stack to 0xBC80, selects interrupt mode 1, disables interrupts and clears I/O port 0x20 | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **VIEW** | diagnostics: ADJUST scrolls 33 items, VIEW starts one; Lexicon asks owners to run only Clear All RAM | Clear All RAM erases the user registers and reloads the factory copy | documented |

### Diagnostics items

Listed in the manuals' order (documented). "Factory only" is Lexicon's own note.

All rows: documented (the manuals), unless a row says otherwise.

| ID | Item | ID | Item | ID | Item |
|---|---|---|---|---|---|
| G1 | Pre burn in test | G12 | Bank B ROM test | G23 | Audio DRAM test |
| G2 | Switch test | G13 | All ROM test | G24 | Go to System (skip diagnostics) |
| G3 | Direct audio test | G14 | Master RAM test | G25 | Slave reset |
| G4 | Processed audio test | G15 | Shared RAM test | G26 | Slave communications test |
| G5 | ADC test (factory only) | G16 | Master WCS test | G27 | Slave RAM test |
| G6 | Go To System | G17 | Master all RAM test | G28 | Slave WCS test |
| G7 | Post burn in test | G18 | Clear All RAM | G29 | All slave tests |
| G8 | ADC monitor | G19 | Interrupt test | G30 | Display contrast |
| G9 | Bank test | G20 | MIDI test | G31 | Display brightness |
| G10 | Base ROM test | G21 | Nonvolatile memory test | G32 | Display test |
| G11 | Bank A ROM test | G22 | Nonvolatile test init | G33 | Repeating test |

Clear All RAM asks for confirmation (the leftmost and rightmost soft buttons together), runs about five seconds,
then flashes the green headroom LED and shows passed, or lights the red LED and shows Failed (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the LXP-15 to LXP-15 II upgrade was done through dealers and Lexicon's distributor | reported ([Sound On Sound, May 1995](https://www.soundonsound.com/reviews/lexicon-lxp15-ii)); that it is a ROM change inferred |
| U2 | no loader over MIDI is documented; a new program means new ROMs | inferred |
| U3 | back up with an all-user-data dump first: Clear All RAM and a repair both reset the registers | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROM is socketed, and the port that switches its banks |
| Q2 | Whether an LXP-15 II is the LXP-15's board with new ROMs only |
| Q3 | What Nonvolatile Test Init and Slave Reset leave behind |
