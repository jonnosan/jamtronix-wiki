# Alesis MMT-8: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, MMT-8 service manual (part 8-31-0018-A) | 1.00; history to 1.11 | [ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html) | circuit description, battery, reset, tape, MIDI, keys, software history, dump format, parts list |
| D2 | Alesis, MMT-8 instruction manual (multi-track MIDI recorder) | version not stated | [ManualsLib](https://www.manualslib.com/manual/207506/Alesis-Mmt-8.html) | pages, filter, echo, clock, click, tape, dump, clearing memory |
| D3 | Alesis MMT-8 SysEx format, transcribed | from a document once offered on an owners' site | [redconfetti's gist](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed) | the event formats, checked against D1 |
| D4 | Alesis, MMT-8 instruction manual (the title of D2), the top- and rear-panel drawing on its first page | version not stated | a scanned copy bound after the HR-16 manuals (PDF page 37 of 72); not linked | [panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mmt-8/panel.json) positions and names; the rear sockets |

Facts are paraphrased from these documents, not quoted. The ManualsLib pages are text from scans; where a table was
garbled the row says so.

## Firmware builds read

Not linked here: the image is not the maker's to share. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names builds 1.08, 1.09 and 1.11 (32 KB each).

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.11 (`* ALESIS MMT-8 ** VERSION 1.11 *` at `2289`) | 32,768 bytes | `a776f45847a305006dd78642374900739efb41207534014926b72c76e2ee9dfe` | the image published in [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), which also holds a disassembly of it; its byte sum is `91C7`, the 1.11 checksum [SLOP-8](https://github.com/ewanuno/SLOP-8) gives |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), built-in `8051:BE:16`, base 0, the six 8051 vectors as entry points | the 1.11 read: 134 functions; about a third of the image is code, the rest text and tables |
| T2 | [radare2](https://github.com/radareorg/radare2)'s 8051 disassembler and a few lines of Python | checking each peripheral and MIDI claim against the bytes |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) | MMT-8 driver beside the HR-16 and SR-16 (not working): memory map, keys, LEDs, port 3 bits, three program builds |
| A2 | [uAdvanced/openmmt-8](https://github.com/uAdvanced/openmmt-8) ([site](https://openmmt8.outand.in)) | OpenMMT-8, a replacement sequencer in C (SDCC), and JAM-8, a loop and pattern ROM; a CLAP plug-in that runs either, or another 32 KB image, on an emulated 8031 (emu8051) with the panel; a hardware header with the I/O and memory map. MIT |
| A3 | [ewanuno/SLOP-8](https://github.com/ewanuno/SLOP-8) ([patcher](https://ewanuno.github.io/SLOP-8/)) | a BPS patch for the owner's 1.11 image: loop overdub, drop in and out, stored mutes, MIDI remote control; lists faults of 1.11, the power-on keys and the 1.11 checksum. MIT; its README says it was developed with an AI model and tested on one unit and in an emulator |
| A4 | [rogerkl/MMHR](https://github.com/rogerkl/MMHR) ([app](https://rogerkl.github.io/MMHR/)) | browser organiser for MMT-8 and HR-16 dumps, as SysEx or cassette WAVs: parts, songs, piano roll, SMF import and export |
| A5 | [redconfetti: MMT-8 SysEx format](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed) | the dump document, transcribed |
| A6 | [altstrument: Alesis MMT-8](https://altstrument.org/devices/alesis-mmt-8/) | device page listing [OpenMMT-8](https://altstrument.org/firmware/alesis-mmt-8/openmmt-8/), [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/) and [SLOP-8](https://altstrument.org/firmware/alesis-mmt-8/slop-8/); the socketed EPROM |
| A7 | [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis) | the list's Alesis section; no MMT-8 entry as of 28 Dec 2026 |
| A8 | [Sound On Sound, Jan 1988: Alesis MMT-8 MIDI Recorder](https://www.muzines.co.uk/articles/alesis-mmt-8-midi-recorder/3459) | review: quantize modes, song position recognised, price |
| A9 | [Music Technology, Feb 1988: Alesis MMT8 Sequencer](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238) | review: rear panel, 96 ppqn, filter pages, echo channels |
| A10 | [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) | a full disassembly and decompilation of 1.11 with a Ghidra project, and a hardware simulator (patched emu8051, SDL panel, ALSA MIDI) that runs the unmodified image; I/O and LED latch tables, the key matrix, both power-on combinations from the reset code, the self test's steps |
| A11 | [polluxsynth/mmt8utils](https://github.com/polluxsynth/mmt8utils) | DOS-era librarian, name lister and part-to-text converters for MMT-8 dumps; notes that song 99 is special |
| A12 | [brandock/mmt8](https://github.com/brandock/mmt8) | Python decoder from a WAV of a tape dump to MIDI files, one per part and song; 1200 Hz carrier. MIT |
| A13 | [rogerkl/mmt8-hr16-tape-sysex-dump](https://github.com/rogerkl/mmt8-hr16-tape-sysex-dump) | Python scripts turning a tape recording into the SysEx dump, with listings and MIDI files; per-record checksums. MIT |
| A14 | [Music Technology, Sep 1987: Alesis HR16 Drum Machine and MMT8 MIDI Recorder](https://www.muzines.co.uk/articles/alesis-hr16-drum-machine-and-mmt8-midi-recorder/2078) | first review, with the HR-16 |
