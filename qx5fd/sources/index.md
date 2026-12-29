# Yamaha QX5FD: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha, QX5FD owner's manual | scan of pages 50–84 (Load/Save to the MIDI chart, chart dated 1 Mar 1988, version 1.0), 41 PDF pages, 9,034,260 bytes; the first 49 pages are not in it | [polynominal](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf); [Yamaha's manual library](https://usa.yamaha.com/support/manuals/) lists a QX5FD owner's manual (image) of about 8.5 MB, likely the same scan | Load/Save, Setup, MIDI 1 and 2, monitor, tape sync, SysEx format, specifications, chart |
| D2 | Yamaha, QX5 owner's manual | 62 PDF pages, version not stated | [polynominal](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf) | the job table, panel, main modes and edit jobs the QX5FD shares; the QX5's settings memory |
| D3 | Simon Trask, Yamaha QX5 sequencer, Music Technology | Dec 1986 | [mu:zines](https://www.muzines.co.uk/articles/yamaha-qx5-sequencer/205) | the QX5's design: track 1 recording, macros, sync |
| D4 | David Mellor, Yamaha QX5 sequencer, Sound On Sound | Dec 1986 | [mu:zines](https://www.muzines.co.uk/articles/yamaha-qx5-sequencer/1454) | the QX5's edit jobs; clear without confirmation |

A QX5FD service manual exists (an original is shown for sale on [Yamaha Black Boxes](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)), but no free copy or schematic was found online. Facts are paraphrased from these documents, not quoted;
the QX5FD scan was read through OCR and its page images.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Program mask ROM XE724B0, firmware V1.00 (1988.06.08) | 65,536 bytes | `4fd133907fe236e586e579894623d077a17db8b388a52af0f5d221d81c5e2f73` | a public collection of EPROM images on the Internet Archive; the file matched the collection's own MD5 and SHA-1; no MAME set to compare with |

## Tools

None run.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Yamaha Black Boxes: QX5-FD](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/) | release (July 1988), price, specifications; a QX5 with a drive and a dial; shows that a service manual exists |
| A2 | [Yamaha Black Boxes: QX5](https://yamahablackboxes.com/collection/yamaha-qx5-sequencer/) and [QX3](https://yamahablackboxes.com/collection/yamaha-qx3-sequencer/) | the related models; the QX5's release (August 1986) and cassette save |
| A4 | [FlashFloppy, Host Platforms: QX1, QX5FD](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) | Gotek firmware; the QX5FD works with a Shugart jumper at S0 and HFE images |
| A5 | [chriswareham.net: floppy disk drive emulation](https://www.chriswareham.net/studio/floppy_emulators.html) | a QX5FD on a Gotek with FlashFloppy |
| A6 | [bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi) | converts Yamaha KSEQ sequences to MIDI files; names NSEQ, the V50, TQ5 and QX5FD format, as KSEQ's parent |
| A7 | [Pekos Bill: Yamaha sequence formats](http://pekos.blogspot.com/2010/01/) | NSEQ and KSEQ notes, the V50's `.Axx` song files; says NSEQ is described in the V50 owner's manual's MIDI data format chapter |
| A8 | [animaux.de: KSEQ](https://animaux.de/kseq/) | KSEQ track encoding, credited by [bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi) |
| A9 | [The Introvert: Yamaha QX5FD and old sequencers](https://theintrovert.net/2014/02/05/yamaha-qx5fd-and-old-sequencers-in-general/) | an owner's account: editing on track 1 only, the loop following the longest track |
| A10 | [MAME's Yamaha drivers](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) | no QX5FD or QX5 driver (28 Dec 2026) |
| A11 | [altstrument](https://altstrument.org/) and [Lapin/awesome-music-gear-firmware, Yamaha](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) | neither lists the QX5FD or any firmware for it (28 Dec 2026) |
