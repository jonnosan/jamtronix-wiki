# Roland TB-303: sources

## Documents

| ID | Title | Version, date | Used for |
|---|---|---|---|
| D1 | [TB-303 Owner's Manual](https://static.roland.com/assets/media/pdf/TB-303_OM.pdf) (Roland) | December 1981 | note entry and the chromatic key legends, the Pattern Play / Pattern Write / Track Play / Track Write modes, programming, accent and slide |
| D2 | NEC µCOM-43 (µPD650 family) device data | NEC, early 1980s | the CPU: ROM and RAM size, the nine ports, the TEST pin, instruction timing |
| D3 | [Roland TB-303 Service Notes](https://archive.org/details/synthmanual-roland-tb-303-service-notes) | Roland, 19 Feb 1982 | the chip complement (CPU IC8, the three µPD444C SRAMs + the 4556 chip-select IC2), the CV output as an R-2R ladder D/A (R74–90), Gate ON = +12 V, the CPU-clock (2.2 µs) and external-interrupt (1.8 ms) periods, the rear SYNC-jack pinout (RUN/STOP, GND, TEMPO CLOCK, TAP) and its wiring to the CPU, the step's stored contents (Pitch, Value, Accent, Slide), and the SLIDE (a capacitor switched into the CV path, IC12 + C35) and ACCENT (envelope boost, ACC ON/OFF) analogue-control paths |

Facts are paraphrased from these documents, not quoted. No unit was examined and no board was traced.

## Firmware builds read

| ID | Build | Size (bytes) | CRC32 | SHA-1 | SHA-256 | Where from |
|---|---|---|---|---|---|---|
| B1 | TB-303 program, NEC µPD650C-**133** mask ROM | 2048 | `268a8d8b` | `7a4236b2bc9a5cd4c80c63ca1a193e03becfcb4c` | `13287a395f529c1a722d36e96b1bfa01cadce5f787747066a609e6309bdf6794` | the **MAME 0.289 ROM set**, where it is listed as `d650c-133.ic8` for the [TB-303 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp). The copy read here matches those hashes |

Roland never issued the program as a file. **No firmware image, decoded image or dump is included in this
repository** — only the size and hashes above, so a copy can be checked. No image download is linked.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [MAME 0.289](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp) | running the stock program on MAME's partial model of the board, to cross-check the read |
| T2 | a µCOM-43 disassembler ported from [MAME's µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) | the listing, cross-references and port uses |
| T3 | Ghidra | **not usable**: there is no Ghidra processor module for the µCOM-43 family |

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [MAME `roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp) | a partial hardware model: the nine ports, the three uPD444C SRAMs behind a 4556, the 4×4 key/LED matrix, the ~1.8 ms interrupt, and the ROM name and hashes. Pattern memory never reads back, and there is no tempo clock, pitch latch or gate |
| R2 | [MAME µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) | the µCOM-4 family CPU core and disassembler; the toolchain was ported from it |
| R3 | [furrtek/GB303](https://github.com/furrtek/GB303) | die- and firmware-level reverse engineering of the TB-303; models the same CPU and corroborates the port/matrix map |
| R4 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware for a µPD650C-socket board; its `pins.h` models the same scan matrix |
| R5 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that runs an emulator of the original program |
| R6 | [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) | a µCOM-43 disassembler and the finding that the related µPD553's TEST mode outputs ROM bytes and runs no code (bearing on the shared ROM tail) |
| R7 | [notebook.zoeblade.com, µPD650](https://notebook.zoeblade.com/UPD650.html) | the µPD650 mask codes of the TR-606, TR-808 and TB-303, with technical notes |
| R8 | [Robin Whittle, Devil Fish](http://www.firstpr.com.au/rwi/dfish/) | a long-standing technical analysis of the TB-303's circuit and sequencer design |
| R9 | [Lemus ro-mono-303](https://github.com/lemus-dev/lemus/tree/main/machines/tb303) ([firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/tb303/docs/firmware.md)) | an emulator plug-in that runs the original µPD650C-133 program on an emulated µCOM-43 with the pattern RAM, key matrix, LEDs, DIN sync and the CV, gate, accent and slide latches; the voice is modelled from the service notes; the owner supplies the ROM |
| R10 | [bjornlustic/SuperOS-303](https://github.com/bjornlustic/SuperOS-303) | replacement firmware for three socket boards, a fork of [djphazer/OS-303](https://github.com/djphazer/OS-303); its D650C mode runs the original program from the 303's mask ROM, uploaded once by the owner |
| R11 | [x0xb0x](https://github.com/x0xb0x/x0xb0x.github.io) ([firmware code](https://github.com/a1k0n/x0xb0x)) | an open-source TB-303 clone with sequencer firmware of its own, not the original program |
| R12 | [RobinSchmidt/Open303](https://github.com/RobinSchmidt/Open303) | an open-source emulation of the 303's voice; no sequencer firmware |
| R13 | [a1k0n/303](https://github.com/a1k0n/303) | Author's measurements against a real circuit-equivalent (x0xb0x analog section) while fitting a 303 resynthesis: the diode-ladder filter matches theory except a high-pass element in the resonance feedback loop |

See also the sibling [TR-808](https://wiki.jamtronix.com/tr-808/index.md) and the µPD650C family comparison,
[compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md).
