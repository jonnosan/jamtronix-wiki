# Simmons SDS 9: documented MIDI implementation

What Simmons documents, restated in our own words. Nothing was tried on a unit.

## Sources

The [SDS 9 user guide](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) (its contents page and opening
chapters; the copy read stops before the MIDI chapter; the 56-page [owner's manual](https://www.manualslib.com/manual/1000929/Simmons-Sds-9.html) was not read), and reviews in
[Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117) and
[Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359). Details in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Interface | MIDI In and MIDI Out, built in; assignable voice changes and note values | documented |
| N2 | Enabling | MIDI is off until enabled from MIDI mode (the third mode on the MODE button) | documented (the guide's chapter titles and mode description) |
| N3 | SysEx frame | not found in the documents read | not known |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Notes out | each pad plays a note on another instrument, the note per drum assignable | guide, reviews | documented; reported ([Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359)) |
| M2 | Notes in | a keyboard or sequencer plays the SDS 9's voices, with dynamics | guide, reviews | documented |
| M3 | Program change | "voice changes" are assignable, so kits follow MIDI programs and send them | guide | documented; the detail not read |
| M4 | Kit, kit-sequence and MIDI data dumps | the guide has a chapter on dumping and loading kit data, the footswitch kit sequence and the MIDI settings over MIDI | guide contents | documented; format not read |
| M5 | Initialise MIDI | a function resets the MIDI settings to a documented initial state | guide contents | documented; the state not read |

## Where the unit differs from the documents

Nothing was tried on a unit, and no document read describes a firmware update over MIDI. What the 6.0 program does
with the documented messages, read off line (code; the image could not be re-checked byte by byte for this page):

| ID | Item | What the program does | Tag |
|---|---|---|---|
| W1 | Serial port | the 8031's own UART, interrupt-driven (handler at `0x3571`), set to 31,250 baud at `0x3828` | code |
| W2 | Real time | the parser drops system real-time bytes (`0xF8`–`0xFF`) before it looks at status | code |
| W3 | Notes in (M2) | on a note-on (`0x90`), the velocity is scaled against a stored level, `((velocity & 0x7F) × level) >> 8`, ORed with `0x80`, and written to `0x4006`, which the schematic wires to the bass drum's audio output (the first demultiplexer's output 6). The read has the voice chosen through the `0x6000` and `0x8000` blocks, but the schematic puts the ADC and the panel's 8255 there and the trigger pulses at `0x4001`–`0x4005`, so how other voices are struck is still open | code; reported (the wiring: [owner's schematic](https://archive.org/details/sm_SDS9-schematics), [hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#A7)) |
| W4 | Dumps (M4) | the guide names kit, kit-sequence and MIDI-settings dumps over MIDI, but no SysEx handler was found in the read: the `F0`…`F7` byte runs in the image are a table and instruction bytes. The dump code is still to be found | documented (the dumps); code (not found in the read) |
| W5 | Tape | the tape input and MIDI in share the serial port's receive pin, and tape out is MIDI out filtered, so the cassette dump is presumably the same serial data as the MIDI dump | reported (the circuit: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)); inferred (the format) |
