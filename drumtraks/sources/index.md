# Drumtraks: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Sequential Circuits, Drumtraks Model 400 operation manual, with "400 Drumtraks MIDI Implementation" | CM400A, November 1983 (display summary and hidden functions dated 12/83); MIDI implementation 17 December 1983 | [polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf); [Vintage Synth Explorer](https://vintagesynth.com/sites/default/files/2017-05/DrumtraksOperationsManual.pdf) | panel, modes, hidden functions, specifications, MIDI, dump layout |
| D2 | Sequential Circuits, Model 400 Drumtraks preliminary service data | TN400-0, December 1983 | [polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf); [Internet Archive](https://archive.org/details/sequential_circuits_Drumtraks_SM) | theory of operation, chips, MIDI hardware, channels, EPROM replacement |
| D3 | Oberheim, DMX Revision 4 addendum, interface guide | Revision 4 | [Electrongate](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf) | the Drumtraks' clock rates as seen by a DMX |

Facts are paraphrased from these documents, not quoted. D1 and D2 are scans without a text layer, read by OCR, with
the MIDI tables checked against the page images.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS EPROM U206 (one 2764); no version string inside; shared as 0.5 (reported, unverified) | 8,192 bytes | `dc96a23be9da83d9284a6da2ac173bb84ccb3df84113c5ffd8332e74e5aee9e4` | a community EPROM read, shared publicly; the only source found, and MAME has no Drumtraks driver to check it against |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Tesseract](https://github.com/tesseract-ocr/tesseract) | reading the scanned manuals |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), built-in Z80 language | reading the OS EPROM ([quick start](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#ghidra-quick-start)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Wikipedia: Drumtraks](https://en.wikipedia.org/wiki/Drumtraks) | release, price, designers (Chris Meyer wrote the MIDI software), units built, LinnDrum chips |
| A2 | [Electronics & Music Maker, March 1984: Sequential Circuits Drumtraks](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581) | review by Warren Cann: MIDI with the Six-Trak and Prophet-T8, LinnDrum chips fitting, the select keys |
| A3 | [Electronic Soundmaker, May 1984: D is for Drum](https://www.muzines.co.uk/articles/d-is-for-drum/3314) | survey with the Drumulator and DX |
| A5 | [Vintage Synth Explorer: Drumtraks](https://vintagesynth.com/sequential-circuits/drumtraks) | overview |
| A6 | [polynominal.com: Drumtraks](https://www.polynominal.com/site/studio/gear/drum/sci_drumtraks/index.html) | an owner's page with both manuals and photos |
| A7 | [Full Bucket Music: DrumTraqs](https://www.fullbucket.de/music/drumtraqs.html) | a free plug-in recreation of the Drumtraks that simulates its Z80 system, with SysEx import and export; whether it runs Sequential's own program is not stated |
| A8 | [R-Massive: Drum Machine Sound ROM Decoder Suite](https://zine.r-massive.com/drum-machine-sound-rom-decoder-suite/) | a tool that decodes the sound EPROMs of several drum machines, the Drumtraks among them, to WAV |
| A9 | [MAME's LinnDrum driver](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | the LinnDrum's voice circuits, by m1macrophage; listed because the Drumtraks takes LinnDrum sound chips ([E&MM](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581)). No Drumtraks driver exists as of 28 Dec 2026 |
| A10 | [imijes/bass-something-2: Drumtraks research](https://github.com/imijes/bass-something-2/blob/main/docs/DRUMTRAKS_RESEARCH.md) (MPL-2.0) | notes for a Drumtraks recreation from Sequential's service data: the six sample channels and their ROMs, choke groups, interrupts, the sequencer's behaviour and its MIDI and SysEx; it cites a 1985 software-update note, TN400-1, not seen here |
