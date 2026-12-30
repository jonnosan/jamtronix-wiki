# SP-12: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, SP-12 service manual, by Steve Davies | version 1.1, 1985 | [Wayback copy of theemus.com's PDF](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf) | interfaces, theory of operation, chips, the debug EPROM, specifications |
| D2 | E-mu, SP-12 owner's manual | version 2.3, 1985 | [Wayback copy of the Emulator Archive's PDF](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf) | modules, MIDI, Special functions, cassette and disk |
| D3 | E-mu, SP-1200 owner's manual | rev. E | [Internet Archive](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual) | the SP-1200's importer for SP-12 data |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 2.6 (Turbo), EPROM A, at `0x0000`; reports Vers 2.6 1/20/87 | 16,384 bytes | `b4d41b30b9031192f4809b44c4c0d3298876800a31a1dfeb01492c8ce5c7ac47` | an owner's dump, shared publicly |
| R2 | OS 2.6 (Turbo), EPROM B, at `0x4000` | 8,192 bytes | `ba78256303dca5901def08fce52453589fbea7785c6d9ab937040c544535d4e1` | as R1 |
| R3 | E-mu's debug EPROM, 27C256; reports Diagnostic 1.8 | 32,768 bytes | `443275fe4ca48553b4d2e71a1af53dd25f1535c61e7769a67ba67cd6dd809d18` | as R1 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://ghidra-sre.org/), Z80 | disassembly of R1 and R2 together, and of R3 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [R-Massive: E-mu SP12 Sound ROM Hacking](https://zine.r-massive.com/?p=5771) | the sound ROMs' layout, checksums and per-sound settings; tools to make replacement ROMs from WAV files |
| A2 | [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/) | by Waters Edge Software: a Mac librarian that saves and loads SP-12 sounds and sequences over MIDI |
| A3 | [EMXP](https://www.emxp.net/) | free Windows software for vintage E-mu samplers; sends samples to an SP-12 over MIDI |
| A4 | [Electronics & Music Maker, May 1986: Emulator SP12 updates](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684) | the Turbo kit, software 2.4, the MIDIdisk, a sample-trigger modification |
| A5 | [Electronics & Music Maker, Aug 1985: Way Down Yonder](https://www.muzines.co.uk/articles/way-down-yonder/9104) | the SP-12's launch |
| A6 | [Wikipedia: E-mu SP-12](https://en.wikipedia.org/wiki/E-mu_SP-12) | history, memory, price |
| A7 | [SP-1200 owners' forum: SP-12 OS upgrade](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html) and [sample dump](https://www.tapatalk.com/groups/sp1200/sample-dump-for-both-sp-12-sp-1200-t289.html) | owners on versions 2.4 and 2.6 and on MIDI sample dumps |
| A8 | [Sound On Sound, Sep 2002: 30 years of E-mu](https://www.soundonsound.com/music-business/30-years-emu) | company history and dates |
| A9 | [Lemus em-drums-12](https://github.com/lemus-dev/lemus/tree/main/machines/sp12) | an emulator plug-in (AGPL-3.0) of the SP-12 Turbo that runs its operating system 2.6 on a Z-80 (MAME's core), with the board modelled from the service manual's 21 schematic sheets (reported) |
| A10 | [SP-12 Turbo Tool](https://github.com/UliAtroma/sp12-tool) | browser editor for .SP12 sound and .SQ12 sequence files; acts as the SP-12's MIDI disk drive (functions 3 1 saves sequences, 3 2 sounds, 3 3 loads sequences, 3 5 loads sounds) |
| A11 | [Lytrix/EMU-SP1200](https://github.com/Lytrix/EMU-SP1200) | SP-1200 schematics and parts list |
