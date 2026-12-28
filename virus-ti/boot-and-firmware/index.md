# Access Virus TI: boot and firmware

## Firmware images

The image read is the OS 5.1.7.00 USB update package for the TI, TI2 and Snow: a container of files, not a flash dump.
It carries the DSP programs, preset banks, display images and the updater's own files; the control MCU's code is not
in it.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Update package | a file for Access's Control Center software, sent over USB | OS 5.1.7.00 read: 8,569,757 bytes, 52 members: 43 display splash images, three DSP firmwares (`vti`, `vti_2`, `vti_snow`) and six updater assets (HTML, PNG, CSS) | code |
| V2 | Control MCU OS | the 8051-family MCU's own flash | not in the package; not read | code (absent from the package); reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |

### Update package layers

| ID | Layer | Contents | Tag |
|---|---|---|---|
| T1 | outer | an IFF `FORM`, without IFF's pad bytes: a `TABL` chunk, then the 52 member chunks | code |
| T2 | each DSP firmware | itself a `FORM`, of sub-chunks named `F###`, `P###` and `S###` | code |
| T3 | records | the sub-chunks unpack into 35-byte records (block ID, a big-endian segment offset, 32 data bytes), each followed by two checksum bytes. The `F` records rebuild a DSP boot image of exactly 1 MiB, the `P` and `S` records preset banks | code; the checksum's sum not solved |
| T4 | the boot image | 15 runs of words at `0x70000`: a boot program of `0x47` words for P:`0x100`, then a host-port command stream with commands `0` P, `1` X, `2` Y, `3` Y in 12-bit halves, `4` jump, the same set as the classic Virus ([B3](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#B3)). Replaying it rebuilds the DSP's memory; the jump is to P:`0x0D0C` | code; the classic set reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| T5 | the three firmwares | the TI and TI2 DSP images are byte for byte the same; the Snow's is a separate DSP firmware, and whether it differs in engine code or only in tables was not worked out | code |

The whole container decodes and re-packs to the same bytes (code). The container format and loader are also
implemented in [Gearmulator](https://github.com/dsp56300/gearmulator) (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The DSP is loaded through its HDI08 host port (X:`FFFFC0`–`FFFFC7`) with the boot program and command stream of [T4](#T4), which fill its external SRAM; the control MCU feeds the stream; where the unit keeps the DSP images between updates was not examined | code (the stream); the MCU's part inferred |
| B2 | The control MCU sees the DSP through mailboxes at XDATA `0x0000` and `0x0100`, with an inbound parameter ring at XDATA `0x0D00`; the two exchange 3-byte triples, with framing keyed on `0xF4` | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| B3 | The DSP starts at P:`0x0D0C`, sets its address attribute registers and jumps to P:`0x51F8F`, in external memory, where the synthesis engine runs ([A1](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A1)) | code |
| B4 | On boot the DSP sends the markers `F40000` and `7F0000` to the host ([X5](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#X5)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

### Power-on keys

None known: they would be handled by the control MCU, whose code is not in the package.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The update arrives as the USB package of [V1](#V1), through Access's Control Center software. How the unit checks it, what it writes and whether a failed update can be redone were not examined | code (the package); the rest open |

### Custom firmware

| ID | Item | Result | Tag |
|---|---|---|---|
| CF1 | DSP program | fully decoded and rebuildable: the container round-trips and the engine is disassembled. A custom image would still need the record checksum ([T3](#T3)) and the update's integrity check, neither solved; no image was built | code; the checks open |
| CF2 | The whole unit | would need the control MCU's flash, which the update package lacks and [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex) says can be obtained; a far larger job | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)); inferred |
| CF3 | Practical route | custom behaviour on the host side, running the stock firmware as [Gearmulator](https://github.com/dsp56300/gearmulator)'s OsTIrus does, rather than reflashing the unit | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The sum behind each record's two checksum bytes ([T3](#T3)), and the integrity check the update applies |
| Q2 | Whether a failed update can be redone, and what part of the unit's flash an update leaves untouched |
| Q3 | Where the unit keeps the DSP images and presets between updates, and how the MCU reads them out at boot |
