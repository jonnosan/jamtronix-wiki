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
top of the 64 KB file is blank `FF`; by the memory map ([A1](https://wiki.jamtronix.com/h3000/hardware/index.md#A1), [A8](https://wiki.jamtronix.com/h3000/hardware/index.md#A8)) the 6809's vectors would sit at file
`0x7FF0`, the top of the fixed half, which this read did not check (inferred).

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
| J1 | Image | the SEROM1 operating system 2.16, 65,536 bytes; hash in [sources.md](https://wiki.jamtronix.com/h3000/sources/index.md#R1). The base 1.53 BIGROM and SMALLROM were looked at beside it | code |
| J2 | Language | `6809:BE:16:default`, built into Ghidra | code |
| J3 | Memory blocks | load the file raw at address `0` so that the labels line up; this is not the run-time map. By the memory map ([A1](https://wiki.jamtronix.com/h3000/hardware/index.md#A1), [A8](https://wiki.jamtronix.com/h3000/hardware/index.md#A8)) file `0x0400`–`0x7FFF` runs fixed at `0x8400`–`0xFFFF`, and the rest is paged into `0x0000`–`0x3FFF` in 16 KB pages: a second pass can rebase on that | code (the raw load); inferred (the run-time placement) |
| J4 | Entry points | not placed: no vectors at the file's top (blank `FF`); by J3 they would be at file `0x7FF0` | code; inferred (where) |
| J5 | Where to start | the SysEx receive test at `0x0634` (`F0`) and `0x065E` (`1C`), further `F0` and `1C` compares at `0x4B56`, `0x7710` and `0x77D8`, the `F0 1C` header at `0x907D`, a table of code pointers at `0x7D6C` (`0xC720`–`0xC75C`, which by J3 is file `0x4720` on), and the screen text from `0x049B` to `0x9784` | code |
| J6 | Traps | a raw load analyses without complaint but finds no cross-references, the sign that the pages aren't placed; runs of `FF` read as valid `STU $FFFF` instructions, so blank space can look like code | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What OS 2.17 changed over 2.16, and which units shipped with it |
| Q2 | Whether the H3500's OS and EPROM layout match the H3000's, as the emulator suggests |
| Q3 | Whether the OS checks the effect EPROMs (a checksum or a signature) before loading code from them |
| Q4 | The format of an effect EPROM: how algorithms, DSP code and presets are laid out and found |
| Q5 | How the factory menu ("Factory Functions; Service People only !") is reached, and whether any of its items erase memory |
| Q6 | The run-time placement of the 2.16 OS: confirming J3's reading of the memory map against the vectors and the pointer tables, so that the SysEx handler can be read command by command |
