# E-mu Morpheus and UltraProteus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Morpheus operation manual | FI420 Rev. C, 1993 | [audiofanzine.com](https://medias.audiofanzine.com/files/e-mu-morph-om-480525.pdf); [manualslib.com](https://www.manualslib.com/manual/642073/E-Mu-Morpheus.html) | SysEx header and the configuration, tuning and program-map commands (some pages only) |
| D2 | E-mu, Proteus SoundEngine MIDI specification | undated | [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | the family's front-panel commands, as a lead |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Edisyn, E-mu Morpheus editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus) | by Sean Luke: preset, hyperpreset and midimap editors for both models; the SysEx's limits; Proteus presets |
| A2 | [lentferj/emorphed](https://github.com/lentferj/emorphed) | a terminal browser and librarian for the Morpheus, with SysEx facts measured on a unit (bank numbers, timings, scratch midimap) |
| A3 | [SaintFlipper/morphedit](https://github.com/SaintFlipper/morphedit) | Morphedit, a Windows editor for both models, its C source and FAQ |
| A4 | [xy5662tfk5-web/emu-morpheus](https://github.com/xy5662tfk5-web/emu-morpheus) | an early research emulator: a 68020 core, no firmware boot; hardware notes from the reviews |
| A5 | [ambientsoundartist/UltraPro](https://github.com/ambientsoundartist/UltraPro) | a clean-room plug-in modelled on the UltraProteus's architecture; no E-mu data |
| A6 | [Sound On Sound, Dec 1993: Morphology](https://www.muzines.co.uk/articles/morphology/10809) | review and teardown: CPU, ASICs, DSP, DACs, memory |
| A7 | [Music Technology, Nov 1993: E-mu Morpheus](https://www.muzines.co.uk/articles/e-mu-morpheus/7649) | the Z-plane filter cube |
| A8 | [polynominal: E-mu UltraProteus](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html) | owner's page: 16 MB, MC68020, diagnostics keys, battery |
| A9 | [Wikipedia: E-mu Proteus](https://en.wikipedia.org/wiki/E-mu_Proteus) | release years |
| A10 | [altstrument](https://altstrument.org/) | no entry for either model |
| A11 | [awesome-music-gear-firmware, E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | no entry for either model |
| A12 | [KnobKraft Orm Emu_Morpheus.py](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Emu_Morpheus.py) | Open-source (AGPL) librarian adaptation: device-detect via version request `F0 18 0C <id> 0A F7` (reply 0B), preset request/data cmds 00/01, bank map RAM 0-127 / ROM 128-255 / CARD 256-319, with a second |
