# Alesis HR-16 and HR-16B: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, HR-16/HR-16B service manual | 1.00 | [ManualsDir](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html) (listed as a user manual); also [ManualsLib](https://www.manualslib.com/manual/1318389/Alesis-Hr-16.html) | circuit description, hidden keys, self test, updates, software history, SysEx and memory layout |
| D2 | Alesis, HR-16 instructions | copy titled HR-16:B; version not stated | [ManualsDir](https://www.manualsdir.com/manuals/724207/alesis-hr-16b-mmt-8.html); also [ManualsLib](https://www.manualslib.com/manual/3981/Alesis-Hr-16.html) | MIDI/UTIL functions, tape pages, MIDI chart |
| D3 | Alesis, SR-16 reference manual | Rev C | [alesis.com](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf) | that the HR-16 always follows song position |
| D4 | Alesis, company timeline | 2026 | [alesis.com](https://www.alesis.com/company) | release year |
| D5 | The Complete Guide to the Alesis HR-16 and MMT-8 (a book, AMSCO Publications) | 1989 | cited by the [SR-16 reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf), whose MIDI chapter is adapted from it | not read |

Facts are paraphrased from these documents, not quoted. The ManualsDir pages are OCR text of scans; where a table was
garbled the row says so.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.07 | 32,768 bytes | raw read `956dff42c1413aaf47b8a90e1d9778acb843536f62d98973f74e28460156db70`; descrambled `6f6e543ba666d0a492a1c2da975c977be618a2db148bbff378dc71dea2731206` | a dump shared by an owner; the raw file's SHA-1 `f1f13533…0e13be` and CRC32 `2582b6a2` match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)'s `hr16` set (version 1.07) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), 8051 language | the 1.07 read |
| T2 | a few lines of Python | undoing the address scramble ([X2](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#X2)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) | HR-16, HR-16B, MMT-8 and SR-16 driver (not working, no sound): memory map, ROM sizes and labels, program builds |
| A2 | [MAME alesis_a.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp) | a partial model of the DM3AG sound chip and its command format |
| A3 | [redconfetti: MMT-8 SysEx format](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed) | the MMT-8's dump header and packing, the same scheme with model byte `00` |
| A4 | [Vintage Synth Explorer: HR-16](https://www.vintagesynth.com/alesis/hr-16) | sounds, voices, the HR-16B, ROM swaps |
| A5 | [Sound On Sound, Jan 1988: Alesis HR-16](https://www.muzines.co.uk/articles/alesis-hr-16-drum-machine/3449) | review; no Thru socket |
| A6 | [Music Technology, Mar 1988: Alesis HR16](https://www.muzines.co.uk/articles/alesis-hr16-drum-machine/1063) | review |
| A7 | [Sound On Sound, Nov 1988: Using the Alesis HR16 as an expander](http://www.muzines.co.uk/articles/using-the-alesis-hr16-as-an-expander/4005) | playing it from MIDI as a sound module |
| A8 | [Sweetwater: Alesis re-initialisation routines](https://www.sweetwater.com/sweetcare/articles/alesis-re-initialization-routines/) | reset keys across Alesis units |
| A9 | [rogerkl/MMHR](https://github.com/rogerkl/MMHR) ([app](https://rogerkl.github.io/MMHR/)) | a browser organiser for HR-16 and MMT-8 memory dumps, as SysEx or as cassette WAVs: song editing, renumbering, the dump request (`07`) and the communications test (`09`) |
| A10 | [schlae/ProcessAlesisHR16Tape](https://github.com/schlae/ProcessAlesisHR16Tape) | a partial decoder of HR-16 cassette WAVs: the bit cells and the block framing |
| A11 | [lysol/hr16utils](https://github.com/lysol/hr16utils) | tools for making HR-16 and HR-16B sound ROMs |
| A12 | [Jacob Vosmaer: HR-16 ROM switcher](https://blog.jacobvosmaer.nl/0016-hr-16-rom-switcher/) | one unit that starts as an HR-16 or an HR-16B, from double-size EPROMs and a switch on their top address line |
| A13 | [altstrument: MMT-8](https://altstrument.org/devices/alesis-mmt-8/) | the MMT-8, which shares the HR-16's board design: three custom firmwares ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8), [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/), [SLOP-8](https://github.com/ewanuno/SLOP-8)); none for the HR-16 |
| A14 | [Lemus al-drums-16](https://github.com/lemus-dev/lemus/tree/main/machines/hr16) (and [al-drums-16b](https://github.com/lemus-dev/lemus/tree/main/machines/hr16b) for the HR-16:B) | an emulator plug-in (AGPL-3.0) that runs firmware v2.00 (or v1.09, v1.07, v1.06) on an 80C31 (MAME's core), with a model of the DM3AG voice chip ([notes](https://github.com/lemus-dev/lemus/blob/main/machines/hr16/docs/dm3ag.md)) (reported) |
