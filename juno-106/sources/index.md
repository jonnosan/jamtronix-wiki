# Roland Juno-106: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, Juno-106 owner's manual | — (a 36-page scan without text, read by OCR) | [roland.com](https://cdn.roland.com/assets/media/pdf/JUNO-106_OM.pdf) | panel drawing (pages 3–4), memory, tape, controls, MIDI functions, MIDI implementation and chart (pages 34–35) |
| D2 | Roland, Juno-106 service notes | first edition 31 Jul 1984 (a later printing), 21 pages | [Internet Archive](https://archive.org/details/roland_JUNO-106_SERVICE_NOTES) | specifications, parts change notes, parts list, block diagram, circuit descriptions, CPU pin tables, adjustment and the test program, MIDI notes |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | CPU board v5 (`v5 a_5.ic2`) | 8,192 bytes, the second half blank | `d43cce5578ee2f16b27c8b06bff30743e3e2dffc796d033811e565d5d578c52e` (CRC32 `4818686b`, as MAME's) | a public firmware collection |
| R2 | module board v2 (`v2 b_2.ic37`), not read | 8,192 bytes, the second half blank | `f3c48e14434e29e264407e9163f30c0473f94c20957799ecf75746099d1bd2a2` (CRC32 `e0dc721e`, as MAME's) | a public firmware collection |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftoppm and tesseract | reading the scanned owner's manual |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's juno106 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) | AJR's skeleton for the Juno-106 and the MKS-7: both µPD7810 CPUs, the battery RAM, the two 8253s; ROM sets for both; no sound |
| A2 | [williamweston/jamrouter](https://github.com/williamweston/jamrouter) ([its Juno-106 notes](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt)) | a Linux MIDI router that translates Juno-106 SysEx to and from controllers; notes the double patch message and All Notes Off in place of the last note-off |
| A3 | [nextrum/juno106cc](https://github.com/nextrum/juno106cc) | translates the SysEx to and from controller messages |
| A4 | [briandunn/Juno-Translator](https://github.com/briandunn/Juno-Translator) | translates the SysEx into controller messages |
| A5 | [bjno/project106](https://github.com/bjno/project106) | a Web MIDI editor |
| A6 | [squeeb/JUNO-106-M4L](https://github.com/squeeb/JUNO-106-M4L) | a Max for Live instrument for the Juno-106 |
| A7 | [Kiwitechnics: Kiwi-106](https://kiwitechnics.com/kiwi-106.htm) | a commercial upgrade with its own firmware: 512 flash patches, CC, NRPN and SysEx control, two envelopes and LFOs, arpeggiator, sequencer; fits the Juno-106, 106S and HS-60 |
| A8 | [keitherz/80017a_clone](https://github.com/keitherz/80017a_clone) | schematics for a discrete replacement of the 80017A VCF and VCA chip |
| A9 | [gerb-ster/Vulcan-DCO](https://github.com/gerb-ster/Vulcan-DCO) | a Eurorack DCO modelled on the Juno-106's DCO core |
| A10 | [stevengoldberg/juno106](https://github.com/stevengoldberg/juno106) | 106.js, a browser emulation |
| A11 | [kayrockscreenprinting/ultramaster_kr106](https://github.com/kayrockscreenprinting/ultramaster_kr106) | a JUCE port of the KR-106 software synth modelled on the Juno-106 |
| A12 | [Wikipedia: Roland Juno-106](https://en.wikipedia.org/wiki/Roland_Juno-106) | overview, release date, the 106S, HS-60 and MKS-7 |

Searched 31 Dec 2026: [altstrument](https://altstrument.org/) has no Juno-106 page, and the
[awesome list](https://github.com/Lapin/awesome-music-gear-firmware#roland) has no Juno-106 entry.
