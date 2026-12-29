# Access Virus: undocumented MIDI

## Summary

A Virus C flash dump was read for its fixed-bank 8051 code ([sources.md](https://wiki.jamtronix.com/virus/sources/index.md#R1)). The one undocumented format known is the OS update itself: Access ships it as
SysEx inside a MIDI file and never published its layout, and [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp)
decodes it back into a flash image. That is the format a custom OS would have to use to get in over MIDI. The Virus C's receiver, read from its code, takes it
as Gearmulator describes ([X4](#X4)); its handler for the parameter SysEx sits in a bank not yet read.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 00 20 33 01 dd tt mm ll <data> cs F7` | one OS update packet: `tt` names the image (below), `mm ll` count the packet within a sector, the data is the flash contents one nibble a byte, low nibble first, and `cs` is the sum of every byte from `tt` up to the checksum, AND `7F` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp)) |
| X2 | `tt` values | `50` Virus A; `53` Virus B OS; `54` Virus Rack and Classic (B); `55` Virus B demo; `57` Virus C; `58` Virus Rack XL (C); `59` Virus Classic demo | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp)) |
| X3 | packet numbering | four data packets per `mm` step; a packet with `mm` = `7F` closes a sector and gives the next sector's number in `ll`; `ll` = `7F` or `7E` there ends the file | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp)) |
| X4 | the receiver in the Virus C | after the header `F0 00 20 33 01`, it reads the packet's type byte, testing for `57` (Virus C, as in X2) and also `5F`, which X2 does not list; it checks each packet's checksum (low seven bits), tracks the sector and bank, and stops with WRONG BANK, CHECKSUM ERROR, BLOCK WAS MISSED, BLOCK INCOMPLETE or BANK WAS MISSED; at the end it refuses an update marked copy-protected, else asks for STORE | code |

## How it was found

From the decoder in [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp), which turns an Access update file into the image its Osirus plug-in boots. The bank layout the image fills is from [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) (see [boot-and-firmware.md](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#F1)). No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the type byte `5F` is, how the copy-protection mark is set in an update, and, and which bytes make a B "S" image differ from a "T" one (the OS 4.5 addendum says the wrong one is refused) |
| Q2 | Whether the 8051 OS has SysEx beyond Access's list: a memory read or write, or a panel or display message; the fixed bank has none, and the banked code holding the parameter SysEx is not read |
| Q3 | Whether the Virus answers a Universal Identity Request |
| Q4 | Which sectors an update writes, and whether a partial update (presets only, as the "second" files do) leaves the OS banks untouched |
