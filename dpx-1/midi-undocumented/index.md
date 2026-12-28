# Oberheim DPX-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**One message: an E-mu SysEx frame, `F0 18 … F7`, is taken in silently as Emulator II sample data** (code, 2.2).
Oberheim documents no SysEx of its own, and the code has none: besides that frame, only the sample dump standard
(`F0 7E`) is recognised, and it is the only SysEx that answers. There is no device inquiry and no vendor command set,
and **no remote panel**: the display is write-only latches that no SysEx reads back, and the keys are read from the
panel's own matrix, which no SysEx feeds. Everything else that is received is handled as documented
([midi-documented.md](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md#the-22-code-as-it-parses-midi)). Read from the 2.2 program; nothing was tried on a unit.

## Messages

| ID | Message | Direction | What it does | Tag |
|---|---|---|---|---|
| U1 | `F0 18 … F7` (`18` is E-mu Systems' maker ID) | in | accepted as Emulator II sample data: the detector for format `0x07` tests the SysEx buffer for `F0 18` and a closing `F7`, and that format's loader takes it ([file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#emulator-ii)); in no published chart. Whether it clears memory first, as a sample dump does, is not traced | code |
| U2 | any other SysEx | in | read to its `F7` and dropped, with no reply; this includes Oberheim's own maker ID, `10` | code |

## Standing hunts

| ID | Hunt | Result | Tag |
|---|---|---|---|
| H1 | Test, service or factory mode | present: a service menu of 16 tests, entered by holding keys at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#B7), [menu-map.md](https://wiki.jamtronix.com/dpx-1/menu-map/index.md#service-tests)); not reachable over MIDI | code |
| H2 | Remote panel, reading the display | absent: the display is write-only latches and no SysEx returns it | code |
| H3 | Remote panel, pressing keys | absent: keys are read from the panel matrix, and no SysEx feeds the key scan | code |
| H4 | Anything else | the E-mu frame (U1); nothing else hidden | code |

## How it was found

Read off line from the 2.2 EPROMs with Ghidra's 68000 module ([sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md#tools)). The MIDI receive
interrupt (`0x40f996`) fills a ring buffer; the parser `FUN_0040f76a` is a running-status state machine; on `F0` the
SysEx routine `FUN_0040fc4c` reads the header into the buffer at `0x1370` and the routine `FUN_004038fc` runs the six
format detectors against it ([file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#how-the-22-code-reads-each-format)). The two that test
the SysEx buffer are the sample dump standard's (`F0 7E`) and the E-mu frame's (`F0 18`); a message neither claims is
flushed to `F7`.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| N1 | A script can select presets and move samples, and nothing else: there is no message to press a key, read the display or ask the unit what it is | code |
| N2 | Sending an `F0 18` frame from an Emulator II tool to a DPX-1 is a sample load, not a no-op; treat it like a sample dump | code; inferred (its effect on memory) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout the E-mu frame must have for the loader to accept it, and whether it clears memory as it starts |
| Q2 | Does it send clock or anything else on MIDI OUT? |
| Q3 | What protocol does the CD-ROM interface use? |
