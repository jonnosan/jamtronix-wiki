# E-mu Proteus: boot and firmware

## Firmware images

| ID | Version | Unit | Where it lives | Tag |
|---|---|---|---|---|
| V1 | 2.00 (1989) | Proteus/1 XR | two 27C512 EPROMs, IC38 even and IC37 odd bytes. Read here as a cross-check of V3; the image matches MAME's `proteusxr` set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); code (the read) |
| V2 | 2.30 (1990) | Proteus/1 XR | as V1; E-mu's update to 2.00. Its sample table also covers the ProtoLogic sound expansion. Not read here | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| V3 | 2.05 (1992) | Proteus/1 | two 64 KB EPROMs, the even one holding the high bytes: one 128 KB big-endian program. The main build read here; the image matches MAME's `proteus1` set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); code (the read) |
| V4 | 2.20 (1992) | Proteus/2 XR (Orchestral) | two program EPROMs, high and low bytes, as V3. Read here as a cross-check of V3; not one of MAME's sets | code |
| V5 | not found | Proteus/2, Proteus/3 and the Proteus/3 XR | two program EPROMs, presumably as V1 | inferred |

Each image holds the instrument data of its sound sets beside the program, so a unit's EPROMs must match its sound ROMs
(documented: a sound set is samples plus instrument data in the program ROMs). E-mu never published an image; the
dumps others work from are owners' reads. The images read here are listed in [sources.md](https://wiki.jamtronix.com/proteus/sources/index.md#firmware-builds-read).

## Interesting strings

From the Proteus/1 2.05 image ([B1](https://wiki.jamtronix.com/proteus/sources/index.md#B1)); curated, not every string. Addresses are the CPU's, which equal
offsets in the joined image (it runs at 0). Screen texts are 32-character templates, the two 16-character lines of
the display one after the other; preset and instrument names are 12-character fields.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x5DBF | version, date | 1992 E-mu v2.05 | the copyright year, maker and version |
| W2 | 0x0C5A | credit | SOFTWARE ~Joshua Jeffe, HARDWARE ~Byron Sheppard, VLSI ~Dave Rossum, MECHANICAL ~John Rossum, SOUNDS ~Dan Borba, SOUNDS ~Kevin Monahan, PRESETS ~Gerry Bassermann, PRESETS ~Bob Bliss, PRESETS ~Janis Chaffin, PRESETS ~David Frost, MANAGER ~Penny Kleinhans, MANAGER Chuck Rudd | the team, twelve screens in the menu-page layout; how the unit shows them: entry not found (inferred) |
| W3 | 0x297E | test mode | 1 Auto Cycle, 2 Auto Test, 3 Panel, … 12 Audio Return, 13 Initialize | the diagnostics menu ([K1](#K1), [R2](#R2)) |
| W4 | 0x1F0C0 | test mode | DIAGNOSTICS, AUTO CYCLE Time:, PANEL TEST Data: Vol:, CALIBRATE VOLUME Min:, SOUND ROM Bank A Bank B, Pattern in Ram., Testing..., Passed., FAILED! | the diagnostics' screens and results ([K1](#K1)) |
| W5 | 0x1F10D, 0x1F1BC | test mode | DESTROYS PRESETS, INITIALIZE RAM Initializing... | the warning and screen of Initialize ([K1](#K1)) |
| W6 | 0x532A | errors | * SYSTEM ERROR * pc= | the crash screen, with the program counter ([R4](#R4), [menu-map S18](https://wiki.jamtronix.com/proteus/menu-map/index.md#S18)) |
| W7 | 0x1F271 | status | RECEIVING DATA.., Bad Checksum!, SAVING PRESET..., SENDING DATA... | SysEx and save messages |
| W8 | 0x03C6 | menu | TRANSPOSE, GLOBAL BEND, GLOBAL VEL CURVE, MIX OUTPUT, … USER KEY TUNING, DEMO SEQUENCE, INSTRUMENT pri, … KEYBOARD TUNING | the Master and Edit pages' templates ([menu-map](https://wiki.jamtronix.com/proteus/menu-map/index.md)) |
| W9 | 0x150C | menu | User Presets, Factory Presets, Tuning Table, Prog/Preset Map, Master Settings | the choices of Send MIDI Data ([menu-map S3](https://wiki.jamtronix.com/proteus/menu-map/index.md#S3)), wider than the user presets alone |
| W10 | 0x1776 | parameters | Equal, Just C, Vallotti, 19-Tone, Gamelan, User | the tuning tables ([menu-map S13](https://wiki.jamtronix.com/proteus/menu-map/index.md#S13)) |
| W11 | 0x8802 | voices | Stereo Piano, Hall Strings, InChoirIrie, BigCityBrass, … MiniMoogBass, B3 Mod->Lesl, … Rock Drums 1 | the factory presets, part of the sound set's data in the program EPROMs |
| W12 | 0x1267C | voices | Piano, Piano Pad, … Oct 1 Sine, … Metlphone 1, … Alto Sax, … Funk Slap, … Standard 1 | the instruments: sampled sounds and single-cycle waves |

## Boot sequence

### Proteus/1 2.05

From the code of 2.05:

| ID | Step | Tag |
|---|---|---|
| R1 | the reset vectors give the stack `0xFFFFFE` and the start `0x5092`: a plain 68000 C start-up that runs in place from the EPROMs, with no boot stub or loader before it | code |
| R2 | reads the MFP byte at `0x600112/13` (panel or jumper sense); if its low four bits are `0xC` (keys held), it jumps to the diagnostics executive at `0x2A1A` ([K1](#K1)) | code |
| R3 | the battery-backed RAM carries a cold-boot magic word, `0x1234` at `0xFFFFC000` | code |
| R4 | a hardware fault goes to a crash and reset routine at `0x52C6` | code |
| R5 | the trace exception vector (`0x24`) points at `0x8800`, a bare return: in normal use tracing does nothing | code |

### Proteus/1 XR 2.00

From others' reading of XR 2.00 ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)), with what the read here adds:

| ID | Step | Tag |
|---|---|---|
| B1 | reads the MFP's input port; low four bits equal to `0xC` (two buttons held) jumps to the diagnostics at `0x25DE` | reported |
| B2 | otherwise sets the LED latch, starts the LCD, checks the presets' checksum, sets up the sound chip and the MFP | reported |
| B3 | probes RAM at `0xFF0000`: 384 presets if found (an XR), 192 if not | reported |
| B4 | the main loop writes `0x0D` to `0x400001` on each pass | reported |
| B5 | a failed check shows SYSTEM ERROR and lights ENTER until it is pressed | reported |
| B6 | hardware faults go to a crash routine at `0x4B44`; the trace exception vector (`0x24`) leads to `0x81D6`, then `0x830A`, the serial monitor ([D3](#D3)) | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | two front-panel buttons held at power-on (Master and Edit, by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/)) | diagnostics menu. In 2.05 it has 13 items, in this firmware order: 1 Auto Cycle, 2 Auto Test, 3 Panel, 4 LCD, 5 NV RAM, 6 Program ROM, 7 Sound ROM, 8 NV Glitch, 9 MIDI, 10 Freq Response, 11 Channel, 12 Audio Return, 13 Initialize; a CALIBRATE VOLUME page (Min, Max) is reached inside the diagnostics ([menu-map.md](https://wiki.jamtronix.com/proteus/menu-map/index.md#S16)) | Initialize does: every user preset back to factory. 2.05 flags its destructive items: a DESTROYS PRESETS warning with a Yes / No confirm, and INITIALIZE RAM on item 13 | code (2.05: the entry, the MFP's low four bits equal to `0xC`, and the items); reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md), the XR's entry and tests; [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/), the keys) |

Which panel buttons make `0xC` at the MFP needs the panel's key matrix or the schematic; the code does not name
them. No SysEx message opens diagnostics (code, 2.05).

## A serial monitor in the Proteus/1 XR 2.00

XR 2.00 carries a complete E-mu 68000 serial monitor, driven through the 6850 serial port at `0xD00000`, the port
[MAME's emu68k](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) calls the factory debug serial
port.

| ID | Item | Tag |
|---|---|---|
| D1 | a 6850 driver (master reset `0x03`, then `0x15`: 9600 baud, 8 data bits, no parity, 1 stop bit), a line editor, and a single-letter command monitor | code |
| D2 | the letter set is `! g s i x w r c p l d f a t m v q b`, dispatched at `0x830A` through a character table at `0x82DA` and a handler table at `0x828A`; what each letter does is in [monitor commands](#monitor-commands). This is the vocabulary of the [Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#a-monitor-in-the-boot-rom)'s "EMX" and the [Emax II](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#a-monitor-in-the-boot-rom)'s "GMX" boot monitors | code |
| D3 | it is entered only through the CPU's trace exception vector (`0x24` to `0x81D6` to `0x830A`); hardware faults go elsewhere (to `0x4B44`), and the serial port's set-up has one caller, inside the monitor. In normal use nothing reaches it: it is present but dormant | code |
| D4 | it would be armed by something that sets the 68000's trace bit, such as a factory test fixture | inferred |
| D5 | the monitor is gone from the 1992 firmware: neither the Proteus/1 2.05 nor the Proteus/2 XR 2.20 has it, and none of the three images has a mailbox monitor of the kind the [ESI](https://wiki.jamtronix.com/esi/midi-undocumented/index.md#a-dormant-68000-debug-monitor) carries | code |

### Monitor commands

As read from the XR 2.00 handler table:

| ID | Letter | Does | Tag |
|---|---|---|---|
| L1 | `b` | boot | code |
| L2 | `q` | resume, quit the monitor | code |
| L3 | `a` | dump the registers | code |
| L4 | `d` | display memory | code |
| L5 | `f` | fill memory | code |
| L6 | `l` | load, deposit | code |
| L7 | `p`, `c` | examine and alter memory or a register | code |
| L8 | `w` | write | code |
| L9 | `g` | go: run from an address | code |
| L10 | `s` | single step | code |
| L11 | `i`, `x`, `r`, `t`, `m`, `v`, `!` | nothing: no-ops in this build | code |

Whether the XR board brings the 6850 out to a connector was not examined.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the two program EPROMs with a new pair; nothing is written in the unit. There is no in-system flash, and 2.05 has no firmware-download command over MIDI, so no message can start a write to the program. E-mu's 2.30 for the XR came as a chip pair | code (2.05: no download command); inferred (the chip swap); 2.30 as an update reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| U2 | a custom build would go the same way. [MAME's proteusxr](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), the [MiSTer core](https://github.com/gmcnaught/emu-proteus-xr-MiSTer) and [Lemus em-digital-p1](https://lemusdev.org/em-digital-p1) run the stock image unmodified, so a patched one can be tried there first | inferred |
| U3 | back up the user presets over SysEx (Master menu send, or [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) before opening the unit; a new image may run Initialize | inferred |

## Custom firmware: feasibility

| ID | Point | Tag |
|---|---|---|
| CF1 | the program is a flat 68000 image at base 0: reset, memory map and the sound chip's registers are all read from the code of 2.05, and it decompiles cleanly | code |
| CF2 | a changed OS is a new EPROM pair burned on an ordinary programmer, not a MIDI flash | inferred |
| CF3 | modifying it is feasible | inferred |
| CF4 | whether the program checks its own EPROMs (a checksum or signature) was not examined; diagnostics has a Program ROM test | code (the test's presence) |

## Ghidra quick start

For your own session on your own copies of the images ([B1, B2](https://wiki.jamtronix.com/proteus/sources/index.md#firmware-builds-read)). Each image is its
own Ghidra program, with its labels file: [ghidra-labels-p1.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/proteus/ghidra-labels-p1.csv) (Proteus/1 2.05, 23 routines,
tables, RAM and I/O addresses) and [ghidra-labels-xr.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/proteus/ghidra-labels-xr.csv) (Proteus/1 XR 2.00, 17, the serial
monitor among them), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | Proteus/1 2.05 ([B1](https://wiki.jamtronix.com/proteus/sources/index.md#B1)) or Proteus/1 XR 2.00 ([B2](https://wiki.jamtronix.com/proteus/sources/index.md#B2)): two 27C512 EPROMs joined byte by byte, the even chip's byte first (the high byte of each word), into one 131,072-byte big-endian program; check the joined file against the SHA-256 in [sources.md](https://wiki.jamtronix.com/proteus/sources/index.md#firmware-builds-read). No container or compression | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, compiler spec `default`, raw binary loader, base 0 | code |
| J3 | Memory blocks | the image at `0x000000`. **2.05**: uninitialised I/O blocks for the LCD `0x600081`–`0x600083`, the MFP `0x600100`–`0x60012F`, the sound chip `0x800000`–`0x8003FF`; RAM as the code addresses it, `0xFFFFC000`–`0xFFFFFFFF` ([N1](https://wiki.jamtronix.com/proteus/hardware/index.md#N1)–[N5](https://wiki.jamtronix.com/proteus/hardware/index.md#N5)). **XR 2.00**: the latch `0x400001`, the LCD `0x700001`–`0x700003`, the sound chip `0x800000`–`0x8003FF`, the MFP `0x900001`–`0x90002F`, the LED latch `0xB00001`, the 6850 `0xD00001`–`0xD00003`, RAM `0xFF0000`–`0xFFFFFF` ([A1](https://wiki.jamtronix.com/proteus/hardware/index.md#A1)–[A10](https://wiki.jamtronix.com/proteus/hardware/index.md#A10)) | code; reported (the XR map, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| J4 | Entry points | the 68000 vector table at `0x000000`: stack `0xFFFFFE` and reset `0x5092` on 2.05, `0x494A` on XR 2.00; the trace vector (`0x24`) goes to `0x8800`, a bare return, on 2.05 and to `0x81D6`, the serial monitor, on the XR; hardware faults go to `0x52C6` (2.05) and `0x4B44` (XR) | code |
| J5 | Where to start | **2.05**: the SysEx command table `0x1E74` and its handlers (`0x1F14` preset change, `0x1F40` preset data, `0x22B0`/`0x2052` tuning, `0x213A` limits, `0x701C` and `0x7100` the name lists), the MIDI Tuning Standard dump `0x246E`, the 512-byte receive ring `0xFFFFF4EC`, the diagnostics `0x2A1A` reached from reset. **XR 2.00**: the monitor's dispatch `0x830A`, its letter table `0x82DA` and handler table `0x828A` ([D2](#D2)); the sample table `0x112EE` | code |
| J6 | Traps | the code addresses RAM with sign-extended short addresses (`0xFFFFxxxx`) while the stack and the XR's probe use 24-bit ones (`0xFFxxxx`): on the 68000's 24-bit bus they are the same RAM, but Ghidra sees two places, so create the block where the code points; the two builds have different I/O maps, so keep each labels file to its own image; the MFP offsets 2.05 uses are not a stock 68901's register layout ([N3](https://wiki.jamtronix.com/proteus/hardware/index.md#N3)), so a stock MFP register map mislabels them; the instrument data of the sound set sits in the program ROM beside the code ([R5](https://wiki.jamtronix.com/proteus/file-formats/index.md#R5)) | code; inferred (the 24-bit alias) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The versions of the Proteus/2, /3 and /3 XR, and whether 2.30 runs on any unit other than the /1 XR |
| Q2 | Which two buttons form `0xC` at the MFP, and the XR's diagnostics list |
| Q3 | Whether the EPROMs are socketed on every board revision |
| Q4 | Whether the firmware checksums its own program EPROMs at boot |
