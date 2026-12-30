# Roland MKS-80 Super Jupiter

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the MKS-80 rack synthesizer, eight analogue voices with VCOs, in both hardware revisions: Rev 4 (CEM3340 VCOs, IR3109 filters) and Rev 5 (Roland IR3R03 VCOs and IR3R05 filter and VCA, from serial 511800); and its MPG-80 programmer where it matters (documented: [service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)) |
| I3 | Firmware studied | PROM A 5 read (CPU board, the master), with A 4 and module PROM B 3 and B 2 compared (code); earlier versions from Roland's service notes |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1984 (documented: owner's manual dated October 1984, service notes December 1984) |
| I8 | Latest official firmware | PROM A 5 with PROM B 3, the Rev 5 set (documented: [service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)); no date found |
| I9 | Program storage | Three 8 KB 2764 EPROMs: PROM A on the CPU board, PROM B on each module board (documented); socketed by inference, as service fitted new versions ([V1](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#V1)) |
| I10 | Update path | EPROM swap by a service centre (documented); no loader is documented ([U1](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in 8051 language for all three images (code; [J2](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#J2)); no emulator of the MKS-80 is known; [MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80) for the SysEx |
| I12 | Hazards | A MIDI load replaces the chosen banks in memory unless the Protect switch is on (documented); Rev 4 PROMs on a Rev 5 board, or the reverse, mistune it ([V3](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#V3), inferred) |
| I13 | How a custom build gets in | New 2764s in place of PROM A or B, undone by refitting the originals (inferred); untried; no custom firmware is known ([U2](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#U2)) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI function table and save and load; Roland's separate MIDI booklet was not found, so the SysEx bytes are from [MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80) | [midi-documented.md](https://wiki.jamtronix.com/mks-80/midi-documented/index.md) |
| S2 | Undocumented MIDI | read from PROM A 5: the SysEx checks confirm the reported set; nothing beyond it; the inter-CPU bus is not MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/mks-80/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the board set, CPUs, PROMs, RAM and voice chips from the service notes; no memory map | [hardware.md](https://wiki.jamtronix.com/mks-80/hardware/index.md) |
| S4 | Boot and firmware update | reset path and Ghidra quick start from the code; PROM revisions and their serial ranges, the version display, test mode by a DIP switch, the MPG-80's RAM test | [boot-and-firmware.md](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | memory, cartridge and the handshake dump's 62-byte records, from others' code; not decoded byte by byte | [file-formats.md](https://wiki.jamtronix.com/mks-80/file-formats/index.md) |
| S6 | Menu map | play and edit, patch and tone selection, save and load, from the owner's manual; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/mks-80/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Three 8051-family CPUs**: a master on the CPU board and a slave on each module board (four voices each), every one a P8051-319 with an external 2764 EPROM; the slaves auto-tune their own VCOs through a comparator and a DAC | documented ([service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)) |
| F2 | **AUTO TUNE + WRITE held at power-on** shows PROM A's version for a few seconds; module PROMs show no version | documented ([service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)) |
| F3 | **Test mode is a DIP switch**: SW-1 on the CPU board set to JIG after power-on; set before, it does nothing | documented ([service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)) |
| F4 | Rev 5 is new module boards and PROMs together: PROM A 4 to 5, PROM B 2 to 3, the voice chips changed; sounds saved on Rev 4 play a little differently | documented ([service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)) |
| F5 | SysEx is Roland's format with model byte 20: PGR (34) and APR (35) messages for each patch and tone, IPR (36) for one parameter, and a handshake dump of 16 blocks (WSF, RQF, DAT, ACK, EOF) | reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |
| F6 | No emulator and no custom firmware for the MKS-80 were found; its siblings' work is the nearest: [Vecoven's Super JX firmware](https://www.vecoven.com/superjx/superjx.html) for the [MKS-70](https://wiki.jamtronix.com/mks-70/index.md) | reported |
| F7 | **The code confirms the reported SysEx**: PROM A 5 checks Roland's ID 41 and model byte 20, filters on the unit's channel, takes operation codes from 34 up (PGR, APR, IPR), and in the handshake dump checks for EOF 45, ERR 4E and RJC 4F; no other operation codes are accepted | code ([R1](https://wiki.jamtronix.com/mks-80/midi-undocumented/index.md#R1)); the names reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |
| F8 | **The master talks to each module board's CPU over a serial line at 31.25 kbaud**, not MIDI: both sides set the 8051 UART to that rate, and each slave parses frames of about 0x5C bytes through jump tables; what each byte means is not decoded | code (the mechanism, [R5](https://wiki.jamtronix.com/mks-80/midi-undocumented/index.md#R5)); the frame layout inferred |

## Sources

[sources.md](https://wiki.jamtronix.com/mks-80/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
