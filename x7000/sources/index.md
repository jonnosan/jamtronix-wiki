# Akai X7000 and S700: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S700 MIDI digital sampler, operator's manual, English | undated | [Internet Archive](https://archive.org/details/manual_S700_OM_AKAI_EN) | buttons, screens, MIDI modes, specifications, power-on |
| D2 | Akai X7000 owner's manual | undated | [Internet Archive](https://archive.org/details/akai-x-7000-owners-manual) | not read for this page |
| D3 | Addendum to the S900 owner's manual, in the S950 manual | undated | [Internet Archive](https://archive.org/details/synthmanual-akai-S950ownersmanual) | the sample dump shared with the S900 |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Owners' EPROM dumps, from a public archive; each one's checksum matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)'s set.
The X7000's keyboard-processor mask ROM has no dump.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | X7000 1.2 | 16,384 bytes | `4abd5a445769dd368b5bf2a63ddd78f63bc6a77b3d4d0d91e382a670b89f677d` | an owner's dump, from a public archive |
| R2 | X7000 1.6 | 16,384 bytes | `9103bf72278729b3f1707789040b12cc4ad5488b0102d0116b1d2bf4db7c160d` | as R1 |
| R3 | S700 1.6 | 16,384 bytes | `54cf4ba63bd8910eeb1bb9e65ea6cd958641bb7bb8be5fd29648fa6472e33fa1` | as R1 |
| R4 | S700 2.1 | 16,384 bytes | `4dba668ba319c6a7a6e60838e9afea8c02b92604406f1cda1ed532e2ed9dbfd1` | as R1 |

## Tools

Ghidra 12.2 (its Z80 module) and radare2, for listings; a byte search for each string's address.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) | by Devin Acker: an emulation of the S612, S700 and X7000 (not yet working): chips, memory banks, keyboard processor |
| A2 | [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) | Gotek-type Quick Disk emulation; the S700 and X7000 listed as tested; wiring |
| A3 | [FlashFloppy: Quick Disk](https://github.com/keirf/FlashFloppy/wiki/Quick-Disk) | Quick Disk emulation; the X7000 listed as tested |
| A4 | [HxC forum: 2.8" QD disk emulation](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288) | owners' reports: the S700 format, verify |
| A5 | [Sound On Sound, January 1987](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493) | Julian Colbeck's X7000 review: MIDI modes, disks, price |
| A6 | [Sound On Sound, March 2001](https://www.soundonsound.com/reviews/akai-s700) | Paul Sellars on the S700: memory, sockets, ASK70 |
| A7 | [polynominal.com: Akai S700](https://www.polynominal.com/akai-s700) | owner's page: CPU, EPROM, memory, options |
| A8 | [Wikipedia: Akai X7000](https://en.wikipedia.org/wiki/Akai_X7000) | history, specifications, price, users |
| A9 | [Espen Kraft: S700 and S900 sample dumps, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html) | a video tutorial on dumps between Akai samplers |
| A10 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads S700 and X7000 Quick Disk images; its [S700/X7000 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md) give the disk blocks, parameters and MIDI dumps |
| A11 | [altstrument: S700 / X7000](https://altstrument.org/devices/akai-s700-x7000) | the directory's page: no custom firmware known; it lists [rogerkl/Axs7](https://github.com/rogerkl/Axs7) |
| A12 | [rogerkl/Axs7](https://github.com/rogerkl/Axs7) ([web app](https://rogerkl.github.io/Axs7/)) | a browser sample editor: sends and fetches samples with their loop, scan mode and key ranges over MIDI, and reads Quick Disk images; its author reports transfers checked on an X7000 |
| A13 | [aTc/X7000-gotek](https://github.com/aTc/X7000-gotek) | an adapter between the X7000's Quick Disk connector and a Gotek drive |
| A14 | [Atari ST sound samplers: Soundfiler](https://sites.google.com/view/ataritosser/music-midi/atari-sound-samplers/soundfiler) ([Music Technology, Mar 1988](https://www.muzines.co.uk/articles/drumware-soundfiler/1057)) | Drumware's Soundfiler X7000/S700 (1988), an Atari ST sample editor over MIDI |
