# DigiTech TSR-24 and TSR-24S: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | DigiTech, TSR-24S Owner's Manual (18-2103-B) | OS V2.00, printed 11/94 | a scan on [tube-tester.com](https://www.tube-tester.com/sites/tsr24/man/TSR-24S-engl.pdf) | panel, menus, MIDI menu and chart, specifications, the S-DISC figures |
| D2 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | DOD Electronics' ID `00 00 10` |
| D3 | DigiTech, MIDI System Exclusive Documentation for MIDI Compatible S-DISC Products | manual version 1.25, 14 May 1996 (10 pages of procedures; covers TSR-24 software 2.0 and up) | a copy on [tube-tester.com](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) | the SysEx header, device byte, every procedure, the key scan codes, the configuration block and the program layout |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Bytes | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 2.30, one 27C4001 (label 72-3142-03 V2.30) | 524,288 | `2a8fec39020a94f8191453d23eec05b972a7a1d4f548a1c429fecae72ca64091` | a public firmware collection |
| R2 | 2.00, U30 (low half) | 262,144 | `13379241367661c3b28709604990610ed9b3276e10b85e8117e05cdffa8f05be` | a public firmware collection |
| R3 | 2.00, U33 (high half) | 262,144 | `9e0b7de671e37054eb467f7175c96f6fba53313efa59411fa7c8cfd016771637` | a public firmware collection |

## Tools

Ghidra, `z180:LE:16:default`.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [tube-tester.com: TSR-24 / TSR-24S](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm) | a repairer's FAQ pages, on a site that also sells parts and upgrades for these units (only the FAQ pages are cited): 2.00 and the 20 MHz clock make a TSR-24S, the PPC-200/210 card, the hard reset, the battery RAM at U21, a power-supply fault |
| A2 | [tube-tester.com: GSP 2101 upgrades](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm) | the same repairer's FAQ on the sibling GSP 2101, which links D3; the PPC-200 named after the 2.00 EPROMs shipped with it for the TSR-24 |
| A3 | [Sound On Sound, Dec 1993: DigiTech TSR24](https://www.muzines.co.uk/articles/digitech-tsr24/10823) | review of the TSR-24: price, programs, controller links, dumps |
| A4 | [Sound On Sound, Oct 1995: DigiTech TSR24S](https://www.soundonsound.com/reviews/digitech-tsr24s) | review of the TSR-24S: what changed, CPU and RAM blocks, the PPC-200 |
| A6 | [altstrument](https://altstrument.org) | the custom-firmware directory: no TSR-24 entry (28 Dec 2026) |
| A7 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DigiTech entry (28 Dec 2026) |
