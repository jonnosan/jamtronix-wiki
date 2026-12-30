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

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 3.04, the three program EPROMs joined in label order (`-0`, `-1`, `-2`), for identification; not a memory image (the board puts `-2` at `6000`) | 12,288 bytes | `1b9dc44cd3dc0c7db54f1aa27d39bc92c7e7abb869f35f5c725d4748bd186c16` | a third-party dump shared publicly; one source only, no MAME driver or second dump to check it against |
| R2 | 3.04, EPROM `-0` (U76) | 4,096 bytes | `7554029f3b1ef3f4cf5fb6e77d0d559732d25b534afd53a22c7415a0b6017aba` | as R1 |
| R3 | 3.04, EPROM `-1` (U63) | 4,096 bytes | `ab3196916641aa7782ea03248f6507dce9a56e9595d8ecdb15aa36c820bbf861` | as R1 |
| R4 | 3.04, EPROM `-2` (U75) | 4,096 bytes | `dfda5a1fdfc99ec293bd05d928b68cab398dcaed33381b1ca772107b40d25d31` | as R1 |
| R5 | debug EPROM | 4,096 bytes | `cf20b1e5a784d3538f7776ba9220d87bbb9dd4fb94dd65feec5673bd3d3a82d3` | as R1; dumped, not yet disassembled |

The image carries no version string; the version is taken from the EPROM labels and agrees with the last documented release (ECO 217). No image is linked.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), Z80 language | the read above; labels in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsx/ghidra-labels.csv) |
| T2 | Reverb listing photo ([listing 103321584](https://reverb.com/item/103321584)) | control positions and names for [panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsx/panel.json) |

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
