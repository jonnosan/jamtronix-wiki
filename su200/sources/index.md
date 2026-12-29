# Yamaha SU200: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | SU200 Owner's Manual (English) | © 2000; MIDI implementation chart version 1.0, 6 Oct 1999; 2,285,468 bytes, SHA-256 `10cd92d10372ebb6fea85a6ce7435ef3c495d8321e7090a8f58f8508734f35de` | [Yamaha's manual library](https://data.yamaha.com/download/files/2075376) | specifications, MIDI, modes and pages, messages, memory initialise |
| D2 | SU200 Service Manual | not dated in the preview | [a copy on Scribd](https://www.scribd.com/document/272196764/YAMAHA-SU200-E-pdf); only its preview could be read | the board names and the disassembly list (DM, PN, VR boards, ribbon controller) |
| D3 | Intel Smart 5 Boot Block Flash Memory Family (2, 4, 8 Mbit), covering the E28F800B5-T/B70 and -T/B90 | order number 290599 | [a datasheet copy](https://manualmachine.com/intelcorporation/e28f800b5b70/3909884-datasheet) | IC16: density, package, boot block, speed |
| D4 | OKI MSM5118160D/DSL, 1,048,576-word × 16-bit DRAM | April 1999 | [a datasheet copy](https://dtsheet.com/model/2708439) | IC13: organisation, speed grade |
| D5 | Hitachi F-ZTAT H8/3039 series hardware manual, flash memory section | — | [ManualsLib](https://manualslib.com/manual/3371033/Hitachi-F-Ztat-H8-3039-Series.html?page=464) | how boot mode treats flash that is not blank on Hitachi's F-ZTAT parts |

Facts are paraphrased from these documents, not quoted. The H8S/2357 series hardware manual itself was not read.

## Firmware builds read

None. The firmware is in the CPU's on-chip flash; no image was read and none is known to be published.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a camera and a screwdriver | photographing both boards and reading the chip markings, including under the two Yamaha labels |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound's SU200 review](https://www.soundonsound.com/reviews/yamaha-su200) (Nov 2000) | the unit as a product; nothing on its internals |

We found no teardown, firmware dump or MIDI study of the SU200.
