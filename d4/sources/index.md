# Alesis D4 and DM5: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, D4/DM5 Drum Modules Service Manual | V1.00, 17 Oct 1995 (pages dated 19 Feb 2003) | [ManualsLib](https://www.manualslib.com/manual/1662669/Alesis-D4.html) | circuit description, parts lists, self tests, reinitialise, updates, software history, the MIDI implementation (D4 1.04 of 3 Apr 1992 and DM5 1.01) |
| D2 | Alesis, DM5 Reference Manual | the copy on alesis.com | [alesis.com](https://www.alesis.com/rscdn/1580/documents/alesis_dm5_refmanual.pdf) | panel, pages, MIDI backup, re-initialise, version display, outputs |
| D3 | Alesis, D4 Reference Manual | not read here | [ManualsLib](https://www.manualslib.com/manual/207475/Alesis-D4.html) | listed for the D4's own panel |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | D4 1.04 | 65,536 bytes | `eacc9b3457f3a19e899d561b0bc56e210ee388b841ed85a9580133a8f4396613` | a dump shared by an owner (SHA-1 `558ea996…`); not in MAME, so there is no second set to check it against; the D4 copyright and screen text confirm it is a D4 program |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), 8051 language | the 1.04 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [suavekeith/Alesis_DM5_Editor](https://github.com/suavekeith/Alesis_DM5_Editor) | a Mac editor (and Logic plug-in) for the DM5's 21 kits, trigger setup and drum map over SysEx and NRPN, with dump timing |
| A2 | [MAME alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) | the HR-16, MMT-8 and SR-16 driver: the same 8031 family and sound chip, not the D4 |
| A3 | [MAME alesis_a.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp) | a partial model of the DM3AG sound chip |
| A4 | [Sound On Sound, Nov 1991: The Beat Box](https://www.muzines.co.uk/articles/the-beat-box/7521) | D4 review: 500 sounds, 21 drum sets, triggers |
| A5 | [Music Technology, Feb 1992: Alesis D4 Drum Module](https://www.muzines.co.uk/articles/alesis-d4-drum-module/939) | D4 review |
| A6 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no D4 or DM5 entry (28 Dec 2026) |
| A7 | [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis) | the list's Alesis heading: the SR18 only (28 Dec 2026) |
| A8 | [Edisyn: Alesis D4 and DM5 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/alesisd4) | a single-drumset patch editor for both units over SysEx and NRPN; its author notes the DM5 side untested on a unit |
| A9 | [JSynthLib AlesisDM5 driver](https://jsynthlib.sourceforge.net/apidocs/org/jsynthlib/synthdrivers/AlesisDM5/package-summary.html) | DM5 drivers and editors: edit buffer, single drumset, program change table, system info |
