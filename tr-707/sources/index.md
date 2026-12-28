# Roland TR-707: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-707 Owner's Manual | 1985 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-707_OM.pdf) | backup cells p.5; demo restore, panel and keys 12/13 p.8; accents and the guide p.11, p.15; scale, flam, shuffle p.17-21; tape p.31-34; cartridge p.35-36; trigger out p.37; sync p.38-41; MIDI operation and note tables p.42-46; DIN socket p.47; MIDI chart p.50; quick reference p.53; MIDI implementation and handshake p.55-56 |
| D2 | TR-727 Owner's Manual | 1985 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-727_OM.pdf) | MIDI chart p.49, implementation p.50-51 (the legible copy of the shared protocol) |
| D3 | TR-707/727 Service Notes | 1st edition, July 1985 | [a scan on archive.org](https://archive.org/download/roland_Roland_TR707/Roland_TR707_text.pdf) | specifications and trigger out p.1; parts list and OS versions p.3; parts p.4; circuit description and timing p.5-8; test mode p.8-9; schematic p.13; IC data and CPU ports p.16; MIDI implementation p.17 |
| D4 | M-64C / M-16C Owner's Manual + schematic | Roland service document, 15 Jun 1984 | [a scan on llamamusic.com](https://llamamusic.com/super-jx/M-64C_M-16C_Owners_Manual.pdf) | the M-64C cartridge circuit: four 2K×8 static RAMs + a 3-to-8 decoder (A11/A12 select), the on-cartridge write-protect switch gating the write-enable line, the connector pinout |

Page numbers are the printed pages of D1 and D2 and the scan pages of D3. Facts are paraphrased from these
documents, not quoted.

## Firmware builds read

None of these files is in this repo, and Roland issued none of them as a download, so no link to an image is given.
Check your own copy against the SHA-256.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-707 OS, **MAME's dump** (IC13, 27128): not labelled, Ver.2 or later (inferred). The build the addresses in this folder refer to | 16,384 | `7ffa2940856ed7d30e9d230f5259e3b60a30ac748cc213926cd6c7d516a0edb2` | a dump shared on a public EPROM-dump archive; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set lists it as `os_rom_firmware.ic13` (matching hashes) |
| B2 | TR-707 OS **Ver.0** (as labelled by the owner who dumped it) | 16,384 | `176115e08153924bf166bd923270324226a2b321045dc126b3d440838e9d59ec` | an owner's dump of a Ver.0 unit, shared on a public archive; not in MAME's set |
| B3 | TR-727 OS **v1.0** (IC13, HN4827128) | 16,384 | `7bca69d382e0deaa13cceed95f15a0bc104b2a3473dcbc7508b95a2e88598122` | the same EPROM-dump archive as B1; MAME's `tr727` ROM set lists it as `osv_1.0_hd4827128.ic13` (matching hashes) |
| B4 | TR-707 voice ROM IC34 ("BD-MT", HN61256P) | 32,768 | `1d17662d522f2ecfcb8e9a7690cda3f4a3d93eb5164e85e57061f7ce8c029403` | the same archive as B1; MAME's `tr707` set lists it as `hn61256p_c71_15179694.ic34`. Read for its format only |
| B5 | TR-707 voice ROM IC35 ("HT-TAMB", HN61256P) | 32,768 | `36caed502da7823ec6b455a645d55b1e571a77cf0119cd301daeaa8fc2a99259` | as B4; MAME: `hn61256p_c72_15179695.ic35` |
| B6 | TR-707 crash cymbal ROM IC19 (HN61256P) | 32,768 | `78ca08d12a080ea69eeca59a43bc43475498a285a5f9ec529df976979c63d072` | as B4; MAME: `hn61256p_c73_15179696.ic19` |
| B7 | TR-707 ride cymbal ROM IC22 (HN61256P) | 32,768 | `82c74701bcadd918ff6a76fc8644f2f5ca271d9d8d89cd6b562294045563fee1` | as B4; MAME: `hn61256p_c74_15179697.ic22` |

The TR-727's four voice ROMs were not found; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) marks them as not dumped. No firmware image, decoded image, dump
or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2, run headless | disassembly and decompilation of B1-B3 |
| T2 | [sigurasg/GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) | the HD6301/6303 processor language for Ghidra, with an HD6303X register setup of our own |
| T3 | [Arakula/f9dasm](https://github.com/Arakula/f9dasm) | an independent disassembly of B1 to cross-check Ghidra's decode (no disagreements) |
| T4 | small scripts written for this read (not published) | comparing the three builds function by function, encoding and decoding the bulk-dump, tape and RAM formats, reading the voice-ROM layout, simulating the trigger and flam paths |

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| P1 | [MAME `roland_tr707.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) | the TR-707 / TR-727 driver: memory map, CPU port wiring, LCD layout, cartridge banking, the voice board, the ROM sets and their hashes. The source of the memory map and of several *reported* bit meanings here |
| P2 | [MAME `mb63h114.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp) | the gate array's eight sample address counters |
| P3 | [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) | a plugin that plays the TR-707/727 voice ROMs, with a provenance-tagged read of the **TR-727 OS v1.0** (vectors, the MIDI parser, note tables, accent, the 0.7 ms / 2.8 ms timing, the flam table) and a voice-ROM layout. Checked against B3 here: most claims agree; this read finds pitch bend dropped on every channel and CC 7C = OMNI off, 7D = OMNI on |
| P4 | [HKA Design TR-707 expansion](https://hkadesign.org.uk/tr707expansion.html) | a sound-ROM expansion: the voice-ROM map, and the differences between the 707 and 727 program ROMs (including the "different SysEx ID" claim discussed in [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md)) |
| P5 | [HKA Design TR-707 expansion install manual, rev 2](https://www.hkadesign.org.uk/tr707expansion/tr707expansion-manual-rev2.pdf) | the factory-reset key combination; board tap points |
| P6 | [Polynominal TR-707 page](https://www.polynominal.com/Roland-Tr707/index.html) | the factory-reset key combination |
| P7 | [Yahoo tr-707 list archive](https://www.florian-anwander.de/yahoo/tr-707/topic.html) | owners' list, 2004-2019. Messages used: [367](https://www.florian-anwander.de/yahoo/tr-707/367.html) (reset keys), [1230](https://www.florian-anwander.de/yahoo/tr-707/1230.html) (sync lock-up), [1238](https://www.florian-anwander.de/yahoo/tr-707/1238.html) (MIDI CH display), [1270](https://www.florian-anwander.de/yahoo/tr-707/1270.html) (Ver.2 ROM; a 727 running the 707 OS), [310](https://www.florian-anwander.de/yahoo/tr-707/310.html) (voice-ROM pinout) |
| P8 | [MatrixSynth, 31 Jul 2010](https://www.matrixsynth.com/2010/07/roland-tr-707-rhythm-composer-drum.html) | a unit offered with a Version 2 EPROM upgrade: OS revisions were sold as EPROMs |
| P9 | [synthhacker: S-triggers from the TR-707](https://synthhacker.blogspot.com/2015/04/s-triggers-from-tr-707-drum-machine.html) | the internal voice triggers and the trigger-out circuit |
| P10 | [midibox forum: Yamaha data cartridges](https://forum.midibox.org/t/yamaha-data-cartridges/6060) | a pointer to an M-64C schematic in the Yahoo tr-707 group's files |
| P11 | [antoniograzioli/VintageEmulatorStudio](https://github.com/antoniograzioli/VintageEmulatorStudio) | Vintage Emulator Studio, a plug-in built on a patched MAME 0.289 with the TR-707 and TR-727 in its machine list; [download page](https://www.autodafe.net/vintage-emulator-studio.html) |
| P12 | [Roland: TR-707 Software Rhythm Composer](https://www.roland.com/global/products/rc_tr-707/) | Roland's own plug-in: the original PCM wave data with the output stage modelled, the original sounds and patterns |
| P13 | [Lemus ro-drums-707](https://github.com/lemus-dev/lemus/tree/main/machines/tr707) ([firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/tr707/docs/firmware.md)) | an emulator plug-in (AGPL-3.0) that runs the original program on an emulated HD6303X with the RAM, keys, LEDs, LCD, MIDI, cartridge slot and MB63H114; its notes give the vectors and memory map (reported) |
| P14 | [tr707_negative_vibes](https://github.com/ewanuno/tr707_negative_vibes) | KiCad project replacing the TR-707/727's hard-to-find negative-supply coil with an ICL7660 DC-DC converter (12 V in, -10 V out); lists the removed parts Q1 Q2 T1 D2 D3 D18 C7 C8 R1 R2 |
| P15 | [Circuitbenders: TR-707](https://www.circuitbenders.co.uk/drummachine/TR707.html) | per-sound pitch controls (nine), separate decay for open/closed hat, crash and ride via the analog envelope, two 3-way DAC-distortion switches, an 18-way patchbay |

No public disassembly of the TR-707 OS itself was found; [Lemus's firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/tr707/docs/firmware.md) give its vectors and
memory map, and [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) read the TR-727's.
