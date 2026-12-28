# SR18: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Alesis, *SR18 Reference Manual* | | alesis.com (SR18 product page) | the documented MIDI implementation, power-on keys, specifications |
| W2 | Alesis' archived SR18 download listing ("SR18 – Firmware Update [v1.02]", 223 KB zip) | archived 2010 | [Wayback Machine](https://web.archive.org/web/20100414120002/http://www.alesis.com/sr18?tt=5) | the release; the file itself sat behind a form and was never crawled |
| W3 | Owner reports on the 1.02 update | | an Alesis drummers' forum thread; [talkbass.com](https://www.talkbass.com/threads/alesis-sr-18-firmware-update-1-02-problem.973524/); [homerecording.com](https://homerecording.com/bbs/threads/sr-18-firmware-update-unit-is-dead.360106/) | version, date, procedure, "Download Ready", the failure reports |
| W4 | Alesis, *SR18 Preset Pattern & Sound List* | 2 pages | Alesis' own document CDN, linked from the SR18 product page's downloads; the CDN copy is gone, archive.org has it: [Wayback Machine](https://web.archive.org/web/20220524101200/https://7132afa424c2f1a2ab6d-54d68a14e2e7c1f76563a2d8c3e9fd82.ssl.cf2.rackcdn.com/919/documents/sr18_patternsoundlist.pdf) | the factory content's names (below) |
| W5 | Alesis, *SR18 Quick Start Guide* | rev C | [Wayback Machine](https://web.archive.org/web/20210818224700/https://7132afa424c2f1a2ab6d-54d68a14e2e7c1f76563a2d8c3e9fd82.ssl.cf2.rackcdn.com/919/documents/sr18_quickstart_guide_revc.pdf) | lists no kits, patterns or sounds |
| W6 | "Accumulated info on the SR18" (an owners' compilation) | 2023 | [alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0) | the power-up key combos, the diagnostics menu entry (`[1]+[2]+[3]`) and its test list, `SOUNDROM V1.04`; a reply quoting the `NBytesPerSample == 2` assert from a bricked unit |

**What the Preset Pattern & Sound List (W4) holds**, so you know whether you need it: every preset pattern's name,
tempo and meter (P00–P99, plus 76 marked "U"); the names of 101 drum kits (000–100) and 50 bass programs (000–049);
and 571 sounds by number, grouped by kind (kicks, snares, rims, hi-hats, toms, cymbals, acoustic and electronic
percussion). **It does not say which kit or bass program any pattern uses, nor which sounds are on any kit's pads.**
The firmware stores kits and bass programs by number ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), pattern field
A6), and the list's numbering agrees: user kits saved from a preset kit carry that preset's number and the list's
name for it, and a saved copy of a preset pattern carries the list's name, tempo and meter [measured 15 Dec 2026
dump, compared 16 Dec 2026]. A kit file names its sounds by 8-character names that sometimes differ in spelling
from the list's. The 76 "U" patterns are not what V1.02 puts in user memory: a factory-reset unit holds no user
patterns at all [measured 15 Dec 2026].

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | V1.02 update zip | `sr18-fw-1.02.zip` | 228,060 | `d0d9c08ba78aacd1869b6d4e0fcb6f12f378b452fd0e4a6c403995df89c8ef3f` | an owner's copy, attached in an owners' forum thread |
| R2 | its one file | `ld32-app-1.02.syx` (dated 26 July 2008) | 407,845 | `01ab6ea6a5001d3afa3959c51eccc6de570aaa6baa3f1110c3422dc606197429` | inside R1 |
| R3 | R2 unpacked (F4–F6 in [boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)): the boot-stream image the addresses refer to | | 327,632 | `52488e8dd5e2cf06f917bc309edf5eea95fe93270535f7bd6382dfa02f706805` | made from R2 |
| R4 | our unofficial **V2.07** build (stock V1.02 + the SysEx monitor; [firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) | `ld32-app-v2.07.syx` | 407,845 | `34f7b0349015a55680b8173fa92b26cb1d0a11cc14e4abb371537890addddb0a` | built from R2 by the patcher on that page |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | GNU binutils 2.43.1 built for `bfin-elf` (`objdump`, `as`, `ld`, `objcopy`) | spot disassembly (code the decompiler missed), and assembling the monitor and flash-writer in [firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) |
| T2 | Our own Python | the update-file unpacker (checks every block), the boot-stream block lister and address converter, the MIDI receive-table printer, string extraction, the property-table finder, the backup decoder and a decoder/builder for every backup file type |
| T3 | Ghidra 12.2 with the Blackfin module from [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (a fork of [geepot/ghidra-blackfin](https://github.com/geepot/ghidra-blackfin)) | decompiling and cross-references, with a pre-script that maps every boot-stream block at its header's runtime address. Another module exists, [sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin) |
| T4 | [jtx-remote](https://github.com/jonnosan/jtx-remote) (our own) | the host-side driver for the V2.07 monitor: ping/peek/poke/call, and `read_flash`/`read_bank` to download the banked NOR (boot loader, app, sample banks) — see [sound-rom.md](https://wiki.jamtronix.com/sr18/sound-rom/index.md) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Sound Quest MIDI Quest 13](https://www.squest.com/Products/MidiQuest13/Instruments/AlesisSR-18/index.html) | lists the SR18 (the documented dump) |
| Y2 | none found | no other custom firmware for the SR18, the XR20 or the LD32 board than the V2.07 monitor ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)) |
| Y3 | [Weichwolf/sr18-emu](https://github.com/Weichwolf/sr18-emu) | an emulator in development that runs the V1.02 application on a Blackfin core, with a reconstructed sound ROM; MIDI in, WAV out |
| Y4 | [altstrument: SR-18](https://altstrument.org/devices/alesis-sr-18/) | the custom-firmware directory's page: lists V2.07 and jtx-remote (ours) |
| Y5 | [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis) | the list's Alesis section: SR-18 V2.07 (ours) |
