# Roland S-220, MKS-100 and S-10: boot and firmware

## Firmware images

The program is in one ROM on the main board; nothing is loaded from disk. No Roland document names a version or
an update; the builds below are those MAME carries.

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | S-220 1.04 | 64 KB ROM at IC25 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)); code (read, [R1](https://wiki.jamtronix.com/s-220/sources/index.md#R1)) |
| V2 | MKS-100 1.04 | 64 KB ROM at IC26 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)); code (read, [R2](https://wiki.jamtronix.com/s-220/sources/index.md#R2)) |
| V3 | S-10 2.0.7 | 64 KB ROM at IC26; the S-10's MIDI implementation is headed version 2.00 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)); documented (the implementation's version); code (read, [R3](https://wiki.jamtronix.com/s-220/sources/index.md#R3)) |
| V4 | Version string | the S-220 returns its model and version as 16 ASCII characters for a SysEx request of `00 09 30` | documented ([X12](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X12)) |

The S-220's MIDI implementation is version 1.00, dated 30 Apr 1987 (documented); how that relates to the
program's 1.04 is not stated.

## Interesting strings

From the S-220 1.04 ROM ([R1](https://wiki.jamtronix.com/s-220/sources/index.md#R1)); curated, not every string. Addresses are the image's own (it runs at
0, [J3](#J3)). Screen texts are mostly 16-character display lines; many are ended by a carriage return byte, and some
lists are run together with no separator.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0031 | version | `  S-220   1.04  ` | the 16-character model and version, very probably what the version request returns ([V4](#V4); inferred) |
| W2 | 0x0139 | status | Roland S-220 | the start-up message ([B1](#B1)) |
| W3 | 0x030B, 0x47D3 | status | Mem. Initialized, Initializing | memory initialisation messages |
| W4 | 0x88CD, 0xED70 | test mode | TESTING BIT-, ROM VERSION, OK !, ERROR !! | the factory test's bit test and ROM version screens ([B5](#B5)); entry not found |
| W5 | 0xF475 | test mode | Connect IN-OUT !, End of Test mode, Please Power Off | the test's MIDI loop step and its end ([B5](#B5)) |
| W6 | 0x43FD | menu | Model/Version is, Status Line Mode, Address Display, Delay Mode … Decimal, Hexadecimal | a settings page's items (inferred) |
| W7 | 0x2B42 | parameters | PFM:VIBRATO, PFM:PITCH BENDER, PFM:ARPEGGIO, PFM:VELOCITY MIX, PFM:VELOCITY SW, PFM:DETUNE MODE, PFM:DELAY MODE, PFM:EXT TRIGGER | the performance parameter pages |
| W8 | 0x5831 | menu | Dual Tone, Velo-Mix, Velo-Switch, Detune, Delay, MULTI- | the structure types, 11 characters each (inferred) |
| W9 | 0x3499 | parameters | SMP CLK, REC KEY, BANK TUNE, LOOP TUNE1 … ENV RATE1 … A-BEND DPTH | the wave parameters |
| W10 | 0x9431 | errors | Wrong QD, Illegal QD, Write protected, I/O Error 1 … 4, Verify Error | Quick Disk messages |
| W11 | 0x91E8 | status | Roland S10 | a name the Quick Disk code uses, very probably the disk format's (inferred) |
| W12 | 0xEC53 | menu | Sample Data Xmt, Sample Data Rcv, One way  mode, Handshake mode, Wait for Data | the sample transfer pages ([midi-documented X4](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X4)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the display shows a start-up message, then the play display; the contrast knob at the rear may need setting | documented |
| B2 | If the unit misbehaves after a quick off-and-on, switch it off and wait a few seconds before switching on again | documented |
| B3 | Settings (MIDI functions, MIDI mode, structure and parameters) are kept through power-off by a battery-backed memory; Roland asks for the cell to be replaced every five years | documented |
| B4 | A new unit holds no sound: the first use is loading a Quick Disk, which starts by itself when one is inserted on the S-10 | documented (the MKS-100 and S-10 manuals) |
| B5 | The S-220 code holds a factory test mode: a bit test, the ROM version, and a MIDI loop test that asks for IN to be connected to OUT; it ends by asking for the power to be switched off. No manual mentions it, and its entry was not traced | code |

### Keys held at power-on

None is documented in the S-220, MKS-100 or S-10 owner's manuals, and no test mode is described in them; the code has one ([B5](#B5)). No
service notes for the family were found. Two key chords reset settings while the unit runs:

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | ENTER while holding MIDI | all MIDI functions back to their defaults, except the basic channel | the MIDI settings | documented |
| K2 | ENTER while holding TUNE | master tune back to 0 cents | the tuning | documented |

## Firmware update

No update procedure appears in any Roland document found for the family, and no update from Roland has been
reported.

| ID | Step | Tag |
|---|---|---|
| U1 | The Quick Disk carries sound data, parameters and settings only; there is no loader that takes a program from disk or MIDI | documented (the disk contents); inferred (no loader) |
| U2 | Changing the program means changing the ROM ([H2](https://wiki.jamtronix.com/s-220/hardware/index.md#H2)); whether it is socketed and which EPROM type fits are not known | inferred |

## Ghidra quick start

For your own session on your own copy of the S-220 1.04 ROM ([R1](https://wiki.jamtronix.com/s-220/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s-220/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 64 KB program ROM, a plain image; hash in [sources.md](https://wiki.jamtronix.com/s-220/sources/index.md#R1) | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`, the image; the external data space for RAM and the chips ([hardware.md](https://wiki.jamtronix.com/s-220/hardware/index.md#memory-map)); internal RAM for the unit number (`0x31`), the received address (`0x59`) and the edit mode (`0x6D`) | code |
| J4 | Entry points | reset `0x0000`; the serial (MIDI) interrupt `0x0023` | code |
| J5 | Where to start | the SysEx receiver `0x08B5` (ID and model checks just after), the command split `0x0919`, the address check `0x0E7A` with its tables at `0x0EAC` and `0x0EF8`, the RQ1 and DT1 tables at `0x093E` and `0x0A67`, reached through `0x83F5`; replies built at `0x8642`, `0x8660` | code |
| J6 | Traps | the handler tables disassemble as code: read them as tables of two-byte addresses, low byte first; the bytes `7E`/`7F` in the MIDI code are the Mono and Poly mode messages, not universal SysEx | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which S-220 versions exist besides 1.04, and what changed |
| Q2 | How the test mode in the code ([B5](#B5)) is entered |
| Q3 | Whether the program ROM is socketed on each model, and its part number |
| Q4 | Whether the sample memory is kept through power-off as the settings are; MAME battery-backs only the 8 KB RAM |
