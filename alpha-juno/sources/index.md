# Roland Alpha Juno-1 and Alpha Juno-2: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, SynthPlus 10 (HS-10) owner's manual | 1986; MIDI implementation chart version 1.1, 27 Jan 1986 | [roland.com](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf) | panel (the JU-1's, under the HS-10 name), operation, MIDI functions, the MIDI implementation (a scan, read by OCR) |
| D2 | Roland, SynthPlus 80 (HS-80) owner's manual | 1986 | [roland.com](https://cdn.roland.com/assets/media/pdf/HS-80_OM.pdf) | the 61-key model's features; its panel differs from the JU-2's, so it was not used for the drawing |
| D3 | Roland, JU-1/HS-10 service notes | December 1985 | [Internet Archive](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985) | specifications, parts list, circuit description, the power-on checks and test mode |
| D4 | Roland, MKS-50 owner's manual | — | [roland.com](https://cdn.roland.com/assets/media/pdf/MKS-50_OM.pdf) | the rack relative; listed, not used for facts here |
| D5 | Roland, MKS-50 service notes | — | [Internet Archive](https://archive.org/details/roland_MKS-50_SERVICE_NOTES) | the MKS-50's CPU and EPROM |
| D6 | Reverb listing 99665811, an Alpha Juno-2 | seen 31 Dec 2026 | [reverb.com](https://reverb.com/item/99665811) | the JU-2 panel drawing: a straight-on photo and close-ups |

No JU-1 or JU-2 owner's manual or JU-2 service notes were found as a public document. Facts are paraphrased from these
documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | JU-1 2.6U (IC10) | 16,384 bytes | `f80bdeaecb35bf34df3e5df6adac0a4a563fdbaea08eea56404b75fcdb5e0aec` (CRC32 `9797fd5b`, as MAME's) | a public firmware collection |
| R2 | JU-2 2.5U (IC24) | 16,384 bytes | `b548d6b2f201b77d493a78a72e4cd0ad401d938fbe3039fdd9de323dd648daf1` (CRC32 `13b9e68e`, as MAME's) | a public firmware collection |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | tesseract | OCR of the scanned owner's manuals |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's alphajuno driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp) | AJR's skeleton for the JU-1, JU-2, HS-80 and MKS-50: CPU, memory maps, LCD, key scanner; ROM sets; no sound |
| A2 | [llamamusic: MKS-50 zone](https://llamamusic.com/mks50/mks-50_info.html) | the Alpha Juno family's EPROM versions and fixes, the version display and RAM initialisation keys, specifications, repairs, SysEx tips |
| A3 | [Jeroen Oldenhof: OLED display for Alpha Juno-2](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/) | a patched JU-2 2.5 for an OLED display: the 8051 disassembly, the LCD's 2 × 8 addressing, the EEPROM fitting |
| A4 | [alanmarcero/OpenAM-AlphaJuno2](https://github.com/alanmarcero/OpenAM-AlphaJuno2) | a JUCE emulator of the JU-2 that runs a 16 KB EPROM on a cycle-timed 8032 with models of the MB87123 and IR3R05, and the PG-300 |
| A5 | [raybellis/mks50](https://github.com/raybellis/mks50) | a disassembly of the MKS-50's 2.1 program, with notes on its port and bank-select use and memory map |
| A6 | [ErroneousBosh/alphajuno](https://github.com/ErroneousBosh/alphajuno) and [ErroneousBosh/alphaOsc](https://github.com/ErroneousBosh/alphaOsc) | experiments on the Alpha Juno's oscillator |
| A7 | [mikerodd/june-21](https://github.com/mikerodd/june-21) | a Csound and Cabbage emulation that plays JU-1, JU-2 and MKS-50 tones |
| A8 | [chriswareham/alphajuno](https://github.com/chriswareham/alphajuno) | a GTK patch editor and librarian for the JU-1, JU-2 and MKS-50 |
| A9 | [banjomasterpete/alpha.ctrl](https://github.com/banjomasterpete/alpha.ctrl) | an open hardware SysEx controller for the Alpha Juno |
| A10 | [eliggett/cc2juno](https://github.com/eliggett/cc2juno) | turns MIDI CCs into Alpha Juno IPR SysEx, in a browser or on the command line |
| A11 | [christofmuc/MidiKraft-roland-mks50](https://github.com/christofmuc/MidiKraft-roland-mks50) | the KnobKraft Orm librarian's MKS-50 SysEx code |
| A12 | [madeinspace/move-juno-controller](https://github.com/madeinspace/move-juno-controller) | a SysEx editor and controller module for the JU-1, JU-2 and MKS-50 |
| A13 | [Skidlz/JUNO2](https://github.com/Skidlz/JUNO2) | a real-time Alpha Juno editor for DOS |
| A14 | [Wikipedia: Roland Alpha Juno](https://en.wikipedia.org/wiki/Roland_Alpha_Juno), [Vintage Synth Explorer: Alpha Juno-1](https://www.vintagesynth.com/roland/alpha-juno-1) and [Alpha Juno-2](https://www.vintagesynth.com/roland/alpha-juno-2) | overview |
| A15 | [altstrument](https://altstrument.org) and the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware) | no Alpha Juno entry in either (checked 31 Dec 2026) |
