# Access Virus TI: documented MIDI implementation

No Access document for the TI's SysEx was read for this folder. Nothing was tried on a unit.

## Sources

None for the TI. The TI keeps the frame and message numbers that Access documents for the classic models; those
documents and the messages they define are restated on the [Access Virus](https://wiki.jamtronix.com/virus/midi-documented/index.md) page. How
OS 5.1.7.00 handles them is taken from [Gearmulator](https://github.com/dsp56300/gearmulator)'s reimplementation of the
TI's control MCU (OsTIrus), since that MCU's code is not in the update package read.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 00 20 33 01 dd cc … F7`: Access's maker ID `00 20 33`, product `01`, device ID `dd`, message `cc`; the same frame as the classic models ([N1](https://wiki.jamtronix.com/virus/midi-documented/index.md#N1)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| N2 | Device ID | a message for another device ID is ignored; `10` is omni | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| N3 | USB | two virtual MIDI cables: cable 1 carries MIDI data, cable 2 the panel's echo for the editor. The MCU's start-up SysEx configures the USB mode and the DSP clock (44100 among its values) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

## Messages

| ID | Message | On the TI, OS 5.1.7.00 | Tag |
|---|---|---|---|
| W1 | `10`, `11` single and multi dumps | written to the unit; it sends no reply | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| W2 | `30`–`37` requests | each answered; a single bank request (`32`) and the multi bank request (`33`) answer with 128 dumps; `37` is streamed | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| W3 | `70`–`73` parameter change | `cc pp nn vv`: page, part, parameter, value | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

The pages the TI adds beside these, `6E` and `6F`, and its other undocumented messages are in
[midi-undocumented.md](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#messages).

## Where the unit differs from the documents

Nothing was tried on a unit, and no TI document was read to compare with.
