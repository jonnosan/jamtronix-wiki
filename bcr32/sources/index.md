# Behringer BCR32: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | BCR32 User Manual (multilingual safety pages, then English) | Rev1, 6 Apr 2026 (the cover says V 2.0); 21 PDF pages, two printed pages to each; 3,922,580 bytes, SHA-256 `619f3ecfdf874210bf2c84e28b0d3d20583c83801781e53aee485ca8557fee04` | [Behringer](https://cdn-media.empowertribe.com/611d8696b95f80f8c46dbecd816d0b65/Manual_BE_0715-AAW_BCR32_A4_WW_2026-04-06_Rev1.pdf), linked from the BCR32 product page | hook-up p.14–15; controls p.16–17; global, ZAQ and CTRL settings p.17; step keys p.17–18; track keys, store and load, chains, programming, drum tracks p.19–20; mixer, erase, ZAQ GLOBAL p.20–21; CTRL mode, SysEx, CV calibration p.22–23; Control Tribe p.23; rear panel p.24; button and encoder modes p.25; LED options p.26; message types p.27–34 |
| D2 | BCR32 Firmware 1.0.5 Release Notes | 27 Nov 2026; 58,784 bytes, SHA-256 `cf50bdbedc993f73220751b5a233ef4bd34efb8f0e5de89af077201beb2f0ac9` | [Behringer](https://cdn-media.empowertribe.com/05c6927b73ae632c8ebb1d8a02145ecb/BCR32-1.0.5-release-notes.pdf), linked from the same page | drum hit levels, record by channel, new defaults, host protocol and SysEx numbers, boot loader and downgrade rules |
| D3 | Open-source hardware documents and demo firmware: README, MCU interface definition, firmware update protocol part 1 (entering the boot loader), schematic BE_0715-AAW_01-Top_Rev03, demo README, linker and scatter files, and the demo application's C sources (`demo/App/`, `demo/Board/`) | commit `464ba16` of 27 Nov 2026, read 22 and 30 Dec 2026; AGPL-3.0 | [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (the maker's own) | CPU, memory sizes, pin map, peripherals, flash layout, image format, USB identity, the hand-over SysEx (`App/sysex.c`), the jump to the boot loader (`App/boot_jump.c`), boot loader entry and recovery |

Facts are paraphrased from these documents, not quoted. Page numbers are the manual's printed ones.

## Firmware builds read

| ID | Build | What was read | Tag |
|---|---|---|---|
| B1 | official application, 1.0.5 and earlier | not read: it reaches a unit only through the maker's Control Tribe app (D1 p.23), and no image was found as a file | documented (the app); none found (the file) |
| B2 | the maker's demo application 0.0.1, as source | every C source in `demo/App/` and the board support, startup and scatter files in `demo/Board/` of [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (D3). A source read, not a disassembly: no binary was built or read | code |
| B3 | the maker's update tools (Windows and macOS) | present in the same repository as binaries without source; not disassembled | documented (their presence) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading D1 and D2 |
| T2 | git, a text editor | reading D3's documents and demo sources at commit `464ba16` |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | none found | no released custom firmware other than the maker's demo ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)); Rotary Club is reported as not yet released ([plentyofnames/eyeofprovidence](https://github.com/plentyofnames/eyeofprovidence)). No search for undocumented MIDI has been made |
| A2 | [TheLazyGeekGuy/bcr32-studio](https://github.com/TheLazyGeekGuy/bcr32-studio) | a browser editor: live front panel, assignments, MIDI Learn, presets, BCL import and export, Zaquencer step editing; reports controller firmware 1.0.2 and 1.0.3 and 82 controls of eight fields each |
| A3 | [UniversalSyntropy/bcr32](https://github.com/UniversalSyntropy/bcr32) | unofficial documentation: the manual restructured as a reference, set-up guides and device data |
| A4 | [plentyofnames/eyeofprovidence](https://github.com/plentyofnames/eyeofprovidence) | a browser editor for Rotary Club, a custom BCR32 firmware that its author reports as not yet released (0.23 or later needed): four pages of 32 knobs and 16 keys, read and written in 256-byte blocks |
| A5 | [tijnisfijn/behringer-desktop-emulators](https://github.com/tijnisfijn/behringer-desktop-emulators) | runs the maker's demo firmware ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)) on macOS with an emulated panel: OLED, LED rings, knobs, CV and gate, MIDI as virtual ports |
| A6 | [altstrument: BCR32](https://altstrument.org/devices/behringer-bcr32/) | the custom-firmware directory's page: the maker's demo firmware and [BCR32 Studio](https://github.com/TheLazyGeekGuy/bcr32-studio) |
| A7 | [GOONS: Behringer BCR32 custom firmware](https://djgoons.com/firmware/behringer-bcr32) | a firmware directory's page; it lists the maker's demo firmware |
