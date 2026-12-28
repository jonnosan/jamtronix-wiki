# Clavia Nord Rack 2: undocumented MIDI

## Summary

For the Nord Lead 2X OS, [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) read the SysEx
handler and found message types Clavia's manual leaves out: dumps aimed at one part, a second multi-dump type, and a
request that makes the unit play back a part's controllers as CCs. Whether the Nord Lead 2 and Rack 2 OS 1.06 has the
same handler is not known. Nothing here was tried on a unit.

## Messages

All for the 2X OS; addresses are in its RAM image as the analysis gives them.

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 33 dd 04 33`–`36 ss <data> F7` | a dump to part 0–3 directly, whatever part is selected; a single-sized body (`ss` < 99) or a multi-sized one | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| U2 | `F0 33 dd 04 3D ss <data> F7` | a multi dump to the edit buffer through another routine than type `1E`; perhaps for bulk transfers or factory reset | reported; its purpose inferred there |
| U3 | `F0 33 dd 04 1C 0p F7` | makes the unit send the CCs of part `p` (portamento, volume, balance and CCs 15–21 among them) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| U4 | patch requests for banks 5–10 | the 2X stores ten banks but its manual documents requests for 1–4 only; [KnobKraft](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Clavia_Nord_Lead.py) warns that `14` would be bank 10 yet is the controllers request | reported |

### Handler facts

| ID | Fact | Tag |
|---|---|---|
| H1 | The header is checked for maker `33`, the device ID and model `04`; the body is decoded two nibbles a byte by a routine at `1010A8` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H2 | SysEx bytes go into a 4,096-byte ring; a longer message is dropped | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H3 | The SysEx handler is at `101660`; MIDI arrives on the 68331's serial port (31,250 baud), one interrupt per byte | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H4 | Received clock and start/continue (the same routine for both) are handled; other real-time bytes ignored | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| H5 | Master tune is set only from the panel: a multi dump's system bytes are saved and put back | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |

## How it was found

By the Gearmulator authors, disassembling the 2X's 512 KB ROM with the code relocated to RAM, as described in [their analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md). No firmware was read for this folder.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Nord Lead 2 / Rack 2 OS 1.06 takes U1 to U3 |
| Q2 | Whether either OS answers a Universal Identity Request, or has a test mode |
| Q3 | What message types 4 to 8 and 10 to 12 of the 2X's internal event table do |
