# Clavia Nord Rack 2: undocumented MIDI

## Summary

For the Nord Lead 2X OS 1.00, from a read of its 68331 code: the SysEx receiver takes message types Clavia's manual
leaves out: per-slot operations (`33`–`36`), a multi-like type behind two flags (`3D`), and a type (`1C`) that makes
the unit send a byte stream back, which [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)
reports as the part's controllers sent as CCs, consistent with the code, which did not decode the bytes. The read found no test or service mode and no remote panel. Whether the
Nord Lead 2 and Rack 2 OS 1.06 has the same receiver is not known: that OS was not read. Nothing here was tried on a unit.

## Hunts

Nord Lead 2X OS 1.00.

| ID | What was looked for | Result | Tag |
|---|---|---|---|
| S1 | Factory, test or service mode | **partly present**: no test, service or calibration strings (a release build) and no hidden engineering menu gated by a string; where pot and wheel calibration is kept was not found. A start-up routine walks a bit across the keyboard and port lines, likely a self test ([B5](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#B5)). The ROM's serial bootstrap loader, reachable from the running OS, loads an application into RAM over MIDI and runs it ([U4](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U4), [U5](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U5)) | code; the self test inferred |
| S2 | Remote panel: screen read and button inject | **absent as a MIDI feature**: the firmware reads the buttons (chip select 6), drives the LEDs and reads the knobs, but no SysEx reads the display or injects a key or knob. [Gearmulator](https://github.com/dsp56300/gearmulator)'s panel works on the emulator's own memory, not through the firmware | code |
| S3 | Anything else undocumented | SysEx types `1C`, `33`–`36` and `3D` ([U1](#U1)–[U3](#U3)); the 68331-to-DSP host-command protocol ([D5](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D5), [D6](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D6)), internal and not on MIDI; the 68-entry command table in RAM at `117C00` ([A7](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#A7)), not mapped | code |

## Messages

All for the 2X OS 1.00; addresses are in its RAM image.

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 33 dd 04 33`–`36 ss <data> F7` | an operation on one slot, the slot being the type minus `33`. [Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) reports it as a dump to part 0–3 directly, whatever part is selected, with a single-sized body (`ss` < 99) or a multi-sized one | code; the dump reported ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| U2 | `F0 33 dd 04 3D ss <data> F7` | handled like a multi dump, gated by two flags in RAM (A4 + `5A1F`, A4 + `5B46`). [Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) reports a multi dump to the edit buffer through another routine than type `1E`, perhaps for bulk transfers or factory reset | code; the routine reported and its purpose inferred there ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| U3 | `F0 33 dd 04 1C 0p F7` | `p` 0–3 selects a slot, and the unit sends a byte stream back, one byte at a time, through a sender routine at `1010D4`; the read did not decode what the bytes mean. [Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) reports them as the CCs of part `p` (portamento, volume, balance and CCs 15–21 among them), which is consistent with the code | code; the CCs reported ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| U4 | patch requests for banks 5–10 | the 2X stores ten banks but its manual documents requests for 1–4 only; in the code, request types `13`–`18` answer for banks E–J ([W3](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md#W3)); [KnobKraft](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Clavia_Nord_Lead.py) warns that `14` would be bank 10 yet is the controllers request | code; reported ([KnobKraft](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Clavia_Nord_Lead.py)) |
| U5 | [Gearmulator](https://github.com/dsp56300/gearmulator)'s own SysEx messages (its "Emu" types, numbered 90–96 in its `n2xstate.cpp`: Gearmulator's own numbering, for its plug-in only) | these act on the emulator's memory; the firmware has no handler for them, so a real unit does not take them | no handler: code; the numbering reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

### Handler facts

| ID | Fact | Tag |
|---|---|---|
| H1 | The header is checked for maker `33`, the device ID (against a byte at A4 + `19ED`) and model `04`; the body is decoded two nibbles a byte by its own routine | code for the check; the nibble routine reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H2 | SysEx bytes go into a 4,096-byte ring; a longer message is dropped | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H3 | The SysEx receiver is at `101660`; MIDI arrives on the 68331's serial interface (31,250 baud), one interrupt per byte | the receiver: code; the baud rate and interrupt reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H4 | Received clock and start/continue (the same routine for both) are handled; other real-time bytes ignored | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H5 | Master tune is set only from the panel: a multi dump's system bytes are saved and put back | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |

## How it was found

The 2X OS 1.00 image was read off line ([sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)): the 68331 code was disassembled with the OS relocated to RAM as the boot code places it (384 functions), the SysEx receiver at `101660` was read type by type, and both DSP programs were extracted and disassembled. The results were cross-checked against [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)'s n2x sources and its [firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md), whose authors disassembled the same 512 KB ROM. No unit was used.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Nord Lead 2 / Rack 2 OS 1.06 takes U1 to U3 |
| Q2 | Whether either OS answers a Universal Identity Request |
| Q3 | What message types 4 to 8 and 10 to 12 of the 2X's internal event table do |
| Q4 | What exactly U3's byte stream holds, what sets U2's two flags, and how the manual's request numbers (`0A`–`0E`, `14`) relate to the code's ([W3](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md#W3)) |
| Q5 | Which SysEx message, if any, starts the bootstrap loader ([Q5](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#Q5)) |
