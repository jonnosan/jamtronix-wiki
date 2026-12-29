# Oberheim Xpander and Matrix-12: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Oberheim, Xpander owner's manual | first edition, June 1984 | [SoundProgramming.net](https://soundprogramming.net/synthesizers/oberheim/oberheim-xpander) | panel, pages, MIDI pages, cassette, master reset, version page (a scan; read by OCR) |
| D2 | Oberheim, Xpander service manual | not dated in the copy read; parts list for main 1.0 and voice 1.0 | [SoundProgramming.net](https://soundprogramming.net/synthesizers/oberheim/oberheim-xpander) | boards, CPU link, calibration, SERVICE tests, software reset, parts list (a scan; read by OCR) |
| D3 | Oberheim, Xpander MIDI specification (covers the Matrix-12), as transcribed by xplorer2716 | original undated; transcription 2008, revised April 2024 and 2026 | [xplorer2716/OberheimXpanderMidiSpec](https://github.com/xplorer2716/OberheimXpanderMidiSpec) | every SysEx command, page numbers, channel messages, the single-patch layout. The original scan was not obtained: the copy in the Xpantastic group archive sits behind a challenge page that refuses scripts |
| D4 | Oberheim, Matrix-12 owner's manual | first edition, September 1986, part no. 950039 | [Audiofanzine scan](https://medias.audiofanzine.com/files/matrix12-om-473799.pdf) | the Matrix-12's specifications, power-up clear, SYSTEMX between Oberheim models, version page, Xpander patch compatibility |

Facts are paraphrased from these documents, not quoted. No Matrix-12 service manual was obtained.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Xpander main 1.2, four 2764s joined | 32,768 bytes | `c0fd37be297f7976ecd9cb859b75881dc218e09651472ae2f0be74604de06933` | a public collection of EPROM images on the Internet Archive; the per-chip sums match the set's notes |
| R2 | Xpander main 1.0, four 2764s joined | 32,768 bytes | `430a5d643088f326fdb5cca0f7083f84facffd248f582037ada0eb5a0ac919b0` | the same collection |
| R3 | Matrix-12 main 1.1 (US), five 2764s U9 to U5 joined | 40,960 bytes | `0fbee5d7812abe967b7534001bcf67c8c7a2ae1067fae4afe63107ced8b397a8` | the same collection |
| R4 | Voice 1.4, U912 and U914 joined; the same chips in both models' sets | 16,384 bytes | `49edeb559516509f36a52aad764168ee831ac8d7876d035870f32aeb73366b3e` | the same collection |

The sets are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp) names, except voice 1.6, not read.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [xplorer2716/XplorerEditor](https://github.com/xplorer2716/XplorerEditor) | real-time editor for the Xpander and Matrix-12 over the documented SysEx (AGPL-3.0) |
| L2 | [jbboz/XpandrLink](https://github.com/jbboz/XpandrLink) | real-time editor, librarian and DAW plug-in for both models; finds the port and device number from the first SysEx it hears (GPL-3.0) |
| L3 | [NutsoSix/super-matrix](https://github.com/NutsoSix/super-matrix) | a software polysynth in the Matrix and Xpander style that loads their SysEx patches |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME: xpander.cpp](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp) and [xpander_vb.cpp](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp) | m1macrophage's drivers from the service manual and schematics: both CPUs' maps, the CPU link, the voice circuits, the Matrix-12's board; ROM sets Xpander 1.2 and 1.0, Matrix-12 1.1, voice 1.6 and 1.4; not working, no sound |
| A2 | [xplorer2716/OberheimXpanderMidiSpec](https://github.com/xplorer2716/OberheimXpanderMidiSpec) | the transcribed MIDI specification, with a C header for the single patch and a patch viewer |
| A3 | [AH list thread on Matrix-12 ROMs, November 2018](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9) | owners compare main and voice versions and quote Oberheim's 1985 update notes |
| A4 | [Wikipedia: Oberheim Xpander](https://en.wikipedia.org/wiki/Oberheim_Xpander) | history and voice architecture |
| A5 | [Vintage Synth Explorer: Xpander](https://www.vintagesynth.com/oberheim/xpander) and [Matrix-12](https://www.vintagesynth.com/oberheim/matrix-12) | overview |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
has an entry for either model (checked 29 Dec 2026). No disassembly or firmware study of either model was found.
