# Roland TR-808 Rhythm Composer

The TR-808 has no MIDI. It is here as the oldest of Roland's three classic TR machines (808, 909, 707), read so
the three programs can be compared. Its only external control surface is the 5-pin DIN SYNC socket and two pedal
jacks, and that is where its one undocumented "port" is: a hidden factory loader that fills the pattern memory
through the sync lines.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (service notes first edition June 1981) |
| I2 | Model(s) covered | the stock TR-808 (CPU NEC uPD650C-085). Retrofits and replacement CPUs are listed for comparison only |
| I3 | Firmware studied | the **uPD650C-085** mask program (2,048-byte image; the part is rated 2,000 bytes). It is the only mask code in any document read. Addresses in this folder are byte addresses in that image (`0x000`–`0x7FF`); `sub_xxx` is the routine at `0xxx`, `$nn` a cell of the CPU's internal 4-bit RAM. Roland's TR-606 program (uPD650C-128) was read alongside for comparison |
| I4 | Units examined | **none**: no unit examined; the program was also run on a software model of the board. Nothing here was sent to or measured on a real TR-808 |
| I5 | Findings as of | 16 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1980 (documented: [Roland](https://www.roland.com/us/company/history/)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | 2 KB mask ROM inside the µPD650C-085 CPU (documented, code: [H2](https://wiki.jamtronix.com/tr-808/hardware/index.md#H2)); there is no external program memory ([Firmware images](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#firmware-images)); patterns sit in four battery-backed 4-bit RAM chips (code: [file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md)) |
| I10 | Update path | none: a mask ROM, with no loader for code and no recovery mode (documented, code: [Firmware update](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#firmware-update)); changing the program means replacing the CPU |
| I11 | Tools to start with | a µCOM-43 disassembler, [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) or [MikeDX/uCOM43-dev](https://github.com/MikeDX/uCOM43-dev) (reported: [R8](https://wiki.jamtronix.com/tr-808/sources/index.md#R8), [R10](https://wiki.jamtronix.com/tr-808/sources/index.md#R10)); [MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) lists the image (code: [V2](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#V2)); a Verilog model of the CPU, [pcornier/ucom43](https://github.com/pcornier/ucom43), exists (reported: [R11](https://wiki.jamtronix.com/tr-808/sources/index.md#R11)); this read used its own instruction emulator ([T2](https://wiki.jamtronix.com/tr-808/sources/index.md#T2)) |
| I12 | Hazards | PB0 held high at reset runs a factory loader that overwrites all pattern RAM (code, inferred: [R4](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#R4)); it needs a fixture, as no panel key can do it (code); turning MODE while running can overwrite a track (code: [S6](#S6)) |
| I13 | How a custom build gets in | a replacement board in the µPD650C socket, as [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) and [RE-CPU](https://github.com/sunflowr/recpu) are (reported: [U1](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#U1), [U3](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#U3)); [Tubbutec's TR-8oh8](https://tubbutec.de/tr-8oh8/) replaces the CPU too (reported: [U2](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md#U2)); undone by refitting the original CPU (inferred); the -085 mask ROM itself can't be changed (documented, code) |

Provenance tags are the repo's usual ones, plus one form used throughout this folder: **inferred (emulator run)**
means the stock program was executed on a software model of the 808's main board (CPU, panel matrix, encoders,
sync lines, tempo clock, the four RAM chips, the MODE switch's write cut, a log of the trigger line), written for
this read. It is only as good as that model: where it disagrees with a real 808, the model is the first suspect.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TR-808 has no MIDI.** The DIN SYNC socket, pedal jacks and trigger outs restated instead, with where the program differs from the documents | [midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented: a **factory RAM loader on the sync lines**, an unreached chip-test-like tail, the use of DIN pins 4 and 5, and a long list of sequencer behaviour explained from the code | [midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete: chips, the port map (the CPU has no address bus), the interrupt, the internal RAM | [hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md) |
| S4 | Boot and firmware update | complete: reset sequence, the loader's entry, no power-on keys, no update path (mask ROM) | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **the battery-RAM layout in full** (patterns, step counts, pre-scale, rhythm tracks) and how each write path changes it | [file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md) |
| S6 | Menu map | complete from the manual and the code: 13 states, and what turning MODE while running does (it can overwrite a track); nothing to navigate remotely | [menu-map.md](https://wiki.jamtronix.com/tr-808/menu-map/index.md) |

## Main findings

1. **No MIDI, no tape, no cartridge, no data port.** The program reads exactly four external lines: START/STOP,
   TAP/FILL IN, RESET & START and TEMPO CLOCK, from the DIN SYNC socket and the pedal jacks. It has no serial
   routine. (documented; code)
2. **A hidden factory RAM loader.** At reset, if port line PB0 is held high (by a fixture: no panel key can do it),
   the CPU never enables its interrupt and instead writes all 4,096 pattern-RAM nibbles from the four sync lines,
   one nibble per PB0 strobe, then halts. Write-only: nothing is read back. Roland's TR-606 program has the same
   loader. (code; inferred (emulator run): strobed nibbles land in order. That Roland loaded the factory patterns
   this way is inferred)
3. **An unreached 49-byte tail** at `0x7CF`–`0x7FF`, byte-identical in the TR-606 image, that reads like a chip
   test; nothing jumps to it. (code; its purpose inferred)
4. **No user-reachable test mode, no power-on key combination, no remote-panel path.** (code)
5. **The battery-RAM layout is complete**: a step is 12 bits across three 4-bit chips; the fourth chip holds step
   counts, pre-scale and the 12 rhythm tracks. (code; inferred (emulator run))
6. **DIN pins 4 and 5 are used**: pin 4 is a level-sensitive measure reset, pin 5 is FILL IN (the TAP line). The
   owner's manual lists only pins 1–3. (documented in the service notes; code)
7. **The trigger line pulses only while running**, not while stopped as the service notes describe. (code;
   inferred (emulator run))
8. **Sequencer behaviour the manual does not give**, explained from the code: one step write per step (a key lock),
   TAP quantised to clocks 1, 3 and 5 of a step, fills of one beat or less never ending, a TAP in beat 1 starting
   the fill at beat 2, PLAY running the compose code (live, unstored overrides), auto fill recorded into a track
   while composing. (code; inferred (emulator run))

## Standing goals

| ID | Goal | TR-808 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the factory RAM loader (fixture on PB0) and an unreached test-like tail. **Absent** as a panel or power-on test mode (code) |
| G2 | Remote panel: read the screen | **absent**: nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent** as such: the only drivable inputs are the four sync lines (TAP into the selected instrument in write modes) and the write-only loader (code) |
| G4 | Anything else undocumented | yes: see [midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) |

## Sources

[sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Compared with the TR-707 and TR-909

The 808 is the 4-bit, port-addressed, all-analogue end of the line: a 2 KB program inside the CPU, no address bus,
one accent level per step, 24 tempo clocks per quarter note counted from an analogue oscillator, and no MIDI,
tape or cartridge. The three programs are compared row by row in
[compare-tr-707-808-909.md](https://wiki.jamtronix.com/tr-707/compare-tr-707-808-909/index.md).
