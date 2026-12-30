# Akai MPC3000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MPC3000 Operator's Manual, by Roger Linn, with the Software Update Version 3.1 manual | software 3.0, May 1994; 3.1 | [mpcstuff.com](https://www.mpcstuff.com/content/MPC_Manuals/MPC3000_manual.pdf) | MIDI charts, panel, files, power-on loading, 3.1 features |
| D2 | MPC3000 Service Manual | undated | [Internet Archive](https://archive.org/details/akai_MPC3000_SERVICE_MANUAL) | specifications, chips, parts list, block diagrams |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 3.12, the two EPROM halves interleaved (low byte even, high byte odd) | 524,288 | `ad9974c9c541e14eae1740825edb23edf58c1f0c3a9f6868e62fcf8f6f9f7eb8` | a dump shared by an owner; each half matches MAME's 3.12 set (CRC32 `d4fb6439` low, `80ee0ab9` high) |

The other versions and chip sizes on these pages are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) lists, with its hashes.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, built-in `x86:LE:16:Real Mode` | reading 3.12 ([Ghidra quick start](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#ghidra-quick-start)) |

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
| A13 | [Deep88: MPC3000 OS Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/) | a free unofficial OS based on 3.12 (now 3.45), booted from a floppy or Gotek image or burned to the EPROM pair: a Track Mute page, sampling while the sequencer runs, a bit and rate crusher, chop, normalize, auto-mapping of takes to pads; the author used MAME's emulation for early tests |
| A14 | [SPODMOD MPC3000XL](https://www.mpc3000xl.com/) | a free OS in two forms: Floppy 1.0, loaded at power-on on Vailixi 3.50 machines, and EPROM 1.1 for any MPC3000; a step grid, piano roll, arpeggiator, wave editor, chop zones, time stretch, offline effects, one large SD-card disk |
| A15 | [3K PLUS (on altstrument.org)](https://altstrument.org/firmware/akai-mpc3000/3k-plus) | a paid OS loaded as `STARTUP.SYS` from floppy or Gotek, reported for EPROMs 3.08, 3.11, 3.12 and Vailixi 3.50: waveform editing, Lazy Chop, mute groups, screen mirroring over MIDI |
| A16 | [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) | Autodafe's AU and VST3 plug-in that hosts MAME's drivers, the MPC3000 among them; it is as complete as MAME's driver |
| A17 | [altstrument.org: MPC3000](https://altstrument.org/devices/akai-mpc3000/) | the custom-firmware directory's entry: [3K PLUS](https://altstrument.org/firmware/akai-mpc3000/3k-plus), the [Track Mute Edition](https://altstrument.org/firmware/akai-mpc3000/mpc3000-track-mute-edition), [SPODMOD](https://altstrument.org/firmware/akai-mpc3000/spodmod-mpc3000xl) and [MPC3K-VST](https://altstrument.org/firmware/akai-mpc3000/mpc3k-vst) |
| A18 | [Awesome Music Gear Firmware: MPC3000](https://github.com/Lapin/awesome-music-gear-firmware#mpc3000) | the list's MPC3000 heading, with [Tuth/MPC3K-VST](https://github.com/Tuth/MPC3K-VST) |
| A19 | [egasimus/mpcemu](https://github.com/egasimus/mpcemu) | Rust NEC V53 emulator and disassembler (72 commits) that prints the MPC3000 boot text from the OS ROM (run targets `mpc3k` with a `mpc3000-v3.12.bin` and `mpc2kxl`); the user supplies the ROMs |
| A20 | [rizumu WAV to MPC3000 .SND gist](https://gist.github.com/rizumu/79dd1cbb72d8ada0be3418dcc78e275b) | Python writer for MPC3000 .SND: 2-byte header (1,2), 16-byte name, level, tune, mono/stereo flag, start/loop-end/end as 32-bit LE, stereo stored as whole-left-then-whole-right (not interleaved) |
