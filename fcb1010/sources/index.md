# Behringer FCB1010: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Behringer, *MIDI Foot Controller FCB1010 User Manual* | 16 pages, PDF created March 2013; 1,736,985 bytes, SHA-256 `6b80a4d7a61799b231721b4d149c27ddac2845bb5d7794d928a3761979353cfc` | the copy in [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib/blob/master/doc/fcb1010_p0089_m_en.pdf) (`doc/fcb1010_p0089_m_en.pdf`) | controls, functions, global configuration, power-on keys, self-test, calibration, factory reset, chart, specifications |
| D2 | Behringer, *FCB1010 SysEx File Structure* | 3 pages, 2003; 18,188 bytes, SHA-256 `f8b5008513c39ef7cc44e93eab28d70e8eb0bc435c68fe309954a8dde2320b37` | [a retailer's copy](https://cachepe2.samedaymusic.com/media/FCB1010_SysEx_Structure-2c6634e4d8b813c58d175d05a0def4d2.pdf) | dump header, packing, preset layout, channel addresses |
| D3 | *FCB1010 UnO v.1.0.4 User Guide* | UnO 1.0.4 | [fcb1010.eu](https://www.fcb1010.eu/downloads/FCB_UnO_v1_0_4_UserGuide.pdf) | UnO's power-on memory initialise and global settings |
| D4 | *UnO2* firmware and ControlCenter manual | — | [fcb1010.eu](https://www.fcb1010.eu/) | UnO2's remote control and licensing |
| D5 | UnO changelog | to v1.0.4 (10 Dec 2013) | [uno_changelog.txt](https://www.fcb1010.eu/downloads/uno_changelog.txt) | dump sizes and acknowledge, the calibration side effect |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Bytes | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Behringer 2.4.1B, for a 27C256 | 32,768 | `469d2356fb6dc489aa70d3959f3e057700aac77f7eafc178181233d586b21fb2` | a public firmware collection |

Its 27C512 image (65,536 bytes) is the same 32 KB twice.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | `pdftotext` | reading D1 and D2 |
| T2 | [SDCC](https://sdcc.sourceforge.net/) | the compiler [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) builds with (not run here) |
| T3 | an 8051 disassembler | reading R1 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) | from-scratch 8051 firmware APIs for the FCB1010 (display, LEDs, keys, relays, pedals, EEPROM, MIDI) with the peripheral map; public domain, unfinished (2019) |
| A2 | [fcb1010.eu: UnO firmwares](https://www.fcb1010.eu/uno.html) | the UnO, UnO2, UnO4Kemper and FCB-505 replacement firmwares; FAQ on the OTP PROM |
| A3 | [UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt) | UnO's changes to dumps and calibration |
| A4 | [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom) | another replacement firmware, revisions 1.1–3.2 |
| A5 | [el34world: FCB1010 UnO chip mod](https://el34world.com/Misc/Music/FCB_1.htm) | photos of the PROM swap; the optical pedals |
| A6 | [Cantabile forum: improved ROM thread](https://community.cantabilesoftware.com/t/behringer-fcb1010-improved-rom/4185) | owners on the replacement firmwares; a "factory mode" by held switches |
| A7 | linuxaudio.org wiki: FCB1010 ([archived copy, 20 Jul 2026](https://web.archive.org/web/20260720041059/https://wiki.linuxaudio.org/hw/behringer_fcb1010)) | editors and links (2013) |
| A8 | [riban-bw/fcb1010](https://github.com/riban-bw/fcb1010) | Python code that reads and writes the SysEx dump (the global channels and the 100 presets) through a CSV file; tested with firmware 2.5 only |
| A9 | [FCB1010 Editor (fcb1010.online)](https://fcb1010.online/) | a free browser editor for the unit's setup |
| A10 | [ludij/fcb1010](https://github.com/ludij/fcb1010) | a Web MIDI simulation of the panel; sending its state to a unit as SysEx is not yet done |
| A11 | [mackatack/FCBInfinity](https://github.com/mackatack/FCBInfinity) | a rebuild of the internals around a Teensy, with an LCD, extra buttons and LEDs; source and schematics (2013) |
| A12 | [JamesRyanATX/fcbnerd](https://github.com/JamesRyanATX/fcbnerd) | a macOS tool that maps the pedals' MIDI messages to computer actions |
| A13 | [fcbtool](https://github.com/trafficpest/fcbtool) | ncurses tool that receives/sends the FCB1010 SysEx dump, parses it, converts to/from CSV; says it ports Brian Walton's Python dump functions to C |

We found no published stock firmware image, disassembly, schematic or service manual.
