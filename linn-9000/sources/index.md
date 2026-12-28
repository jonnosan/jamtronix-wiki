# Linn 9000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Linn 9000 owner's and service manual | undated | [polynominal.com](https://www.polynominal.com/linn-9000/linn9000-service-manual.pdf) | circuit descriptions, options, panel, MIDI use |
| D2 | Linn 9000 schematics | drawings of 1984 and 1985 | [manuals.fdiskc.com](https://manuals.fdiskc.com/tree/Linn/); [synthmanuals.com](https://synthmanuals.com/manuals/linn/linn_9000/schematics/) | voices, option cards, sockets |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 5.17, chip B | 16,384 bytes | `f48348cb928872287cf11e7f93d8dae4ecd255cfd8bf5e76aadd87ec2d9c8a1f` | an owner's dump, from a public archive |
| R2 | 5.17, chip C | 16,384 bytes | `327788cdeeb351ee680eae6f378ac7477ac40da8ff5ba57a4c41a676194cd1bc` | an owner's dump, from a public archive |
| R3 | 5.17, chip D | 16,384 bytes | `c37acaf91e62b7831c9700ebf0286a4badfbcccf16e512e54011d9164da974e1` | an owner's dump, from a public archive |
| R4 | 5.17, chip E | 16,384 bytes | `c4d796f2e83675975539116e62a0cf32dabcbb78abd4fef3a0884933541c0733` | an owner's dump, from a public archive |
| R5 | 5.17, chip F | 16,384 bytes | `6f9a3631eaebd072ac5b189beb0a722fd812a518d07337acc1e6ef097f342837` | an owner's dump, from a public archive |
| R6 | 6.62, chip B | 16,384 bytes | `773982daeb49ab26d06d911bbc04110dfc32f8c8c0a65267f651f4e244c0cab4` | an owner's dump, from a public archive |
| R7 | 6.62, chip C | 16,384 bytes | `238937a6f434f3a98e0b7241b4811ac57727f718b2ad3b428cca54480c30acee` | an owner's dump, from a public archive |
| R8 | 6.62, chip D | 16,384 bytes | `1a74f03e2c76fed6059aadb0eae86c68d2db02147ce7176d46107c17037403b5` | an owner's dump, from a public archive |
| R9 | 6.62, chip E | 16,384 bytes | `585a65c9beb26022c157faec623bc836eb94ec936a74c7fea386a15cfdd4c46c` | an owner's dump, from a public archive |
| R10 | 6.62, chip F | 16,384 bytes | `b65a6b21c2519b780773df8ef1f37b157a9f33fcb87540beadd3fb044a82b6c8` | an owner's dump, from a public archive |

Dumps of the sample chips were compared with each other and the LinnDrum's; the results are in [file-formats.md](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#sample-eproms).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Capstone](https://www.capstone-engine.org/) | 8088 disassembly |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [linn9000fs](https://sourceforge.net/projects/linn9000fs/) ([GitHub page](https://github.com/kmi9000/linn9000fs)) | by Klaus Michael Indlekofer: reads and writes Linn 9000 and LinnSequencer disks, sounds and sequences. The source of our disk and sequence formats |
| A2 | [linn9000cass](https://sourceforge.net/projects/linn9000cass/) ([GitHub page](https://github.com/kmi9000/linn9000cass)) | by the same author: decodes the data cassettes |
| A3 | [ivop/am6070towav](https://github.com/ivop/am6070towav) | converts AM6070 sample chips to WAV |
| A4 | [HxC forum: Linn 9000 disks](https://hxc2001.com/floppy/forum/viewtopic.php?t=3342) | floppy emulators and the drive's wiring |
| A5 | [polynominal.com: Linn 9000](https://www.polynominal.com/linn-9000/) | photos, specifications, manual |
| A6 | [Electronics & Music Maker, April 1985](https://www.muzines.co.uk/articles/linn-9000/1874) | a review when it was new |
| A7 | [Wikipedia: Linn 9000](https://en.wikipedia.org/wiki/Linn_9000) | history, numbers, the program's troubles |
| A8 | [cyborgstudio.com: Linn 9000](https://www.cyborgstudio.com/linn-9000) | overview |
| A9 | [electrongate.com](http://www.electrongate.com/) | a list of Linn sound files; the origin of the sound list used here |
| A10 | [Synthesizer firmware collection, midisoft.de](https://www.midisoft.de/firmware/Synthesizer_Firmware_Update_Eproms.html) | public archive with Linn 9000 chips |
| A11 | [Synth EPROM dumps, dbwbp.com](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) | public archive with Linn 9000 chips |
| A12 | [Music Technologies Group EPROM list](http://www.musictechnologiesgroup.com/mtg_eproms.htm) | lists versions 3.19 and 5.17 |
| A13 | [R-Massive: Drum Machine Sound ROM Decoder Suite](https://zine.r-massive.com/drum-machine-sound-rom-decoder-suite/) | a tool that decodes the sound EPROMs of several drum machines, the Linn 9000 among them, to WAV |
| A14 | [Wikipedia: Forat F9000](https://en.wikipedia.org/wiki/Forat_F9000) | Forat's rewritten Linn 9000: its OS (latest 7.09), more sounds and sequence memory, MIDI clock and song position |
