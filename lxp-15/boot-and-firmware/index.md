# Lexicon LXP-15 and LXP-15 II: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM | one 64 KB EPROM (U45, reported) with two 32 KB banks run at 0x0000 ([M1](https://wiki.jamtronix.com/lxp-15/hardware/index.md#memory-map), code); the diagnostics test a base ROM and banks A and B (documented); socket not known | 1.31 (Copyright 1991, the LXP-15's MIDI chart) and 2.00 (Copyright 1994; very likely the II's, inferred) | documented; code |

Lexicon published no image.

## Interesting strings

From 2.00 ([R1](https://wiki.jamtronix.com/lxp-15/sources/index.md#R1)); curated, not every string. Addresses are CPU addresses ([M1](https://wiki.jamtronix.com/lxp-15/hardware/index.md#M1)): plain
ones are in the image's first 32 KB bank; those written `2:` are in its second half, run at the same addresses (file
offset = address + 0x8000). Names and labels are fixed-width, space-padded fields; the second half also has C-style
format strings (`%-12.12s`), which suggest the program was written in C (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x1165 | version, credit | …exicon LXP-15  Version 2.00, Copyright 1994 Lexicon, Inc. | the power-up message ([B1](#B1)); the "L" is a byte `0x08`, very likely a custom character for the logo (inferred) |
| W2 | 0x026A | status | Hi! This is Bank A., Bank B, here. | in the code both banks share, the answers of the bank test ([G9](#G9)) (inferred) |
| W3 | 0x0EDF | test mode | LXP-15 Diagnostics, Turn ADJUST to select test., Press VIEW to start | the diagnostics' opening screen ([K1](#K1)) |
| W4 | 0x12FE | test mode | Pre-burnin Test, incl Clear RAM; Post-burnin Test; Rep Test - runs until failure; Bank Test; Base ROM Test … Audio DRAM Test (takes 25 seconds); Clear All RAM, (inits registers); Go To System (skip diags) | the diagnostics items as the display names them ([G1](#G1) to [G33](#G33)) |
| W5 | 0x171E | debug | mumble, poop, scu | loose text just before the "Interrupt Test" label, with no use found; very likely a programmer's leftover (inferred) |
| W6 | 0x1D46 | test mode | No way. | just before "Slave Reset Test" ([G25](#G25)); very likely shown when that test is refused (inferred) |
| W7 | 0x0020 | test mode | Passed, Failed | the result words of the diagnostics, Clear All RAM among them |
| W8 | 0x07A7 | status | MIDI Error, Register Store Received, MIDI Store Failed: Memory Protected, All Registers Dump Received, Dump Failed: Memory Protected | what a SysEx store or dump puts on the display ([MIDI](https://wiki.jamtronix.com/lxp-15/midi-documented/index.md)) |
| W9 | 0x4313 | algorithms | Large Hall, Bright Hall, Chamber, Smacko!, Big Plate, Mega Gate, 6VoiceChorus, Glub...Glub., Elvis Gate … Bypass | the presets' 12-character names, one per 0x43-byte preset record |
| W10 | 0x703B | parameters | Delay 1, Feedbk3, Pitch Intrvl, Decay Time, Room Size, Diffusion, Patch Src 1, Threshold 1, Patch Dest 1 … MIDI Channel, Disp Cntrast, Mem Protect | each parameter's 7-character and 12-character names, in pairs |
| W11 | 2:0x15BE | menu | %s %-3d Name Edit: %-12.12s, Store into Register %-3d %-12.12s ?, Stored Register …, SysEx Transmit | the store, name and SysEx-send pages' format strings |
| W12 | 2:0x2F15 | parameters | InLevel, Foot 5 … Foot 1, Hi Note, LowNote, LFO Out, Tempo, PchBend, Aftrtch, Velocty … Breath, Mod Whl | the patch sources, 8-byte fields in reverse order |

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

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/lxp-15/ghidra-labels.csv) (27 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 2.00, 65,536 bytes ([R1](https://wiki.jamtronix.com/lxp-15/sources/index.md#R1)) | code |
| J2 | Language | Ghidra's built-in `z80:LE:16:default`, raw binary | code |
| J3 | Memory blocks | the first half at `0x0000`; the second half as an overlay `BANK2` at `0x0000`; RAM `0x8000`–`0xFFFF`; in the I/O space `0x00`–`0xFF` ([memory map](https://wiki.jamtronix.com/lxp-15/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000`, on to `0x00C6`; the mode-1 interrupt `0x0038`, which jumps through RAM `0xA372` | code |
| J5 | Where to start | the MIDI parser `0x3687`, its SysEx checks `0x3718` and `0x3723`; the test items `0x12FE` | code |
| J6 | Traps | the interrupt and the next MIDI byte's handler are addresses in RAM (`0xA372`, `0xA667`): look for what writes them, such as `0x0032`. The halves share their first 0x400 bytes, so the same routine shows twice | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROM is socketed, and the port that switches its banks |
| Q2 | Whether an LXP-15 II is the LXP-15's board with new ROMs only |
| Q3 | What Nonvolatile Test Init and Slave Reset leave behind |
