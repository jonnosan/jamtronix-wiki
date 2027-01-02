# Lexicon JamMan: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM | on the main board, read by the Z80; size and socket not found. The author describes it as small, with a jumper that doubles the space | none named | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |
| V2 | Program image read | 32 KB, 0x0000–0x7FFF | start-up text "JamManEnhanced", "c. 1994", no version number; stock or later build not known; it does not match the controller map of "JamMan Special" 0.4 | code; reported (0.4's map: [Stec's change list](https://web.archive.org/web/20070904163557/http://www.stecrecords.com/gear/jamman/_04Manual/Changes.htm)) |

Lexicon published no image or version list.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | outputs muted while power settles; the unit starts in the mode the MODE knob points at, with program changes on channel 1 | documented; that nothing else is kept inferred |
| B2 | no DRAM test at power-on; the diagnostics menu has one | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| B3 | in the image read, reset runs 0x006C: interrupts off, the USART reset and set up, interrupt mode 1, stack at 0xFFFF, then initialisation | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **RESET/BYPASS + FUNCTION** | User Diagnostics: "d" shows; the MODE knob picks an item, RESET/BYPASS, FUNCTION or TAP runs it | no (nothing is stored) | documented (the channel procedure); reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |

### Diagnostics items

| ID | Item | MODE position | What it does | Tag |
|---|---|---|---|---|
| G1 | 0 | SAMPLE | encoder test | reported |
| G2 | 1 | PUNCH IN LOOP 24 | switch test | reported |
| G3 | 2 | PUNCH IN LOOP 16 | SRAM test | reported |
| G4 | 3 | PUNCH IN LOOP 12 | WCS test | reported |
| G5 | 4 | PUNCH IN LOOP 8 | interrupt test | reported |
| G6 | 5 | PUNCH IN LOOP 6 | ROM test | reported |
| G7 | 6 | PUNCH IN LOOP 4 | DRAM test through the Lexichip; finds 256 K or 1 M parts; a failure flashes a 4-bit code, one bit per chip U20–U23 | reported |
| G8 | 7 | PUNCH IN LOOP 3 | burn-in: items 2–6 in a loop until one fails or power is removed | reported |
| G9 | 8 | ECHO | audio in and out test | reported |
| G10 | 9 | PHRASED LOOP 3 | back to normal play | documented |
| G11 | 10 | PHRASED LOOP 4 | read the error log | reported |
| G12 | 11 | PHRASED LOOP 6 | MIDI loop-back test | reported |
| G13 | 12 | PHRASED LOOP 8 | MIDI troubleshooting tool | reported |
| G14 | 13 | PHRASED LOOP 12 | sine-wave generator | reported |
| G15 | 14 | PHRASED LOOP 16 | the last test's result and codes (1: 5555 pattern, 2: AAAA pattern, 3: address test) | reported |
| G16 | 15 | PHRASED LOOP 24 | MIDI configuration: the program-change channel, 0 (off) or 1–16 | documented |

Results: "+" passed, "−" failed, a small "r" while a long test runs (reported). All reported rows are from
[Looper's Delight's copy of the service manual's diagnostics](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update was issued by Lexicon and no loader is documented; a new program means a new ROM | inferred |
| U2 | Bob Sellon, the JamMan's programmer, planned a Stec ROM upgrade in 1997 (a larger ROM via the doubling jumper; an optional EEPROM kit for settings; factory upgrades for memory and converter filters; up to 120 s of memory with one more chip and larger RAMs), and looked at a flash ROM for updates over MIDI; whether it shipped is not known | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |
| U3 | changing the ZIP DRAMs: the bevelled corner faces the rear; handle them as static-sensitive | documented |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/jamman/ghidra-labels.csv) (20 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 32,768-byte image ([R1](https://wiki.jamtronix.com/jamman/sources/index.md#R1)) | code |
| J2 | Language | Ghidra's built-in `z80:LE:16:default`, raw binary | code |
| J3 | Memory blocks | the image at `0x0000`; RAM `0xE000`–`0xFFFF`; one byte at `0xA000` (panel); in the I/O space `0xE000`–`0xE001` (the USART) | code |
| J4 | Entry points | reset `0x0000`, on to `0x006C`; the mode-1 interrupt `0x0DA8`; NMI `0x0066` | code |
| J5 | Where to start | the MIDI parser `0x0E24`; program change `0x13E3`; control change `0x1879` and its table `0x19DA` | code |
| J6 | Traps | the same number means two things: memory `0xE000` is the MIDI ring, I/O `0xE000` the USART. The panel code `0x5036` jumps through IY, and the controllers through the helper `0x698F`, so their handlers need references by hand | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The ROM's socket, and whether the image read is Lexicon's stock program |
| Q2 | The Z80's clock |
| Q3 | How many "JamMan Special" ROMs were sold, and whether an image of one exists |
| Q4 | Which Lexichip generation is fitted |
