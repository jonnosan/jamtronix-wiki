# Sony DPS-V55 and DPS-V77: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Sony, DPS-V55M Operating Instructions | MIDI chart version 1.0, 1 Mar 1998 | [ManualsDir](https://www.manualsdir.com/manuals/151933/sony-dps-v55m.html) | panel, System menu, reset, battery, specifications, MIDI chart |
| D2 | Sony, DPS-V77 Operating Instructions | MIDI chart version 1.0, 21 Aug 1995 | [ManualsLib (French site)](https://www.manualslib.fr/manual/81327/Sony-Dps-V77.html?page=92) | the V77's chart date and controller rows |
| D3 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | Sony's ID `4C` |

Facts are paraphrased from these documents, not quoted. Sony's separate MIDI guide for the DPS-V55, which carries the
SysEx details, was not found online.

## Firmware builds read

None. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp) names DPS-V55 build 1.02 (label
759-499-74), 128 KB, with its CRC and SHA-1.

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | [mehmooda/F2MC-16LX](https://github.com/mehmooda/F2MC-16LX) | a Ghidra processor module for the F²MC-16LX, a superset of the MB90641A's F²MC-16L core; also packaged in [Ghidra-Rare](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Fujitsu-F2MC16LX/blob/ghidra-rare/GHIDRA-RARE.md) |
| T2 | [MAME f2mc16](https://github.com/mamedev/mame/tree/master/src/devices/cpu/f2mc16) | an F²MC-16 core and disassembler with an MB90641A device |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME dpsv55.cpp](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp) | a skeleton driver (not working, no sound): CPU, crystal, EPROM, battery SRAM and its support chips, LCD wiring, the DSP's part |
| A2 | [Sound On Sound, Sep 1996: Sony DPS-V77](https://www.soundonsound.com/reviews/sony-dpsv77) | review: I/O, digital I/O, morphing, MIDI control sources |
| A3 | [Sound On Sound, Jan 1999: Sony DPS-V55M](https://www.soundonsound.com/reviews/sony-dps-v55m) | review: converters, the 52-bit engine shared with the V77, algorithms, memory |
| A4 | [altstrument](https://altstrument.org) | the custom-firmware directory: no DPS entry (28 Dec 2026) |
| A5 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Sony entry (28 Dec 2026) |
