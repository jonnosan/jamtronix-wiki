# Casio FZ-10M: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Casio FZ-1 owner's manual | 1987, scanned | [manuals.fdiskc.com](https://manuals.fdiskc.com/tree/Casio/Casio%20FZ-1%20Owners%20Manual.pdf) | modes, MIDI functions, dumps, specifications |
| D2 | Casio FZ-1 service manual and parts list | April 1987 | [Rainer Buchty's FZ page](http://www.buchty.net/casio/) | chips, diagnostic program, System Tools at power-on |
| D3 | Casio FZ-1 data structures and programmer's reference (translated by Casio's overseas division) | undated | [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1/blob/master/Casio%20FZ-1%20Data%20Structures.pdf); [Rainer Buchty's FZ page](http://www.buchty.net/casio/) | the MIDI and port transfer protocol, disk layout, program files |
| D4 | Casio FZ-20M service manual and schematics | — | [Florian Anwander's page](http://www.florian-anwander.de/casio_fz20m/) | the FZ-20M (listed, not read in full) |
| D5 | Sound On Sound review of the FZ-20M | August 1989 | [muzines.co.uk](https://www.muzines.co.uk/articles/casio-fz20m-sampler/5621) | SCSI, HDD Operator, ROM and disk |
| D6 | Micro Music, "FZ Update" | February 1990 | [muzines.co.uk](https://www.muzines.co.uk/articles/fz-update/5346) | memory and prices of the three models |

Facts are paraphrased from these documents, not quoted. Documents D1 to D3 are for the FZ-1.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | none | — | — | no image was read |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Tesseract OCR | reading the scanned manuals |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Rainer Buchty: Casiorama](http://www.buchty.net/casio/) | hardware, I/O map, ROM routines, disk format, Linux toolkit, SIMM and IDE upgrades |
| A2 | [Rainer Buchty: FZ-1 disk format](http://buchty.net/casio/fz1-diskformat.html) | geometry, management sectors, directory, file types |
| A3 | [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp) | FZ-1, FZ-10M and FZ-20M driver by Devin Acker: chips, memory and I/O map, ROM versions, disk format |
| A4 | [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) | disk image tools: format, list, put files, WAV to voice, build full dumps ([blog post](https://blog.jacobvosmaer.nl/0057-fz-1-images/)) |
| A5 | [stdjon/fzutility](https://github.com/stdjon/fzutility) | reads FZ dump files into XML and WAV |
| A6 | [Deftaudio/Casio-FZ-1](https://github.com/Deftaudio/Casio-FZ-1) | FZDUMP2026 parallel-port transfer, a 1 MB board, OLED display, floppy-emulator set-up |
| A7 | [Dreambrother7/FZ1oledlc](https://github.com/Dreambrother7/FZ1oledlc) | OLED replacement display that listens to the LCD bus |
| A8 | [Florian Anwander: Casio FZ-20M](http://www.florian-anwander.de/casio_fz20m/) | FZ-20M service manual and board scan |
| A9 | [Vintage Synth Explorer: Casio FZ-1](https://www.vintagesynth.com/casio/fz-1) | specifications |
| A10 | [soundprogramming.net: Casio FZ-10M](https://soundprogramming.net/samplers/casio/casio-fz-10m/) | specifications |
| A11 | [filib.io: Notes on a 1987 Sampler's Firmware](https://filib.io/posts/2026-05-31-notes-on-a-1987-samplers-firmware.html) | a Ghidra read of the FZ-1 program: the interleave, the reset vector, voice allocation, one load and save path for disk, port and SysEx; and [the tools post](https://filib.io/posts/2026-05-29-tools-for-a-1987-sampler.html) |
| A12 | [philipcunningham/fizzle](https://github.com/philipcunningham/fizzle) | a CLI and [browser editor](https://philipcunningham.github.io/fizzle/) that turns WAV and SFZ into FZ voices, full dumps and disk images; tested mainly on an FZ-10M |
| A13 | [reubenfinger/FZED](https://github.com/reubenfinger/FZED) | optional software, loaded from disk, that puts the voice under real-time MIDI control (filter, envelopes, LFOs, a mod matrix), with a browser editor; tested on the FZ-1 |
| A14 | [dean-musson/FZ-Editor-Librarian](https://github.com/dean-musson/FZ-Editor-Librarian) | a desktop editor and librarian for the FZ series over MIDI |
| A15 | [DigitalArtDeco/FW_VZ_FZ_HS-XE](https://github.com/DigitalArtDeco/FW_VZ_FZ_HS-XE) | an ESP32 OLED replacement for the display of Casio VZ and FZ and Hohner HS models, hardware and firmware |
