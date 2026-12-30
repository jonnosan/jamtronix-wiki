# Roland SH-101: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, SH-101 owner's manual (Japanese and English) | 62 pp. scan, no text layer (read by OCR) | [roland.com](https://cdn.roland.com/assets/media/pdf/SH-101_OM.pdf) | panel drawing (page 3), controls, arpeggio, sequencer, hold, key transpose, connections, power, specifications |
| D2 | Roland, SH-101 service notes | 1 Nov 1982, 10 pp. | [Internet Archive](https://archive.org/details/synthmanual-roland-sh-101-service-notes) | block diagram, CPU program and flowchart, test mode, adjustments, parts list, circuit diagrams |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. The program is the TMP80C49P-6-7301 mask ROM ([V1](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#V1)); no image was read for this folder.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | tesseract | the text of the owner's manual scan |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) | a commented disassembly of the 80C49 program: ports, the LED decoder, the RAM layout with the sequence at `1B`–`7F`, the test-mode check, note priority |
| A2 | [Tubbutec SH-1oh1](https://tubbutec.de/sh-1oh1/) ([user manual](https://tubbutec.de/files/SH-1oh1_User_Manual.pdf), [installation manual](https://tubbutec.de/files/SH-1oh1_Installation_Manual.pdf)) | a commercial replacement CPU: MIDI in and out, accent, second ADSR, filter LFO, 32 sequences of 120 steps; fitted in a socket in place of the 80C49 |
| A3 | [cozycactus/sh-101](https://github.com/cozycactus/sh-101) | the SH-101 redrawn in KiCad: a Eurorack desktop version and Roland-size replacement boards traced from the service notes |
| A4 | [minisystem/SH101-MIDI-IO](https://github.com/minisystem/SH101-MIDI-IO) | a TRS MIDI jack board in place of the modulation-grip board, for the SH-1oh1 |
| A5 | [bjornlustic/SuperOS-101](https://github.com/bjornlustic/SuperOS-101) | a named replacement firmware for the SH-101; no files in it on 31 Dec 2026 |
| A6 | [Wikipedia: Roland SH-101](https://en.wikipedia.org/wiki/Roland_SH-101) and [Vintage Synth Explorer: SH-101](https://www.vintagesynth.com/roland/sh-101) | overview |
| A7 | [altstrument](https://altstrument.org) and [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#roland) | the custom-firmware directories: no SH-101 entry (31 Dec 2026) |
