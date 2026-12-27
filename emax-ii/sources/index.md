# Emax II: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Emax II operation manual | 1989 | sections on synth-diy.org's Emax group archive: [contents](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/18_00-Contents.pdf), [introduction](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/16_01-Intro.pdf), [Master](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf), [appendix](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/1_14-Appendix.pdf) | panel, modules, Master and Special pages, connections, chart, specifications, memory |
| D2 | E-mu, Emax MIDI and RS-422 specs | software 3.0, 16 Dec 1986 (for the first Emax) | [synth-diy.org](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) | the Emax SysEx command set the Emax II's messages match |
| D3 | E-mu, Emax Diagnostics and Trims | 1987 (for the first Emax) | [synth-diy.org](https://synth-diy.org/yg-archives2/raw/emax/files/33_EmaxDiagnostics.pdf) | comparison with the first Emax's diagnostics |

Facts are paraphrased from these documents, not quoted. No Emax II service manual, schematic or SysEx document was found.

## Firmware builds read

None. MAME lists the boot PROM set; no image was downloaded or read.

## Tools

None.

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
