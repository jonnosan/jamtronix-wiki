# MOTU 828x: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | CDM, "MOTU 828x gets Thunderbolt" | 21 Jan 2014 | [cdm.link](https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/) | release year, host connection, channel count |
| D2 | SonicState news, MOTU 828x | 22 Jan 2014 | [sonicstate.com](https://sonicstate.com/news/2014/01/22/new-motu-828x-interface-with-thunderbolt-/) | that it shipped; the I/O shape |
| D3 | MOTU firmware tech note and updater readme | — | [tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html) | how firmware is updated |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

MOTU's own download, unpacked and read off line; the updater was not run. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 828x v1.03, `828x.bin` (dated 2 Jul 2014) | 1,231,644 bytes | `9d042e9e05956ab7194860e152720ef8c2c573cb13b93c862e6e6860a31a37dd` | unpacked from MOTU's [`828x103_win.zip`](https://cdn-data.motu.com/downloads/audio/828x103_win.zip) (1,250,117 bytes, SHA-256 `d60c489e8d6d5f435cad34868add1d6cbfb6aea34e6140f787c34344d7e28c03`) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 and short Python unpackers | splitting the update file, verifying the checksums, and disassembling and decompiling the ARM application |
| T2 | a bitstream-header read for the Xilinx IDCODE | identifying the FPGA as a Spartan-6 XC6SLX45T (`0x04024093`) |

A Spartan-6 netlist read (to answer whether the FPGA exposes any MIDI byte to the ARM) would need a Spartan-6
device database; the mk3 work used a Spartan-3 one, and the Spartan-6 database was not obtained, so that question
is not answerable from this image yet.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Khron's Cave: MOTU 828 mk3 teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html) | the chips the 828x carries over from the mk3 (the ARM7, the C6722 DSP, the serial flash) |
| A2 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) | lists no custom firmware or tool for the 828x |
| A3 | [rm2kdev/CuteMotu](https://github.com/rm2kdev/CuteMotu) (GPL-3.0) | an open-source native Apple-silicon USB audio driver, hardware mixer and analysis suite for the 828x (experimental) |

We found no MOTU protocol document, firmware disassembly, update-file description, service manual or test-mode
report for the 828x; the DSP program is byte-identical to the 828mk3 Hybrid's ([motu-828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md)).
