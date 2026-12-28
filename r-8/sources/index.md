# Roland R-8, R-8M and R-8 MkII: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, R-8 owner's manual | 1988–89; MIDI implementation 1.00, 30 Sep 1988 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf) | modes, menus, initialise keys, MIDI chapter, implementation, address map, chart, specifications |
| D2 | Roland, R-8M owner's manual | print code Feb 1991; implementation 1.00 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf) | initialise keys, patches and program change map, SysEx (model `36`, RQ1 answered), address map, sockets |
| D3 | Roland, R-8 MkII owner's manual | print code Nov 1992 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf) | initialise keys, SysEx (model `5E`), address map, R-8 data conversion |
| D4 | Roland, R-8 MkII service notes | 1st edition, Jan 1993 | [ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html) (an OCR rendering; key names partly missing) | test mode, test points, DAC part |
| D5 | Roland, R-8 service notes | not read | listed on [ManualsLib](https://www.manualslib.com/manual/1331862/Roland-R-8.html), 26 pages, without readable text | — |

The owner's manuals are scans without a text layer; they were read by OCR, and the model IDs, address-map ends and
initialise keys checked on the page images. Facts are paraphrased, not quoted.

## Firmware builds read

None. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) names R-8 2.02, R-8M 1.04 and R-8 MkII 1.0.3; none is linked here, since Roland did not issue them as
downloads.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's R-8 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) | by AJR and Valley Bell: CPU, memory map, the LP, card scrambling and tone-table format, ROM sets for all three models; not working, no sound |
| A2 | [MAME's Roland LP device](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp) | by Valley Bell: the MB87419/MB87420's registers and rate |
| A3 | [MAME's SN-R8 card list](https://github.com/mamedev/mame/blob/master/hash/r8_card.xml) | the eleven sound cards |
| A4 | [The Usual Suspects, FAQ](https://theusualsuspects.io/docs/faqs) | lists an R-8M emulator, with one Roland LP, as in development |
| A5 | [dsp56300/gearmulator, LP chip](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/lp) | The Usual Suspects' LP core (32 voices, DPCM decode, envelopes), credited to ValleyBell's research |
| A6 | [Wikipedia: Roland R-8](https://en.wikipedia.org/wiki/Roland_R-8) | history, the three models, the cards, reviews |
| A7 | [Vintage Synth Explorer: Roland R-8](https://www.vintagesynth.com/roland/r-8) | overview |
| A8 | [Music Technology, Feb 1989: Roland R8](https://www.muzines.co.uk/articles/roland-r8/2188) | review |
| A9 | [Sound On Sound, Feb 1989: Roland R8 Rhythm Composer](https://www.muzines.co.uk/articles/roland-r8-rhythm-composer/4490) | review |
| A10 | [Home & Studio Recording, Mar 1989: Roland R8](https://www.muzines.co.uk/articles/roland-r8/1373) | review |
| A11 | [Music Technology, Apr 1990: Roland R8M](https://www.muzines.co.uk/articles/roland-r8m/331) | review |
| A12 | [Sound On Sound, Apr 1990: Roland R8M](https://www.muzines.co.uk/articles/roland-r8m/5789) | review |
| A13 | [Music Technology, Jul 1993: Roland R-8 MKII](https://www.muzines.co.uk/articles/roland-r-8-mkii/5557) | review |
| A14 | [hasibm1/r8-studio](https://github.com/hasibm1/r8-studio) | a desktop step sequencer that plays the R-8 with MIDI notes; no SysEx yet |
