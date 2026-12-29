# Roland TB-303 Bass Line

The original Roland TB-303 Bass Line, a monophonic analogue bass synth and step sequencer. This is the
original, not the Behringer **TD-3** clone, which is its modern reinterpretation and has its own folder at
[`../td-3/`](https://wiki.jamtronix.com/td-3/index.md). The TB-303 **has no MIDI** — its external control surface is **CV/GATE** plus a rear
**SYNC jack** for transport and clock. It is here as the youngest of the three NEC µPD650C machines (the
[TR-808](https://wiki.jamtronix.com/tr-808/index.md), the TR-606 and this), read so the three programs can be compared, and because its firmware
carries the same hidden factory loader the others do.

The program was read **off line** from the mask-ROM image and **cross-checked in MAME 0.289**, a public emulator
whose TB-303 driver models part of the board; the chip complement, the CV D/A, the gate level, the clock and
interrupt periods, the SYNC-jack pinout and a step's stored contents are **documented** in the TB-303 Service
Notes. **No unit is owned and nothing was sent to any device.**

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (1981) |
| I2 | Model(s) covered | the stock TB-303 (CPU NEC µPD650C-133). Socket-replacement CPUs are listed for comparison only |
| I3 | Firmware studied | the **µPD650C-133** mask program, 2 KB, read in full. Addresses in this folder are byte addresses in that image; `sub_xxx` / `loc_xxx` is the routine at `$xxx`, and `RAM $nn` a cell of the CPU's internal 4-bit RAM |
| I4 | Units examined | **none**: the program was read off line and run in **MAME 0.289** (a public emulator whose TB-303 driver models part of the board) and in a model of the board built from the Service Notes. Nothing here was sent to or measured on a real TB-303 |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1981 (documented: [Roland](https://www.roland.com/global/promos/303day/)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | 2 KB mask ROM inside the µPD650C-133 CPU (reported, code: [H2](https://wiki.jamtronix.com/tb-303/hardware/index.md#H2)); there is no external program memory; patterns sit in battery-backed SRAM (code, inferred: [R5](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#R5)) |
| I10 | Update path | none: a mask ROM, with no loader for code and no recovery mode (code: [Firmware update](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#firmware-update)); changing the program means replacing the CPU |
| I11 | Tools to start with | a µCOM-43 disassembler such as [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) (reported: [R6](https://wiki.jamtronix.com/tb-303/sources/index.md#R6)); [MAME's TB-303 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp) runs the program, without tempo clock, gate or pattern read-back (reported: [R1](https://wiki.jamtronix.com/tb-303/sources/index.md#R1)); this read ran it in MAME 0.289 ([I4](#I4)) |
| I12 | Hazards | the service loader at reset overwrites every stored pattern (code: [R4](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#R4)); it needs SYNC pin 2 held high at power-on, which no panel key can do (code, documented: [Power-on keys and hidden modes](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#power-on-keys-and-hidden-modes)) |
| I13 | How a custom build gets in | a replacement board in the µPD650C socket, as [djphazer/OS-303](https://github.com/djphazer/OS-303) and [RE-CPU](https://github.com/sunflowr/recpu) are (reported: [U1](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md#U2)); undone by refitting the original CPU (inferred); the stock mask ROM can't be changed (code) |

Provenance tags are the repo's usual ones ([documented / code / inferred / reported](https://wiki.jamtronix.com/about/index.md#provenance)),
plus one form used throughout this folder: **emulated (MAME 0.289)** means the stock program was seen running in
MAME 0.289, whose [`roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp)
driver models the CPU, the SRAM decode, the key/LED matrix and the interrupt. Pattern memory never reads back in it, and it has
no tempo clock, pitch latch or gate; where a run needed the clock or the memory, a script supplied them. Facts first taken from
the driver are **reported (MAME)**; most are also **documented** in the Service Notes or read as **code**.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TB-303 has no MIDI.** Its CV/GATE interface and its transport (Run/Stop, Tap, clock) on the rear SYNC jack are restated instead | [midi-documented.md](https://wiki.jamtronix.com/tb-303/midi-documented/index.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented, from the firmware: a **line-gated service loader** at reset, the **LED map**, the **pattern and track memory map**, the **pitch-CV + GATE output**, the **tempo/step clock on a STATUS line**, and an unreached ROM tail | [midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete (from the Service Notes and MAME's driver, confirmed in code where noted): the CPU, the three uPD444C SRAMs and the 4556, the nine ports, the interrupt, the internal RAM | [hardware.md](https://wiki.jamtronix.com/tb-303/hardware/index.md) |
| S4 | Boot and firmware update | complete: the reset sequence, the service-loader entry, no user power-on keys, no update path (mask ROM) | [boot-and-firmware.md](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **the battery-RAM pattern/track store in full**: the address, the step and its flags, the rest and length markers, the track bars, the last-bar and repeat marks, the pitch work area | [file-formats.md](https://wiki.jamtronix.com/tb-303/file-formats/index.md) |
| S6 | Menu map | complete: every mode and button, stopped and running, from the manual, the program and the emulator; nothing seen on a unit | [menu-map.md](https://wiki.jamtronix.com/tb-303/menu-map/index.md) |

## Main findings

1. **No MIDI, no tape or cartridge port.** The external interfaces are **CV/GATE** (the pitch
   control voltage from an R-2R ladder D/A, R74–90, and the gate at +12 V) and the rear **SYNC jack**, which
   carries the transport/clock (Run/Stop, Tempo Clock, Tap); all nine CPU ports are accounted for by the key/LED
   matrix, the external RAM, the pitch-CV latch and the gate. Modern "303 over MIDI" exists only in clones and
   CPU-replacement boards, not the original. (documented; code; reported (MAME))
2. **A hidden line-gated service loader at reset.** With SYNC pin 2 (port B bit 0) high at power-on, the CPU enters a
   **write-only** loader (`$0AE`) that fills all pattern and track memory from the STATUS lines, one nibble per strobe, and
   after 4096 strobes goes on to normal operation. It needs a fixture: the unit ties that pin to ground and no panel key can
   raise it. The [TR-808](https://wiki.jamtronix.com/tr-808/index.md) and TR-606 have the same kind of loader. It **overwrites the stored patterns**. (code;
   documented (the line))
3. **The mode LEDs have a port of their own.** NORMAL, PITCH and TIME MODE (and the A# key) are driven from port C, which is
   also the SRAM data port; the other LEDs are a 4×4 matrix on ports G and H. (code; documented)
4. **The tempo/step clock enters on a port-A STATUS line, not an internal counter.** The only hardware clock is
   the ~1.8 ms scan interrupt, which does not count a tempo; the run engine spins on a STATUS flag the scan sets.
   The Service Notes document the rear SYNC jack that carries these signals (Run/Stop, Tempo Clock, Tap).
   (code; documented)
5. **A step is two nibbles in two planes** selected by port F bit 3 (A7): the note (0–12 = C to C', **15 a rest**) and the
   flags (bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE). 14 ends a short pattern, 13 in step 16 marks triplets. The whole map is in
   [file-formats.md](https://wiki.jamtronix.com/tb-303/file-formats/index.md). (code; documented step contents)
6. **The pitch-CV + GATE note output**: a **6-bit** pitch, bits 0–3 on port D and 4–5 on port F, latched into an R-2R ladder
   D/A, with the **GATE on port I bit 2** (ON = +12 V). **ACCENT** leaves on port E bit 0, latched with the pitch; **SLIDE**
   holds port I bit 1 high, which switches a capacitor into the CV path so that the pitch glides. (code; documented)
7. **An unreached ROM tail** (`$7D0`–`$7FF`), the µPD650C family's shared top-of-ROM block, inferred to be NEC's
   mask-ROM chip test rather than Roland code. (code; purpose inferred)

## Standing goals

| ID | Goal | TB-303 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the line-gated service loader (a fixture on SYNC pin 2 at power-on, write-only, ends by itself after 4096 strobes, overwrites the patterns). **Absent** as a panel or power-on self-test; the unreached tail is inferred to be NEC's chip test (code; inferred) |
| G2 | Remote panel: read the screen | **absent**: no MIDI or serial, no screen, and nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent** as such: the only externally drivable inputs are the SYNC-jack STATUS lines (Run/Stop, Tap and the clock) and, at reset, the write-only loader (code; documented) |
| G4 | Anything else undocumented | **yes**: the whole pattern and track memory map, the CPU lines for accent and slide, and the clock on a STATUS line (code; documented) |

## Sources

[sources.md](https://wiki.jamtronix.com/tb-303/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Compared with the TR-808 and TR-606

The TB-303 shares its CPU family, the port-addressed external SRAM (no address bus), the slot-dispatched scan
interrupt, the RAM strobe conventions and the reset service loader with the [TR-808](https://wiki.jamtronix.com/tr-808/index.md) and the TR-606;
its unreached ROM tail is byte-identical to theirs but for the first byte. Where it differs is that it is a
**monophonic pitch machine, not a drum machine**: the step engine drives a pitch-CV D/A and a gate instead of a
common trigger, and it carries per-step pitch, accent and slide rather than one accent level per step. The three
programs are compared in the µPD650C family page,
[compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md).
