# Emulator (Emulator I): sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | "First Born: E-mu Emulator", by Gordon Reid | Music Technology, February 1991 | [muzines.co.uk](https://www.muzines.co.uk/articles/first-born/784) | hardware, panel, disks, interfaces, upgrades, prices |
| D2 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates, models, sales, later additions |
| D3 | Emax Service Manual (E-mu's own document, which compares the Emax with the Emulator 1) | 1987 | [Internet Archive](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | that the Emulator 1 companded its samples |

No E-mu owner's manual, service manual or schematic of the Emulator I was read. Facts are paraphrased, not quoted.

## Firmware builds read

The 1 KB 2708 Z80 boot ROM, as a set of EPROM images from a public EPROM-dump archive ("Emu Emulator Boot ROMs,
various, includes the rare WILDCARD"). Each image is the single 1 KB boot ROM; the 2 KB files hold that 1 KB image
stored twice. No image was redistributed; only facts and tables are published here. SHA-256 of each image:

| ID | Build | Size | SHA-256 |
|---|---|---|---|
| B1 | serialled unit image a | 1 KB (stored in a 2 KB file, twice) | `f262a0ee618ddb81d2862b431bedab34b8e8b0dabb88dbc297ab52bf642e67e1` |
| B2 | serialled unit image b | 1 KB (stored in a 2 KB file, twice) | `1650cac25632c45ef44e35b946e1dd5867775b25a61eb611c6b41ed0af8f8af9` |
| B3 | serialled unit image c | 1 KB (stored in a 2 KB file, twice) | `292674fc4bc67d3aada11d70de05854c0bfe4594f49cbd2232c1551fbddc022c` |
| B4 | serialled unit image d | 1 KB (stored in a 2 KB file, twice) | `093d7f8fdfceb252fb10d18292ea1a0b00dabca3508191acec7c8dde8df485de` |
| B5 | serialled unit image e (2708) | 1 KB | `27f74e3793e0f3725907fe9b7cb00b12fa3f6326eb4fc3a2408e009973ad8809` |
| B6 | WILDCARD master image | 1 KB | `1db68cbfce47c4db053c7dd029d9255c14fd5dcf596805bfed2176ad40b157bd` |

The six images are byte-identical except for three per-unit bytes (the serial low and high bytes and the
copy-protection gate's branch opcode). They are not in MAME.

## Tools

A Z80 disassembler, and a short descramble script that applies the address- and data-line permutation from
[unknown-technologies/emulator](https://github.com/unknown-technologies/emulator) to put the board-order dump into
CPU order.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | reads, writes and serves Emulator I disk images (`.emufd`); credits the Software Preservation Society with the first dump and track format, and Jan Kiefer and Kris Van de Cappelle with materials, tests and information |
| A2 | [HxC Gotek firmware: image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html) | the Emulator I loader on Gotek drives |
| A3 | [Awave Studio 12.9 (KVR news)](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | reads Emulator banks, `.E1B` and `.E1H` |
| A4 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | history and models; some claims flagged as needing citations |
| A5 | [Vintage Synth Explorer: Emulator](https://www.vintagesynth.com/e-mu/emulator) | specifications, prices, retrofits |
| A6 | [sequencer.de: Emulator 1](https://sequencer.de/syns/emu/Emulator1_EmulatorI.html) | overview; a MIDI and filter retrofit |
| A7 | [MAME source tree, emusys](https://github.com/mamedev/mame/tree/master/src/mame/emusys) | drivers for the later E-mu samplers; none for the Emulator I |
| A8 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes Emulator disk images; its [Emulator disk notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR1_FORMAT.md) give the track layout, bank, zones and pitch table |
| A9 | [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator) | an Emulator I emulator; its source documents the boot-ROM address- and data-line descramble and the per-unit serial key, and offers a WILDCARD master mode |
| A10 | [Tuth/eii-emu](https://github.com/Tuth/eii-emu) | an Emulator II emulator (the next model, not this one): two emulated Z80s run the original main and scanner firmware; owners supply the EPROMs and OS disk |
