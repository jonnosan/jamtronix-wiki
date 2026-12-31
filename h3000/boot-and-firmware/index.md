# Eventide H3000 family: boot and firmware

## Firmware images

All the code is in socketed EPROMs: one for the 6809's operating system (U53) and up to four "effect" EPROMs
(U250–U253) holding the DSP programs, algorithms and presets. Each model is a set of these chips (documented:
[service manual](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Service.pdf)).

| ID | Part | Where it lives | Tag |
|---|---|---|---|
| V1 | Operating system | one 512 Kbit EPROM at U53; its address lines above A13 come through the expansion multiplexer, so the 6809 sees it in pages | documented |
| V2 | Effect EPROMs | four sockets, U250–U253, interchangeable, of 256 K, 512 K or 1 Mbit; jumpers X6, X7 and X8 set the address lines for the size | documented |
| V3 | DSP code at run time | the PELs run from 2 K words of RAM each, loaded by the 6809 from the effect EPROMs whenever a program is loaded | documented |
| V4 | PEL boot PROMs | two factory-programmed S288-type PROMs per PEL, a short loader that takes address and data from the 6809 and keeps only the words meant for its own PEL; the two PROMs' address and data lines are permuted | documented; the permutation reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |

### Versions and EPROM sets

| ID | Model | OS | EPROM set | Tag |
|---|---|---|---|---|
| E1 | H3000-S | 1.53 | BIGROM, SMALLROM (one 256 K effect EPROM), SELFTEST 1.53 | documented |
| E2 | H3000-S | 2.16 (optional) | SROM1 operating system, SROM2 algorithms, SROM3 more algorithms, SROM4 factory presets; SELFTEST | documented |
| E3 | H3000-B | 2.11 (optional 2.13) | ROM1 operating system, ROM2 and ROM3 applications, ROM4 studio presets (ROM1 and ROM4 2.13 with 2.13) | documented |
| E4 | H3000-B | 2.16 | BROM1 operating system, BROM2 algorithms, BROM3 more algorithms; optional ROM4 studio presets 2.13 | documented |
| E5 | H3000-SE | 2.16 | SEROM1 operating system (512 K), SEROM2 algorithms (1 M), SEROM3 factory presets (1 M); optional ROM4 (512 K); ROM5 SELFTEST | documented |
| E6 | SELFTEST | 2.14 or 2.16 | a 512 K diagnostic EPROM for an effect socket | documented |
| E7 | any | 2.17 | the OS named by the two current third-party projects ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin), [true-hybrid-systems/hxxx-project](https://github.com/true-hybrid-systems/hxxx-project)) | reported |

The service manual counts six OS versions over the S, B and SE models (documented). Eventide never published an image.
The SE 2.16 OS EPROM was read here (an owner's dump, [R1](https://wiki.jamtronix.com/h3000/sources/index.md#R1)): its banner reads "COPYRIGHT 1987 EVENTIDE INC" (code). The
6809's vectors sit at file `0x7FF0`, the top of the fixed half (the file's own top is blank `FF`): RESET `0x8400`, IRQ
`0x85B4`, FIRQ `0x8858`, NMI `0x8806`, and SWI, SWI2 and SWI3 into RAM at `0x67xx`, handlers set up at run time (code). So
file `0x0400`–`0x7FFF` runs fixed at `0x8400`–`0xFFFF`, the run-time address being the file offset plus `0x8000` (code),
as the memory map has it ([A1](https://wiki.jamtronix.com/h3000/hardware/index.md#A1), [A8](https://wiki.jamtronix.com/h3000/hardware/index.md#A8)); the rest of the file is paged into
`0x0000`–`0x3FFF`, and which page holds which part is not yet placed.

## Interesting strings

From the SE operating system 2.16 ([R1](https://wiki.jamtronix.com/h3000/sources/index.md#R1)); curated, not every string. Addresses in the fixed half are
run-time addresses (file offset + `0x8000`, [J3](#J3)); rows in the paged half, which is not placed, give the file
offset, written "file". List entries are fixed-width fields padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xC77E | credit | COPYRIGHT 1987 EVENTIDE INC | the copyright line |
| W2 | 0x849B | version | Welcome to the H3000 ULTRA HARMONIZER | the start-up banner, first of the screen text ([J5](#J5)) |
| W3 | 0xC80B | test mode | Factory Functions; Service People only ! | the factory menu's title ([README F9](https://wiki.jamtronix.com/h3000/index.md#F9)); its entry is not traced ([Q5](#Q5)) |
| W4 | 0xC886 | test mode | (OS Rev, With Tests, No Tests, ( Virgin ), (Exercise), (Selftest) | soft-key and status words beside the factory menu's title; that they are its items, and what Virgin and Exercise do, inferred |
| W5 | 0xC9CA | menu | Remove all presets ?, Reset the Operating System ? | the two questions after FUNCTION held at power-on ([K1](#K1)) |
| W6 | 0x8538 | errors | non-volatile error | a start-up error about the battery-backed memory (inferred, [U5](#U5)) |
| W7 | 0xB02B | errors | rom preset missing, algorithm missing; *NO ROM PRESET* (0xA21C) | a program that needs an effect EPROM that isn't fitted (inferred) |
| W8 | 0xEB87 | menu | (MIDI-Mon), MIDI Input in Hex, Bypass to Esc | the MIDI monitor ([menu-map S15](https://wiki.jamtronix.com/h3000/menu-map/index.md#S15)) |
| W9 | 0xE2BA | parameters | Turned Off, Cont. Ramp Wave, Cont. Sine Wave … Triggered S & H, Toggle Ramp | the function generator's 19 shapes, 23-byte fields |
| W10 | file 0x86BD | menu | MIDI Overrun Catcher Has been Reset, Fixes for MIDI Problems, Note Off Command, Note On Zero Velocity, Both Off and Zero | the Expert MIDI page ([menu-map S13](https://wiki.jamtronix.com/h3000/menu-map/index.md#S13)) |
| W11 | file 0x97B7 | parameters | Patch is disabled, Modulation Wheel, Pitch Wheel only … MIDI Clock Frequency … Soft Function 1 … Function Generator | the sources a parameter can be patched to, 28-byte fields |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset circuit holds RESET low until the 5 V supply settles, then releases the 6809 | documented |
| B2 | the 6809 runs the OS from U53; a 1 kHz timer on NMI keeps time and samples the wheel | documented |
| B3 | to load an algorithm the 6809 resets the PELs and holds their sample clock (BIO); each PEL runs its boot PROM, which reads address and data words from the host registers and keeps its own | documented |
| B4 | the audio path is bypassed by a relay while the power is off | documented |
| B5 | after a reset of the operating system, program 100 (Diatonic Shift) is loaded | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **FUNCTION** held while switching on | asks "Remove all presets?"; YES clears them. Then asks "Reset the Operating System?"; YES returns every enable, channel and setting to the factory state and restarts on program 100 | YES to the first: **all user presets**. On S models resetting the OS also clears user memory; on B models it keeps the presets | documented (user manual, Appendix F; service manual) |

No other power-on key is documented or reported. The SELFTEST EPROM is the service route to diagnostics.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the EPROMs.** Upgrades and model conversions (for example the B conversion kit) are new chips; there is no loader over MIDI | documented (the kits); no loader inferred |
| U2 | 256 K and 512 K EPROMs cannot share the four effect sockets; 512 K and 1 M can. A 512 K set needs X8 cut from +5 V and joined to X7; 1 M needs a further cut and jumper | documented |
| U3 | The SELFTEST EPROM goes in an effect socket, with the other effect EPROMs removed on S models and the jumpers set for its size; it tests and logs the digital circuits, and with audio and MIDI looped back the converters and MIDI too | documented |
| U4 | After a change from S to B software, clear the presets (K1) if the names show garbage | documented |
| U5 | The NVRAM (U55) holds the presets on a built-in battery of about ten years; a dump to a computer (D1 in [midi-documented.md](https://wiki.jamtronix.com/h3000/midi-documented/index.md#dumps)) is the backup | documented |
| U6 | A custom OS would replace U53, and custom DSP code would sit in the effect EPROMs, loaded by the stock or a new OS (inferred); the boot PROMs need no change, since they only load what the 6809 sends | inferred |

## Ghidra quick start

For your own session on your own copy of the SE 2.16 OS EPROM ([R1](https://wiki.jamtronix.com/h3000/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/h3000/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its
addresses are **file offsets in the EPROM, not 6809 addresses**: the OS is paged and its pages were not placed in this read.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the SEROM1 operating system 2.16, 65,536 bytes; hash in [sources.md](https://wiki.jamtronix.com/h3000/sources/index.md#R1). Two labels files: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/h3000/ghidra-labels.csv) for the fixed half at run-time addresses, [ghidra-labels-banked.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/h3000/ghidra-labels-banked.csv) for the paged part as file offsets. The base 1.53 BIGROM and SMALLROM were looked at beside it | code |
| J2 | Language | `6809:BE:16:default`, built into Ghidra | code |
| J3 | Memory blocks | file `0x0400`–`0x7FFF` loaded at `0x8400` (run-time address = file offset + `0x8000`), with RAM at `0x4000`–`0x7FFF`, for ghidra-labels.csv; the paged part (file `0x8000` up) isn't placed, so for ghidra-labels-banked.csv load the whole file raw at `0` in a second program, where the addresses are file offsets. The placement agrees with the memory map ([A1](https://wiki.jamtronix.com/h3000/hardware/index.md#A1), [A8](https://wiki.jamtronix.com/h3000/hardware/index.md#A8)) | code |
| J4 | Entry points | RESET `0x8400` (clears RAM `0x6000`–`0x7FFF`, stack at `0x6500`), IRQ `0x85B4` (MIDI receive and timer), FIRQ `0x8858`, NMI `0x8806`; SWI, SWI2 and SWI3 point into RAM at `0x67xx`; vectors at file `0x7FF0` | code |
| J5 | Where to start | the SysEx receive path: the `F0` test at `0x8634`, which puts the next-byte handler in the RAM pointer at `0x608B`; the handlers at `0x8656` (`7F` at `0x8658` leads to the universal path at `0x871C`; Eventide's `1C` at `0x865E`) and `0x8667` (the model byte `60` at `0x8669`), then the command parser at `0x8672`; further `F0` and `1C` compares at `0xCB56`, `0xF710` and `0xF7D8`; the pointer table at `0xFD6C` (handlers `0xC720`–`0xC75C`); the screen text from `0x849B`; the `F0 1C` header at file `0x907D` (paged) | code |
| J6 | Traps | a raw load analyses without complaint but finds no cross-references; loaded at `0x8400` it finds about 150 functions. `0x8656` and `0x8667` are handler entries, not the compares, which are a few bytes in (`0x865E`, `0x8669`). The SysEx command handlers are reached through the RAM pointer at `0x608B`, so static analysis doesn't list them. Runs of `FF` read as valid `STU $FFFF` instructions, so blank space can look like code | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What OS 2.17 changed over 2.16, and which units shipped with it |
| Q2 | Whether the H3500's OS and EPROM layout match the H3000's, as the emulator suggests |
| Q3 | Whether the OS checks the effect EPROMs (a checksum or a signature) before loading code from them |
| Q4 | The format of an effect EPROM: how algorithms, DSP code and presets are laid out and found |
| Q5 | How the factory menu ("Factory Functions; Service People only !", `0xC80B`) is reached (its entry goes through a RAM vector, not traced), and whether any of its items erase memory |
| Q6 | Which page holds which part of the paged half (file `0x8000` up), and which command handlers the RAM pointer at `0x608B` takes, so that the SysEx handler can be read command by command |
