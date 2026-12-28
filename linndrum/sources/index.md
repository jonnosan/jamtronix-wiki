# LinnDrum: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | LinnDrum owner's manual | undated | [Internet Archive](https://archive.org/details/synthmanual-linndrum-owners-manual) | panel, sockets |
| D2 | LinnDrum service manual | undated | [Internet Archive](https://archive.org/details/synthmanual-linndrum-service-notes); [manuals.fdiskc.com](https://manuals.fdiskc.com/tree/Linn/) | circuit, parts |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 2.1, chip A | 4,096 bytes | `bfb5ad3a62653292ae802882137a91339214b787cb3c64fa4f20be43b9b1e38a` | an owner's dump, from a public archive |
| R2 | 2.1, chip B | 4,096 bytes | `2b4fb09916a29e220843a336542358e755767ecdc549a723c52418fcd45ac6c2` | as R1 |
| R3 | 3.1, chip A | 4,096 bytes | `8e5fa539d2ba5f6c410ebe0447d38a0bc184972149d584c78262f592798f88e4` | as R1 |
| R4 | 3.1, chip B | 4,096 bytes | `b3cdb353781395ff44ee0947aa2a6c244ddf99750045ceefeed7eee19a1073e9` | as R1 |

Dumps of the sample chips were compared too. In [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) the cabasa, claps and bass chips are marked as not dumped. A public archive has a 4 KB cabasa that is the first half
of the [Linn 9000's](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#sample-eproms) byte for byte, so it is probably the factory one (inferred). Two copies of the second conga
chip circulate, 73 bytes apart; every difference is a bit that reads 1 instead of 0 in one of them, as an ageing EPROM would give (inferred).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [z80dis](https://pypi.org/project/z80dis/) | disassembly |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [linndrumcass](https://sourceforge.net/projects/linndrumcass/) ([GitHub page](https://github.com/kmi9000/linndrumcass)) | by Klaus Michael Indlekofer: reads and writes LinnDrum tapes as WAV and turns patterns into MIDI files. The source of our memory and tape formats |
| A2 | [MAME's linndrum driver](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | by m1macrophage: a working emulation with a detailed account of the circuits, ports and ROM set |
| A3 | [ivop/am6070towav](https://github.com/ivop/am6070towav) | converts AM6070 sample chips to WAV and recognises known Linn chips |
| A4 | [Wikipedia: LinnDrum](https://en.wikipedia.org/wiki/LinnDrum) | history, the "LM-2" name, numbers |
| A5 | [Synthesizer firmware collection, midisoft.de](https://www.midisoft.de/firmware/Synthesizer_Firmware_Update_Eproms.html) | public archive with LinnDrum chips |
| A6 | [Synth EPROM dumps, dbwbp.com](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) | public archive with LinnDrum chips |
| A7 | [thesynthdump.com](https://thesynthdump.com/) | public archive of synth ROMs |
| A8 | [seriescircuits.com ROM archive](https://seriescircuits.com/vintage-synthesizer-rom-archive/) | public archive with Linn chips |
| A9 | [Music Technologies Group EPROM list](http://www.musictechnologiesgroup.com/mtg_eproms.htm) | lists LinnDrum 3.1 and Linn 9000 versions |
| A10 | [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) | a MAME-based plug-in (AU, VST3) whose machines include the LinnDrum |
