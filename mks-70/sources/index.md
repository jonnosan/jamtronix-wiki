# Roland MKS-70: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, MKS-70 owner's manual | with the MIDI implementation version 1.00, 6 Sep 1986 | [roland.com](https://cdn.roland.com/assets/media/pdf/MKS-70_OM.pdf) | panel, modes, MIDI functions, SysEx, parameter lists, writing, bulk dump (a scan; read by OCR) |
| D2 | Roland, JX-10 owner's manual | — | [roland.com](https://cdn.roland.com/assets/media/pdf/JX-10_OM.pdf) | listed for the family; not read |
| D3 | Vecoven, EPROM A replacement guide for the MKS-70 | 2014 | [vecoven.com](https://www.vecoven.com/superjx/downloads/files/EPROM_A_REPLACEMENT_MKS70.pdf) | where ROM A sits, how the boards are lifted |
| D4 | Vecoven, Super JX flash module manual | — | [vecoven.com](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf) | the module, banks, bootloader keys, technical notes |
| D5 | Vecoven, SysEx and MIDI CC for 4.0x; MIDI CC description | — | [4.x document](https://www.vecoven.com/superjx/downloads/files/Sysex_IPR_MidiCC_V4.pdf), [CC document](https://www.vecoven.com/superjx/downloads/files/SuperJX_NRPN.pdf) | Vecoven's SysEx and CC layout |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | ROM A 1.08 (assigner, IC6) | 32,768 bytes | `6b2b712b48df3b78ecdda8c8581dedcee19b2849c08db4bd86c7f75f05a7a782` | a dump shared by an owner; CRC32 `d0f2ed4e`, the same as MAME's mks70 set |
| R2 | ROM B (sound board) | 16,384 bytes | not recorded here; CRC32 `d568f6d3`, the same as MAME's set | a dump shared by an owner |
| R3 | ROM C (sound board) | 16,384 bytes | not recorded here; CRC32 `4808729c`, the same as MAME's set | a dump shared by an owner |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, `HD6301:BE:16` and `8051:BE:16` | the ROM A read; ROMs B and C identified |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Vecoven: Super JX](https://www.vecoven.com/superjx/superjx.html), [release notes](https://www.vecoven.com/superjx/superjx/release.html), [FAQ](https://www.vecoven.com/superjx/superjx/faq.html), [history](https://www.vecoven.com/superjx/superjx/history.html), [flash module](https://www.vecoven.com/superjx/flash/flash.html), [PWM kit](https://www.vecoven.com/superjx/styled/pwm.html) | Frederic Vecoven's rewritten assigner firmware 3.x and 4.x, the flash module and bootloader, the PWM sound board firmware |
| A2 | [Vecoven: JX-8P](https://www.vecoven.com/jx8p/jx8p.html) | the same work for the single-board JX-8P |
| A3 | [MAME's JX-8P family driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) and [sound board](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp) | AJR's skeleton for the JX-8P, JX-10 and MKS-70: the assigner's and sound boards' maps; ROM sets 1.03 and 1.08, and Colin Fraser's JX-10 tone edit patch; not working, no sound |
| A4 | [houtson/mks-70_control](https://github.com/houtson/mks-70_control) | a browser programmer for Vecoven 3.x and an experimental display-echo patch of Vecoven 3.24 with notes on its code, bootloader packets and CRC, tested in MAME |
| A5 | [giulioz/mks-zombie](https://github.com/giulioz/mks-zombie) | drives the JX-10, MKS-70 and JX-8P sound boards from a computer over a serial adapter ([video](https://www.youtube.com/watch?v=X7epZf2e9so)) |
| A6 | [Colin Fraser: JX-10](http://www.colinfraser.com/jx10/jx.htm) | a SysEx tone-edit patch of the JX-10's 2.30 assigner, and notes Vecoven started from |
| A7 | [llamamusic: Super JX ROMs](https://llamamusic.com/super-jx/ROMs.html) and [utilities](https://llamamusic.com/super-jx/utils.html) | the factory ROM versions and where each sits; editors and tools |
| A8 | [StillNotWorking/PG800](https://github.com/StillNotWorking/PG800) | a clone of the PG-800 programmer |
| A9 | [tartina/pg800](https://github.com/tartina/pg800) | a GTK tone editor for the MKS-70 |
| A10 | [David12752/mks70-editor](https://github.com/David12752/mks70-editor) | a JUCE editor and librarian for Vecoven firmware |
| A11 | [markusschloesser/M4L_MKS-70](https://github.com/markusschloesser/M4L_MKS-70) | a Max for Live editor for Vecoven firmware |
| A12 | [10x10sw/SuperJX](https://github.com/10x10sw/SuperJX) | scripts and code for Super JX users |
| A13 | [withakay/JX10_BCR2000](https://github.com/withakay/JX10_BCR2000) | BCR2000 control of a Vecoven JX-10 |
| A14 | [craigyjp/Super-JX-10-V4-Vecoven-Editor-SysEx](https://github.com/craigyjp/Super-JX-10-V4-Vecoven-Editor-SysEx) and [craigyjp/Super-JX-10-V4-Vecoven-Editor-Serial](https://github.com/craigyjp/Super-JX-10-V4-Vecoven-Editor-Serial) | hardware editors for Vecoven 4.x on the JX-10 |
| A15 | [Possemo's SuperJX Ctrlr panel](https://roet32.wixsite.com/ctrlr/roland-superjx) | an editor and librarian for Vecoven 4.x |
| A18 | [altstrument: MKS-70](https://altstrument.org/devices/roland-mks-70/), [JX-10](https://altstrument.org/devices/roland-jx-10/) and [JX-8P](https://altstrument.org/devices/roland-jx-8p/) | the custom-firmware directory: Vecoven Super JX, editors. The [awesome list's Roland heading](https://github.com/Lapin/awesome-music-gear-firmware#roland) has no Super JX entry (28 Dec 2026) |
| A19 | [Wikipedia: Roland JX-10](https://en.wikipedia.org/wiki/Roland_JX-10) and [Vintage Synth Explorer: MKS-70](https://www.vintagesynth.com/roland/mks-70) | overview |
| A20 | [KnobKraft Orm Roland_MKS70V4.py](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Roland_MKS70V4.py) | Open-source librarian adaptations for stock and Vecoven-V4 firmware: operation codes 34h PGR, 35h APR, 36h IPR, 37h BLD plus Vecoven 38h/3Ah (all params / bulk dump) |
