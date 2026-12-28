# Oberheim DPX-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | DPX-1 Owner's Manual | 1st edition, 1987 | [an owners' archive](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Owner%20Manual.pdf); listed at [synthmanuals.com](https://synthmanuals.com/manuals/oberheim/dpx-1/) | specifications, functions, MIDI, loading |
| D2 | DPX-1 Software Revision 2.1 and 2.2, Owner's Manual Addendum (parts 950090, 950093) | September 1987 | [an owners' archive](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf) | versions, formats, disk writing, sample dump, CD-ROM, outputs |
| D3 | DPX-1 Service Manual, with engineering change orders | ECOs to 22 Jan 1988 | [an owners' archive](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf) | EPROM sockets and labels, versions, the 68000, test tones, upgrade kits; its digital-board schematic (drawing 2114, sheets 1 to 4) for the chips, the MIDI wiring, the EPROM jumper, the latches and the memory map |

Facts are paraphrased from these documents, not quoted. The service manual is a scan, read with OCR.

## Firmware builds read

| ID | Build | EPROMs | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| B1 | 2.2, disassembled | two 27512s, H (even bytes) and L (odd), interleaved | 131,072 bytes | `efaf07ff24df2e2b46664cd9e625191456bd332ae45554be80a5e18a8b5f3f16` | an EPROM-dump archive |
| B2 | 1.4, held for comparison, not disassembled | two 27256s, interleaved | 65,536 bytes | `549747240414a0e8349b3ad4be9b5ba9f00b11d79700eedee9e07b3e2c5506f0` | the same archive |

The hashes are of the interleaved images. No other checksums exist to compare against (no emulator set covers the
DPX-1); the byte order is confirmed by a sound reset vector and by the program's texts reading only in that order.
The images themselves are not published or linked here.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftoppm and Tesseract OCR | rendering and reading the scanned service manual; the schematic sheets were read by eye |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, its built-in 68000 module (68000, big-endian, 32-bit), base `0x400000` | disassembly and decompilation of 2.2: 467 functions after the jump tables were seeded |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, July 1987: Oberheim DPX1 Sample Player](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478) | review: formats, loading, limits, the options |
| A2 | [r-massive.com: Oberheim DPX-1 archive](https://zine.r-massive.com/oberheim-dpx-1-archive/) | an owners' archive of manuals, disks and floppy-emulator advice |
| A3 | [ranum.dk: Oberheim DPX-1](https://ranum.dk/oberheim-dpx-1-sample-player/) | an owner's notes: formats, latency, the Optical Media library |
| A4 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | DPX-1 disk images (`.DPX`) on HxC and Gotek drives |
| A5 | [HxC forum: Oberheim DPX1 floppy](https://hxc2001.com/floppy/forum/viewtopic.php?p=2669) | a 2010 description of the DPX-1's own track format, quoted from a disk utility's author |
