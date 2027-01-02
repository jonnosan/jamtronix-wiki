# Emax II: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Emax II operation manual | 1989 | sections on synth-diy.org's Emax group archive: [contents](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/18_00-Contents.pdf), [introduction](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/16_01-Intro.pdf), [Master](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf), [appendix](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/1_14-Appendix.pdf) | panel, modules, Master and Special pages, connections, chart, specifications, memory |
| D2 | E-mu, Emax MIDI and RS-422 specs | software 3.0, 16 Dec 1986 (for the first Emax) | [synth-diy.org](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) | the Emax SysEx command set the Emax II's messages match |
| D3 | E-mu, Emax Diagnostics and Trims | 1987 (for the first Emax) | [synth-diy.org](https://synth-diy.org/yg-archives2/raw/emax/files/33_EmaxDiagnostics.pdf) | comparison with the first Emax's diagnostics |
| D4 | E-mu, Emax II Diagnostics and Trims (Diagnostics and Functional Test Procedures) | 1990; the Emulator Archive's edition of 1999 | [Wayback copy of emulatorarchive.com](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf) | power-on LED self-test, every hidden diagnostic test, EEPROM options, custom chips, sound-RAM layout |
| D5 | Emax users' group threads: "EMAX2 Editor/Librarian" (Oct 2000) and "Emax sysex control success!" (Oct 2003) | 2000, 2003 | [thread 165](https://synth-diy.org/yg-archives2/group/emax/thread/165/), [thread 1567](https://synth-diy.org/yg-archives2/group/emax/thread/1567/) | that the SysEx has no all-parameter dump; the Emax voice-parameter edit working on an Emax II |

Facts are paraphrased from these documents, not quoted. No Emax II schematic or SysEx document was found; the Emax users' group files, the Emulator Archive's Emax pages and the E-mu legacy mirror were searched for the SysEx document on 28 Dec 2026.

## Firmware builds read

EPROM dumps by [Edward d-tech](https://www.dtech.lv), from a public archive; both chips match the SHA-1 in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp).

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | boot ROM IP43A (even bytes) | 8,192 bytes | `df88a6c718018ba2641ea7d127376f9b6da10913fdf60e0a17859404fd04bde5` | dumped by [Edward d-tech](https://www.dtech.lv) |
| R2 | boot ROM IP43B (odd bytes) | 8,192 bytes | `51c65dc58c25574b5e01d2cfb10a0806e2640ec872df92f37e95ddc954bd6f35` | as R1 |
| R3 | joined | 16,384 bytes | `0645553ae25c7f87523af43441ca7b20322e3ac2fb17129baa68bb04e8ad07a4` | R1 and R2 interleaved |

## Tools

`strings` with offsets. No NS32000 code was traced.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's emax driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) | skeleton driver for the Emax, Emax Plus and Emax II: CPU, peripherals, address map, boot PROM set; not working, no sound |
| A2 | [CTRLR panel for the Emax II](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel) ([author's note](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/2_Note.txt)) | an owner's SysEx editor panel; the source of the messages on [midi-undocumented.md](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md) |
| A3 | [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt) and [emaxio.h](https://synth-diy.org/yg-archives2/raw/emax/files/4_EMAX-SRC-FOLDER/9_EMAXIO.H) | by Mike Prudence, 1993: DOS program that reads, writes and formats Emax I and II floppies; floppy geometry |
| A4 | [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm) | by James Grahame, Feb 1993: models, memory and drive upgrades, the hidden diagnostics code |
| A5 | [EMXP](https://www.emxp.net/) | free Windows software for vintage E-mu samplers: Emax II files, floppies, images, RS-422 and MIDI sample transfer |
| A6 | [Sound On Sound, Jul 1998: Emax II (Retrozone)](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone) | models, production years, last OS 2.14, diagnostics code, floppy capacity |
| A7 | [Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300) | review: prices, memory, voices, SCSI, RS-422, sample dump |
| A8 | [Wikipedia: E-mu Emax](https://en.wikipedia.org/wiki/E-mu_Emax) | dates, models |
| A9 | [Sound On Sound, Nov 1994: ESi32](https://www.soundonsound.com/reviews/emu-esi32) | the ESI-32 reads Emax II libraries |
| A10 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes Emax II banks; its [Emax bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMAX_FORMAT.md) cover both models |
| A11 | [senioradvisor2016-ux/EmaxForge](https://github.com/senioradvisor2016-ux/EmaxForge) | a macOS manager of Emax II disk images, for ZuluSCSI |
| A12 | [futschikato/EMuSer](https://github.com/futschikato/EMuSer) | a USB to RS-422 adapter board for the Emax and Emax II, from [EMXP's EMuSer](https://www.emxp.net/EMuSer.htm) |
| A13 | [aselstyne/E4B-Repair-Tool](https://github.com/aselstyne/E4B-Repair-Tool) | repairs Emax II banks converted by an Emulator IV, and lists the parameters the conversion gets wrong |
| A14 | [E-mu Emax II Memory Upgrade Unlocked](https://zine.r-massive.com/?p=5817) | a bootable disk that makes the "Adjust Features" service menu accept any diagnostics code (3629) and any authorization challenge; the second screen then takes upgrade codes (for example 00050 = 8 MB mono |
| A15 | [Edward d-tech](https://www.dtech.lv) | the public boot ROM images and their labels |
