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

None.

## Tools

None.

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
