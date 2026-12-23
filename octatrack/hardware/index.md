# Elektron Octatrack: hardware

The chip facts are other people's, from an MKII; we have not opened a unit or read an image.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Freescale ColdFire, likely MCF5445x, big-endian | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| H2 | Audio DSP | Motorola DSP56xxx (56300 family); its program is uploaded by the boot loader | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| H3 | Converters | 44.1 kHz, 24-bit | documented |
| H4 | Audio I/O | main and cue outs (balanced 1/4"), headphones, inputs A/B and C/D | documented |
| H5 | Sample RAM | 85.5 MB per project for Flex samples and recorder buffers | documented |
| H6 | Storage | Compact Flash (UDMA, FAT16/32, up to 64 GB); battery-backed RAM for patterns and parts | documented |
| H7 | Display | 128 × 64 pixels | reported ([nordseele/octadraw](https://github.com/nordseele/octadraw)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ColdFire | main CPU; MBAR (on-chip peripherals) at `0xFC000000` | `0xFC000000` | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| P2 | DSP56xxx | audio DSP; shared RAM at `0x80000000`, its registers at `0x20000000` | `0x80000000`, `0x20000000` | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `0x40000400` | main OS load address (1,112,560 bytes in 1.40C) | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R2 | `0x80000000` | DSP shared RAM | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R3 | `0x20000000` | DSP registers | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R4 | `0xFC000000` | ColdFire MBAR | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

All from an MKII; the MKI board is not confirmed to match. Free memory ("caves") used by mods is mapped in
[nordseele/octalab](https://github.com/nordseele/octalab) (reported).

## Sources

No schematic or service manual is public that we found ([sources.md](https://wiki.jamtronix.com/octatrack/sources/index.md)).
