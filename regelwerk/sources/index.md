# Doepfer Regelwerk: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Regelwerk user manual | user manual V1.0 for software V1.2; first edition 13 Oct 2000; 48 pages | [Doepfer PDF](https://doepfer.de/pdf/rw_man.pdf) | panel, menus, MIDI behaviour, power-on format, connections |
| D2 | Regelwerk English online manual, with its chapters on connections, the concept and the FAQ | preliminary edition, May 1998 | [Doepfer](https://doepfer.de/seq/rwme_0_3.htm) | the same topics, earlier wording; the FAQ |
| D3 | Note: preset, pattern and snapshot data | undated | [Doepfer](https://doepfer.de/seq/Note_Pres_Patt_Snap.htm) | record fields and defaults |
| D4 | Note: the pattern sequencer | undated | [Doepfer](https://doepfer.de/seq/Note_PatternSeq.htm) | steps, tracks, patterns |
| D5 | Note: how to build a SysEx string | undated | [Doepfer](https://doepfer.de/seq/Note_EditString.htm) | the string editor |
| D6 | Regelwerk download page | latest files 30 Jul 1999 | [Doepfer](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm) | versions and changes, firmware files, Werkmap, user presets |
| D7 | SysEx dump header of Schaltwerk and Regelwerk | undated | [Doepfer](https://doepfer.de/pub/rw_sw_sysformat.htm) | the header and dump types |
| D8 | EPROM software update, general | undated | [Doepfer](https://doepfer.de/pub/epromupdate.htm) | the update procedure, file name |
| D9 | Summary of the Regelwerk mailing list | to autumn 1999 | [Doepfer](https://doepfer.de/faq/rw_faq.htm) | Doepfer's answers: memory use, boards, faders, dump sizes, no MIDI update |
| D10 | Regelwerk product page | undated | [Doepfer](https://doepfer.de/rw_e.htm) | specifications |
| D11 | Regelwerk Editor page | V2.40, 19 Oct 2000 | [Doepfer](https://doepfer.de/pub/regelwrk/RegelwerkEditor.htm) | the PC editor |
| D12 | Doepfer timeline | current | [Doepfer](https://doepfer.de/time.htm) | release year |

Facts are paraphrased from these documents, not quoted. A local copy of D1 (with a text extraction) was kept for this
work; the pages D2 to D12 were read on line.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | V1.70 (`regel.170`, for the 27C512) | 65,388 bytes | `1ff5590bddfbbf2707e75ea5de7d9d53bc176e9d590def56b46b40db38fa8a46` | Doepfer's [download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm) |
| R2 | V1.71 (`regel.171`, for the 27C010) | 130,924 bytes | `50b78bee6e05c17013e3a1b952f3921057f846592e9904adcea983700133fb3d` | the same page |

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [Regelwerk Editor](https://doepfer.de/pub/regelwrk/RegelwerkEditor.htm) | Doepfer's freeware Windows editor (V2.40): a virtual Regelwerk, preset and pattern exchange with the unit, a MIDI monitor, standard MIDI file load and save |
| L2 | Werkmap ([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) | Doepfer's Windows tool that renumbers Regelwerk and Schaltwerk dumps in `.SYX` files |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound: Doepfer Regelwerk, February 1999](https://www.soundonsound.com/reviews/doepfer-regelwerk) | review when new: panel, sync, strings, the EPROM update route, early bugs |

No disassembly, emulator or other reverse engineering of the Regelwerk was found (GitHub and web searches, 29 Dec 2026).
