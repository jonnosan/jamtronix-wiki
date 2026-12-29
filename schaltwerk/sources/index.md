# Doepfer Schaltwerk: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Schaltwerk users manual | August 1997, for software 1.1 (first English edition August 1996 as printed); 32 pages | [Doepfer PDF](https://doepfer.de/pdf/sw_man.pdf) | everything documented here: panel, menus, MIDI, effects, songs, power-on format, connections |
| D2 | Schaltwerk download page | latest files summer 2000 | [Doepfer](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm) | versions, dates, chip types, the V1.30 changes |
| D3 | SysEx dump header of Schaltwerk and Regelwerk | undated | [Doepfer](https://doepfer.de/pub/rw_sw_sysformat.htm) | the header |
| D4 | Regelwerk download page | 30 Jul 1999 | [Doepfer](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm) | Werkmap; the warning that loading a dump overwrites its slot |
| D5 | EPROM software update, general | undated | [Doepfer](https://doepfer.de/pub/epromupdate.htm) | the update procedure (written for the Regelwerk, linked from the Schaltwerk page) |
| D6 | Schaltwerk product page | undated | [Doepfer](https://doepfer.de/sw.htm) | specifications, case, price |
| D7 | Doepfer timeline | current | [Doepfer](https://doepfer.de/time.htm) | release year |

Facts are paraphrased from these documents, not quoted. A local copy of D1 (with a text extraction) was kept for this
work; D2 to D7 were read on line.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | V1.10 (`SCHALT.110`, for the 27C512) | 59,528 bytes | `a4493d8384cda22527330138b56d88a89f8cd48a818352ccc75a8a6b67716ae4` | Doepfer's [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm) |
| R2 | V1.30 (`schalt.130`, for the 27C512) | 58,723 bytes | `5af559f102db856446c1871b6b352a8825b79d2eb9080efba9b4d586b2ea2868` | the same page |

V1.20 and V1.31, the same code for the 27C010, were not downloaded.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | Werkmap ([Regelwerk download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) | Doepfer's Windows tool that renumbers Schaltwerk and Regelwerk dumps in `.SYX` files |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MATRIXSYNTH: Doepfer Schaltwerk pattern sequencer (2012)](https://www.matrixsynth.com/2012/10/doepfer-schaltwerk-pattern-sequencer.html) | a sale listing quoting Doepfer's specification |

No disassembly, emulator or other reverse engineering of the Schaltwerk was found (GitHub and web searches, 29 Dec 2026).
A later Sound On Sound article mentions an earlier review of the unit; it was not found.
