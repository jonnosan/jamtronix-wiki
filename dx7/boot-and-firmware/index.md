# Yamaha DX7: boot and firmware

## Firmware images

No image was read for this folder. The program runs on the main CPU from external ROM; the sub-CPU runs from the ROM
inside its own chip. Yamaha never issued an image for download. Dumps of several Yamaha builds and of the sub-CPU's mask
ROM are known to exist: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp) names them with
their CRC32 and SHA-1 (the images MAME's dx7 set names), and owners' dumps of V1.8 and of the Special Edition ROM
circulate on synth-dump sites (reported).

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Main program, 16 KB | one ROM at IC14, read at `C000`–`FFFF`, in units from serial number 2661; a 16 KB mask ROM (HN613128PC86 for IG11461) | IG11461 (the first single-ROM part), then IG11464, IG11467, IG11468 and IG11469 (V1.8, 24 Oct 1985) | documented (service manual parts list: one ROM from #2661); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp): the part numbers, V1.8's date) |
| V2 | Main program, two 8 KB EPROMs | IC14 at `C000`–`DFFF` and IC15 at `E000`–`FFFF` (2764s), units up to serial number 2660 | IG10570 (ROM1) and IG10575 (ROM2) | documented (service manual: the map and, in the parts list, ROM1 and ROM2 up to #2660); the part numbers reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| V3 | Test program | inside the main program; the two-ROM map puts it at `F000`–`FFFF` | every build | documented (service manual memory map); reported (its entry: [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| V4 | Sub-CPU program, 2 KB | inside the HD6805S1P-A33 (IC13), a mask ROM | one known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp): CRC32 `ac1d84b3`) |
| V5 | IG11464 | IC14 | dumped; MAME notes it carries no version string, [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) calls a build of that number version 1.6 | reported |

### Dumps that MAME's dx7 set names

All rows: reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)), unless a row says otherwise.

| ID | Image | Size | CRC32 | SHA-1 |
|---|---|---|---|---|
| D1 | IG11469, V1.8 | 16,384 bytes | `6cbb0865` | `715dbb8e96a4df2a7f096b368334a7654860bb26` |
| D2 | IG11464 | 16,384 bytes | `126c5a98` | `ce4df31878dda9ec27b31c7bc172f16419264b90` |
| D3 | IG11461 | 16,384 bytes | `fb50c62b` | `21c4995d65d0ae6f4868ac89bf7a4ae81dc3bd31` |
| D4 | HD6805S1P-A33 internal ROM | 2,048 bytes | `ac1d84b3` | `ee0ebb118dd0d282d7c195d3b246a0094b2cb6ad` |

### Other programs

| ID | Build | Where it goes | What it is | Tag |
|---|---|---|---|---|
| W1 | Special Edition ROM (Yamaha Canada) | the IC14 socket; two-ROM units first need a change to the board so a single ROM fits (the guide's Appendix A, by serial number) | function settings stored with each voice in internal memory or a RAM cartridge; the master tune shown; MIDI channel-information and system-information on/off; omni or any channel for receive; single-voice and all-voice function initialise; keys 1, 8, 10, 12 and 13 work differently from the standard ROM | documented ([instruction guide, version 1.3, 14 Feb 1989](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| W2 | E! (Grey Matter Response) | a board that plugs into the sockets of the Yamaha program ROMs | a new operating system with more memory, patch maps, velocity curves and limits, key limits, microtuning, MIDI merge and filter settings, MIDI volume | reported ([Music Technology review, 1987](https://www.muzines.co.uk/articles/grey-matter-response-e/2082), [E! function list](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/e-board.txt), [E! MIDI specification](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/E-midispec.txt)) |
| W3 | V1.8, reassembled | an EPROM at IC14 | [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly): an annotated disassembly that assembles back to the same bytes with dasm; a base for changes | reported |
| W4 | DX9/7 | the DX9, not the DX7 | [ajxs/yamaha_dx97](https://github.com/ajxs/yamaha_dx97): a new DX9 program that makes it a six-operator DX7-compatible synth; shows the two machines share hardware design | reported |

Neither firmware directory lists a DX7 firmware: [altstrument](https://altstrument.org/devices/yamaha-dx7) has editors
only, and the [awesome list's Yamaha heading](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) has no DX7
entry (both searched 31 Dec 2026).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on the screen shows a Yamaha DX7 synthesizer greeting; after a few seconds the mode in use at power-off comes back (play, edit or function), with the same voice | documented |
| B2 | The main CPU starts in expanded multiplexed mode, set by levels on P20–P22 at reset | documented (service manual) |
| B3 | The reset vector at `0xFFFE` leads to the reset handler, which sets up the peripherals and memory and falls through to the main loop; the timer interrupt runs the LFO and envelopes, the serial interrupt MIDI | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |

### Power-on keys

Neither the owner's manual nor the service manual gives a key held at power-on, and none is reported.

### Test program

Entered from the running program, not at power-on: in function mode, hold key **16** and press key **32**. The screen
shows the version and date (in V1.8 `V1.8 24-Oct-85`) and `Test Entry ?`; YES starts the tests, any other key goes back
(reported: [Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html),
[ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly); the service manual's adjustment
table uses TEST 1 for the output level and TEST 5 for the aftertouch sensor, documented). The internal RAM test keeps
the memory's contents (reported: [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)).

All rows: reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly), V1.8), unless a row says otherwise.

| ID | Stage | Screen | What it does | Erases |
|---|---|---|---|---|
| T1 | 1 | `1 LEVEL` | a RAM test, then a 440 Hz sine for setting the output level | no |
| T2 | 2 | `1 LEVEL` | the same name is shown again; what differs is not settled | not known |
| T3 | 3 | `3 SW` | press the panel switches in turn, starting from 1 on the LED | no |
| T4 | 4 | `4 KBD` | the keyboard | no |
| T5 | 5 | `5 A/D` | the analogue inputs: wheels, slider, pedals, breath, aftertouch, battery | no |
| T6 | 6 | `6 CRT R` | reads a cartridge written with a fixed test pattern | no |
| T7 | 7 | `7 CRT W` | writes both cartridge memory chips, shows `WRITE OK` | the RAM cartridge |
| T8 | 8 | `8 CRT RW` | clears the cartridge, checks every byte can be written and read, clears it again; past stage 8 the program restarts | the RAM cartridge |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Yamaha's updates were ROM swaps by a service centre. A unit with one ROM at IC14 takes a new 28-pin ROM there; a unit with two ROMs (IC14 and IC15) needs a change to the board before a single ROM fits | documented ([Special Edition guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| U2 | The guide warns that mains voltages are exposed with the case open, and advises saving the voices to a RAM cartridge or by MIDI before the swap | documented ([Special Edition guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf)) |
| U3 | No program is loaded over MIDI or from a cartridge: the ROM holds the program, the cartridge port only voices (and, for E!, a board in the ROM sockets) | inferred (no loader in the documents or in [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)'s labels) |
| U4 | The sub-CPU's program is in its mask ROM and can't be changed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between IG11461, IG11464, IG11467, IG11468 and IG11469, and which version number each shows |
| Q2 | The Special Edition ROM's part number and how its test entry differs |
| Q3 | Whether the test program's stage 2 differs from stage 1, and whether any stage copies the cartridge into internal voices (V1.8 has a routine for it) |
| Q4 | Whether the early two-ROM builds have the same test entry |
