# Alesis SR-16: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, SR-16 reference manual | Rev C (PDF made 2004, last modified 2016) | [alesis.com](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf) | everything on the panel, MIDI, backup, reset and version |
| D2 | Alesis, SR-16 quickstart guide | Rev C | [alesis.com](https://www.alesis.com/rscdn/920/documents/SR16_Quickstart_Guide_RevC.pdf) | listed for completeness; nothing beyond D1 used |
| D3 | Alesis, company timeline | 2026 | [alesis.com](https://www.alesis.com/company) | release year, still in production |
| D4 | Alesis, HR-16/HR-16B service manual | 1.00 | [ManualsDir](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html) | the predecessor's SysEx and hardware, for comparison |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.04 | 65,536 bytes | `d6b5d42901b119d4b29e370825b0ee5ddb07555e3c156855387a3ab70e8337b0` | a dump shared by an owner; SHA-1 `0bbeb4bd…617e` and CRC32 `d049af6e` match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)'s `sr16` set |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), 8051 language | the 1.04 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) | SR-16 driver (not working, no sound): CPU, memory map, ROM sizes, the LCD, build 1.04 |
| A2 | [Vintage Synth Explorer: SR-16](https://www.vintagesynth.com/alesis/sr-16) | overview |
| A3 | [Sound On Sound, Dec 1990: Alesis SR16](https://www.muzines.co.uk/articles/alesis-sr16/7337) | review: no headphone output, no record button |
| A4 | [Music Technology, Feb 1991: Alesis SR16](https://www.muzines.co.uk/articles/alesis-sr16/776) | review: 233 sounds, LCD not backlit, eight velocity levels |
| A5 | [Sweetwater: Alesis re-initialisation routines](https://www.sweetwater.com/sweetcare/articles/alesis-re-initialization-routines/) | the SR-16's reset keys |
| A7 | [redconfetti: MMT-8 SysEx format](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed) | the Alesis dump header and packing on a sibling |
