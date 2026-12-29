# DigiTech Studio Vocalist: boot and firmware

## Firmware images

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | 1.02 | one NM27C010 EPROM, 128 KB, labelled with IVL, 1995 and the version | public: `digitech_studio_vocalist_v1-02.bin` (131,072 bytes) in `digitech_studio_vocalist.zip` of the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)) |
| V2 | 3.02 (EX) | an EPROM in DigiTech's EX upgrade kit | none found | reported ([a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)) |

DigiTech published no image. V1 was read for these pages ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| K1 | Reset jumps to `0x002E`: the stack is set, RAM is cleared and the hardware is set up | code |
| K2 | No key is read at power-on: the start-up path reads no panel port before the main loop | code |
| K3 | The serial interrupt (`0x6887` for receive) fills the MIDI ring; the main loop empties it into the SysEx receiver `0x0E7B` | code |

### Power-on keys

None: no test, diagnostic, calibration or service mode is in the code. The one reset is a factory initialisation in
the menus, which asks for Store before it runs (code). A self-test of the DSP, if any, would be in the DSP's own
program, not this image.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the update path is an EPROM swap: DigiTech's EX kit replaced the program EPROM with 3.02; the code has no loader over MIDI | reported ([a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); code (no loader) |
| U2 | save the user programs over MIDI before a swap, as a new version may not keep them | inferred |

## Ghidra quick start

For your own session on your own copy of v1.02 ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/studio-vocalist/ghidra-labels.csv), a first-pass file for the fixed half and the MIDI window, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | a 64 KB load image: EPROM `0x00000`–`0x07FFF` then `0x10000`–`0x17FFF` (the MIDI and menu window); hash in [sources.md](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B2). Load the `0x08000` or `0x18000` window the same way as its own program for the rest | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`, the image; EXTMEM for XDATA, uninitialised, with the latches at `0x9008`–`0xA800` ([A6, A7](https://wiki.jamtronix.com/studio-vocalist/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000` (`LJMP 0x002E`); the serial interrupt, receive branch `0x6887` | code |
| J5 | Where to start | the SysEx receiver `0x0E7B` and its state table `0x0E8F`; the header check in state 0, `0x0F27`; the header set-up `0x78AF` and sender `0x793D`; the dump sender `0x3988` and bulk receiver `0x18C9`; the bank setter `0x7CEA` | code |
| J6 | Traps | auto-analysis leaves much of the code undisassembled: disassemble the fixed half and the window in full. Calls into a window go through a trampoline (`0x7D14`) that writes the latch, so they look like jumps to `0x7CF1`. `0x5C61` is the MIDI send routine, not a parser | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The DSP part and where its program lives |
| Q2 | What changed between 1.02 and the EX's 3.02, and whether any version between them shipped |
| Q3 | Whether the program EPROM is socketed |
