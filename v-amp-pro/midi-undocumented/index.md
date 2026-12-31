# Behringer V-AMP PRO and BASS V-AMP PRO: undocumented MIDI

Everything the firmware accepts or sends that no document we found describes. Both manuals' charts refer to a
separate "SysEx Documentation" from Behringer ([A1, A2](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md#sources)); it was not found, so some of
this may once have been documented there.

## Summary

The SysEx set is read from the V-AMP PRO 2.2.3 code; the BASS V-AMP PRO 1.09 has the same parser and grammar, with
56-byte presets. With it a script can read and write single presets or the whole memory without touching the panel,
set the channel, and **read 24-bit values from the DSP56364's memory**. Nothing in it writes the program chip.

## Messages

### Frame

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Frame | `F0 00 20 32 <dev> <cmd> <type> <data…> F7`; `00 20 32` is Behringer's maker ID | code |
| X2 | `<dev>` | the unit's MIDI channel, 0–15, or `7F` for any unit | code |
| X3 | `<cmd>` | `0D`, `11` or `7F`; anything else ends the message. `0D` stores received preset data in memory; `11` and `7F` load it into the edit buffer without storing | code |

### Types

| ID | Message after `<cmd>` | Function | Tag |
|---|---|---|---|
| X4 | `60 pp` | **request a preset**: the unit sends `F0 00 20 32 <ch> 11 20 pp 30 <48 bytes> F7`; `pp` 0–124 a stored preset, `7F` the edit buffer | code |
| X5 | `20 pp 30 <48 bytes>` | one preset, to slot `pp` or (with `7F`) the edit buffer; the length byte `30` is required (V-AMP PRO) | code |
| X6 | `21 7D <125 × 48 bytes>` | all presets, in order; the count byte `7D` (125) is required | code |
| X7 | `22 nn` | sets the MIDI channel to `nn` (0–15) | code |
| X8 | `25 <up to 16 bytes>` | 16 characters of text into external RAM `0x0010`–`0x001F`; bytes under `20` become spaces; what shows it was not traced | code |
| X9 | `7E hi lo nn` | **reads DSP memory**: the unit answers `F0 00 20 32 <ch> 11 3E hi lo` then `nn` values of three 7-bit bytes each, then `F7`. Address `(hi & 1F) × 128 + lo`; bits `60` of `hi` are passed on, presumably the memory space | code; inferred (the space) |
| X10 | `3E <7 bytes>` | a parameter packet, applied at once. That a reply to `7E` carries type `3E` suggests it writes an address and value in the same form | code; inferred (the form) |

On the BASS V-AMP PRO a preset is 56 bytes (`38`), not 48: its length byte was not checked.

### Sending

| ID | When | What goes out | Tag |
|---|---|---|---|
| X11 | after `60` or the panel's single-preset send | `F0 00 20 32 <ch> 11 20 pp 30 <data> F7`; data bytes are masked to 7 bits | code |
| X12 | after `7E` | `F0 00 20 32 <ch> 11 3E hi lo …` ([X9](#X9)) | code |
| X13 | MIDI THRU on | every received byte is echoed and the unit sends nothing of its own, replies included | code |

## How it was found

The serial interrupt (vector `0x0023`) collects bytes in a ring buffer; its state machine accepts `F0 00 20 32`,
then the channel or `7F`, then `0D`, `11` or `7F` (V-AMP PRO handler at `0xE230`). A later routine (`0xC5AA` on the
V-AMP PRO) reads the type byte and the data. The reply header is built at `0xFC8F`, each byte queued at `0xFAC8`;
the DSP read at `0xF13A` selects the DSP on P1.3, waits on P1.4 and shifts the command, the address and three
bytes over port 1. The BASS was matched to these by its identical start-up and parser shape. Nothing was sent to a
unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The `3E` packet's fields, and whether it writes DSP memory |
| Q2 | What bits `60` of the `7E` address select, and which DSP memory a preset's parameters live in |
| Q3 | Where the `25` text is shown |
| Q4 | The BASS's length byte for one preset (presumably `38`) |
| Q5 | The 48-byte (V-AMP PRO) and 56-byte (BASS) preset layouts beyond the name ([R1](https://wiki.jamtronix.com/v-amp-pro/file-formats/index.md#R1)) |
