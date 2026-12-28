# Akai S01: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S01 operator's manual, with its MIDI implementation chart | chart dated September 1992 | [ManualsLib](https://www.manualslib.com/manual/3337195/Akai-S01.html); scan on the [Internet Archive](https://archive.org/details/synthmanual-akai-S01ownersmanual) | specification, MIDI chart, bulk dump, mode diagram (read in the ManualsLib copy; the SysEx row checked in the Internet Archive scan's text) |
| D2 | Review: Akai S01 sampler | Music Technology, November 1992, Vic Lennard | [muzines.co.uk](https://www.muzines.co.uk/articles/akai-s01-sampler/2362) | sampling, panel, disks, MIDI |
| D3 | Review: Akai S01 ("Steal of the Century") | Recording Musician, December 1992, Paul White and Derek Johnson | [muzines.co.uk](https://www.muzines.co.uk/articles/steal-of-the-century/3001) | outputs, disks, files |
| D4 | Akai's 3000 series: the MT guide | Music Technology, February 1993 | [muzines.co.uk](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420) | the 1993 price |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

An owner's dump of the two EPROMs, shared on a public archive, with checksums that match the archive's own record.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 1.0, first chip (data) | 32,768 bytes | `92a85128404ff44c10c65758d4552e776b4d09566d11ead5e71b119b7f13d3ec` | an owner's dump of the two chips, from a public archive |
| R2 | OS 1.0, second chip (program, `0x8000`–`0xFFFF`) | 32,768 bytes | `bc4ad5096cb5084fe67355a73ff6b7f8908b17ce832aa91c3ba1006fc4d18b1b` | as R1 |
| R3 | OS 1.0, joined (first chip, then second; not interleaved) | 65,536 bytes | `63cbf43a52f595de3bda6dc663e880d4804275a41d5e7342dabca1902912015d` | R1 and R2 |

## Tools

Ghidra, with a MELPS 740 processor module ([Ghidra-Rare's M740](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Mitsubishi-M740)), for the disassembly and the function map, seeded from
the interrupt vectors; Ghidra's built-in 6502 module first, for the reset code. A short script that joins the two
chips in every order and interleave and counts the structured content of each, for the layout.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Vintage Synth Explorer: Akai S01](https://www.vintagesynth.com/akai/s01) | specifications and the year |
| A2 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | lists the S01 among the machines whose floppies it emulates, from raw sector images |
| A3 | [HxC forum: AKAI S01](https://hxc2001.com/floppy/forum/viewtopic.php?p=12827) | an owner's 2011 notes on the OS 1.0 floppy's low-level format and the emulator settings |
| A4 | [aleph-void/AV-Ghidra-SLEIGH-Mitsubishi-M740](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Mitsubishi-M740) | the Ghidra-Rare MELPS 740 processor module this read used |
| A5 | [MAME's m740 core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/m6502/m740.cpp) | an emulation of the MELPS 740 CPU core; MAME has no S01 driver |

No emulator, SysEx project or file-level disk tool for the S01 itself was found; [akaiutil](https://sourceforge.net/projects/akaiutil/), which covers Akai's other samplers, does not list it,
while [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) handles its floppies as raw images.
