# Korg SQ-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | SQ-1 Owner's Manual (English, French, German, Spanish, Japanese) | edition EFGSJ 2, published 03/2024; 1,008,731 bytes, SHA-256 `7018977276724f1efc1d083de1ab078204d39937fecf1b19ced0eea520831aaa` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2017/) | controls, modes, global settings, specifications, the update path |
| D2 | SQ-1 MIDI Implementation | revision 1.00, 27 Feb 2015; 7,259 bytes, SHA-256 `b8862b6a057b79ef0a7d24e2b23e7233a747eb07e57280b4a58f3ab2c0b2fd95` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2726/) | every MIDI message |
| D3 | SQ-1 MIDI Implementation Chart | dated 7 Oct 2014; 998,387 bytes, SHA-256 `943bda43c58272091e6dacc8536a3553a14cac4abba652216750a56a1615bb14` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2018/) | cross-check of D2 |
| D4 | SQ-1 FAQ / tips | 103,847 bytes, SHA-256 `97d3039b1bbba99bf433dd2d21a3b7ac1b8fa070da873d7762524187731ab0b3` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2303/) | sync, MIDI-to-CV, gate polarity, factory settings |
| D5 | FM3 MB9BFxxx series hardware set-up (application note AN204877) | — | [Infineon](https://www.infineon.com/assets/row/public/documents/30/42/infineon-an204877-fm3-mb9bfxxx-series-hardware-set-up-applicationnotes-en.pdf) | the FM3's mode pins and serial programming mode |
| D6 | OpenOCD's FM3 flash driver | — | [openocd.org](https://openocd.org/doc/doxygen/html/fm3_8c_source.html) | SWD tool support for the family |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No SQ-1 firmware image is published, and none has been read from a unit.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading D1, D3 and D4 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Auxren, "Inside the Korg SQ1"](https://www.auxren.com/2015/08/inside-korg-sq1.html) (Aug 2015) | teardown photos; the FM3 microcontroller |
| A2 | [betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) (Dec 2026) | board names and the 6-pad header from A1's photo; that no SQ-1 updater exists and what the MS-20M Kit updater is; the MIDI and global settings |
| A3 | [Markus Fuller's SQ-1 teardown video (MF#67)](https://www.youtube.com/watch?v=UHRWX-sRAhk) | a video teardown; not used for any fact here |
| A4 | [Audiostry, "Korg SQ-1 mod - Start/Stop control"](https://www.audiostry.com/post/korg-sq-1-mod-start-stop-control) | an external start/stop input wired to the START/STOP button |
| A5 | [ModWiggler thread on SQ-1 trigger outputs](https://www.modwiggler.com/forum/viewtopic.php?t=168368) | hardware mods for per-step triggers |
| A6 | [Infineon developer forum, unlocking FM3 flash security](https://community.infineon.com/t5/Legacy-microcontrollers/Unlocking-flash-after-security-is-enabled/td-p/239518) | what flash security blocks and how it is cleared |
| A7 | [Emil's Projects, volca fm firmware](https://uglyduck.vajn.icu/ep/archive/2018/01/) | a Korg FM4 unit read out over J-Link |
| A8 | [okyeron/simpleseq](https://github.com/okyeron/simpleseq), [zetof/web-zq1](https://github.com/zetof/web-zq1) | software sequencers modelled on the SQ-1; nothing on its internals |
| A9 | [Auxren, "How to bananafy the Korg SQ-1"](http://www.auxren.com/2017/12/how-to-bananafy-korg-sq-1.html) (2017) | how the case comes apart |

No custom firmware, firmware dump or undocumented-MIDI study of the SQ-1 was found, and
[altstrument](https://github.com/philmillman/altstrument) lists none (searched 22 Dec 2026).
