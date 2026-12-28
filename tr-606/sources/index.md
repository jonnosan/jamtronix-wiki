# Roland TR-606: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-606 Owner's Manual (Basic and Advanced courses) | — | [Roland's own scan](https://static.roland.com/assets/media/pdf/TR-606_OM.pdf) | the panel and its modes, the 7 voices and accent, the capacity, the rear SYNC switch |
| D2 | [TR-606 Service Notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) (Roland) | first edition 6 January 1982 | [archive.org](https://archive.org/details/synthmanual-roland-tr-606-service-notes) | the µPD650C port map (functional description + main-board schematic), the STATUS / SYNC inputs (SYNC jack pins, the TAP button, no RESET line), the CPU clock / interrupt / TEMPO-CLOCK timings, and the INSTRUMENT-DATA (voice-slot) layout |

Facts are paraphrased from these documents, not quoted. The DIN-pin, port and switch assignments in this folder are
**documented** by the TR-606 Service Notes (the µPD650C functional description and the main-board schematic).

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-606 program, NEC µPD650C-**128** mask ROM | 2,048 | `4c1041440e19d7dbf60bd42cbb93a66e6c75da5ca2c6b392ae59f6abfe7d29d0` | the **MAME 0.289 ROM set**, which lists it as `d650c-128.ic4` (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`), described in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp). The copy read here matches that CRC32 and SHA-1 |

Roland never issued this program as a file. **No firmware image, decoded image or dump is included in this
repository**, and no download of the image is linked; the hashes above are so you can check your own copy.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small µCOM-43 disassembler ported from [MAME's µCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the listing, cross-references and port uses — the same tool as the TR-808 read |
| T2 | [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) | confirming CPU/instruction execution and the loader control flow only: it is a port-less skeleton (`MACHINE_NOT_WORKING`, `NO_SOUND`, no INPUT_PORTS, no I/O map), so it verifies no port assignment |
| T3 | Ghidra | **not usable**: no µCOM-43 processor module exists |

The program was also run in a µCOM-43 model of the board, wired from the service notes' schematic: panel switches, LEDs, both
SRAMs, the status lines. What was seen there is tagged **code**.

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [MAME `roland_tr606.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) | a skeleton driver: the ROM name and hashes, the CPU clock, the ~1.8 ms interrupt period. No I/O map |
| R2 | [MAME µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the µCOM-4 family CPU core and disassembler that T1 is built from |
| R3 | [furrtek/GB303](https://github.com/furrtek/GB303) | TB-303 die-level and firmware reverse engineering on the shared µPD650C platform |
| R4 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware in the µPD650C socket (TB-303); scan-matrix and socket details that apply to the shared platform |
| R5 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | replacement firmware in the µPD650C socket (TR-808), with a µCOM-43 emulator and scan-matrix maps for the shared platform |
| R6 | [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) | a µCOM-43 disassembler and a µPD553 ROM dumper through the TEST pin (and the finding that TEST mode outputs ROM bytes and runs no code) — relevant to the unreached tail |
| R7 | [notebook.zoeblade.com, µPD650](https://notebook.zoeblade.com/UPD650.html) and [TR-606](https://notebook.zoeblade.com/TR-606.html) | the µPD650C mask codes of the TR-606, TR-808 and TB-303; the 606 voices/accent and technical notes |
| R8 | [bjornlustic/SuperOS-606](https://github.com/bjornlustic/SuperOS-606) | open firmware for this machine on an AT90USB1286 board in the µPD650C socket: 64-step patterns, probability, ratchets, MIDI with clock sync, SysEx pattern editing and MIDI updates; its combined build emulates the stock chip from a dump the owner supplies, with a port of [MAME's µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (alpha releases) |
| R9 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 whose RE-Emu firmware runs the original program; its release notes add a TR-606 MIDI remote mode |
| R10 | [Tubbutec TR-6oh6](https://tubbutec.de/tr-6oh6/) | a commercial CPU upgrade for this machine, fitted in a socket in place of the desoldered chip: a larger sequencer, nine more sounds, MIDI, firmware updates over SysEx |
| R11 | [altstrument.org: TR-606](https://altstrument.org/devices/roland-tr-606/) | the custom-firmware directory's entry, which lists [SuperOS-606](https://altstrument.org/firmware/roland-tr-606/superos-606) |
| R12 | [Lemus ro-drums-606](https://github.com/lemus-dev/lemus/tree/main/machines/tr606) ([firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/tr606/docs/firmware.md)) | an emulator plug-in (AGPL-3.0) that runs the original µPD650C-128 program on an emulated µCOM-43 with the two pattern RAMs and their address gate, the switch matrix, LEDs and the trigger and accent lines (reported) |

The row-by-row firmware lineage across the three Roland µPD650C machines is in
[../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md); the sibling TR-808 analysis is
at [../tr-808/](https://wiki.jamtronix.com/tr-808/index.md), and the modern Cyclone TT-606 clone at [../tt606/](https://wiki.jamtronix.com/tt606/index.md).
