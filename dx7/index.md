# Yamaha DX7

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | the original DX7 (the 1983 "Mark I"), a 61-key, 16-voice, six-operator FM keyboard (documented). The DX7II, DX7s and TX7 are other machines with other programs and are not covered |
| I3 | Firmware studied | none read for this folder; the Yamaha builds known are the early two-chip set and the single-ROM set named in the [service manual](https://archive.org/details/yamaha_dx7_9_service_manual) (documented), and the images [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp) names: IG11469 (V1.8, 24 Oct 1985), IG11464, IG11461 and the sub-CPU's mask ROM (reported). No addresses in this folder are from our own reading |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1983 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_DX7)); the owner's manual is not dated |
| I8 | Latest official firmware | V1.8, 24 Oct 1985, ROM IG11469 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp), [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)); Yamaha Canada's Special Edition ROM is a later variant, its guide version 1.3 of 14 Feb 1989 (documented: [its instruction guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| I9 | Program storage | One 16 KB ROM at IC14 (units to serial 2660: two 8 KB 2764s, IC14 and IC15); sub-CPU mask ROM; see [V1](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md#V1) (documented; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| I10 | Update path | Chip swap at IC14; two-ROM units need a board change first; see [U1](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md#U1) (documented: [Special Edition guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| I11 | Tools to start with | Ghidra, HC11 module's HD6301 language, ROM at `0xC000`; [ajxs's 1.8 disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) reassembles; [VDX7](https://github.com/chiaccona/VDX7) runs the ROM (reported) |
| I12 | Hazards | A 32-voice dump or cartridge load overwrites internal voices if protect is off (documented); CC 0 resets V1.8 and clears some functions ([VDX7](https://github.com/chiaccona/VDX7), reported); test stages 7 and 8 write and clear a RAM cartridge ([T7](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md#T7), reported) |
| I13 | How a custom build gets in | An EPROM in the IC14 socket, as the Special Edition ROM goes in; undone by refitting the old ROM (documented); [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) assembles with dasm (reported) |
| I14 | Presets | 32 internal RAM voices; two 64-voice ROM cartridges supplied; a RAM cartridge holds 32 (documented) |
| I15 | Processor | Hitachi HD63B03RP main CPU and HD6805S1 sub-CPU with its own mask ROM; Yamaha YM21290 EGS and YM21280 OPS make the sound (documented: service manual; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the owner's manual: channel messages, controllers, one-voice and 32-voice dumps, parameter changes with the voice and function parameter numbers, the DX1 performance format received | [midi-documented.md](https://wiki.jamtronix.com/dx7/midi-documented/index.md) |
| S2 | Undocumented MIDI | from others' reading of V1.8 only: SysEx key presses (function parameters 0–41), CC 126/127 mode changes, CC 96/97 as NO/YES, a CC 0 reset | [midi-undocumented.md](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the service manual's chips, RAM and ROM map; MAME's and ajxs's peripheral addresses | [hardware.md](https://wiki.jamtronix.com/dx7/hardware/index.md) |
| S4 | Boot and firmware update | ROM part numbers and versions, the Special Edition ROM, the hidden test program and its key combination | [boot-and-firmware.md](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | internal RAM, cartridges, the one-voice and packed 32-voice formats | [file-formats.md](https://wiki.jamtronix.com/dx7/file-formats/index.md) |
| S6 | Menu map | pages only: play, function, edit, store, memory protect and the test program, from the owner's manual; a script can press keys by SysEx (reported) but reads no screen | [menu-map.md](https://wiki.jamtronix.com/dx7/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two CPUs**: an HD63B03RP runs the program from a 16 KB ROM at `C000`–`FFFF` and drives the EGS and OPS; an HD6805S1 with its own mask ROM scans the keyboard, panel keys and analogue inputs and hands events over | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| F2 | **A hidden test program**: in function mode, hold key 16 and press key 32; the screen shows the version and date and asks `Test Entry ?`; YES runs eight test stages (level, switches, keyboard, A/D, cartridge read and write) | reported ([Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html), [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)); the service manual names TEST 1 and TEST 5 in its adjustments (documented) |
| F3 | **Panel keys by SysEx**: a function parameter change with a parameter number below 42 is taken as a press (`7F`) or release (`00`) of that panel key, so a script can drive the whole panel; the screen can't be read back | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| F4 | Yamaha SysEx: `F0 43 0n 00 01 1B` (one voice, 155 bytes), `F0 43 0n 09 20 00` (32 voices, 4096 bytes), `F0 43 1n gg pp dd F7` (parameter change); received only with SYS INFO AVAIL and memory protect off; 32 voices are sent from function key 8, on channel 1 | documented |
| F5 | **CC 0 resets the V1.8 program** (the CC jump table overruns) and clears some function settings | reported ([VDX7](https://github.com/chiaccona/VDX7)) |
| F6 | The **Special Edition ROM** (Yamaha Canada) stores function settings per voice, shows the master tune, adds MIDI channel-information and receive switches, and gives function keys 1, 8, 10, 12 and 13 new jobs | documented ([its instruction guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| F7 | **E!** by Grey Matter Response replaces the program ROMs with a board of its own: ten times the memory, patch maps, velocity curves, microtuning, more MIDI | reported ([Music Technology review](https://www.muzines.co.uk/articles/grey-matter-response-e/2082), [E! function list](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/e-board.txt)) |

## Sources

[sources.md](https://wiki.jamtronix.com/dx7/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
