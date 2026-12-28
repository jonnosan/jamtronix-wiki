# Oberheim Matrix-6R: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Oberheim, Matrix-6 owner's manual | first edition, August 1985 | [polynominal](https://www.polynominal.com/oberheim-matrix-6/) (manual archive) | panel, modes and pages, MIDI and cassette parameters, master parameters (a scan; read by OCR) |
| D2 | Oberheim, Matrix-6 service manual, with the Revision 2.13 owner's manual addendum | preliminary edition, February 1986; addendum part no. 950062 | [polynominal](https://www.polynominal.com/oberheim-matrix-6/) (service archive) | calibration modes, reset and initialise, memory voltage, the 2.13 changes |
| D3 | Oberheim, Matrix-1000 owner's manual | second edition, July 1988 | [Audiofanzine scan](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf) | the shared SysEx header, packing and opcodes |
| D4 | A second manual archive on polynominal's 6R page | not read | [polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html) | listed for completeness; no 6R-only manual was read |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Origin |
|---|---|---|---|---|
| B1 | Matrix-6R OS 2.13, the 27256 EPROM at U5 (6809, loaded at 0x8000) | 32,768 bytes | `9e37cbd383f6f7e2dc903fc39ecb1e5eba1fffd14158463e736dbdef3f36a474` | a copy of the EPROM from a public archive of Oberheim operating systems; byte for byte the same as the 6R 2.13 set [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) carries (SHA-1 `8cf86af681c6b01a337e8202b57beb1626ba5372`) |

Oberheim's 2.11 for the 6R, the keyboard's 2.13a and [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)'s 2.14
and 2.15 were not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, with its built-in 6809 processor | disassembly of B1 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's Matrix-6 driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) and [keyboard device](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrixsynth_kbd.cpp) | by m1macrophage, from the schematics: the 6 and 6R memory map, VIA wiring, display, LED latches, protect switch, keyboard scan; ROM sets 2.11 and 2.13; not working, no sound |
| A2 | [Tauntek: Matrix 6 and 6R firmware update](http://www.tauntek.com/Matrix6Firmware.htm) | Bob Grieb's 2.14 and 2.15; the REMOTE connector; initialise after an early version |
| A3 | [Tauntek: code notes](http://www.tauntek.com/codeinfo.txt) | the update stack and why parameter changes are slow |
| A4 | [Tauntek: Matrix-6 LCD](http://www.tauntek.com/Matrix6LCD.htm), [keyscan](http://www.tauntek.com/M6keyscan.htm), [a voice board fault](http://www.tauntek.com/OBMatrixSix.htm) | a PIC that turns the display's serial data into a 1x16 LCD; the keyboard scan circuit; a CMOS latch-up at U711 |
| A5 | [CMU: Matrix-6 SysEx](https://www.cs.cmu.edu/~eli/music/m6-sysex.html) and [patch format](https://www.cs.cmu.edu/~eli/music/m6-patch.html) | Eli Brandt's summary of the May 1987 MIDI specification for 2.13 |
| A6 | [Stereoping: 1016R addendum](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf) | the 6's QUICK-mode requirement and the positive-only SysEx amounts |
| A7 | [tensquaresoftware/matrix-control](https://github.com/tensquaresoftware/matrix-control) | SysEx editor for the Matrix-1000, 6 and 6R |
| A8 | [coffeeshopped/matrix-editor](https://github.com/coffeeshopped/matrix-editor) and [Patch Base's Matrix-6 notes](https://coffeeshopped.com/patch-base-manual/oberheim-matrix-6) | Max editor; Patch Base's help, with the memory protect switch and aftermarket firmware notes |
| A9 | [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k) | runs the Matrix-1000's program (1.20), the 6R's sibling, on an emulated 6809 board |
| A10 | [fredconte-code/matrix-6000](https://github.com/fredconte-code/matrix-6000) | firmware for the M-VAVE FM-1 after the Matrix-6 and 1000, not for this unit |
| A11 | [polynominal: Matrix 6R](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html) and [Matrix 6](https://www.polynominal.com/oberheim-matrix-6/) | overview, panel and rear connectors |
| A12 | [Vintage Synth Explorer: Matrix-6R](https://www.vintagesynth.com/oberheim/matrix-6r), [Music Technology: Matrix-6R](https://www.muzines.co.uk/articles/oberheim-matrix-6r-expander/1920), [Wikipedia: Oberheim Matrix synthesizers](https://en.wikipedia.org/wiki/Oberheim_Matrix_synthesizers) | overview and review |
| A13 | [gligli's blog](https://gliglisynth.blogspot.com/) | GliGli's Matrix-1000 firmware work, the 6R's sibling |
| A14 | [KnobKraft Orm "Matrix 6/6R" adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Matrix%206.py) | explicit 6/6R SysEx adaptation: the unit must be put in QuickEdit mode (F0 10 06 05 F7) before any other SysEx and loses it on MIDI reset; master-data request used for device detect |
| A15 | [Edisyn Oberheim Matrix 1000 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/oberheimmatrix1000) | open-source Java patch + global editor (Matrix-1000 family; same patch format as the 6/6R) |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
has a Matrix-6 or 6R entry (searched 28 Dec 2026).
