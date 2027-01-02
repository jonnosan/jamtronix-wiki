# TC-Helicon VoicePrism Plus: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | TC-Helicon, VoicePrism user manual | edition 1.4, PDF of Nov 2000 | [Wayback copy of tc-helicon.com](https://web.archive.org/web/20101231163749/http://www.tc-helicon.com/download/manuals/voiceprism/VOICEprism.pdf) | panel, connectors, Utility pages, MIDI appendix |
| D2 | TC-Helicon, VoicePrismPlus MIDI System Exclusive | version 1.0 | [Wayback copy of tc-helicon.com](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf) | the parameter-edit message |
| D3 | TC-IVL Ventures, How to upgrade VoicePrism software | undated | [Wayback copy of TC's service site](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf) | the owner and technician update routes, recovery, the self test |
| D4 | TC-Helicon, VoicePrism Plus manual supplement (VoiceCraft), IVL part SUP0129 | R1.1 | [Wayback copy of tc-helicon.com](https://web.archive.org/web/20110617100829/http://www.tc-helicon.com:80/download/manuals/voiceprismplus/VoicePrismPlus_11.pdf) | the card's digital I/O and specifications, the Routing and Version pages |
| D5 | TC-Helicon, VoicePrism Plus Upgrade Troubleshooting (service document) | undated | TC's service site, which no longer answers; read through a search engine's extract of it (29 Dec 2026); no copy found to link | the block diagram: a Philips XA host CPU, the flash at U38, a Xilinx FPGA |
| D6 | TC-Helicon, VoiceCraft installation guide | | [ManualMachine](https://manualmachine.com/tchelicon/voicecraft/1803709-installation-guide) | the card's header J12, board and part designations |
| D7 | TC-Helicon, VoiceCraft service bulletins and installation notes | | [zZounds copy](https://cf3.zzounds.com/media/VC-Ins-man-494bfbc5b73286167a99124537724bad.pdf) | the board designations, U28 |
| D8 | Philips, 80C51XA data handbook (XA-G3, P51XAG3x) | | NXP's product page (no longer online) | the XA family's architecture |
| D9 | CMX Systems, CMX-RTX | | cmx.com ([archived copy, 2 Dec 2026](https://web.archive.org/web/20261202063555/http://www.cmx.com/)) | the real-time kernel the host OS names |
| D10 | Wireshark, MIDI SysEx maker-ID table | current | [data-midi-sysex-id.h](https://github.com/wireshark/wireshark/blob/master/epan/dissectors/data-midi-sysex-id.h) | whose IDs `00 00 0B` (IVL Technologies) and `00 01 38` (TC-Helicon) are |

Facts are paraphrased from these documents, not quoted. TC's service host no longer answers, so its files are
linked through the Wayback Machine.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | host OS 1.05 (Philips XA) | 524,288 bytes | 84227b07d78a350633b1b3a3e5e0dffa3951467b956bd4125af350a551d43793 | a third-party archive of EPROM images; the dumps come with notes by [Edward d-tech](https://www.dtech.lv) |
| R2 | host OS 1.05 with demo content | 524,288 bytes | df2a6c2852c8757f05eed0fd0b9a2b32b0d3ae8dcfb42058c2d1034ce7cb4cfe | the same archive |
| R3 | voice engine `vmx306` (ADSP-2181) | 262,144 bytes | 419d33ad066f6bd66ad1a2898390afe3fc53c0ca7d6b01a5dc3f9500e240740b | the same archive |
| R4 | VoiceCraft card 1.14 (DSP56362) | 524,288 bytes | d0dd7c227e03fe513c57b65c4f059e252f84c6179705d42f1d5f1acdd3dbb4bf | the same archive |

TC distributed its updates as SysEx files; none of those was read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, `DSP56300:LE:24:default` | the VoiceCraft card's program |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 with the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) ADSP-218x module, `ADSP218x:BE:16:default` | the voice engine |
| T3 | [MAME's XA disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/xa/xadasm.cpp) (`xadasm.cpp`, in [mamedev/mame](https://github.com/mamedev/mame/tree/master/src/devices/cpu/xa)) | identifying the host CPU from the OS's instructions, then disassembling the OS's MIDI, SysEx and flash code |
| T4 | [IDA Pro's processor list](https://docs.hex-rays.com/8.4/user-guide/disassembler/supported-processors) | a 51XA-G3 module exists; not used |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, Nov 2001: TC-Helicon VoicePrism Plus](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus) | review: the card's digital I/O and external sync, the doubled dynamics, the MIDI modes |
| A2 | [altstrument.org](https://altstrument.org/) | the custom-firmware directory: no entry for the VoicePrism or VoicePrism Plus (28 Dec 2026) |
| A3 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the custom-firmware list: no TC-Helicon entry (28 Dec 2026) |
| A4 | [Edward d-tech](https://www.dtech.lv) | notes on the image's chips and labels, and on the demo sounds' ADPCM format |

No editor, emulator, custom firmware or reverse-engineering write-up for the VoicePrism or the Plus was found.
