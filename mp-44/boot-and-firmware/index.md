# MIDItemp MP-44: boot and firmware

## Firmware images

| ID | Build | What is known | Tag |
|---|---|---|---|
| V1 | 0.92 | the version of one owner's unit; other owners' units in the same thread were on 1.x | reported ([VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152), through a search summary) |
| V2 | 1.04 | the reviewed unit, December 1990; packetised SysEx failed in the review | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| V3 | 1.09 | named by MIDItemp to the reviewer as the next release, with an improved manual and firmware; an image so labelled, "floppy drive version", on a 27C256, is in a public EPROM collection on the Internet Archive (not linked: MIDItemp did not publish it) | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the label inferred from the collection's file list; code (read, [R1](https://wiki.jamtronix.com/mp-44/sources/index.md#R1)) |

The same collection holds a set of firmware updates for MIDItemp's later MP series, whose models (MP-22, MP-88, PMM-88,
MT-16X) are covered by a later owner's manual ([ManualsLib](https://www.manualslib.com/manual/2618562/Miditemp-Mp-22-W.html))
that does not name the MP-44. "Floppy drive version" suggests an MP-44 without a floppy drive existed (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Switch on at the front panel | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| B2 | With Installation (matrix function 88) set, the unit loads `Assign.asg` from the floppy and the songs it lists; then a Job can be called over MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| B3 | Reset at `0x80A3` sets the stack, waits, calls the start-up at `0x8110` and jumps to the main program at `0xE6B6`; the NMI and IRQ handlers are copied to RAM (`0x16A0`, `0x16C2`) | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | none known | no key held at switch-on, test mode or reset is described anywhere found, and no test-mode text is in the 1.09 code | — | not known; code (no test text) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the EPROM in its socket with one burned with the new version | reported ([VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152)) |
| U2 | Function 88 in sequencer mode opens a disk dialogue that lists .MPF files and loads extra functions from them, formatting among them; whether an .MPF file can replace the OS is not known | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| U3 | No update over MIDI is reported | not known |

## Ghidra quick start

For your own session on your own copy of 1.09 ([R1](https://wiki.jamtronix.com/mp-44/sources/index.md#R1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mp-44/ghidra-labels.csv),
a first-pass file naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 27C256's 32,768 bytes, a plain image; hash in [sources.md](https://wiki.jamtronix.com/mp-44/sources/index.md#R1) | code |
| J2 | Language | Ghidra's built-in `6502:LE:16:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x8000`–`0xFFFF`, the image; RAM and I/O `0x0000`–`0x7FFF`; mark `0xBA00`–`0xC0FF` as I/O over the ROM ([A3](https://wiki.jamtronix.com/mp-44/hardware/index.md#A3)) | code; inferred (the exact range) |
| J4 | Entry points | reset `0x80A3`; NMI `0x16A0` and IRQ `0x16C2` are in RAM, filled at start-up; a table of jumps at `0x8000` | code |
| J5 | Where to start | the MIDI engine `0xE903` (port in X), its output writer `0xE9F3`, the SysEx buffer `0xEB0C`; RAM: per-port status at `0x19E9` and `0x1A7E` | code |
| J6 | Traps | bytes the program writes inside the ROM window (`0xBA00`–`0xC0FF`) are I/O, not ROM data | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Where exactly the I/O decode cuts into the ROM window ([A3](https://wiki.jamtronix.com/mp-44/hardware/index.md#A3)) |
| Q2 | What an .MPF file holds: code run by the unit, or settings for code already in the EPROM |
| Q3 | Every version after 1.09, and whether a version without the floppy drive existed |
| Q4 | Whether there is a test mode, a factory reset of the battery RAM, or a key held at power-on |
| Q5 | How the RAM is expanded to 4 MB |
| Q6 | An owner's manual for the MP-44 itself: none was found online |
