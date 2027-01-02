# DigiTech VHM5 Vocalist: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | DigiTech, Vocalist VHM5 owner's manual | for version 1.0; MIDI chart dated June 1991; a 47-page scan (PDF of Aug 2002) | [Wayback copy of DigiTech's manual archive](https://web.archive.org/web/20050129122848/http://digitech.com/ftp_mirror/PDFs/Discontinued%20Products/Manuals/VHM5.pdf), linked from DigiTech's [discontinued products list](https://web.archive.org/web/20041204034228/http://digitech.com/discontinued.htm) | features, specifications, panels, menus, the MIDI pages and chart |
| D2 | Rowland Jones, "Intelligent Harmoniser", Sound On Sound | October 1991 | [muzines](https://www.muzines.co.uk/articles/digitech-vhm5/7504) | price, size, the pitch-correction mode in use |

Facts are paraphrased from these documents, not quoted. The manual is a scan without a text layer; it was read
through OCR and the page images.

## Firmware builds read

The two program builds were read on 29 Dec 2026 and the microcode was not. All four images are in one zip, `digitech_vhm-5.zip`, in the
[Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) (zip 648,756
bytes, SHA-1 `c6b1eaff588393492974fa89b052b4a98fc4bffb`); dumped by [Edward d-tech](https://www.dtech.lv), with a note giving the chips and their
labels and photos of the chips:

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | program 1.02, `digitech_vhm5_v102.bin` | 65,536 bytes | `3621d26de37523b30cc43b3a0add21e75b7f8030cd4888fa9f41f219bd82e7ee` | the zip above |
| B2 | program 1.09, `digitech_vhm5_v109.bin` | 65,536 bytes | `f90a1ab494c431e2de6d910765b7d63f4ef071deb53cad647009f246817b2413` | the zip above |
| B3 | microcode 1.00 A, `digitech_vhm5_microcode_v100_rom-a.bin` | 1,024 bytes | `bf8ae6db2c38785966b6c4c30b52d4f4a7041f72a7d751e834d8539f5c81efd7` | the zip above |
| B4 | microcode 1.00 B, `digitech_vhm5_microcode_v100_rom-b.bin` | 1,024 bytes | `f13f91f9235b87e93f1c760e28c5e6dd6bd86073491275b6f1a2548a90471413` | the zip above |

## Tools

Tesseract OCR, to read the scanned manual; Ghidra with its 8051 language, and a linear disassembly pass over the whole image.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, Oct 1991: Intelligent Harmoniser](https://www.muzines.co.uk/articles/digitech-vhm5/7504) | review: harmony modes, pitch correction, MIDI, specifications |
| A2 | [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | the two program EPROMs and the microcode PROMs, with a note |
| A3 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no DigiTech entry (29 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DigiTech heading (29 Dec 2026) |
| A5 | [Edward d-tech](https://www.dtech.lv) | the public images of both program versions and the microcode, with chip photos |
