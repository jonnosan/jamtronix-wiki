# Drumulator: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Drumulator service manual | version 1.0, 11 April 1983, with the external computer interface specification (revision 0, 19 May 1983), ECOs and a software release notice to March 1984, and the Pad Programmer instructions; the scan is from [The Emulator Archive](http://www.emulatorarchive.com/), named on its pages | [manuals.fdiskc.com](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf); [Internet Archive](https://archive.org/details/emu-drumulator-service-manual) | everything on these pages not marked reported |
| D2 | E-mu, Drumulator owner's manual | undated | [Wayback Machine copy of theemus.com](https://web.archive.org/web/20250709000635/https://www.theemus.com/documentation/drumulator/Drumulator_Owners_Manual.pdf) | cited; not read (the service manual summarises it by section) |
| D3 | Oberheim, DMX Revision 4 addendum, interface guide | Revision 4 | [Electrongate](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf) | the Drumulator's clock rates as seen by a DMX |

Facts are paraphrased from these documents, not quoted. D1's scans have no text layer and were read by OCR; one
handwritten line of its software release notice is partly illegible.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 3.00 program EPROM (file named 3.0, 840917), E-mu's 1984 copyright inside | 8,192 bytes | `bd9ae4d21ed562a07406c101a1cc14863acfacaf179f5d3994d6068c68e6cd02` | a dump shared in a public EPROM archive |

The sound ROMs were not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Tesseract](https://github.com/tesseract-ocr/tesseract) | reading the service manual's scanned pages |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), headless, `z80:LE:16:default` | the OS 3.00 image: auto-analysis, function list, strings, the reset and boot routines |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [HKA Design, Drumulator 8 Kits + MIDI](https://hkadesign.org.uk/d8km.html) | a replacement sound board with eight kits, P3.00 programs for each, MIDI clock; notes on E-mu's retrofit and switcher boards |
| A2 | [HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf) | installation (signal names, sockets), MIDI clock and notes, P3.00's shared channel and divider number, the POOF clear |
| A3 | [Wikipedia: E-mu Drumulator](https://en.wikipedia.org/wiki/E-mu_Drumulator) | release, price, sales, Digidrums |
| A4 | [Electronic Music Wiki: Drumulator](https://electronicmusic.fandom.com/wiki/Drumulator) | E-mu's MIDI In retrofit |
| A5 | [Electronics & Music Maker, June 1983: E-mu Drumulator](https://www.muzines.co.uk/articles/e-mu-drumulator/6047) | review: sounds, memory, sync, cassette, Dave Rossum as designer |
| A6 | [Electronics & Music Maker: Drumulator](https://www.muzines.co.uk/articles/drumulator/4713) | review |
| A7 | [Electronic Soundmaker, May 1984: D is for Drum](https://www.muzines.co.uk/articles/d-is-for-drum/3314) | survey: Drumulator, DX, Drumtraks; clock output, memory update |
| A8 | [Electronic Soundmaker: Oberheim vs Drumulator](https://www.muzines.co.uk/articles/oberheim-vs-drumulator/3222) | the Drumulator against the DX |
| A9 | [Sound On Sound: 30 years of E-mu](https://www.soundonsound.com/music-business/30-years-emu) | company history |
| A10 | [Vintage Synth Explorer: Drumulator](https://vintagesynth.com/e-mu/drumulator) | overview |
| A11 | [drumucass](https://sourceforge.net/projects/drumucass/) ([GitHub page](https://github.com/kmi9000/drumucass)) | Klaus Michael Indlekofer's tools for the Drumulator's data cassette format |
| A12 | [BenZonneveld/DrumulatorRomEditor](https://github.com/BenZonneveld/DrumulatorRomEditor) | a Windows sound ROM editor working with WAV files; source only, no notes |
| A13 | [Lemus em-drums-d](https://github.com/lemus-dev/lemus/tree/main/machines/drumulator) ([firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) | an emulator plug-in (AGPL-3.0) that runs E-mu's operating system 3.00, with the MIDI IN board, on a Z-80 (MAME's core) and models the board from the service manual's schematics; its firmware notes give OS 3.00's boot, interrupt table, display font, slider, sound table, MIDI receive and cassette routines with addresses (reported) |
| A14 | [ivop/am6070towav](https://github.com/ivop/am6070towav) | ROM-to-WAV decoder (FLTK GUI + CLI) for companded sample ROMs; its database lists the E-mu Drumulator banks alongside Linn, Oberheim DX/DMX and DrumTraks |
