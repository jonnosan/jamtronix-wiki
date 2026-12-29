# Roland TR-606 Drumatix

The TR-606 (1981) has no MIDI. It is here as the smaller sibling of the TR-808, built on the same NEC µCOM-43
microcontroller, read so the two programs can be compared. Its only external control surface is the 5-pin DIN SYNC
socket, two trigger outputs and a pedal start, and that is where its one undocumented "port" is: a hidden factory
loader that fills the pattern memory through the status lines, the same mechanism as the TR-808.

This is the original Roland TR-606, **not** the modern Cyclone Analogic TT-606 clone, which is a separate device
with its own firmware and its own write-up at [../tt606/](https://wiki.jamtronix.com/tt606/index.md).

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (1981) |
| I2 | Model(s) covered | the stock TR-606 Drumatix (CPU NEC **µPD650C-128**). uPD650C-socket replacement firmwares are listed for comparison only |
| I3 | Firmware studied | the **µPD650C-128** mask program (2,048-byte image; the part is rated 2,000 bytes). Addresses in this folder are byte addresses in that image (`$000`–`$7FF`); `sub_xxx` is the routine at `$xxx`, `$nn` a cell of the CPU's internal 4-bit RAM. Roland's TR-808 program (µPD650C-085) was read alongside for comparison ([../tr-808/](https://wiki.jamtronix.com/tr-808/index.md)) |
| I4 | Units examined | **none**: no unit is owned and nothing was sent to or measured on any device. The program was run in a model of the board (see below) |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1981 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_TR-606)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Mask ROM inside the NEC µPD650C-128 CPU, 2,048 bytes of µCOM-43 code (code, reported); no external program memory ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md#firmware-images)) |
| I10 | Update path | None: a mask ROM, with no loader for code and no recovery mode (code, reported); the only loader fills the pattern RAM ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md#firmware-update)) |
| I11 | Tools to start with | A µCOM-43 disassembler such as [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) (reported); [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) is a port-less skeleton ([I4](#I4)); [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) has a µCOM-43 emulator of the shared platform, and [bjornlustic/SuperOS-606](https://github.com/bjornlustic/SuperOS-606) one that runs this machine's program, as does the [Lemus ro-drums-606](https://github.com/lemus-dev/lemus/tree/main/machines/tr606) plug-in (reported) |
| I12 | Hazards | DIN SYNC pin 2 held high at power-on starts a loader that overwrites the patterns (code; inferred: that a fixture on pin 2 is what drives it); see [L1](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md#L1); one of two hidden memory walks overwrites all memory, but no panel switch reaches it ([L8](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md#L8), code) |
| I13 | How a custom build gets in | Replacing the CPU, as [SuperOS-606](https://github.com/bjornlustic/SuperOS-606) and [TR-6oh6](https://tubbutec.de/tr-6oh6/) do on this machine (reported); [djphazer/OS-303](https://github.com/djphazer/OS-303) and [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) do the same on sibling machines; see [U1](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md#U1) to [U5](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md#U5); undone by refitting the original chip (inferred) |

No unit is owned and nothing was sent to or measured on any device. The **TR-606 Service Notes** (Roland,
January 1982) document the µPD650C port map, the switch codes, the STATUS / SYNC inputs and the INSTRUMENT-DATA
(voice-slot) layout. The firmware behaviour is read from the ROM image; MAME's TR-606 driver is a port-less skeleton
(`MACHINE_NOT_WORKING | NO_SOUND`, no INPUT_PORTS, no I/O map), confirming only CPU/instruction execution. The image was also
run in a µCOM-43 model of the board wired from the service notes' schematic, which is how the panel, the memory map and the
hidden loader were followed; such facts are tagged **code**. Every fact here is tagged **documented**, **code**, **inferred**
or **reported**.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TR-606 has no MIDI.** The DIN SYNC socket, trigger outputs and pedal start restated instead, with where the program differs from the documents | [midi-documented.md](https://wiki.jamtronix.com/tr-606/midi-documented/index.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented: a **factory RAM loader on the sync/status lines**, an unreached chip-test-like tail, **triggers quantised to the ~1.8 ms interrupt**, and the battery-RAM data model the manual never states | [midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the port map **documented** by the TR-606 Service Notes (the CPU has no address bus), the interrupt, the internal RAM, the two external SRAMs | [hardware.md](https://wiki.jamtronix.com/tr-606/hardware/index.md) |
| S4 | Boot and firmware update | complete from the image: reset sequence, the loader's entry, no power-on keys, no update path (mask ROM) | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-606/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the battery-RAM map: patterns, tracks, the D.C. and D.S. bars, scale, last step and group | [file-formats.md](https://wiki.jamtronix.com/tr-606/file-formats/index.md) |
| S6 | Menu map | complete: every mode, button and held view, from the manual and the program; nothing seen on a unit | [menu-map.md](https://wiki.jamtronix.com/tr-606/menu-map/index.md) |

## Main findings

1. **No MIDI, no CV/gate, no cassette interface.** The program reads a handful of external lines — a tempo clock,
   START/STOP, and one more line — from the DIN SYNC socket; its only outputs are the LEDs, the voice triggers and
   a common analog trigger. There is no serial routine, no tape save/load routine and no CPU-generated DIN-sync-out
   routine in the ROM. (documented; code)
2. **A hidden factory RAM loader, the same mechanism as the TR-808.** At reset, if port line PB0 is held high (by a
   fixture on DIN SYNC pin 2; no panel key can do it), the CPU never enables its interrupt and instead
   writes the pattern RAM one nibble per PB0 strobe from the status lines, then rejoins normal flow at `$133` (the
   808 halts in a one-instruction loop instead). Write-only. Two more memory walks, reached only by lines no panel switch drives, sit beside it. (code; that Roland loaded the
   factory patterns this way is inferred by direct analogy to the 808)
3. **An unreached 49-byte tail** at `$7CF`–`$7FF`, byte-identical to the TR-808 image (and all but the first byte
   of the TB-303's), that reads like a chip test; nothing jumps to it. (code; purpose inferred)
4. **Triggers are quantised to the ~1.8 ms interrupt.** The step engine requests a hit (`SFB 2`) and busy-waits
   until the next interrupt emits the common-trigger pulse (port I bit 2), so every drum hit lands on the scan
   grid — unlike the 808, which pulses its common trigger from the main loop. A real 606/808 difference. (code)
5. **No user-reachable test/service/calibration mode, no power-on key combination, no remote-panel path.** Before
   the main loop the program reads only PB0. (code)
6. **The port map and switch codes are documented by the TR-606 Service Notes**, and match how the ROM drives each port.
   MODE is a 2-bit code: PATTERN PLAY 0, PATTERN WRITE 1, TRACK PLAY 2, TRACK WRITE 3. (documented; code)
7. **The battery-RAM map**: one step is 2 nibbles (7 voices plus a shared accent) in two halves of one µPD444C; the other
   holds 12 blocks of 64 track bars and the settings. Port E bits 0–3 = CH, OH, CY, HT and port F bits 0–3 = LT, SD, BD, AC
   (accent). (documented; code)
8. **Turning MODE while running acts at once**, unlike on the TR-808. Deleting or inserting a bar past a track's last bar shifts
   the following tracks too. See [menu-map.md](https://wiki.jamtronix.com/tr-606/menu-map/index.md). (code)

## Standing goals

| ID | Goal | TR-606 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the factory RAM loader (a fixture on PB0, DIN pin 2, at reset) and two memory walks beside it. **Absent** as a panel or power-on test mode; the unreached tail is NEC's, not reachable (code; inferred) |
| G2 | Remote panel: read the screen | **absent**: no MIDI/serial, no screen, and nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent**: the only externally drivable inputs are the sync/status lines and the write-only loader (a fixture on PB0) (code) |
| G4 | Anything else undocumented | yes: triggers quantised to the ~1.8 ms interrupt; port-A bit 1 is the TAP input and bit 2 (DIN pin 5) is wired but ignored by the sequencer (the 606 has no RESET line, unlike the 808); no tape or CPU DIN-sync-out routine in the ROM. See [midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md) (documented; code) |

## Sources

[sources.md](https://wiki.jamtronix.com/tr-606/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Compared with the TR-808 and the TB-303

The TR-606, TR-808 and TB-303 all run NEC µPD650C mask code (`-128`, `-085` and `-133`): a 2 KB program inside a
4-bit µCOM-43 CPU with no address bus, the RAM hung off the ports, a slot-dispatched panel/sync interrupt, the same
RAM strobe conventions, the same PB0 factory loader and the same unreached tail. The sibling analysis is
[../tr-808/](https://wiki.jamtronix.com/tr-808/index.md); the row-by-row firmware lineage across the three is
[../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md). The modern reinterpretation of
this instrument, the Cyclone Analogic TT-606, is at [../tt606/](https://wiki.jamtronix.com/tt606/index.md).

Where the 606 differs from the 808: it has 7 analogue voices instead of 16 sounds, no hand-clap/cowbell trigger
set, and it **raises its common trigger inside the interrupt** rather than from the main loop, tying every hit to
the ~1.8 ms grid.
