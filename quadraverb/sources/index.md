# Alesis QuadraVerb Plus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis QuadraVerb owner's manual | V1 | archive.org (uploaded by the textfiles.com manual library): https://archive.org/download/QuadraVerb_V1_owners_manual/QuadraVerb_V1_owners_manual.pdf | channels, program change, modulation, configurations, the general CC list, the panel, digits, STORE and compare |
| D2 | Alesis QuadraVerb Plus users manual addendum | 25 pp. | ManualsLib: https://www.manualslib.com/manual/207550/Alesis-Plus.html | the Plus configurations (resonators, ring modulator, sampling, multi-tap delay, auto-pan/tremolo) and their parameters |
| D3 | Bob Page, QuadraVerb SysEx / program format notes | 1989 | public document (textfiles.com mirror): https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy | commands `01`–`03`, the SysEx program dump format and the 7-to-8 bit packing. Credited to Bob Page, who published it under his name and asked to be credited |
| D4 | Alesis QuadraVerb Service Manual | 1.00, 28 Jun 1994, 46 pp. | quadraverb.nl: http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf (found through [Lemus's source list](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/sources.md)) | the circuit description, schematic, parts list, board revisions and software history |
| D5 | Music Technology review of the QuadraVerb Plus | April 1991 | [muzines](https://www.muzines.co.uk/articles/alesis-quadraverb-plus/813) | the Plus's release year and chip upgrade (README I7) |
| D6 | Sound On Sound competition offering the QuadraVerb Plus | February 1991 | [muzines](https://www.muzines.co.uk/articles/win-an-alesis-quadraverb-plus/7378) | the Plus's release year (README I7) |
| D7 | Home & Studio Recording review of the QuadraVerb | March 1989 | [muzines](https://www.muzines.co.uk/articles/alesis-quadraverb/1377) | the original's release year (README I7) |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | QuadraVerb Plus OS EPROM **v2.03** (`27C512`) | 65,536 bytes | `001799079b3234683a393a1ba7b313b345310276be7c642a97aa5d9ccc93e22e` | a community firmware archive; not an Alesis-issued download, so no link is given. Check your own copy against the hash. The hash is of the file as archived, with address lines A0–A7 reversed; put in order it is `d1f00ecec397ac7e7066b3f94220d49ca55faf1a87aa057d50c5e81825e37f54` |
| B2 | QuadraVerb Plus OS EPROM labelled **v2.00** (`27C512`); it shows `NUMBER: 2.01` | 65,536 bytes | `ed3f93316bfd3c9c0a5476ac69a3bfe490f248e5ca5935bd640bedde75ea80f3` | as B1; put in order it is `2ee155031283fe9f787868ee6c0e88998bfe68683ab73c8599be9dbdc32b348a`. Differs from 2.03 in most bytes in place: mostly moved code, same factory programs and pages |

The images themselves are never in this repo. Alesis issued no firmware download for the QuadraVerb, so no link to
an image is given; the versions, sizes and hashes are here so you can check a copy you obtain yourself.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra's 8051 module and a small 8051 disassembler | reading the images with their address lines put right (2.03 in full; the other compared) |

## Prior art

| ID | Project | Relevance |
|---|---|---|
| R1 | [Bob Page, QuadraVerb SysEx / program format notes](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy) (1989) | the QuadraVerb SysEx program format and the 7-to-8 bit packing are well covered by this long-standing public document (D3). editors build on the same format: [jbeuckm/Ctrlr-Quadraverb](https://github.com/jbeuckm/Ctrlr-Quadraverb), [maik365hd/quadraverb_free_browser_editor](https://github.com/maik365hd/quadraverb_free_browser_editor), [AngusOfStockholm/aux-editors](https://github.com/AngusOfStockholm/aux-editors) |
| R2 | [Lemus](https://github.com/lemus-dev/lemus) (AGPL-3.0; the [QuadraVerb plugin](https://lemusdev.org/al-fx-quad) and the [GT plugin](https://lemusdev.org/al-fx-quadgt)) | decoded the DASP 24's instruction set from firmware 1.07 and emulates the whole unit. The instruction format in [sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md) is its [DASP 24 document](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md), restated; its [research notes](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/research.md) also led us to the service manual. Read as documents; none of its code is used here |
| R3 | [quadraverb.nl](http://quadraverb.nl/downloads.htm) | keeps the service manual and other QuadraVerb documents available |
| R4 | [Temecula DSP QDV1](https://temeculadsp.com/qdv1) | a commercial plug-in: the eight configurations (the sampler among them), the factory algorithms and 90 factory programs, SysEx program and bank import, set beside recordings of a real unit |
| R5 | [CPU Quad](https://cpurecords.net/software/cpu-quad/) | a commercial plug-in reported to emulate the original QuadraVerb with firmware 1.07, at the hardware's clock |
| R6 | [repeat98/modwerk pull request #2203](https://github.com/repeat98/modwerk/pull/2203) (draft) | the factory programs on a model of the DSP, then 22 reverbs compiled for an Elektron Octatrack effect; emulator only ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md#O4)) |
| R7 | [jbeuckm/Ctrlr-Quadraverb](https://github.com/jbeuckm/Ctrlr-Quadraverb) | an unfinished Ctrlr editor panel |
| R8 | [maik365hd/quadraverb_free_browser_editor](https://github.com/maik365hd/quadraverb_free_browser_editor) | a single-file Web MIDI editor for the original and the Plus that reads written programs back to compare; tried on a simulated unit only |
| R9 | [AngusOfStockholm/aux-editors](https://github.com/AngusOfStockholm/aux-editors) | a browser editor for the QuadraVerb Plus, beside one for a Zoom pedal |
| R10 | [jlop/QuadraverbSysExTools](https://github.com/jlop/QuadraverbSysExTools) | an Android library of QuadraVerb SysEx commands |
| R11 | [quadraverb-docs](https://github.com/tymcode/quadraverb-docs) | OCR-corrected HTML transcription of the original QuadraVerb user manual (live site tymcode.github.io/quadraverb-docs); a readable alternative to the poor scans of the archive.org V1 manual already cited |
| R12 | [QuadEdit](https://sourceforge.net/projects/quadedit/) | C++ MIDI patch editor for the QuadraVerb GT (the page already cites the lemus GT work); BSD licence, source on SourceForge, alpha, last update Sep 2016; loads patches from the unit or raw SysEx and writes them back |

No earlier public write-up was found of the Plus firmware's note handling (the Note On dispatch behind the
playable Resonators) or of its 8051 memory layout.
