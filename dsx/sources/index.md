# Oberheim DSX: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Oberheim, DSX Digital Polyphonic Sequencer service manual | February 1982 technical notes; schematics 1 Dec 1981; ECOs 201–203 | [Electrongate](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf) | improvements, test and calibration, the diagnostic cassette, cassette and sync circuits, computer interface, software history, connectors, parts, schematics |
| D2 | Oberheim, DSX engineering change orders 201 to 217, with the Revision 3.01 software installation guide | 1982 to 17 Sep 1984 | [Electrongate](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf) | software versions 2.10 to 3.04, EPROM labels, the update procedure, hardware changes |
| D3 | Oberheim, DSX Revision 3.01 software operation guide (P/N 950030) | 1 Apr 1984 | [Electrongate](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf) | 3.01 features: options page, punch in, copy, tape format changes, power-on state, CVs to OB-8 MIDI |
| D4 | Oberheim, DSX schematics: processor board (3 sheets), switch board, rear panel | 1 Dec 1981, drawings 1591A, 1592A, 1593A | [Electrongate](https://www.electrongate.com/obfiles/index.html) ([sheet 1](https://www.electrongate.com/obfiles/dsx_sch1.png), [2](https://www.electrongate.com/obfiles/dsx_sch2.png), [3](https://www.electrongate.com/obfiles/dsx_sch3.png), [switch board](https://www.electrongate.com/obfiles/dsx_sch5.png), [rear panel](https://www.electrongate.com/obfiles/dsx_sch6.png)) | chips, decoding, I/O, panel switch names |

Facts are paraphrased from these documents, not quoted. They are scans; our text comes from OCR checked against the
page images where a value mattered. A few ECO numbers and EPROM labels are not legible and are left out.

## Firmware builds read

None.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Electrongate: Oberheim documents](https://www.electrongate.com/obfiles/index.html) | hosts the DSX service manual, ECOs, the 3.01 guide and schematics, and lists a DSX test EPROM image |
| A2 | [DSX Hack](https://defectiverecords.com/?p=1847) (Defective Records) | a paid program ($40, with a free demo; no source published) that converts MIDI files into DSX sequences and merges as cassette audio, and plays CV and gate from them; needs DSX software 3.0 or later |
| A3 | [Encore Electronics OB8-MK](https://encoreelectronics.com/cont_ob8mk.html) | an OB-8 MIDI kit that also sends DSX notes out of the OB-8's MIDI port |
| A4 | [MAME ob8.cpp](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/ob8.cpp) and [obsx.cpp](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/obsx.cpp) | drivers for two of the synths the DSX plays; no DSX driver |
| A5 | [Wikipedia: Oberheim DSX](https://en.wikipedia.org/wiki/Oberheim_DSX) | overview: tracks, 6,000 events, the 37-pin parallel bus, battery-backed RAM |
| A6 | [Vintage Synth Explorer: Oberheim DSX](https://vintagesynth.com/oberheim/dsx) | overview, 1981, compatible synths |
| A7 | [MusicRadar: Blast from the past, Oberheim DSX](https://www.musicradar.com/news/blast-from-the-past-oberheim-dsx) | history, and DSX Hack as a modern route in |
| A8 | [Electronics & Music Maker, Sep 1983: Oberheim DX](https://www.muzines.co.uk/articles/oberheim-dx/6156) | the DX review, on the System's clock and the 37-pin parallel interface between sequencer and synth |
| A9 | [altstrument: Oberheim](https://altstrument.org/manufacturers/oberheim/) | lists Oberheim devices with alternative firmware; no DSX (28 Dec 2026) |
| A10 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | firmware list; no Oberheim heading (28 Dec 2026) |
| A11 | [MAME dmx.cpp](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) | a working driver for the DMX drum machine, the DSX's partner: the nearest emulator, Z80 like the DSX |
