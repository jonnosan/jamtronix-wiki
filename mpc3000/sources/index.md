# Akai MPC3000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MPC3000 Operator's Manual, by Roger Linn, with the Software Update Version 3.1 manual | software 3.0, May 1994; 3.1 | [mpcstuff.com](https://www.mpcstuff.com/content/MPC_Manuals/MPC3000_manual.pdf) | MIDI charts, panel, files, power-on loading, 3.1 features |
| D2 | MPC3000 Service Manual | undated | [Internet Archive](https://archive.org/details/akai_MPC3000_SERVICE_MANUAL) | specifications, chips, parts list, block diagrams |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No image was downloaded or read; the versions and chip sizes on these pages are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)
lists, with its hashes.

## Tools

None: no tool was run for this page.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's mpc3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) | by R. Belmont: the chips, memory and I/O map, interrupts, DMA, the key and LED matrix, the ROM sets 3.10–3.12 and Vailixi 3.50; marked not working. Its notes also list the chips of later MPCs |
| A2 | [MAME's L7A1045 emulation](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) | the sound DSP shared with the MPC2000 and MPC2000XL |
| A3 | [Tuth/MPC3K-VST](https://github.com/Tuth/MPC3K-VST) | a VST3 and AU plugin that boots the 3.12 OS in an embedded MAME |
| A4 | [rjprieto939/mpc3000-mame](https://github.com/rjprieto939/mpc3000-mame) | a dedicated MAME build of the mpc3000 driver |
| A5 | [christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor) | reads and writes MPC3000 floppy and hard disk images, converts sounds to WAV |
| A6 | [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) | Kaitai Struct descriptions of MPC3000 `.SND`, `.PGM`, `.APS` and sequence files, beside the MPC2000XL and MPC60 ones |
| A7 | [mpcstuff.com: Vailixi 3.50](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000) | the third-party OS on EPROM and its feature list |
| A8 | [Sound On Sound: Akai MPC3000](https://www.soundonsound.com/reviews/akai-mpc3000) | by David Mellor, October 1994: OS 3.0, specifications |
| A9 | [The Mix: Back to the Future](https://www.muzines.co.uk/articles/back-to-the-future/12262) | by Bob Dormon, June 1995: the missing Sample Dump and SMPTE |
| A10 | [Vintage Synth Explorer: Akai MPC3000](https://www.vintagesynth.com/akai/mpc3000) | the year, the limited edition, memory to 32 MB |
| A11 | [MusicRadar: Vintage music tech icons, Akai MPC3000](https://www.musicradar.com/news/vintage-music-tech-icons-akai-mpc3000) | history |
| A12 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads `.PGM` programs with their sounds (read only) |
