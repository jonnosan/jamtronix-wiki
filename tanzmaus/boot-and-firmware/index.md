# MFB Tanzmaus: boot and firmware

## Firmware images

None is held here, and none was read by us. MFB posted its OS updates with its sample tool on mfberlin.de; that site
is gone, and by an owner's report the maker's file survives in a web-archive copy:
[`mfb tanzmaus update.rar`, archived 28 Apr 2019](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar)
(reported: [Elektronauts, post 85](https://www.elektronauts.com/t/mfb-tanzmaus/13803/85)), from MFB's
[Tanzmaus page, archived](https://web.archive.org/web/20190825160258/http://mfberlin.de/en/device/mfb-tanzmaus_en/).
Its contents were not checked by us.

All rows: reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md), which decoded the four files), unless a row says otherwise.

| ID | Build | Frames | Image bytes |
|---|---|---|---|
| V1 | 1.6 | 3,384 | 111,638 |
| V2 | 1.61 | 3,393 | 111,926 |
| V3 | 1.62 | 3,416 | 112,677 |
| V4 | 1.63; an owner's post calls the package's OS v1_6.3, the same build (inferred) | 3,418 | 112,743 |

That the factory OS of the first units was older than 1.6 follows from the sample tool's need for 1.6 (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the setup functions (MIDI and record switches, MIDI learn) are kept through power-off | documented |
| B2 | the version shows on Shift + Setup, step 16: one lit step of 1–6 for the whole number, one of 7–16 for the decimal (steps 1 and 7 mean 1.0) | documented |
| B3 | the OS image carries its own Cortex-M vector table at offset `0x1E0` (stack top `0x2000A000`, the end of the STM32F303's 40 KB RAM; reset `0x08012FC5`), after 480 bytes the file leaves zero. It never touches the CPU's vector-table register, so the hardware vectors very probably belong to a loader at the start of flash, which the update file doesn't carry and the update leaves alone; it has no flash-writing code | code (1.63: the table, no table-register access); inferred (the loader's vectors); reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md): no flash writer) |

By B2, a unit on 1.6x shows steps 1 and 13; the second decimal cannot be shown (inferred).

### Power-on keys

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | sequencer steps **1 and 16** | the OS update loader: it waits for the update `.syx` and restarts the unit by itself when done; the same for the Tanzbär Lite | documented (MFB's OS update manual, in [the update package](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the update is a `.syx` sent to MIDI In after powering on with steps 1 and 16 held ([K1](#K1)): one session of `F0 00 21 0B 04 00 01` frames, the last one a header whose address is the frame count; MFB's manual says to wait some minutes, after which the unit restarts | documented (MFB's OS update manual); reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md): the frames) |
| U2 | each data frame: a 14-bit address, 38 bytes of 7-bit packed image (unpacked low bit first, frame by frame), a 21-bit XOR-linear checksum over address and payload | reported; code: an affine model over GF(2) learned from 1.63's frames predicts the checksum of every full frame of 1.6, 1.61 and 1.62 (10,190 frames, none wrong); the short last frame and the exact formula not pinned |
| U2a | the header frame, sent first, carries a zero word, a 16-bit check (not a common CRC or sum) and the image size, big-endian, equal to the image's length less 481 (`0x1E1`) in all four versions | code |
| U3 | with the checksum reproducible ([U2](#U2)), a new image could be framed the same way; the header's 16-bit check ([U2a](#U2a)) is the one part not solved; nobody is reported to have tried | code (the checksum); untried |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tanzmaus/ghidra-labels.csv) (13 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 1.63, the 109,325-byte image ([R2](https://wiki.jamtronix.com/tanzmaus/sources/index.md#R2)) unpacked from MFB's update file ([R1](https://wiki.jamtronix.com/tanzmaus/sources/index.md#R1)) as in [U2](#U2), without the header frame | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex`, raw binary | code |
| J3 | Memory blocks | the image at `0x08000000`; uninitialised: RAM `0x20000000`–`0x20009FFF`, USART1 `0x40013800`, clock control `0x40021000`, the ports `0x48000000` ([memory map](https://wiki.jamtronix.com/tanzmaus/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the vector table `0x080001E0`; reset `0x08012FC4` | code |
| J5 | Where to start | the SysEx dispatch `0x0801161C`, command 02 `0x080112B4`; the MIDI set-up `0x080105EC` | code |
| J6 | Traps | the vector table is not at the start, so Ghidra doesn't find it: make the entries by hand, with the low bit cleared. The unit's loader is not in this image ([B3](#B3)). Number tables lie between the routines from `0x08014000` up | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the loader is left after a failed update |
| Q2 | Where the loader lives in the STM32's flash, and whether an update can overwrite it |
| Q3 | Which version units shipped with, and what each update changed |
| Q4 | Whether the STM32's own ROM loader (BOOT0) is reachable on the board, for a full read of the flash |
