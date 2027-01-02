# DigiTech Studio Vocalist: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | DigiTech, Studio Vocalist Harmony Processor product page | captured 24 Jan 1997 | [Wayback copy of digitech.com](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm) | features, I/O, converters, panel, programs, case |
| D2 | DigiTech, discontinued products list with manual links | captured 4 Dec 2004 | [Wayback copy of digitech.com](https://web.archive.org/web/20041204034228/http://digitech.com/discontinued.htm) | that DigiTech issued a Studio Vocalist manual and a Studio Vocalist EX manual; neither PDF was archived (both links give 404 in the Wayback Machine, 29 Dec 2026) |
| D3 | DigiTech, Studio Vocalist EX user manual | not read | [ManualMachine](https://manualmachine.com/digitech/studiovocalistex/1120133-user-manual) | not read: the host refuses automated readers |
| D4 | David Mellor, review of the Studio 5000 and Studio Vocalist, Sound On Sound | August 1995 | [soundonsound.com](https://www.soundonsound.com/node/4925530) | I/O, the harmony modes, how pitch correction behaves |

Facts are paraphrased from these documents, not quoted. Searched 29 Dec 2026: DigiTech's current site (no page for the
unit), two Internet Archive items catalogued as Studio Vocalist manuals (each held another unit's manual), and web
searches; ManualsLib and ManualMachine refuse automated readers.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.02, `digitech_studio_vocalist_v1-02.bin` | 131,072 bytes | `0885bda82fe9e0cf8093f167848dcdbd7c169ace0891060a476041b4b6790f45` | zip `digitech_studio_vocalist.zip` in the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) (zip 412,845 bytes, SHA-1 `dfa307e0e71913962997511f1acdc4ee897d419f`); dumped by [Edward d-tech](https://www.dtech.lv), with a note giving the chip and its label |
| B2 | 1.02, load image for Ghidra: EPROM `0x00000`–`0x07FFF` then `0x10000`–`0x17FFF` | 65,536 bytes | `c9f7f81e27d98f6dcd2f93dc06f0dc1c7f8577ed7602a270952a1f356445f18c` | made from B1 |

## Tools

Ghidra (8051 language), with a full disassembly of the fixed half and the `0x10000` window.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, Aug 1995: Studio 5000 and Studio Vocalist](https://www.soundonsound.com/node/4925530) | review: I/O, modes, pitch correction |
| A2 | [Reverb: a Studio Vocalist upgraded to EX](https://reverb.com/item/101965620-digitech-studio-vocalist-ex) | a seller's account of the EX EPROM kit and firmware 3.02 |
| A3 | [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | the v1.02 EPROM image and its note |
| A4 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no DigiTech entry (29 Dec 2026) |
| A5 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DigiTech heading (29 Dec 2026) |
| A6 | [Edward d-tech](https://www.dtech.lv) | the public image, its chip and label |
