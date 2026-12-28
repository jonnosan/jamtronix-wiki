# Roland TR-626 and TR-505: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, TR-626 owner's manual | 1987 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf) | modes, initialisation keys, level and pitch reset, memory card, tape, MIDI pages, SysEx transfer procedure, Roland's generic exclusive-message pages |
| D2 | Roland, TR-626 service notes | 1st edition, Sep 1987 | [Polynominal's copy](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf) | specifications, CPU change information, parts list, block diagram, circuit description, sound-ROM map, troubleshooting, MIDI implementation and chart (Jul 1987) |
| D3 | Roland, TR-505 owner's manual | 1986 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-505_OM.pdf) | modes, initialisation keys, MIDI pages |
| D4 | Roland, TR-505 service notes | 1st edition, June 1986 | [Polynominal's copy](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf) | specifications, block diagram, CPU port table, test program 1.0 and 1.1, MIDI implementation and chart |

All four are scans without a text layer; they were read by OCR and the tables checked against the page images.
Facts are paraphrased, not quoted.

## Firmware builds read

None. No image of either program is public.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's TR-505 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) | a skeleton by AJR: HD6301Y0A in single-chip mode, MB63H114, the sound ROM's hash, the two CPU parts and their serial ranges; not working, no program dump |
| A2 | [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) | a plugin that plays the TR-505 and TR-626 sound ROMs, with measured note maps, rates, envelopes, voice groups and pan ([TR-626 analysis](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-626.md), [TR-505 analysis](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-505.md)) |
| A3 | [HKA Design, TR-626 ROM expansion](https://hkadesign.org.uk/tr626expansion.html) | the TR-626 sound ROM's layout and pin swap; a four-bank replacement board ([install manual](https://hkadesign.org.uk/tr626expansion/tr626expansion-manual.pdf)) |
| A4 | [HKA Design, TR-505 ROM expansion](https://hkadesign.org.uk/tr505expansion.html) | the TR-505 sound ROM's pinout and layout; a four-bank replacement board ([install manual](https://hkadesign.org.uk/tr505expansion/tr505expansion-manual.pdf)) |
| A5 | [Polynominal, Roland TR-626](https://www.polynominal.com/roland-tr626/) | overview, CPU and ROM parts, battery, a factory-reset key pair, mods |
| A6 | [Polynominal, Roland TR-505](https://www.polynominal.com/roland-tr505/) | overview, CPU part, factory reset, trigger-out mod |
| A7 | [Wikipedia: Roland TR-505](https://en.wikipedia.org/wiki/Roland_TR-505) | history, sounds, modifications, references |
| A8 | [Vintage Synth Explorer: Roland TR-626](https://www.vintagesynth.com/roland/tr-626) | overview |
| A9 | [Vintage Synth Explorer: Roland TR-505](https://www.vintagesynth.com/roland/tr-505) | overview |
| A10 | [Music Technology, Nov 1987: Roland TR-626](https://www.muzines.co.uk/articles/roland-tr626/2125) | review: outputs, memory card, MIDI, price |
| A11 | [Making Music, Dec 1987: Roland TR-626](https://www.muzines.co.uk/articles/roland-tr626-drums/13276) | review |
| A12 | [Sound On Sound, Nov 1998: Roland TR-626](https://www.soundonsound.com/reviews/roland-tr626) | retrospective: launch, trigger out, voice groups, SysEx dump |
| A13 | [Sound On Sound, Apr 1986: Beat Box](https://www.muzines.co.uk/articles/beat-box/1393) | TR-505 review |
| A14 | [R-Massive: Roland TR-505 Sound ROM Creator](https://zine.r-massive.com/roland-tr-505-sound-rom-creator/) | decoder/encoder tools (v0.50) for TR-505 sound-ROM content, aimed at authoring 512 KB images for HKA's 4x bank expansion; page only (link to the tool, not to a ROM image) |
