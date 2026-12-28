# Korg DSM-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Korg DSM-1 owner's manual | undated, scanned | [polynominal.com](https://www.polynominal.com/Korg-DSM-1/korg-dsm1-manual.pdf) | modes, specifications, the MIDI implementation, the Disk Utility functions; it has no version page |
| D2 | DSM-1 voice data | 2017 PDF | [Korg USA support](https://www.korg.com/us/support/download/manual/1/373/3758/) | factory sound lists (not used for facts here) |
| D3 | Music Technology review, "This Year's Model", Lorenz Rychner | January 1988 | [muzines.co.uk](https://www.muzines.co.uk/articles/this-years-model/2225) | memory, disks, DSS-1 compatibility, dropped features, load times, the planned SCSI option; it names no software version. The only DSM-1 review in the [muzines.co.uk gear index](https://www.muzines.co.uk/gear/22/1/841) |

Facts are paraphrased from these documents, not quoted. No DSM-1 service manual was found (one for the DSS-1 exists).

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | none | — | — | no image was read |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Tesseract OCR | reading the scanned manual |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [polynominal.com: Korg DSM-1](https://www.polynominal.com/Korg-DSM-1/index.html) | specifications, CPU, filter chips, editors, a short-lived third-party upgrade |
| A2 | [HxC forum: Gotek and Korg DSM-1](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899) | DSM-1 and DSS-1 disk geometry, the drive, imaging with CopyQM, HxC set-up |
| A3 | [R-Massive: Korg DSS-1 and DSM-1 archive](https://zine.r-massive.com/?p=6555) | image converters (CopyQM to IMG and HFE) and a DSS-1 program lister |
| A4 | [MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp) | DSS-1 driver (not the DSM-1): chips and program versions of the keyboard |
| A5 | [Wikipedia: Korg DSS-1](https://en.wikipedia.org/wiki/Korg_DSS-1) | DSS-1 and DSM-1 history and figures |
| A6 | [Vintage Synth Explorer: DSS-1 and DSM-1](https://www.vintagesynth.com/korg/dss-1) | dates |
| A7 | [soundprogramming.net: Korg DSM-1](https://soundprogramming.net/samplers/korg/korg-dsm-1) | specifications |
| A8 | [Sound On Sound: Korg DSS-1](https://www.soundonsound.com/reviews/korg-dss1) | retrospective on the keyboard |
| A9 | [VSTizer DSS-1 (Kiss-Box)](https://www.kvraudio.com/product/vstizer-dss-1-by-kiss-box) | a plug-in editor and librarian for the DSS-1 (not the DSM-1) over RTP-MIDI, reported to move samples to and from the keyboard |
| A10 | [ST-Log: Edit DSS](https://www.atarimagazines.com/st-log/issue29/08-1_ST_NEWS_KORG_DSS-1_EDITING_SOFTWARE.php) | news of Savant Audio's Atari ST patch editor and librarian for the DSS-1 |
| A11 | [Vladistone/Arduino-MIDI-translator](https://github.com/Vladistone/Arduino-MIDI-translator) | an Arduino that turns MIDI CCs into the SysEx parameter changes of the DSS-1 and other early Korgs |
