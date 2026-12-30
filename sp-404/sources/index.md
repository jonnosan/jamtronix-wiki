# Roland SP-404 family: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | SP-404MKII Reference Manual (HTML) | 5.50; MIDI chart version 5, 1 Jul 2025 | [static.roland.com](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/index.html); PDF edition [SP-404mk2_v550_reference_eng04_W.pdf](https://static.roland.com/assets/media/pdf/SP-404mk2_v550_reference_eng04_W.pdf); all editions on [Roland's manuals page](https://www.roland.com/global/support/by_product/sp-404mk2/owners_manuals/) | MIDI chart, note map, CC effect numbers, system settings, card folders, image formats, specifications, panel and shortcuts; the [Panel descriptions](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/7878631578441099.html) drawing for [panel-mk2.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-404/panel-mk2.json) |
| D2 | SP-404MKII System Program 5.52 page | Jun 2026, with history back to 4.04 | [roland.com](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/) | versions, update procedure, version check |
| D3 | SP-404MKII System Program 4.04 page | Apr 2024, with history back to 3.00 | [tr.roland.com](https://tr.roland.com/support/by_product/sp-404mk2/updates_drivers/508400) | 3.x versions |
| D4 | SP-404MKII System Program 3.02 page | May 2023, with history back to 1.11 | [tw.roland.com](https://tw.roland.com/support/by_product/sp-404mk2/updates_drivers/507270) | 1.x and 2.x versions |
| D5 | Roland press release, SP-404MKII | 13 Oct 2021 | [roland.com](https://www.roland.com/us/company/press_releases/2021/Roland-Announces-SP-404MKII-Creative-Sampler-and-E/) | release |
| D6 | SP-404SX Owner's Manual (seven languages) | 2009; MIDI chart 1.00, 1 Jul 2009 | [static.roland.com](https://static.roland.com/assets/media/pdf/SP-404SX_egfsipd02_W.pdf) | SX MIDI, card folders, functions, factory reset, power-on keys, specifications |
| D7 | SP-404SX System Update 1.07 page | undated | [roland.com](https://www.roland.com/us/support/by_product/sp-404sx/updates_drivers/39ba2f11-6740-46d0-9286-0229f3c71bf7/) | SX versions and update procedure |
| D8 | SP-404A support downloads | — | [roland.com](https://www.roland.com/global/support/by_product/sp-404a/updates_drivers/) | the Wave Converter for the SX and A |
| D9 | Roland press release, SP-404A | 2017 | [roland.com](https://www.roland.com/us/company/press_releases/2017/ROLAND-INTRODUCES-SP-404A-LINEAR-WAVE-SAMPLER/) | release |
| D10 | SP-404 Service Notes | Sep 2005; Oct 2006 edition | [a copy on music-electronics-forum.com](https://music-electronics-forum.com/filedata/fetch?id=981354) | SP-404 specifications, parts, version check, backup, factory initialisation, update, test mode |
| D11 | SP-404 System Update 1.04 page | undated | [roland.com](https://www.roland.com/global/support/by_product/sp-404/updates_drivers/21b13e64-a247-438e-85bb-2589ce9fc656/) | SP-404 latest version |
| D12 | Wikipedia: Roland SP-404 | — | [en.wikipedia.org](https://en.wikipedia.org/wiki/Roland_SP-404) | release years of the SP-404 and SX |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None of these files are in this repo. Roland issues them free from its [5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/); check your own copy against the SHA-256. The APP1 hash is the stock file [klangfeld-labs/doom-os](https://github.com/klangfeld-labs/doom-os/blob/main/checksums.txt) patches. No SX or SP-404 image was read.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | MKII system program **5.52** | `sp404mk2_sys_v552.zip`, holding R2 and R3 | 1,966,465 | `ffe5cbbbc971383bcbef34959ea32cb36470d3c9eadad296f52bc4ea6a3cb3c5` | [Roland's 5.52 page](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/) |
| R2 | **APP0**, the BMC's program; header `App1_Main`, `2026/06/12 08:51`, `5.520001`; banner `TD003_C0A` 1.03, build 07426 | `SP404MKII_APP0.bin` | 2,359,296 | `3e35ff30137f741a715566e205384f9b434ca7ac3847e247bad3f0c9c8a2bd23` | in R1 |
| R3 | **APP1**, the main processor's program, 5.52, `2026/06/12` | `SP404MKII_APP1.bin` | 2,652,672 | `4a3d67711e14dcc97d50249a4eee7dd6df0251a2f37757cbbe2556c233730d80` | in R1 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | `strings -t x` and short Python scripts | string offsets, headers, the vector table, byte entropy, and the run addresses that string references fit |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2) ([notes](https://github.com/TuscanPL/SparkyMK2/tree/main/docs/re)) | open editor and librarian for the MKII over USB; its notes give the USB topology, the serial link, and the `SMP` and `PADCONF.BIN` formats |
| A2 | [iare-digital/open404](https://github.com/iare-digital/open404) ([protocol](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) | Go library and command line for the MKII's serial protocol: short commands, parameters, the SysEx file channel, patterns to MIDI files |
| A3 | [moahbeatlab/404tui](https://github.com/moahbeatlab/404tui) ([unit messages](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md)) | terminal app for the MKII, a port of [TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2); what the unit sends on USB MIDI and in its status reply |
| A4 | [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab) ([hardware notes](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md), [safety](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SAFETY.md)) | MKII firmware research and mod builder: chips, memory map, loader, dangerous update files, the BMC link |
| A5 | [nickpetty/dm-404](https://github.com/nickpetty/dm-404) | MKII emulator: Roland's 5.52 program on an emulated i.MX RT1060 in QEMU, with a DAW plug-in |
| A6 | [gsterlin/sp404mk2-tools](https://github.com/gsterlin/sp404mk2-tools) | early notes and scripts on the MKII's `PADCONF.BIN` and pattern files |
| A7 | [oblivia-simplex/404-stems](https://github.com/oblivia-simplex/404-stems) | MKII project files arranged as stems |
| A8 | [klangfeld-labs/doom-os](https://github.com/klangfeld-labs/doom-os) ([site](https://klangfeldlabs.com/doom-os), [checksums](https://github.com/klangfeld-labs/doom-os/blob/main/checksums.txt)) | a modified 5.52 for the MKII with a sequencer, piano roll and instruments; web patcher; patches APP1 only |
| A9 | [tracelistener/SP-ETC](https://github.com/tracelistener/SP-ETC) | a fork of [DOOM OS](https://github.com/klangfeld-labs/doom-os) for the MKII with a sound generator and drum kits |
| A10 | [Side-Piece](https://freakierfirmware.com/sp-404mk2/) | an added OS layer for the MKII built from the owner's 5.52 file |
| A11 | [izzieg-byte/tallfree](https://github.com/izzieg-byte/tallfree) | screen-reader firmware for the MKII, from 5.52 |
| A12 | [littletools404/404busdriver](https://github.com/littletools404/404busdriver) | Web MIDI controller for the MKII's effect buses |
| A13 | [moahbeatlab/404jam](https://github.com/moahbeatlab/404jam) | fork of [littletools404/404busdriver](https://github.com/littletools404/404busdriver) with more controls |
| A14 | [c023-DeV/SpTool](https://github.com/c023-DeV/SpTool) | Web MIDI effect controller for the MKII |
| A15 | [fxcircus/roland-sp404mkii-controller](https://github.com/fxcircus/roland-sp404mkii-controller) | Web MIDI controller and monitor for the MKII |
| A16 | [SP-404MKII FX CTRL](https://wftlrd.uk/sp404mk2fxctrl/) | closed-source browser effect controller for the MKII |
| A17 | [danielmcc123/doom-os-midi-conductor](https://github.com/danielmcc123/doom-os-midi-conductor) | a [DOOM OS](https://github.com/klangfeld-labs/doom-os) add-on that plays external synths from the MKII |
| A18 | [alei1180/sp-404-audio-converter](https://github.com/alei1180/sp-404-audio-converter) | browser converter of audio to the WAV formats of the SX, A and MKII |
| A19 | [good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware) ([developer notes](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) | custom firmware for the SX and A, patched from 1.07; the update container, memory map and test-mode entry |
| A20 | [jeromeboivin/404next](https://github.com/jeromeboivin/404next) ([hardware notes](https://github.com/jeromeboivin/404next/tree/main/docs/hardware)) | custom firmware for the SX and A, built on [EXTRAfirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware), and an emulator of the whole machine; the SH7263, the WSP, the SD format, MIDI IN |
| A21 | [MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads) | desktop manager of SX cards: pad settings, samples, patterns to and from MIDI |
| A22 | [uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools) | the library behind [MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads): `PAD_INFO.BIN` and pattern parsers for the SX and MKII |
| A23 | [bobgonzalez/spEdit404](https://github.com/bobgonzalez/spEdit404) | reads, edits and writes SX pattern files |
| A24 | [TylerOderkirk/ptn2midi](https://github.com/TylerOderkirk/ptn2midi) ([write-up](http://tyleroderkirk.github.io/ptn2midi/)) | SX patterns and samples to MIDI and SoundFont files |
| A25 | [altstrument: SP-404MKII](https://altstrument.org/devices/roland-sp-404-mkii) | a directory of the third-party MKII firmware and tools above |
| A26 | [MAME, Roland drivers](https://github.com/mamedev/mame/tree/master/src/mame/roland) | none found: no SP-404 driver among them |
| A27 | [altstrument: SP-404, SP-404SX and SP-404A](https://altstrument.org/devices/roland-sp-404) | the directory's page for the SX and A: the firmware and card tools above |
| A28 | [Awesome Music Gear Firmware: SP-404, SP-404SX and SP-404A](https://github.com/Lapin/awesome-music-gear-firmware#sp-404-sp-404sx-and-sp-404a) and [SP-404MKII](https://github.com/Lapin/awesome-music-gear-firmware#sp-404mkii) | the list's two SP-404 sections |
| A29 | [GOONS: SP-404MKII](https://djgoons.com/firmware/roland-sp-404mk2) and [SP-404SX](https://djgoons.com/firmware/roland-sp-404sx); [FW//RADAR: SP-404 MKII](https://fwradar.com/p/roland-sp-404-mkii/custom-firmware) | more directories of the firmware and tools |
| A30 | [uttori/uttori-audio-padinfo](https://github.com/uttori/uttori-audio-padinfo) | reads and writes `PAD_INFO.BIN` for the SP-404, SX and A |
| A31 | [jeromeboivin/SP404SXWaveConverter](https://github.com/jeromeboivin/SP404SXWaveConverter) | a Rust sample manager for SX and A cards |
| A32 | [filouDeNesque/sp404-A_VST](https://github.com/filouDeNesque/sp404-A_VST) | a VST3 and AU companion plug-in for the SX and A |
| A33 | [irpina/Sampson-Sample-Manager](https://github.com/irpina/Sampson-Sample-Manager) | a sample manager for several samplers, the MKII among them |
| A34 | [joanroig/nitools](https://github.com/joanroig/nitools) | exports Native Instruments Maschine groups and sounds for the MKII |
| A35 | [austinatchley/sp404-firmware-notes](https://github.com/austinatchley/sp404-firmware-notes) | notes toward a custom MKII OS, each claim tagged as fact or guess: the update files, the image layout the [DOOM OS](https://github.com/klangfeld-labs/doom-os) patcher shows, recovery rules |
| A36 | [alei1180/sp-404mk2-screen-customizer](https://github.com/alei1180/sp-404mk2-screen-customizer) | makes custom MKII start-up screens |
