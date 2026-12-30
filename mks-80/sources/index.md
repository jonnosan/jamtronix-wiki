# Roland MKS-80: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, MKS-80 owner's manual | October 1984 | [roland.com](https://cdn.roland.com/assets/media/pdf/MKS-80_OM.pdf) | panel, play and edit, MIDI channel and function switch, function table, save and load, cartridge (a scan; read by OCR) |
| D2 | Roland, MKS-80 / MPG-80 service notes | second edition, April 1985, with the SN 511800 change information and later PROM bulletins | [Internet Archive](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd) | boards, CPUs, PROMs and revisions, version display, test mode, RAM, Rev 5 parts, the MPG-80 (its OCR text) |
| D3 | Roland, MKS-80 MIDI booklet | not found | — | — |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | PROM A 5 (master, Rev 5) | 8,192 bytes | `3d7adb636cce8beb74de39eab0ece9263fb73012294655ef12fa87c29a03f0af` | a dump shared by an owner; not in MAME |
| R2 | PROM A 4 (compared) | 8,192 bytes | `d275cee78622e5d89a03acbdd6efca89a49de970e2dc7f80aa612a1945e83ba1` | a dump shared by an owner |
| R3 | PROM B 3 (module board, Rev 5) | 8,192 bytes | `75cacbd4338dfe8ec8d6a69499e0c25e4c2d5f3f5e9ab885ba396f8cc9f6af43` | a dump shared by an owner |
| R4 | PROM B 2 (compared) | 8,192 bytes | `dc960b6d38644f71370d19f7e00e4c7724db52301345106fb68ac2c0b6e3128e` | a dump shared by an owner |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://ghidra-sre.org/) 12.2, built-in 8051 language | the reading of PROM A 5 and PROM B 3 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [christofmuc/MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80) | the MKS-80 code of the [KnobKraft Orm](https://github.com/christofmuc/KnobKraft-orm) librarian: Roland ID and model byte, operation codes, APR sections, the handshake dump, checksums, the parameter list |
| A2 | [markusschloesser/Roland-MKS-80-Maxforlive-Device](https://github.com/markusschloesser/Roland-MKS-80-Maxforlive-Device) | a Max for Live editor |
| A3 | [Momo Müller's MKS-80 editor](https://synthtopia.com/?p=101821) | a commercial editor and controller (Synthtopia's report) |
| A4 | [Stereoping: MKS-80 programmer manual](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_Programmer_Roland_MKS-80_Manual.pdf) | a hardware programmer's CC-to-SysEx notes |
| A5 | [subidiom: MKS-80](https://subidiom.com/mks80) | an owner's notes: seven boards, the CPU board under the voice boards, a Version 3 unit upgraded to 4 |
| A6 | [Wikipedia: Roland MKS-80](https://en.wikipedia.org/wiki/Roland_MKS-80) and [Vintage Synth Explorer](https://www.vintagesynth.com/roland/mks-80) | overview: Rev 5 dates and chips |
| A7 | [Sound On Sound: Jupiter retrospective](https://www.soundonsound.com/sos/feb98/articles/rolandjupiter.html) | the Jupiter family |
| A8 | [Vecoven: Super JX](https://www.vecoven.com/superjx/superjx.html) | not for the MKS-80: the nearest custom firmware, for the [MKS-70](https://wiki.jamtronix.com/mks-70/index.md) |
| A9 | [pjac1810/zeus80](https://github.com/pjac1810/zeus80) | an MKS-80-style synth for the M-VAVE FM-1, not for this unit |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
has an MKS-80 entry (searched 28 Dec 2026).
