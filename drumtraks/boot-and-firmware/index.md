# Drumtraks: boot and firmware

## Firmware images

The program is one 2764 EPROM, U206, read from address 0 at reset (documented: [Sequential, Drumtraks service data, Dec 1983](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)).

| ID | Version | Date | What changed | Tag |
|---|---|---|---|---|
| V1 | the version the manual describes | November–December 1983 | the functions of the operation manual and the MIDI implementation of 17 Dec 1983 | documented ([operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| V2 | 0.4 | not found | omni and poly on 16 channels, pad-out MIDI, MIDI velocity | unverified: a seller of copied EPROMs claims it; no Sequential document found |
| V3 | 0.5 | not found | the last Sequential issued | unverified: a seller of copied EPROMs claims it; no Sequential document found |
| V4 | the image read here | not in the image | an 8,192-byte image of U206 from a community EPROM read, shared publicly as 0.5 ([R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1)) | the version reported (unverified); the image holds no version string (code) |

The functions credited to 0.4 are all in the December 1983 manual, so that manual may describe 0.4 or later
(inferred). The image read (V4) has a single source and no MAME driver to compare it with, so whether it is 0.5, or a
clean copy of any Sequential issue, is not known. No image is reproduced or linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the power-detect circuit holds reset for about a second after the supply rises, and only then lets the CPU write the battery RAM | documented |
| B2 | the unit starts in pattern mode with PATTERN # lit, pattern 00 in the right display, the left blank | documented |
| B3 | tempo 100 beats a minute; MIDI omni on; key events off; internal clock | documented |
| B4 | the program's reset at `0x0000`: writes `0x0F` to port `0xE4`, sets interrupt mode 1, puts the stack at `0x21FC`, clears RAM, and writes `0x54` to port `0xFF` (an 8253 mode word, inferred) | code; which RAM is cleared not recorded (the battery-backed songs survive power-off by B1, so presumably only the working area, inferred) |

### Hidden functions

The operation manual gathers these under "Hidden functions" (documented: [operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)).

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | INC + DEC held | memory remaining, per cent, in the left display | no | documented |
| K2 | **7 + 8 + 9 + INC + DEC** held together | clears all memory | everything | documented |
| K3 | both TEMPO keys held, ENTER, then INC/DEC | clock source: internal, 24, 48, 96, MIDI, shown by decimal points | no | documented |
| K4 | ENTER + 1, ENTER + 2 | clock out 24 (square) or 48 (pulse) | no | documented |
| K5 | ENTER + 3 | sends a MIDI program dump request | the receiving end's memory, if a dump comes back | documented |
| K6 | ENTER + 0, INC/DEC | MIDI channel | no | documented |
| K7 | ENTER + 4, ENTER + 5 | key events out on, off | no | documented |
| K8 | **ENTER + 8** | service: connects Clock In to Clock Out and halts if it fails | not stated | documented |
| K9 | **ENTER + 7** | service: connects MIDI In to MIDI Out and halts if it fails | not stated | documented |

In the firmware read the keys are scanned through port `0xF4`, but the routines behind these combinations were not
isolated by name (code); the table stays as documented. No key held at power-on is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the one EPROM: switch off and unplug, open the top panel, lift the old chip out evenly, fit the new one with its notch the same way, then test | documented ([service data](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)) |
| U2 | whether an update is under warranty depends on the version; old EPROMs went back to Sequential with an RMA form, and a damaged one was charged for | documented |
| U3 | sound ROMs are swapped the same way; LinnDrum chips fit | reported ([Electronics & Music Maker, March 1984](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581)) |
| U4 | recovery: refit the old EPROM (inferred) | inferred |

## Ghidra quick start

All rows: code (our reading of the image in [R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1)), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | the U206 EPROM, one 2764, 8,192 bytes, SHA-256 in [R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1); version reported as 0.5 (unverified), no version string inside |
| J2 | Language | `z80:LE:16:default` (built into Ghidra), base `0x0000` |
| J3 | Memory blocks | ROM `0x0000`–`0x1FFF`; RAM `0x2000`–`0x3FFF` (documented, [H3](https://wiki.jamtronix.com/drumtraks/hardware/index.md#H3)); the UART sits in memory near the top (documented, [A5](https://wiki.jamtronix.com/drumtraks/hardware/index.md#A5)); the 8253 and the latches are on Z80 I/O ports ([Q1](https://wiki.jamtronix.com/drumtraks/hardware/index.md#Q1)–[Q6](https://wiki.jamtronix.com/drumtraks/hardware/index.md#Q6)) |
| J4 | Entry points | reset `0x0000`; the tempo interrupt `0x0038` (`RST 38`, interrupt mode 1); the MIDI receive NMI `0x0066` (documented source, [N2](https://wiki.jamtronix.com/drumtraks/hardware/index.md#N2)). Seeded this way, auto-analysis finds 91 functions, about 79 % of the image |
| J5 | Where to start | the MIDI parser at `0x0AF3`; the receive-ring reader at `0x0D87`; the dump's nibble and byte senders at `0x0DC2` and `0x0DB0`; the marker builder at `0x0465`; the note table near `0x1F00`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/drumtraks/ghidra-labels.csv) |
| J6 | Traps | the panel, LEDs, timer and latches are `IN`/`OUT` ports, not memory, so name the port numbers; `0x1D00`–`0x1FFF` is tables, not code; there is only one image, so a byte error can't be found by comparison |

## Open questions

| ID | Question |
|---|---|
| Q1 | Version numbers and dates from a Sequential document, how a unit shows its version, and what differs between 0.4 and 0.5 |
| Q2 | What "halts" means for K8 and K9: does a pass return to normal play |
| Q3 | Whether the memory clear also resets the MIDI channel |
| Q4 | A second image of the OS EPROM, to check the one read byte for byte |
