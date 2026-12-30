# Kurzweil 1000 series: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Kurzweil 1000 Series Developer Information: MIDI implementation, system exclusive messages, binary data transfer protocol, object overview | 1st edition March 1988; protocol 2nd edition April 1988 | [K1000.net](https://www.k1000.net/downloads/Manuals/K1Ksysex.pdf) | the SysEx, the remote front panel, the packet protocol, the product IDs |
| D2 | K1000.net, Kurzweil 1000 series upgrade process #1 | undated | [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/) | chips, sockets, jumpers, upgrade paths, the test and reset keys |
| D3 | Kurzweil 1000 Series Expanders Musician's Guide | undated | [K1000.net](https://www.k1000.net/downloads/Manuals/K1000EMG.PDF) | the front-panel drawing (Figure 1-1, the 1000 PX) |
| D4 | Kurzweil 1000 Series service manual (online), chapter 1: the Test Supervisor | undated | [K1000.net](https://www.k1000.net/manuals/service-manual-chapter-1/) | the Test Supervisor's entry keys and which tests clear memory |

Facts are paraphrased, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 2.1, high byte (U21) | 131,072 | `f28376134fad3ead887c5f2868379cd95480f78b66d9585412f30a66b2767b12` | a dump shared by an owner |
| R2 | OS 2.1, low byte (U32) | 131,072 | `0e45513abd34926bf90b578c28930f68bf5d98e3665717670d94c7b3eca49858` | the same dump |
| R3 | R1 and R2 interleaved (program and SETUP) | 262,144 | `13f2710f596cd91d7ca6ee24eb36255286830c86cb95c525b9a7d18097a5b297` | made here ([J1](https://wiki.jamtronix.com/k1000/boot-and-firmware/index.md#J1)) |
| R4 | keyscan program, "KMSI PORTABLE KEYBOARDS 2.0" | 16,384 | `e9176c1fbb8443f1a9d315e406af0ab4afef71b9e50b093abf0d74b0f0ef96bf` | the same dump |

Not in MAME; the hashes are our own.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, built-in 68000 | the 2.1 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta) | K1000 Studio: new wave ROMs and SETUP chips for the GX from WAV files; [FINDINGS.md](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md) maps the GX's chips, memory, boot keys, Test Supervisor, SETUP and wave formats ([its page](https://yuyoi.github.io/Kurzweil-1000-Rosetta/)) |
| A2 | [K1000.net](https://www.k1000.net/) | the K1000/K1200 users' support site: upgrades, patches, repairs, Kurlewin |
| A3 | [r1b/k1000](https://github.com/r1b/k1000) | scripts to run Kurzweil's Mac ObjectMover in an emulated Mac OS 9 |
| A4 | [Sound On Sound: Kurzweil 1000/1200 series](https://www.soundonsound.com/reviews/kurzweil-10001200-series) | models, upgrade paths, the version 5 OS, MIDI program scheme, ObjectMover, K-edit and Kurle |
| A6 | [altstrument: Kurzweil 1000 GX](https://altstrument.org/devices/kurzweil-1000-gx) | the custom-firmware directory's page: lists K1000 Studio |
| A7 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | no entry for the 1000 series |
