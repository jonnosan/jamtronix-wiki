# Roland S-220, MKS-100 and S-10: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland S-220 owner's manual, with MIDI implementation and chart | manual © 1987; implementation version 1.00, chart 30 Apr 1987 | [Roland](https://cdn.roland.com/assets/media/pdf/S-220_OM.pdf) | everything documented on these pages for the S-220: panel, modes, Quick Disk, SysEx map, edit control |
| D2 | Roland MKS-100 owner's manual, with MIDI implementation and chart | manual © 1986; chart 18 Oct 1986 | [Roland](https://cdn.roland.com/assets/media/pdf/MKS-100_OM.pdf) | the MKS-100's voices, output and shorter SysEx map |
| D3 | Roland S-10 owner's manual, with MIDI implementation and chart | implementation version 2.00 | [Roland](https://cdn.roland.com/assets/media/pdf/S-10_OM.pdf) | the S-10's map and its shared model ID |

All three are scans without a text layer; they were read by OCR and checked against the page images where readings
differed. Facts are paraphrased from these documents, not quoted. No service notes for the family were found.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | S-220 1.04 (IC25) | 65,536 bytes | `73bf5bfaadf280848caf16ce695d886c646a15d9a74b6d342c9f29caecc1d977` | a public collection of EPROM images on the Internet Archive; its MD5 matched the collection's own, and its CRC32 and SHA-1 match MAME's `s220` set |
| R2 | MKS-100 1.04 (IC26) | 65,536 bytes | `e67c10f6cf59d53570091351dc68a235715029a48ffddd652d2f5c2764b9bd0e` | the same collection; matches MAME's `mks100` |
| R3 | S-10 2.07 | 65,536 bytes | `e450a31beef1c26dccb663c3812a4fa71e8b9da3278069cf5e725cb59525fffb` | the same collection; matches MAME's `s10` |

The versions are those [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp) names; the S-220 and MKS-100 1.04 are not the same bytes.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | converts sampler formats; reads S-10 family SysEx dumps (S-220 files untested by its author), not Quick Disk images |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME: roland_s10.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp) | skeleton driver by AJR for the S-10, MKS-100 and S-220: CPU, sampler chip, Quick Disk interface, LCD, output control, the external memory map and the three ROM sets; not working, no sound |
| A2 | [Music Technology: Roland S-220, November 1987](https://www.muzines.co.uk/articles/roland-s220-sampler/2117) | review when new: sample times, outputs, the 16-bit output converter, its place after the S-10 and MKS-100 |
| A3 | [ConvertWithMoss format notes: Roland S-10 series](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md) | what the converter reads of the family's SysEx |
| A4 | [Vintage Synth Explorer: S-220](https://www.vintagesynth.com/roland/s-220) | overview |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
has an entry for any of the three models (checked 29 Dec 2026). No disassembly or firmware study of the family was
found.
