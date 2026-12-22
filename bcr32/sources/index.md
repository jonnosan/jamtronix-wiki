# Behringer BCR32: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | BCR32 User Manual (multilingual safety pages, then English) | Rev1, 6 Apr 2026 (the cover says V 2.0); 21 PDF pages, two printed pages to each; 3,922,580 bytes, SHA-256 `619f3ecfdf874210bf2c84e28b0d3d20583c83801781e53aee485ca8557fee04` | [Behringer](https://cdn-media.empowertribe.com/611d8696b95f80f8c46dbecd816d0b65/Manual_BE_0715-AAW_BCR32_A4_WW_2026-04-06_Rev1.pdf), linked from the BCR32 product page | hook-up p.14–15; controls p.16–17; global, ZAQ and CTRL settings p.17; step keys p.17–18; track keys, store and load, chains, programming, drum tracks p.19–20; mixer, erase, ZAQ GLOBAL p.20–21; CTRL mode, SysEx, CV calibration p.22–23; Control Tribe p.23; rear panel p.24; button and encoder modes p.25; LED options p.26; message types p.27–34 |
| D2 | BCR32 Firmware 1.0.5 Release Notes | 27 Nov 2026; 58,784 bytes, SHA-256 `cf50bdbedc993f73220751b5a233ef4bd34efb8f0e5de89af077201beb2f0ac9` | [Behringer](https://cdn-media.empowertribe.com/05c6927b73ae632c8ebb1d8a02145ecb/BCR32-1.0.5-release-notes.pdf), linked from the same page | drum hit levels, record by channel, new defaults, host protocol and SysEx numbers, boot loader and downgrade rules |
| D3 | Open-source hardware documents and demo firmware: README, MCU interface, firmware update protocol (entering the boot loader), schematic BE_0715-AAW_01-Top_Rev03, demo README and linker files | repository as read 22 Dec 2026 (last change 27 Nov 2026); AGPL-3.0 | [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (the maker's own) | CPU, memory sizes, pinout, peripherals, flash layout, USB identity, boot loader entry and recovery |

Facts are paraphrased from these documents, not quoted. Page numbers are the manual's printed ones.

## Firmware builds read

None. The official firmware reaches a unit through the maker's Control Tribe app (D1 p.23); whether it is also
published as a separate file was not checked, and no image has been read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading D1 and D2 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | none found | A search on 9 Dec 2026, for display and LED-ring feedback and for custom firmware, found only the maker's own repository (D3). No search for undocumented MIDI has been made |
