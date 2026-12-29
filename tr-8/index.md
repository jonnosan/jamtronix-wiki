# Roland TR-8 (AIRA Rhythm Performer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (2014) |
| I2 | Model(s) covered | the TR-8 (not the later TR-8S): modelled TR-808/909 drum voices (plus 606/707/727 with the 7X7-TR8 expansion), a 16-step sequencer, two assignable outs, USB audio and MIDI |
| I3 | Firmware studied | **system program v1.61** (`TR8_UPD.BIN`, application built 26 Sep 2018). The update file is a raw 4 MiB flash image carrying four modules; the main application runs at `0x60000000`, and addresses in this folder are for that build |
| I4 | Units examined | **one**, for a few facts: which kit a Program Change selects (12 Dec 2026), and over 5-pin DIN on 17 Dec 2026 the Identity Reply (as the image has it), the `00 20 7F` handler (no result) and the model-`3C` read (no reply). Everything else is an off-line read of the v1.61 image and of maker documents. Findings tagged *reported* were established on real units by the prior-art projects below (chiefly [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2014 (documented: [Roland](https://www.roland.com/us/company/press_releases/2014/1781/)) |
| I8 | Latest official firmware | 1.61 (January 2019) (documented: [Roland](https://www.roland.com/us/support/by_product/tr-8/updates_drivers/9d8e26ad-8810-479e-84d7-13d3f1362497/)) |
| I9 | Program storage | A 4 MB MX25L3206E SPI flash (reported: [H4](https://wiki.jamtronix.com/tr-8/hardware/index.md#H4)); the application runs decompressed in SDRAM at `0x60000000` (code: [H1](https://wiki.jamtronix.com/tr-8/hardware/index.md#H1)); four modules, Okumura LZSS ([firmware images](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#firmware-images)) |
| I10 | Update path | `TR8_UPD.BIN` over USB mass storage, step [1] held at power-on (documented: [firmware update](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#firmware-update)); the updater writes blocks `0x30`–`0x3DF` only and checks each by read-back and byte-sum (code) |
| I11 | Tools to start with | Ghidra ARM Cortex (Thumb-2) for the ESC2, base `0x60000000` (code); [tr8-re](https://github.com/yo1frenchtoast/tr8-re) has a MIDI monitor and patcher, [roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng) the DSP family's tools (reported); no emulator of the unit is known |
| I12 | Hazards | Test page M-9 erases all patterns, kits and settings without asking (code: [B1](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#B1)); a power cut during the flash write is the one unrecoverable case ([firmware update](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#firmware-update), code; Roland warns); SysEx can change a flash flag or commit a DSP image ([R5](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md#R5), [D4](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md#D4)); over USB, a host that never reads the MIDI port makes the sequencer stutter and stall (reported: [amplogik/tr8-bridge](https://github.com/amplogik/tr8-bridge)) |
| I13 | How a custom build gets in | a patched `TR8_UPD.BIN` by the normal update, with no signature to pass (code: [firmware images](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#firmware-images)); step [1] always reaches the updater, which is never rewritten, so the stock file can be reflashed (code; reported) |

## This device is already well documented elsewhere

Unusually, the TR-8's firmware has been reverse-engineered in depth by two public projects:
**[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)** (the v1.61 application — container, boot, memory
map, sequencer, controls, display, and a feature patcher) and **[enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng)** (the Roland
ESC/"BMC" DSP used as the TR-8's audio processor, in the SYSTEM-1/8). This folder does not duplicate them: it is an
**independent read of the v1.61 image focused on the MIDI/SysEx surface** — the part the maker's MIDI chart denies
entirely — and on the panel's states and power-on modes. Where a fact rests on their work it is
tagged *reported* and linked.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the maker's chart (notes, CCs, program change, clock) restated; the chart's claim of **no SysEx** is false | [midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md) |
| S2 | Undocumented MIDI | a SysEx receive path the chart denies: an **Identity Reply**, a stubbed Roland DT1/RQ1 with one live address range, an undocumented `00 20 7F` control handler, and the second processor's model-`3C` DSP channel; read from the image. On a unit over DIN the Identity Reply answers and the `3C` channel is silent | [midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md) |
| S3 | Hardware and memory map | two Roland ESC2 processors, SDRAM and SPI flash; summary only (the memory map is covered fully by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) | [hardware.md](https://wiki.jamtronix.com/tr-8/hardware/index.md) |
| S4 | Boot and firmware update | the four-module update container, LZSS, byte-sum, no signature; USB-mass-storage update; a factory test mode in the image | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | kit/pattern backup over USB mass storage; on-chip layout not decoded here | [file-formats.md](https://wiki.jamtronix.com/tr-8/file-formats/index.md) |
| S6 | Menu map | complete for the panel and the power-on modes, from the manual, the update notes and the code; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/tr-8/menu-map/index.md) |

## Main findings

1. **The MIDI chart's "SysEx: not supported" is wrong.** The v1.61 firmware has a full SysEx receive path: a
   dispatcher tries three handlers in turn [code].
2. **The TR-8 answers a Universal Identity Request.** `F0 7E 7F 06 01 F7` → `F0 7E 10 06 02 41 7D 02 00 00 00 03
   01 00 F7` (Roland `41`, family `7D 02`, model `00 00`, version `00 03 01 00`); the reply is built from a fixed
   template in the image [code; measured 17 Dec 2026 (over 5-pin DIN, byte for byte); also confirmed on a unit by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), *reported*].
3. **A Roland DT1/RQ1 address protocol exists but is nearly empty** — `F0 41 10 00 00 7D …` (model id `00 00 7D`), commands
   `0x11` (RQ1) / `0x12` (DT1). Its parameter table holds only dummy entries. Messages to addresses `70 xx xx xx` go to a
   handler tied to the individual unit, not a general memory write; don't send to it [code].
4. **An undocumented `F0 00 20 7F cc … F7` handler**: `cc` `00` turns sync on and sends Start or Stop, `01` sets a second
   flag, `02` turns sync off [code]. Tried on a unit over DIN without a result: nothing came back, but the unit was not
   following incoming clock at the time either [measured 17 Dec 2026].
5. **A factory test mode**, not described by Roland: hold steps [14] + [16] at power-on. Nine pages; **the ninth is a factory
   reset that doesn't ask**. See [menu-map.md](https://wiki.jamtronix.com/tr-8/menu-map/index.md) [code].
6. **Two Roland ESC2 processors**: a main application (ARMv7-M / Cortex-M3 class) and a second processor (the audio
   DSP and the USB and MIDI I/O, module strings `BSSESC2`) [reported: [tr8-re](https://github.com/yo1frenchtoast/tr8-re); code (module names)], with SDRAM and a 4 MB SPI flash [reported: [2015 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html)].
7. **A second, readable SysEx channel on the second processor**: Roland model `3C` RQ1/DT1, which reads and writes the
   audio DSP's program and coefficient memory [code]. On a unit it did not answer over 5-pin DIN, at 16 addresses across
   every range it accepts; USB was not tried [measured 17 Dec 2026].

## Sources

[sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
