# E-mu Proteus: boot and firmware

## Firmware images

| ID | Version | Unit | Where it lives | Tag |
|---|---|---|---|---|
| V1 | 2.00 (1989) | Proteus/1 XR | two 27C512 EPROMs, IC38 even and IC37 odd bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| V2 | 2.30 (1990) | Proteus/1 XR | as V1; E-mu's update to 2.00. Its sample table also covers the ProtoLogic sound expansion | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| V3 | 2.05 (1992) | Proteus/1 | two 64 KB EPROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| V4 | not found | Proteus/2, Proteus/3 and their XRs | two program EPROMs, presumably as V1 | inferred |

Each image holds the instrument data of its sound sets beside the program, so a unit's EPROMs must match its sound ROMs
(documented: a sound set is samples plus instrument data in the program ROMs). E-mu never published an image; the
dumps others work from are owners' reads.

## Boot sequence

From others' reading of XR 2.00 ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)), reported:

| ID | Step | Tag |
|---|---|---|
| B1 | reads the MFP's input port; low four bits equal to `0x0C` (two buttons held) jumps to the diagnostics at `0x25DE` | reported |
| B2 | otherwise sets the LED latch, starts the LCD, checks the presets' checksum, sets up the sound chip and the MFP | reported |
| B3 | probes RAM at `0xFF0000`: 384 presets if found (an XR), 192 if not | reported |
| B4 | the main loop writes `0x0D` to `0x400001` on each pass | reported |
| B5 | a failed check shows SYSTEM ERROR and lights ENTER until it is pressed | reported |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | two front-panel buttons held at power-on (Master and Edit, by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/)) | diagnostics menu: sound ROM test, output channel test, Initialize | Initialize does: every user preset back to factory | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md), the entry and tests; [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/), the keys) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the two program EPROMs with a new pair; nothing is written in the unit. E-mu's 2.30 for the XR came this way | inferred (no loader is documented or reported); 2.30 as an update reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| U2 | a custom build would go the same way. [MAME's proteusxr](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), the [MiSTer core](https://github.com/gmcnaught/emu-proteus-xr-MiSTer) and [Lemus em-digital-p1](https://lemusdev.org/em-digital-p1) run the stock image unmodified, so a patched one can be tried there first | inferred |
| U3 | back up the user presets over SysEx (Master menu send, or [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) before opening the unit; a new image may run Initialize | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The versions of the Proteus/2 and /3, and whether 2.30 runs on any unit other than the /1 XR |
| Q2 | Which two buttons form `0x0C` at the MFP, and the full diagnostics list |
| Q3 | Whether the EPROMs are socketed on every board revision |
| Q4 | Whether the firmware checksums its own program EPROMs at boot |
