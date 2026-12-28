# Akai S612: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S612 MIDI digital sampler, owner's manual | undated | [Internet Archive](https://archive.org/details/synthmanual-akai-S612ownersmanual) | controls, sockets, sampling rates, MIDI, disk and cassette |
| D2 | Akai S612 service manual, part 1 | undated | [Internet Archive](https://archive.org/details/AkaiS612ServiceManualPart1) | not read for this page |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Both 8 KB Z80 EPROM images, from a public dump archive. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)
names the same two versions; the SHA-1 of each matches MAME's.

| ID | Version | Size | SHA-256 |
|---|---|---|---|
| F1 | 1.0 | 8 KB | `898ad03361de0bb4d85627326c922b14563e97c9c2b74bc1c36d2c6f9497d594` |
| F2 | 1.1 | 8 KB | `8e6348050f9670e6b1645f78a170067332c7516032575ff752bf7152e053f4c3` |

## Tools

A headless disassembler (Z80), run off line over the two images.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) | by Devin Acker: an emulation of the S612 with the S700 and X7000 (not yet working): chips, memory map, panel, cassette |
| A2 | [Soundgas: S612 Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info) | the MIDI control board by Dan Wilson of Hideaway Studio |
| A3 | [Soundgas: S612 with Front Panel Animator](https://soundgas.com/products/akai-s612-midi-front-panel-animator) | dealer's description of the board and Hideaway's other S612 upgrades |
| A4 | [Gearspace: prototype S612 Front Panel Animator](https://gearspace.com/threads/prototype-akai-s612-midi-front-panel-animator.1079521/) | the designer's thread |
| A5 | [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) | Gotek-type Quick Disk emulation; the MD280 listed as tested |
| A6 | [HxC forum: 2.8" QD disk emulation](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288) | owners' reports: S612 against S700 formats |
| A7 | [Electronics & Music Maker, January 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209) | Tim Goodyer on the production unit and the MD280 |
| A8 | [Electronics & Music Maker, May 1985](https://www.muzines.co.uk/articles/akai-s612/9029) | first review |
| A9 | [International Musician & Recording World, June 1985](https://www.muzines.co.uk/articles/akai-s612-midi-sampler/12539) | Curtis Schwartz's review: panel, prices |
| A10 | [Vintage Synth Explorer: S612](https://vintagesynth.com/akai/s612) | specifications, users |
| A11 | [Zoe Blade's notebook: S612](https://notebook.zoeblade.com/S612.html) | a bibliography of reviews and users |
| A12 | [Espen Kraft: S700 and S900 sample dumps, with the S612, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html) | a video tutorial on dumps between Akai samplers |
| A13 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads S612 Quick Disk images; its [S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md) give the disk block, the 32 parameters and the SysEx dump |
| A14 | [opt-fx/s612rx](https://github.com/opt-fx/s612rx) | S612rx, a browser tool ([opt-fx.com/s612rx](https://opt-fx.com/s612rx/)) that sends a sound to the S612 and reads one back over MIDI, edits it, and keeps a library as Quick Disk images; tested on one unit by its own account |
| A15 | [rogerkl/Axs7](https://github.com/rogerkl/Axs7) | a browser sample editor for the S700 and X7000 that also loads S612 Quick Disk images |
| A16 | [altstrument: S700 / X7000](https://altstrument.org/devices/akai-s700-x7000/) | the custom-firmware directory's page for the S612's successors (no S612 page): no custom firmware, only Axs7 |
