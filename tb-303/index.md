# Roland TB-303 Bass Line

The original 1982 Roland TB-303 Bass Line, a monophonic analogue bass synth and step sequencer. This is the
original, not the Behringer **TD-3** clone, which is its modern reinterpretation and has its own folder at
[`../td-3/`](../td-3/). The TB-303 **has no MIDI** — its external control surface is **CV/GATE** plus a rear
**SYNC jack** for transport and clock. It is here as the youngest of the three NEC µPD650C machines (the
[TR-808](../tr-808/), the TR-606 and this), read so the three programs can be compared, and because its firmware
carries the same hidden factory loader the others do.

The program was read **off line** from the mask-ROM image and **cross-checked in MAME 0.289**, a public emulator
whose TB-303 driver models part of the board; the chip complement, the CV D/A, the gate level, the clock and
interrupt periods, the SYNC-jack pinout and a step's stored contents are **documented** in the TB-303 Service
Notes. **No unit is owned and nothing was sent to any device.**

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (1982) |
| I2 | Model(s) covered | the stock TB-303 (CPU NEC µPD650C-133). Socket-replacement CPUs are listed for comparison only |
| I3 | Firmware studied | the **µPD650C-133** mask program, 2 KB, read in full. Addresses in this folder are byte addresses in that image; `sub_xxx` / `loc_xxx` is the routine at `$xxx`, and `RAM $nn` a cell of the CPU's internal 4-bit RAM |
| I4 | Units examined | **none**: the program was read off line and run in **MAME 0.289** (a public emulator whose TB-303 driver models part of the board) and in a model of the board built from the Service Notes. Nothing here was sent to or measured on a real TB-303 |
| I5 | Findings as of | 17 Dec 2026 |

Provenance tags are the repo's usual ones ([documented / code / inferred / reported](../README.md#provenance)),
plus one form used throughout this folder: **emulated (MAME 0.289)** means the stock program was seen running in
MAME 0.289, whose [`roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp)
driver models the CPU, the SRAM decode, the key/LED matrix and the interrupt. Pattern memory never reads back in it, and it has
no tempo clock, pitch latch or gate; where a run needed the clock or the memory, a script supplied them. Facts first taken from
the driver are **reported (MAME)**; most are also **documented** in the Service Notes or read as **code**.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TB-303 has no MIDI.** Its CV/GATE interface and its transport (Run/Stop, Tap, clock) on the rear SYNC jack are restated instead | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented, from the firmware: a **key-gated service loader** at reset, the **LED map**, the **pattern and track memory map**, the **pitch-CV + GATE output**, the **tempo/step clock on a STATUS line**, and an unreached ROM tail | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | complete (from the Service Notes and MAME's driver, confirmed in code where noted): the CPU, the three uPD444C SRAMs and the 4556, the nine ports, the interrupt, the internal RAM | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | complete: the reset sequence, the service-loader entry, no user power-on keys, no update path (mask ROM) | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | **the battery-RAM pattern/track store in full**: the address, the step and its flags, the rest and length markers, the track bars, the last-bar and repeat marks, the pitch work area | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: every mode and button, stopped and running, from the manual, the program and the emulator; nothing seen on a unit | [menu-map.md](menu-map.md) |

## Main findings

1. **No MIDI, no tape or cartridge port.** The external interfaces are **CV/GATE** (the pitch
   control voltage from an R-2R ladder D/A, R74–90, and the gate at +12 V) and the rear **SYNC jack**, which
   carries the transport/clock (Run/Stop, Tempo Clock, Tap); all nine CPU ports are accounted for by the key/LED
   matrix, the external RAM, the pitch-CV latch and the gate. Modern "303 over MIDI" exists only in clones and
   CPU-replacement boards, not the original. (documented; code; reported (MAME))
2. **A hidden key-gated service loader at reset.** With SYNC pin 2 (port B bit 0) high at power-on, the CPU enters a
   **write-only** loader (`$0AE`) that fills all pattern and track memory from the STATUS lines, one nibble per strobe, and
   after 4096 strobes goes on to normal operation. It needs a fixture: the unit ties that pin to ground and no panel key can
   raise it. The [TR-808](../tr-808/) and TR-606 have the same kind of loader. It **overwrites the stored patterns**. (code;
   documented (the line))
3. **The mode LEDs have a port of their own.** NORMAL, PITCH and TIME MODE (and the A# key) are driven from port C, which is
   also the SRAM data port; the other LEDs are a 4×4 matrix on ports G and H. (code; documented)
4. **The tempo/step clock enters on a port-A STATUS line, not an internal counter.** The only hardware clock is
   the ~1.8 ms scan interrupt, which does not count a tempo; the run engine spins on a STATUS flag the scan sets.
   The Service Notes document the rear SYNC jack that carries these signals (Run/Stop, Tempo Clock, Tap).
   (code; documented)
5. **A step is two nibbles in two planes** selected by port F bit 3 (A7): the note (0–12 = C to C', **15 a rest**) and the
   flags (bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE). 14 ends a short pattern, 13 in step 16 marks triplets. The whole map is in
   [file-formats.md](file-formats.md). (code; documented step contents)
6. **The pitch-CV + GATE note output**: a **6-bit** pitch, bits 0–3 on port D and 4–5 on port F, latched into an R-2R ladder
   D/A, with the **GATE on port I bit 2** (ON = +12 V). **ACCENT** leaves on port E bit 0, latched with the pitch; **SLIDE**
   holds port I bit 1 high, which switches a capacitor into the CV path so that the pitch glides. (code; documented)
7. **An unreached ROM tail** (`$7D0`–`$7FF`), the µPD650C family's shared top-of-ROM block, inferred to be NEC's
   mask-ROM chip test rather than Roland code. (code; purpose inferred)

## Standing goals

| ID | Goal | TB-303 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the key-gated service loader (a fixture on SYNC pin 2 at power-on, write-only, ends by itself after 4096 strobes, overwrites the patterns). **Absent** as a panel or power-on self-test; the unreached tail is inferred to be NEC's chip test (code; inferred) |
| G2 | Remote panel: read the screen | **absent**: no MIDI or serial, no screen, and nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent** as such: the only externally drivable inputs are the SYNC-jack STATUS lines (Run/Stop, Tap and the clock) and, at reset, the write-only loader (code; documented) |
| G4 | Anything else undocumented | **yes**: the whole pattern and track memory map, the CPU lines for accent and slide, and the clock on a STATUS line (code; documented) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Compared with the TR-808 and TR-606

The TB-303 shares its CPU family, the port-addressed external SRAM (no address bus), the slot-dispatched scan
interrupt, the RAM strobe conventions and the reset service loader with the [TR-808](../tr-808/) and the TR-606;
its unreached ROM tail is byte-identical to theirs but for the first byte. Where it differs is that it is a
**monophonic pitch machine, not a drum machine**: the step engine drives a pitch-CV D/A and a gate instead of a
common trigger, and it carries per-step pitch, accent and slide rather than one accent level per step. The three
programs are compared in the µPD650C family page,
[compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md).


# Roland TB-303: documented MIDI implementation

**None: the TB-303 has no MIDI.** It predates MIDI (1982); the stock unit has no MIDI circuit and its program has
no serial routine. This file restates instead what the 303 does expose to the outside world — its **CV/GATE**
note output and the transport state its sequencer reads on the rear **SYNC jack** — and where the firmware adds to
the documented picture. "emulated (MAME 0.289)" is explained in the [README](README.md).

## Sources

The TB-303 owner's manual (note entry, the Pattern/Track modes, programming) and the TB-303 Service Notes (the
CV/GATE levels and the SYNC-jack pinout). The 303's circuit has also been analysed publicly, e.g.
[Robin Whittle's Devil Fish pages](http://www.firstpr.com.au/rwi/dfish/). Facts are paraphrased, not quoted.
Details in [sources.md](sources.md).

## Conventions

None: the TB-303 has no MIDI, so there are no header bytes, IDs or checksums. The conventions of its CV/GATE
interface instead:

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Interface | **CV/GATE** — a pitch control voltage and a gate, driven from the CPU through a D/A and a gate line. No connector carries note data as a protocol | documented; code |
| C2 | Gate | the **GATE** line (port I bit 2) is held high for the note's duration; **ON = +12 V** | documented; code |
| C3 | Pitch CV | a **6-bit** value (0–59, in semitones) latched to an **R-2R ladder D/A** (R74–90): bits 0–3 on port D, bits 4–5 on port F, strobed by port I bit 1 | documented; code |
| C4 | Accent / slide | **per-step flags with their own CPU lines**. **ACCENT** leaves on port E bit 0, latched together with the pitch. **SLIDE** holds port I bit 1 high, which switches a capacitor (C35, through IC12) into the CV path so that the pitch glides; the gate stays on between the two notes | documented; code |
| C5 | Sync | the rear **SYNC jack**, an input: pin 1 Run/Stop, pin 2 GND, pin 3 Tempo Clock, pin 4 Tap. There is **no tape and no MIDI** port | documented; code; reported (MAME) |

## Messages

None: the TB-303 has no MIDI. What takes their place is the CV, the gate and the transport state the sequencer
reads on its STATUS lines (the rear SYNC jack):

| ID | Signal | What it is | Tag |
|---|---|---|---|
| M1 | Pitch CV | the step's note plus octave and transpose, 6 bits, latched to the D/A | code |
| M2 | GATE | high while a note sounds (ON = +12 V); raised after the pitch latch and cleared at note-off | documented; code |
| M3 | Run/Stop | port A bit 0, SYNC pin 1: a level, high = run | documented; code; emulated (MAME 0.289) |
| M4 | Tap | port A bit 1, SYNC pin 4; acts on the rising edge | documented; code |
| M5 | Tempo / step clock | port A bit 3, SYNC pin 3; acts on the rising edge, 24 to a quarter note | documented; code |

## Where the unit differs from the documents

The owner's manual describes panel operation only. What the firmware adds, read from the code:

| ID | Item | What the program does | Tag |
|---|---|---|---|
| X1 | Note output | `sub_600` adds octave, note and transpose, puts bits 0–3 on port D and bits 4–5 on port F (`sub_624`), pulses the latch (port I bit 1), then raises the GATE (port I bit 2); `sub_004` clears the gate | code |
| X2 | Accent and slide | **per-step flags with their own CPU lines**. **ACCENT** leaves on port E bit 0, latched together with the pitch. **SLIDE** holds port I bit 1 high, which switches a capacitor (C35, through IC12) into the CV path so that the pitch glides; the gate stays on between the two notes | documented; code |
| X3 | Mode LEDs | the mode LEDs are RAM `$02`, sent out on port C: bit 3 NORMAL MODE, 2 PITCH MODE, 0 TIME MODE | code; documented |
| X4 | Tempo / step clock | enters on a port-A STATUS line (the SYNC jack's Tempo Clock pin) rather than from an internal counter (see [midi-undocumented.md](midi-undocumented.md)) | documented; code |


# Roland TB-303: undocumented MIDI

**There is no MIDI surface on a stock TB-303**: no MIDI circuit, no serial routine, and no other data port. What
this file records instead is everything the µPD650C-133 program does that no Roland document describes — the
hidden service loader, the LED map, the pattern and track memory, the pitch, gate, accent and slide outputs, the clock input,
and the unreached ROM tail.

Nothing here was tried on a real TB-303; "emulated (MAME 0.289)" means the stock program was seen running in
MAME 0.289 (see the [README](README.md)).

## Summary

- **No MIDI, no SysEx, no remote panel.** The only externally drivable inputs are the STATUS
  lines (Run/Stop, Tap and the tempo/step clock, carried on the rear SYNC jack) and, at reset only, port B bit 0.
  (code; documented)
- **A hidden key-gated service loader**: with port B bit 0 (SYNC pin 2) high at power-on, the CPU fills all pattern and track
  memory from the STATUS lines, one nibble per strobe, write-only. After 4096 strobes it ends by itself and the unit starts
  normally. It needs a fixture; no panel key can raise that line. The [TR-808](../tr-808/) and TR-606 programs have the same
  kind of loader. (code; documented (the line))
- **The LEDs' RAM cells**: `$0E`, `$0F`, `$0D`, `$0C` for the key rows, `$02` on port C for TIME, A#, PITCH and NORMAL. (code;
  documented)
- **A step is two nibbles in two planes** selected by port F bit 3 (A7): the note (0–12, 15 = rest) and the flags (DOWN, UP,
  ACCENT, SLIDE). (code; documented step contents)
- **Accent and slide have their own CPU lines**: port E bit 0 latched with the pitch, and port I bit 1 held high. (code;
  documented)
- **The tempo clock enters on port A bit 3** (SYNC pin 3), not an internal counter. (code; documented)
- **An unreached ROM tail** shared byte for byte with the TR-808/TR-606 but for its first byte, inferred to be
  NEC's chip test. (code; purpose inferred)

### Standing goals

| ID | Goal | Present? | Detail | Tag |
|---|---|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**; **absent** as a panel or power-on test mode | the service loader (L1–L6) and the unreached tail (K1–K2); before the main loop only port B bit 0 is read, with no column driven, and there is no RAM or LED self-test | code; emulated (MAME 0.289) |
| G2 | Remote panel: read the screen | **absent** | no MIDI or serial, no screen; nothing sends LED or memory state out | code |
| G3 | Remote panel: inject a key | **absent** as such | the only drivable inputs are the STATUS lines (the SYNC jack) and the write-only loader (a fixture on SYNC pin 2, port B bit 0) | code; documented |
| G4 | Anything else undocumented | **present** | the tables under Messages | code; documented |

## Messages

No MIDI messages: the TB-303 has no MIDI. The undocumented "messages" are the firmware's behaviour behind the
panel and on the external lines.

### The key-gated service loader (reset + port B bit 0)

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Entry | at reset, after the STATUS group is selected (port H = 15), the program tests port B bit 0 at `$0AB`. Low → `JMP $17F` (the normal loop); **high → the loader at `$0AE`**. By the Service Notes' diagram the line is SYNC pin 2, through 15K, with 22 ohms to ground | code; documented (the line) |
| L2 | Address | the loop (`$0AE`–`$0C9`) drives a 3-nibble external-RAM address from RAM `$03`/`$04`/`$05` onto ports D/E/F | code |
| L3 | Strobe | for each nibble, port B bit 0 goes high, then low | code |
| L4 | Data | it reads port A after the strobe falls, SYNC pins 1, 4, 5, 3 = bits 0–3, and writes the nibble to pattern memory | code; documented (the pins) |
| L5 | End | the address counts port D, then F, then E. After **4096 strobes** (the first 1024 select no chip, the other 3072 fill the whole memory) it goes on to the normal program at `$17F`. Write-only | code |
| L6 | What it is | a **factory-only loader** needing an external fixture: a panel key cannot raise port B bit 0 with the status gate open. The [TR-808](../tr-808/) and TR-606 have the same kind of loader. It **overwrites every pattern and track** | code; inferred |

### The unreached tail

| ID | Item | Detail | Tag |
|---|---|---|---|
| K1 | Where | `$7D0`–`$7FF`: no traced flow reaches it; it decodes as plausible code fragments | code; purpose inferred |
| K2 | Shared | the µPD650C family's shared top-of-ROM block, byte-identical to the TR-808/TR-606 tail **except the first byte** (`$7CF`: on the 303 = `48`/`RT`, on the 606/808 = `00`/`NOP`). Inferred to be **NEC's mask-ROM chip-test routine** in the silicon, not Roland code | code; inferred; see the family comparison |

### LEDs and entry modes

| ID | Item | Detail | Tag |
|---|---|---|---|
| D1 | Note keys | `sub_6BB` lights one of the 13 note-key LEDs, chosen by RAM `$1F` (0–12 = C to C') | code |
| D2 | LED rows | the interrupt sends RAM `$0E`, `$0F`, `$0D`, `$0C` to the four LED rows; port C carries RAM `$02`: bit 3 NORMAL, 2 PITCH, 1 A#, 0 TIME | code; documented |
| D4 | Entry modes | the foreground picks an entry mode on RAM `$04` (the H2-row port-A snapshot): bit 2 (Pitch Mode) → `loc_700`, bit 3 (Time Mode) → `loc_770` — the pitch-write and time-write handlers | code |

### The pitch-CV + GATE output

| ID | Item | Detail | Tag |
|---|---|---|---|
| O1 | Pitch build | `sub_600` adds the octave (flags bit 0 = down, bit 1 = up), the note (RAM `$0A`) and, when a transpose is on, RAM `$2F`: a 6-bit value, 0–59 | code |
| O2 | Latch | bits 0–3 on port D, 4–5 on port F, latched by a pulse on port I bit 1 into a six-bit latch (IC9) and the R-2R ladder | code; documented |
| O3 | Gate | it raises the **GATE on port I bit 2** (ON = +12 V); the note-off `sub_004` clears it | code; documented |
| O4 | Accent / slide | **per-step flags with their own CPU lines**. **ACCENT** leaves on port E bit 0, latched together with the pitch. **SLIDE** holds port I bit 1 high, which switches a capacitor (C35, through IC12) into the CV path so that the pitch glides; the gate stays on between the two notes | documented; code |

### The tempo/step clock on a STATUS line

The only hardware clock is the ~1.8 ms `$03C` interrupt, which does the scan and does **not** count a tempo. The
run engine advances by spinning (`TMB`) on a STATUS-group flag the scan sets, inside `DI`/`EI` critical sections
that protect the shared D/E/F/C/I ports. So the **tempo/step clock enters on a port-A STATUS line** (read with the
mux at 0), not from an internal counter. The Service Notes' diagram gives the lines: SYNC pin 1 Run/Stop → port A bit 0, pin 4
Tap → bit 1, pin 5 → bit 2 (the program never tests it), pin 3 Tempo Clock → bit 3. The program acts on the rising edge of the
clock and of Tap, and reads Run/Stop as a level. (code; documented)

## How it was found

- The 2 KB image was disassembled with a µCOM-43 toolchain ported from
  [MAME's µCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (there is no Ghidra
  processor module for the family).
- The flow was followed from reset (`$000`), the interrupt (`$03C`) and the main loop (`$17F`); every
  port access was listed, which is how the complete set of inputs (the STATUS lines, port B bit 0 at reset, the
  key matrix) and outputs (the SRAM strobes, the pitch-CV latch, the gate, the LED matrix) was established.
- The program was then run in **MAME 0.289** ([`roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp)).
  The driver models the CPU, the matrix and the interrupt, but pattern memory never reads back there, and the tempo clock, the
  pitch latch and the gate are not modelled; a script and a separate model of the board, built from the Service Notes' diagram,
  supplied what the driver lacks.
- The TB-303 Service Notes supplied the chip complement, the CV D/A and gate levels, the clock and interrupt
  periods, the SYNC-jack pinout and the step's stored contents (Pitch, Value, Accent, Slide), which match the
  firmware read.
- The die/firmware reverse-engineering in [furrtek/GB303](https://github.com/furrtek/GB303) and the
  µPD650C-socket replacement firmware [djphazer/OS-303](https://github.com/djphazer/OS-303) model the same CPU
  and corroborate the port and matrix map.

## Open questions

Each needs further work or a real TB-303.

| ID | Question | What would settle it |
|---|---|---|
| Q4 | What fixture Roland used with the service loader, and what it loaded | factory documents |
| Q6 | Whether the `$7D0`–`$7FF` tail is NEC's chip test or 303-specific data | compare further family images (the comparison page) |


# Roland TB-303: hardware

The hardware model is taken from the TB-303 Service Notes and from MAME 0.289's TB-303 driver ([`roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp)), and checked
against the ROM where noted ([sources.md](sources.md)). The driver models the CPU, the key and LED matrix, the RAM decode and
the interrupt; in 0.289 pattern memory never reads back, and the tempo clock, the pitch latch, the gate, four panel LEDs and
the battery LED are not modelled. "emulated (MAME 0.289)" is explained in the [README](README.md). The CPU has **no
external address bus**: the SRAM and the panel both hang off the nine ports, so the "address" of everything is a set of port
lines.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | **IC8**, NEC **µPD650C-133**: a 4-bit µCOM-43-class microcontroller with 2 KB of internal mask ROM, internal 4-bit RAM and nine ports A–I; no external address bus | documented; reported (MAME); code (the program runs as µCOM-43) |
| H2 | Program memory | 2 KB mask ROM inside the CPU (image `d650c-133.ic8`, 2048 bytes); no external program memory | reported (MAME); code |
| H3 | CPU clock | an LC oscillator (a TI S74230 device): **2.2 µs per clock** (MAME runs it at 454545 Hz) | documented; reported (MAME) |
| H4 | Scan / tempo interrupt | an external interrupt clock of **1.8 ms** (MAME's `irq_clock`, 1800 µs, 10 % duty): the scan tick | documented; reported (MAME) |
| H5 | Pattern / track memory | **three** NEC **µPD444C** 1024×4 static CMOS SRAMs (IC5, IC3, IC4) = **3072 nibbles**, battery-backed | documented; reported (MAME); code |
| H6 | Sound engine | a monophonic analogue bass voice (oscillator, 24 dB ladder filter, envelope), with accent and slide. The program drives a **pitch-CV D/A and a gate**; the voice itself is analogue and not in the program | documented; code (the program's outputs) |
| H7 | I/O | **CV/GATE** out: the pitch control voltage from an **R-2R ladder D/A** (R74–90) and the **GATE** (ON = +12 V). **No MIDI, no tape or cartridge port** | documented; code (no such routine); reported (MAME) |
| H8 | Rear SYNC jack | a DIN **sync input** carrying the transport as the sequencer's STATUS lines: pin 1 **RUN/STOP** (PA0), pin 2 **GND**, pin 3 **TEMPO CLOCK** (PA3), pin 4 **TAP** (PA1). Pin 5 is wired to PA2, which the program never tests. The same connector as the TR-606's. No MIDI | documented; code (the STATUS lines) |

## Chips

| ID | Ref | Part | Role | Ports | Tag |
|---|---|---|---|---|---|
| C1 | IC8 | NEC µPD650C-133 | the CPU: panel scan, LEDs, pattern and track memory, pitch CV and gate | — | documented; reported (MAME); code |
| C2 | IC3–IC5 | µPD444C, 1024×4 static CMOS, three of them | pattern and track memory, battery-backed | data PC; address PD, PF, PE0–1; select PE2–3 | documented; reported (MAME); code |
| C3 | IC2 | 4556 decoder | decodes port-E bits 2,3 to one SRAM chip-enable: 0 = none, 1 = IC5, 2 = IC3, 3 = IC4 | PE2–3 | documented; reported (MAME) |
| C4 | — | LC oscillator (TI S74230) | the CPU clock | — | reported (MAME) |

## Memory map

The ports are the whole memory and I/O map. The bit order and uses are read from the code; the chip select and
the interrupt period come from MAME's driver and the Service Notes.

### Ports

| ID | Port | Dir | Use | Tag |
|---|---|---|---|---|
| P1 | A | in | multiplexed key/switch inputs; with H = 15, the **STATUS group**: PA0 run/stop, PA1 TAP, PA2 SYNC pin 5 (unused), PA3 tempo clock | documented; code |
| P2 | B | in | multiplexed key inputs; with H = 15, **bit 0** is SYNC pin 2, normally ground: the reset service-loader line | documented; code |
| P3 | C | i/o | external SRAM data nibble; between accesses, four LEDs: bit 0 TIME MODE, 1 A#, 2 PITCH MODE, 3 NORMAL MODE | documented; code |
| P4 | D | out | SRAM A0–A3, **and** pitch bits 0–3 (latched by port I bit 1) | documented; code |
| P5 | E | out | SRAM A8/A9 (bits 0, 1) and the chip select (bits 2, 3 → 4556); bit 0 is also the **ACCENT** line, latched with the pitch | documented; code |
| P6 | F | out | SRAM A4–A7 (bit 3 / A7 selects the note or the flag plane), **and** pitch bits 4–5 on bits 0–1 | documented; code |
| P7 | G | out | the 4×4 LED-matrix rows (driven from RAM `$0C`–`$0F`) | code; reported (MAME) |
| P8 | H | out | the input/LED **mux select, active-low** (MAME inverts it); H = 15 selects the port-A STATUS group | code; reported (MAME) |
| P9 | I | out | **bit 0** SRAM write (high = write, inverted by a transistor to /WE), **bit 1** the pitch and accent latch; held high it is also **SLIDE** on, **bit 2** the **GATE** | documented; code |

### Panel and matrix

The keyboard enters notes as the chromatic keys **C C# D D# E F F# G G# A# B**; the black keys double as DEL/INS
and the numeric/step legends (1–8, 9/Step, 0/3n, 100/A, 200/B). The controls are a **Mode** rotary (Pattern Play /
Pattern Write / Track Play / Track Write), a **Track / Pattern-Group** rotary (tracks 1–7, groups I–IV), and the
**Function, Pitch Mode, Time Mode, Pattern Clear, DEL, INS, Back, Run/Stop** and **Tap** keys (documented). The
scan matrix, from MAME's input ports cross-checked to the scan row each key is read on:

| ID | Scan row (port H low) | port A (switches) | port B (keys) | Tag |
|---|---|---|---|---|
| K1 | H0 | Mode rotary (2 bits), DEL/C#, INS/D# | 1/C, 2/D, 3/E, 4/F | reported (MAME); code |
| K2 | H1 | Track / Pattern-Group (3 bits) | 5/G, 6/A, 7/B, 8/C | reported (MAME); code |
| K3 | H2 | Pattern Clear, Function, Pitch Mode, Time Mode | 9/Step, 0/3n, 100/A, 200/B | reported (MAME); code |
| K4 | H3 | — | F#, G#, A#, Back | reported (MAME); code |
| K5 | mux 0 (H = 15) | STATUS group: PA0 run/stop, PA1 TAP, PA2 SYNC pin 5 (unused), PA3 tempo clock | — | code; reported (MAME) |

### CPU internal RAM

| ID | Cells | Use | Tag |
|---|---|---|---|
| N1 | `$00`, `$01`, `$03`–`$06`, `$09` | the scanned key/switch snapshot, one group per scan row | code |
| N2 | `$04` | the H2-row port-A snapshot (Pattern Clear / Function / Pitch Mode / Time Mode): the run-engine select | code |
| N3 | `$07` | the upper part of the 6-bit pitch (bits 4–5); the lower four bits go straight to port D | code |
| N4 | `$0A` / `$0B` | the note / the step's flags: bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE | code |
| N5 | `$0E`, `$0F`, `$0D`, `$0C`, `$02` | **the LEDs**: the four matrix rows (keys 1–4; 5–8; DOWN, UP, ACCENT, SLIDE; C#, D#, F#, G#) and, on port C, TIME MODE, A#, PITCH MODE, NORMAL MODE | code |
| N6 | `$10` / `$11` / `$12` | the bar number's decimal digits: hundreds, tens, units | code |
| N7 | `$13`, `$14`, `$15` | the current track bar: bar >> 4, bar & 15, track | code |
| N8 | `$1B` | the last STATUS reading: bit 0 run/stop, 1 TAP, 3 clock; rising edges of TAP and clock set CPU flags | code |
| N9 | `$1C` | the scan-slot counter (init 15), the interrupt's `JPA` index | code |
| N10 | `$1F` | the note key whose LED is to be lit, 0–12 (C to C'); also the bar's transpose | code |
| N11 | `$25`, `$2C`, `$2D` | the **PLAY** pointer into pattern SRAM (port E, A0–3, A4–7) | code |
| N12 | `$2C`–`$2F` ↔ `$3C`–`$3F` | the shadow-pointer swap that saves the read cursor around edits | code |
| N13 | `$2F` | the transpose, added to every note while it is switched on | code |
| N14 | `$35` / `$36` | metronome and LED-flash phase: `$36` counts clocks 0–5, `$35` counts sixteenths 0–7 | code |

### Interrupt

Every ~1.8 ms the external interrupt (`$03C`–`$095`) does the panel scan: it saves context (`XHR`/`XLS`/`XAZ`),
drives the mux on port H, reads the STATUS group on port A and edge-detects two bits into F flags, then runs
**one of four matrix rows per tick** by `JPA` on RAM `$1C` — the row's LED on port G, the keys read on ports A/B
into RAM `$00`–`$06`,`$09` — and returns `EI; RT` at `$095`. The boot-to-scan settle and the per-tick scan were
watched in a MAME run (the machine lands in the `$04E`/`$050` scan page and the RAM cells tick as expected).
(code; emulated (MAME 0.289))

## Sources

MAME's TB-303 driver (the port map, the three uPD444C + 4556, the 4×4 matrix, the interrupt and the ROM hashes), the TB-303
Service Notes (the schematic's port, SYNC, accent and slide lines, the chip list including IC8/IC2, the R-2R CV D/A, the
+12 V gate, the 2.2 µs clock and 1.8 ms interrupt, and the SYNC-jack pinout), NEC's µCOM-43 data for the CPU, and
the owner's manual for the panel. No board was examined. See [sources.md](sources.md).


# Roland TB-303: boot and firmware

"emulated (MAME 0.289)" is explained in the [README](README.md). Addresses are byte addresses in the
µPD650C-133 image.

## Firmware images

The program is a **mask ROM inside the CPU** (NEC µPD650C, mask code 133): 2 KB of µCOM-43 code, with no external
program memory and no way to change it short of replacing the chip.

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | µPD650C-**133** — the only 303 mask code known; no other OS revision is documented | reported (MAME) |
| V2 | Image | 2048 bytes. MAME's ROM set lists it as `d650c-133.ic8` (CRC32 `268a8d8b`, SHA-1 `7a4236b2bc9a5cd4c80c63ca1a193e03becfcb4c`), in [MAME's TB-303 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp). The copy read here matches those hashes | reported (MAME); hashes in [sources.md](sources.md) |
| V3 | Siblings | the same family: TR-808 = µPD650C-085, TR-606 = µPD650C-128. The 303's unreached ROM tail is byte-identical to theirs but for the first byte (see the family comparison) | code; reported (MAME) |
| V4 | Header / version string | none: the image is the µCOM-43 program from `$000`, with no header, checksum or version text | code |

Beyond the code the program reaches sits an unreached block at `$7D0`–`$7FF` (the family's shared top-of-ROM
block, see [midi-undocumented.md](midi-undocumented.md) K1–K2).

## Boot sequence

### Reset

From `$000`, read from the code and watched in MAME:

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Clear RAM | zero-fill internal RAM `$00`–`$1F` (the `$09A` loop, over both data-pointer banks) | code |
| R2 | Display/edit init | call `sub_426`, which clears RAM `$10`–`$14` and sets RAM `$12` = 1 | code |
| R3 | Scan seed | seed the scan-slot counter RAM `$1C` = 15; drive port H = 15, so the STATUS group is selected on port A | code |
| R4 | **Service-loader test** | test **port B bit 0** at `$0AB`: **low → `JMP $17F`** (the normal main loop); **held high → fall into the service loader at `$0AE`** ([midi-undocumented.md](midi-undocumented.md) L1–L6) | code |
| R5 | Patterns persist | the reset does **not** wipe the external SRAM — the uPD444C memory is battery-backed, so patterns survive power-off | code; inferred |
| R6 | No RAM / LED test | boot reads only port B bit 0 before the main loop; there is no RAM test and no diagnostic LED pattern | code |

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only port B bit 0, with no panel column
driven, so no key held at power-on is seen, and there is no alternate key-combo boot, RAM test or LED self-test
(`$0AB`–`$0C9`; emulated (MAME 0.289), boot coverage). The one hidden path at reset is the **service loader**, entered
only if port B bit 0 is high at power-on. By the Service Notes' diagram that line is SYNC pin 2, which the unit itself ties to
ground through 22 ohms, so it takes a fixture on the SYNC jack; no panel key can raise it
([midi-undocumented.md](midi-undocumented.md) L1–L6). The unreached tail (`$7D0`–`$7FF`) has no entry at all.

### Modes and LEDs

There is no stored mode: the program reads the MODE knob and the keys as it goes. From the stopped loop, PITCH MODE (RAM `$04`
bit 2) enters `loc_700` and TIME MODE (bit 3) enters `loc_770`, the pitch-write and time-write handlers. The mode LEDs are RAM
`$02`, sent out on port C: bit 3 NORMAL MODE, 2 PITCH MODE, 0 TIME MODE (bit 1 is the A# key). `sub_6BB` lights one of the 13
note-key LEDs, chosen by RAM `$1F` (0–12 = C to C'). (code; documented)

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode.
The only loader in the image fills pattern RAM, not the program (the service loader, which is write-only and
does not run code off the external RAM). Changing the program means replacing the CPU.

Boards that drop into the µPD650C socket, for comparison only (none examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware for a µPD650C-socket board; its `pins.h` models the same scan matrix and corroborates the port map | reported ([djphazer/OS-303](https://github.com/djphazer/OS-303)) |
| U2 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that runs an emulator of the original program, uploaded as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | What fixture Roland used with the service loader, and what it loaded | factory documents |
| Q2 | Is the `$7D0`–`$7FF` tail NEC's mask-ROM chip test, as the shared bytes suggest? | compare further µPD650 / µPD553 images for the same bytes (the family comparison) |
| Q3 | Was there ever a second 303 mask code? | a dump from another production run |


# Roland TB-303: file and filesystem formats

The TB-303 has no MIDI, no removable media and no data port, so its stored data never travels anywhere: its
"file format" is the layout of its **battery-backed pattern/track memory**, as the program reads and writes it.
The firmware image is in [boot-and-firmware.md](boot-and-firmware.md). "emulated (MAME 0.289)" is explained in the
[README](README.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: **three** µPD444C 1024×4 static CMOS SRAMs = **3072 nibbles**, battery-backed | the patterns and the track/pattern-group chains | the panel only; at the factory, the hidden service loader ([midi-undocumented.md](midi-undocumented.md) L1–L6) | documented; reported (MAME); code |
| S2 | tape, cartridge, MIDI, any data port | **none** | — | code (no such routine); reported (MAME) |

The SRAMs sit on the CPU's ports, not on a bus: an address is a chip number (port E bits 2,3 → the 4556) plus
A9–A0, and each cell is one nibble ([hardware.md](hardware.md)). The reset does not clear this memory, so patterns
persist across power-off.

## Formats

Read from the code (`sub_010`, `sub_00C`, `$400`, `sub_676`, `sub_689`, `$473`–`$4A0`); the address
decode agrees with the Service Notes' diagram. There is no filesystem: the pointers address a flat 3072-nibble space.

### The address

The 3072 nibbles form a 12-bit space:

```
address = chip<<10 | PE.b1<<9 | PE.b0<<8 | PF<<4 | PD
```

with chip = 0 for IC5, 1 for IC3, 2 for IC4 (port E bits 2–3 hold 1, 2, 3; 0 selects none), i.e. PD = A0–A3, PF = A4–A7, port E bits 0/1 = A8/A9, and port E bits 2/3 → the 4556 → one of IC5/IC3/IC4. The
address is **never held in latches** between accesses: the ROM re-drives D/F/E from internal-RAM pointers before
every access. (code; documented)

| ID | Item | Detail | Tag |
|---|---|---|---|
| A1 | PLAY pointer | RAM `$2C` = step (A0–3), `$2D` = pattern (A4–6) with bit 3 = section B (A8), `$25` = group (port E): the running read cursor | code |
| A2 | Track-bar pointer | RAM `$14` = bar & 15 (A0–3), `$15` = track (A4–6), `$13` = bar >> 4 (port E) | code |
| A3 | Read | `sub_010`: output the address (`OP 0`), then input the nibble on port C (`IP`) | code |
| A4 | Write | `sub_00C` (output the data to port C) + `$400` (the /WE pulse on port I bit 0, then clear the port E chip-select) | code |

### Where things are

| ID | What | Address | Tag |
|---|---|---|---|
| A5 | Pattern step (IC3: groups I–II, IC4: III–IV) | `0x400 + group × 0x200 + section B × 0x100 + pattern × 16 + step`, all counted from 0; the flags at + `0x80` | code |
| A6 | Track bar (IC5) | bar >> 4 in A8–A9, track in A4–A6, bar & 15 in A0–A3: bits 0–2 the pattern, bit 3 section B; the transpose, 0–12, at + `0x80` | code |
| A7 | Last bar, repeat point (IC5) | low nibble at `0x370 + track`, `0x378 + track`; high nibble at + `0x80`; bars counted from 0 | code |
| A8 | Pitch work area (IC5) | 48 notes, filled downwards: `0x27F`–`0x270`, `0x17F`–`0x170`, `0x07F`–`0x070`; flags at + `0x80` | code |

### The step

| ID | Item | Detail | Tag |
|---|---|---|---|
| T1 | Two planes | a step is **two nibbles at one low address**, in two planes selected by **port F bit 3 (A7)**. `sub_676` reads the A7 = 1 nibble into W and the A7 = 0 nibble into ACC | code |
| T2 | Rest marker | a value of **15 (`F`)** marks a **rest / empty step** | code |
| T3 | The two planes | the **A7 = 0** plane is the note, 0–12 = C to C' (15 = rest; 13 and 14 are markers, L3); the **A7 = 1** plane is the flags: bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE | code |
| T4 | Note vs rest | the step reader signals note-vs-rest to its caller by a **return-and-skip**: `RTS` skips the caller's rest branch when a real note is present | code |
| T5 | Stored contents | the Service Notes name a step's contents as **Pitch, Value** (gate/time), **Accent** and **Slide**, which matches the two planes | documented; code |

### Step advance and length

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Advance | `sub_689`: increment RAM `$2C` (the step), carry into RAM `$2D` (the block/pattern) | code |
| L2 | Shadow swap | a shadow-pointer swap (RAM `$2C`–`$2F` ↔ `$3C`–`$3F`) saves the read cursor around edits | code |
| L3 | Markers | **14** in the step after the last one ends a pattern shorter than 16 steps. **13** in step 16 marks a pattern in triplets (8 clocks a step instead of 6) and ends one of 15 steps | code |
| L4 | Timing phase | RAM `$36` counts clocks 0–5 and `$35` sixteenths 0–7, for the metronome and the flashing LEDs; a pattern's length is its marker (L3), a track's is its last-bar mark (A7) | code |

### Key internal-RAM cells

The internal-RAM cells that back the store are listed in [hardware.md](hardware.md) (N1–N14): the key/switch snapshot, the
pitch, note and flag cells, the LED rows, the STATUS reading (`$1B`), the scan-slot counter (`$1C`), the bar number's digits,
and the pattern and track pointers.


# Roland TB-303: menu map

The original TB-303 (1982) has no screen and no menus. The **MODE knob** picks PATTERN or TRACK, PLAY or WRITE;
RUN/STOP runs or stops it. PATTERN WRITE has two entry modes of its own, **PITCH MODE** and **TIME MODE**, and the
normal state between them, NORMAL MODE. MODE is read all the time, also while running, so a turn in mid-play can put
you where the same button means something else. The traps: CLEAR while running rests out the playing pattern
(M30) or cuts the track short (M47), TAP in TRACK WRITE writes a bar (M46), and deleting a bar past the end disturbs
the tracks after it (H5).

From [Roland's owner's manual](https://static.roland.com/assets/media/pdf/TB-303_OM.pdf), the Service Notes and the
CPU's program. No unit was examined. **emulated (MAME 0.289)** marks what the stock program did when run in MAME 0.289
and in a second model of the board, which agreed except where a row says the result depends on timing. MAME's TB-303 driver has no tempo clock and, going by the Service
Notes' diagram, has the memory's write line the wrong way round, so a script supplied the clock and the pattern memory,
and read the four LEDs that the driver leaves out. The other tags are the [usual ones](../README.md#provenance). The
sound controls (TUNING to ACCENT, WAVEFORM) and VOLUME don't change the state and are left out. The
[TD-3](../td-3/menu-map.md) has nearly the same panel but not the same behaviour. The format is explained in [the
template](../TEMPLATE/menu-map.md).

## Panel

There is no MIDI. Three things can be worked through the SYNC socket; a plug in it **disconnects RUN/STOP and TEMPO**
on the panel, not TAP. Buttons with several printed names are called by the one in the first column.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | from the top: TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE | none | documented |
| C2 | TRACK / PATT. GROUP | seven positions: track 1–7, or pattern group I (1, 2), II (3, 4), III (5, 6), IV (7) | none | documented |
| C3 | RUN/STOP | runs and stops. Its LED also warns of weak batteries, by flashing | SYNC pin 1: high = run, low = stop | documented |
| C4 | TEMPO | speed; no effect on the state | SYNC pin 3, the clock | documented |
| C5 | FUNCTION | BAR: back to NORMAL MODE; held: step count and triplets (PATTERN WRITE) or the bar number (TRACK) | none | documented |
| C6 | PITCH MODE | PATTERN WRITE, stopped: note entry. Elsewhere, held: transpose | none | documented |
| C7 | TIME MODE | PATTERN WRITE, stopped: entry of notes, ties and rests | none | documented |
| C8 | 1–8 | patterns 1–8, digits, or the notes C D E F G A B C | none | documented |
| C9 | DEL, INS and the other black keys | C#, D#, F#, G#, A#; DEL and INS with FUNCTION held | none | documented |
| C10 | DOWN | TRANSPOSE DOWN, note (●), STEP, digit 9 | none | documented |
| C11 | UP | TRANSPOSE UP, tie (○), triplet, digit 0 | none | documented |
| C12 | ACCENT | accent, rest (–), pattern section A, 100 | none | documented |
| C13 | SLIDE | slide, pattern section B, 200 | none | documented |
| C14 | CLEAR | PATTERN CLEAR, BAR RESET, D.C.: erases, returns to bar 1, starts tapped timing, or marks the last bar | none | documented |
| C15 | BACK | one note back; marks a track's repeat point (the segno sign) | none | documented |
| C16 | TAP | WRITE/NEXT, D.S.: next note or step, writes a track bar, taps timing, jumps to the repeat point | SYNC pin 4 | documented |

### What each button does in each mode

"—" = nothing. "Running" is after a start in that mode; for a turn of MODE in mid-play see M14–M22.

| ID | Button | PATTERN PLAY | PATTERN WRITE, stopped | PATTERN WRITE, running | PITCH MODE | TIME MODE | TRACK PLAY | TRACK WRITE | Tag |
|---|---|---|---|---|---|---|---|---|---|
| C20 | RUN/STOP | starts, stops | starts | stops | LED only; plays once you leave | LED only; plays once you leave | starts, stops | starts, stops | documented; code; emulated (MAME 0.289: entry modes) |
| C21 | 1–8 | choose; running: the next pattern | choose | — | note | — | — | stopped: —; running: pattern for this bar | documented; code; emulated (MAME 0.289: —) |
| C22 | two of 1–4, or of 5–8 | a run of patterns | a run, **edited as one** (H8) | — | note | — | — | running: a run for the bars from here | documented; code; emulated (MAME 0.289: PATTERN WRITE, —) |
| C23 | ACCENT, SLIDE | section A, B | section A, B | — | with TAP held: accent, slide | ACCENT: rest; SLIDE: — | — | running: section A, B | documented; code; emulated (MAME 0.289: —) |
| C24 | DOWN, UP | — | — | — | held: octave down, up | note, tie | — | — | documented; code; emulated (MAME 0.289: —) |
| C25 | CLEAR | — | with 1–8: **erases** | **rests out the pattern** | leaves; with 1–8 also **erases** (H1) | leaves; with 1–8 also **erases** (H1) | stopped: bar 1; running: — | stopped: bar 1; running: **last bar here** | documented; code; emulated (MAME 0.289: entry modes, —) |
| C26 | PITCH MODE | held: transpose | → `write.pitch` | — | back to the first note | → `write.pitch` | held: shows the transpose | stopped: shows; running: sets the transpose | documented; code; emulated (MAME 0.289: —, TRACK PLAY) |
| C27 | TIME MODE | — | → `write.time` | — | → `write.time` | back to step 1 | — | — | documented; code; emulated (MAME 0.289: —, from the entry modes) |
| C28 | FUNCTION | — | held: C29, C30 | — | leaves | leaves | held: bar number | held: bar number | documented; code; emulated (MAME 0.289: —) |
| C29 | FUNCTION+DOWN, FUNCTION+UP | — | step count, triplets | — | leaves, then **step count, triplets** (H2) | leaves, then **step count, triplets** (H2) | stopped: digits 9, 0 | stopped: digits 9, 0 | documented; code; emulated (MAME 0.289: —, entry modes) |
| C30 | FUNCTION+CLEAR | — | —, but with 1–8 **erases the current pattern**, not the one pressed | — | leaves | leaves | stopped: shows the last bar | stopped: shows the last bar; running: **sets it** | documented (stopped, TRACK); code; emulated (MAME 0.289) |
| C31 | BACK, FUNCTION+BACK | — | — | — | BACK: one note back | — | stopped, with FUNCTION: shows the repeat point | the same; running: **sets it**, with or without FUNCTION | documented; code; emulated (MAME 0.289: with FUNCTION, running; —) |
| C32 | FUNCTION+DEL, FUNCTION+INS | — | — | — | leaves | leaves | — | stopped: delete, insert a bar; running: — | documented; code; emulated (MAME 0.289: —) |
| C33 | TAP | stopped: tuning note; running: kept for after STOP | — | — until CLEAR, then writes notes | next note | next step | stopped: next bar; running: D.S. | stopped: next bar, **nothing written**; running: **writes the bar** and moves on | documented; code; emulated (MAME 0.289: stopped in TRACK, —) |
| C34 | TRACK / PATT. GROUP | the group; running: when the pattern ends | the group | at STOP | once you leave | once you leave | the track, **same bar number**; running: after the last bar | the same; running: at STOP | documented; code; emulated (MAME 0.289: running, entry modes, bar number) |

While running, hold CLEAR and BACK in TRACK WRITE for a whole step (a sixteenth, 125 ms at 120 BPM): they are looked at
only once a step, and a quick press is missed [code; board model only]. The other buttons take a quick press.

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    stopped_pattern_play --> stopped_pattern_write: MODE
    stopped_pattern_play --> stopped_track_play: MODE
    stopped_track_play --> stopped_track_write: MODE
    stopped --> running: RUN/STOP
    running --> stopped: RUN/STOP
    stopped_pattern_write --> write_pitch: PITCH MODE
    stopped_pattern_write --> write_time: TIME MODE
    write_pitch --> write_time: TIME MODE
    write_time --> stopped_pattern_write: last step, or FUNCTION
    write_pitch --> stopped_pattern_write: FUNCTION
    running_pattern_write --> running_tap_write: CLEAR
    running_tap_write --> running_pattern_write: one bar with a TAP in it
    running_pattern_play --> running_track_write: MODE, at once
    running_track_play --> running_track_write: MODE, at once
```

Held buttons (`held.*`) are in the tables.

## States

The NORMAL MODE LED is lit except in `write.*` and `held.*`. "Flashes" is in time with the clock: with no clock (a plug
in SYNC and nothing sent) the LED stands still, lit or dark.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | the chosen pattern's LED (1–8) flashes, ACCENT (A) or SLIDE (B) is lit, RUN is dark. In a run of patterns the first flashes and the others are lit. After power-on: 1 and A | (home) | group, pattern, section, a run of patterns | documented; code; emulated (MAME 0.289: 1 and A) |
| S2 | `stopped.pattern-write` | as `stopped.pattern-play`; only the MODE knob tells them apart | MODE=PATTERN WRITE | which pattern is written; erasing; step count, triplets | documented; code; emulated (MAME 0.289) |
| S3 | `stopped.track-play` | the pattern of the track's current bar flashes, with its A or B | MODE=TRACK PLAY | track; the bar to start from | documented; code; emulated (MAME 0.289) |
| S4 | `stopped.track-write` | as `stopped.track-play`; only the MODE knob tells them apart. **1–8 do nothing while stopped** | MODE=TRACK WRITE | track; bar; delete or insert a bar | documented; code; emulated (MAME 0.289: 1–8) |
| S5 | `running.pattern-play` | RUN lit; the playing pattern flashes; the others of a run are lit | RUN/STOP | the next pattern or run; transpose | documented |
| S6 | `running.pattern-write` | as `running.pattern-play`, but **buttons other than CLEAR and RUN/STOP do nothing** | MODE=PATTERN WRITE, RUN/STOP | nothing until CLEAR; a TAP is remembered (H6) | documented; code; emulated (MAME 0.289: other buttons) |
| S7 | `running.track-play` | RUN lit; the bar's pattern flashes and changes as the track goes on | MODE=TRACK PLAY, RUN/STOP | the next track; a jump to the repeat point | documented |
| S8 | `running.track-write` | RUN lit; the bar's pattern flashes. **The track stays on one bar**, repeating its pattern, until TAP | MODE=TRACK WRITE, RUN/STOP | pattern and transpose for this bar; the last bar; the repeat point | documented |
| S9 | `running.tap-write` | LEDs as `running.pattern-write`; a metronome in place of the pattern, in eighth notes (quarter notes in triplets), the first one lower | MODE=PATTERN WRITE, RUN/STOP, CLEAR | the timing, by tapping TAP; with any of 1–8 held, the notes are sustained | documented |
| S10 | `write.pitch` | PITCH MODE lit, NORMAL MODE dark, all others dark until a key or TAP is pressed: then that note's key. With TAP held, also DOWN, UP, ACCENT and SLIDE as stored | MODE=PATTERN WRITE, PITCH MODE | up to 16 notes, octave, accent, slide | documented; code; emulated (MAME 0.289) |
| S11 | `write.time` | TIME MODE lit, NORMAL MODE dark; no sound. While pressed, DOWN, UP or ACCENT shows the step as note, tie or rest | MODE=PATTERN WRITE, TIME MODE | note, tie or rest, step by step | documented |
| S12 | `held.transpose` | PITCH MODE lit, NORMAL MODE dark, and one key: the transpose now set; the lower C = none | hold PITCH MODE | transpose, 0–12 semitones up | documented |
| S13 | `held.bar-number` | NORMAL MODE dark; the bar's number: hundreds (ACCENT = 100, SLIDE = 200) and tens lit, units flashing; 9 = DOWN, 0 = UP. Two equal digits share an LED that lights and flashes by turns | MODE=TRACK PLAY, hold FUNCTION | the bar, by digits | documented |
| S14 | `held.function` | NORMAL MODE dark; the pattern's LED stops flashing, lit or dark; UP lit if the pattern is in triplets, DOWN once a step count has been started | MODE=PATTERN WRITE, hold FUNCTION | step count, triplets | documented (DOWN, UP); code; emulated (MAME 0.289) |
| S15 | `service.memory-loader` | not known | unknown | nothing; fills the memory from outside and ends by itself, see [boot-and-firmware.md](boot-and-firmware.md) | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.pattern-play` | with MODE there; at another position, that mode stopped. Pattern 1, A, bar 1. No key held at power-on does anything | none | documented; code; emulated (MAME 0.289) |
| M2 | `stopped.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | coming from a TRACK position, the bar's pattern is now the chosen one | none | documented; code; emulated (MAME 0.289: the choice) |
| M3 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | coming from a TRACK position, the bar's pattern is now the chosen one | none | documented; code; emulated (MAME 0.289: the choice) |
| M4 | `stopped.*` | MODE=TRACK PLAY | `stopped.track-play` | at the bar it was on | none | documented; code; emulated (MAME 0.289: the bar) |
| M5 | `stopped.*` | MODE=TRACK WRITE | `stopped.track-write` | at the bar it was on | none | documented; code; emulated (MAME 0.289: the bar) |
| M6 | `write.*` | MODE=any other | same | not looked at until you leave by FUNCTION; then you are in the mode the knob points to. The edit is still stored in the right pattern | none | code; emulated (MAME 0.289) |
| M7 | `stopped.*` | RUN/STOP | `running.=` | a pattern starts at its first step, a track at its current bar. Nothing is written by starting | SYNC pin 1 high, then a clock on pin 3 | documented; code; emulated (MAME 0.289) |
| M8 | `write.*` | RUN/STOP | same | RUN lights, nothing plays, entry goes on; the pattern starts when you leave by FUNCTION | SYNC pin 1, with the same effect | code; emulated (MAME 0.289) |
| M9 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | RUN/STOP | `stopped.=` | with MODE where it was; else the mode it points to. At once. Clears the transpose, and a pattern chosen in TRACK WRITE but not written | SYNC pin 1 low | documented; code; emulated (MAME 0.289: what is cleared) |
| M10 | `running.tap-write` | RUN/STOP | `stopped.pattern-write` | the steps not yet passed keep their old timing | SYNC pin 1 low | code; emulated (MAME 0.289) |
| M14 | `running.pattern-play` | MODE=PATTERN WRITE | same | goes on as PATTERN PLAY, and CLEAR does nothing, until a stop and start. The manual says not to turn MODE while running | none | code; emulated (MAME 0.289) |
| M15 | `running.pattern-play`, `running.pattern-write` | MODE=TRACK PLAY | `running.track-play` | when the pattern ends; with the bar **after** the one last current. After a start in PATTERN WRITE, see H4 | none | code; emulated (MAME 0.289) |
| M16 | `running.pattern-play`, `running.pattern-write` | MODE=TRACK WRITE | `running.track-write` | at once, at the track's last current bar, still playing the pattern. **Nothing is written by the turn**, but a TAP pressed since the last start is, now. After a start in PATTERN WRITE, see H4 | none | code; emulated (MAME 0.289) |
| M17 | `running.pattern-write` | MODE=PATTERN PLAY | same | goes on as PATTERN WRITE: CLEAR still rests out the pattern (H4) | none | code; emulated (MAME 0.289) |
| M18 | `running.track-play` | MODE=TRACK WRITE | `running.track-write` | at once; stays on the bar it has reached | none | code; emulated (MAME 0.289) |
| M19 | `running.track-write` | MODE=TRACK PLAY | `running.track-play` | at once; goes on from that bar | none | code; emulated (MAME 0.289) |
| M20 | `running.track-play`, `running.track-write` | MODE=PATTERN PLAY | `running.pattern-play` | at once; the bar's pattern repeats | none | code; emulated (MAME 0.289) |
| M21 | `running.track-play`, `running.track-write` | MODE=PATTERN WRITE | `running.pattern-play` | the same: it acts as PATTERN PLAY until a stop and start | none | code; emulated (MAME 0.289) |
| M22 | `running.tap-write` | MODE=any other | same | the metronome goes on and still rests out the pattern. **At TRACK WRITE** a TAP writes either a note or the current track bar, depending on the moment; CLEAR also sets the last bar and BACK the repeat point. Press RUN/STOP first | none | code; emulated (MAME 0.289) |
| M23 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | 1–8 | same | chooses the pattern; running: from the next measure, or when the whole run of patterns has played. Clears the transpose, so choose first, then transpose | none | documented; code; emulated (MAME 0.289: TRACK WRITE's order) |
| M24 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | ACCENT or SLIDE | same | section A or B; keeps a run and the transpose | none | documented; code; emulated (MAME 0.289: what it keeps) |
| M25 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | hold 1–8, press another | same | a run: both and all between, lowest first, if both are in 1–4 or both in 5–8; otherwise one is chosen | none | documented; code; emulated (MAME 0.289: PATTERN WRITE) |
| M26 | `stopped.*`, `running.*` | TRACK/PATT. GROUP | same | see C34. The manual says the group can't be changed while playing; in the program it changes when the pattern ends | none | documented; code; emulated (MAME 0.289); documented and code disagree |
| M27 | `stopped.pattern-write` | hold 1–8, press CLEAR | same | **erases** the pattern: 16 rests, straight steps. Either may go down first | none | documented; code; emulated (MAME 0.289: the order) |
| M28 | `stopped.pattern-write` | FUNCTION+DOWN | same | the step count = the number of presses, 1–16, after which it starts again at 1. In triplets 1–15: the 16th press turns the pattern back to 16 straight steps. **Each press makes its step a rest** (H2) | none | documented; code; emulated (MAME 0.289: the rests, the 17th) |
| M29 | `stopped.pattern-write` | FUNCTION+UP | same | triplets, 12 steps, or fewer if a shorter count was set before. Must come before DOWN while FUNCTION is held. Back to straight: erase the pattern, or press DOWN 16 times | none | documented; code; emulated (MAME 0.289: shorter, the order) |
| M30 | `running.pattern-write` | CLEAR | `running.tap-write` | **turns each step into a rest as it goes by** (H3) | none | documented; code; emulated (MAME 0.289: step by step) |
| M31 | `running.tap-write` | TAP | same | a note at this step, its pitch the next in the list; held, or with 1–8 held: sustained. At the end of the measure it goes back to `running.pattern-write` by itself; with no TAP the metronome goes on | SYNC pin 4 | documented; code; emulated (MAME 0.289) |
| M32 | `stopped.pattern-write`, `write.time` | PITCH MODE | `write.pitch` | at the first note. Stopped only | none | documented; code; emulated (MAME 0.289) |
| M33 | `write.pitch` | PITCH MODE | same | back to the first note | none | documented; code; emulated (MAME 0.289) |
| M34 | `stopped.pattern-write`, `write.pitch` | TIME MODE | `write.time` | at step 1. Stopped only | none | documented; code; emulated (MAME 0.289) |
| M35 | `write.time` | TIME MODE | same | back to step 1 | none | documented; code; emulated (MAME 0.289) |
| M36 | `write.*` | FUNCTION | `stopped.pattern-write` | stores the edit, in under 0.1 s, also when only part was entered. CLEAR does the same, **but not with 1–8 held** (H1) | none | documented; code; emulated (MAME 0.289: CLEAR, the time) |
| M37 | `write.pitch` | 1–8 or a black key | same | stores the note **without accent and slide** and moves on; with DOWN or UP held, an octave lower or higher | none | documented |
| M38 | `write.pitch` | TAP | same | sounds the next note. While held: ACCENT, SLIDE, DOWN and UP switch on and off for that note. Past the last note, leftovers sound | SYNC pin 4 | documented; code; emulated (MAME 0.289: DOWN, UP) |
| M39 | `write.pitch` | BACK | same | one note back, **once only** after each key or TAP | none | documented; code; emulated (MAME 0.289: once) |
| M40 | `write.time` | DOWN, UP or ACCENT | same | note, tie or rest, then the next step; after the last one `stopped.pattern-write`. No effect once TAP has been used: press TIME MODE again | none | documented; code; emulated (MAME 0.289: after TAP) |
| M41 | `write.time` | TAP | same | shows the next step, changes nothing; after the last one `stopped.pattern-write`. No effect once a step has been entered | SYNC pin 4 | documented; code; emulated (MAME 0.289: after an entry) |
| M42 | `stopped.pattern-play`, `running.pattern-play`, `stopped.track-play`, `running.track-play`, `stopped.track-write`, `running.track-write` | hold PITCH MODE | `held.transpose` | release to return. In the two TRACK PLAY states and `stopped.track-write` it only shows the bar's transpose | none | documented (PATTERN PLAY, TRACK WRITE); code; emulated (MAME 0.289) |
| M43 | `held.transpose` | NOTE KEY | same | any of the 13 keys; playing: from the next measure, or after the whole run of patterns. In TRACK WRITE stored with TAP. In PATTERN PLAY gone at STOP. The manual shows it for PATTERN PLAY, then says it can't be done there | none | documented; code; emulated (MAME 0.289: what keeps it) |
| M44 | `stopped.pattern-play` | TAP | same | a tuning note: the transpose key, an octave up. With `held.transpose` at 6 it is A, 220 Hz. Pressed while playing, it sounds after STOP | SYNC pin 4 | documented; code; emulated (MAME 0.289: after STOP) |
| M45 | `stopped.track-play`, `stopped.track-write` | TAP | same | the next bar; nothing is written | SYNC pin 4 | code; emulated (MAME 0.289) |
| M46 | `running.track-write` | TAP | same | **writes** the pattern now playing, and its transpose, over this bar, at once, and goes on to the next when the pattern ends (H6) | SYNC pin 4 | documented; code; emulated (MAME 0.289: at once) |
| M47 | `running.track-write` | CLEAR | same | **makes this the last bar** (D.C.), at once; the manual follows it with TAP, which only writes the bar (H4) | none | documented; code; emulated (MAME 0.289: at once) |
| M48 | `running.track-write` | BACK | same | marks this bar as the repeat point, at once | none | documented; code; emulated (MAME 0.289: at once) |
| M49 | `running.track-play` | TAP | same | D.S.: after this bar, jumps to the repeat point. Don't use it after turning the track knob: the repeat point isn't read properly then. Stopping before the bar ends moves one bar on instead | SYNC pin 4 | documented; code; emulated (MAME 0.289: stopping) |
| M50 | `stopped.track-play`, `stopped.track-write` | CLEAR | same | back to bar 1 | none | documented |
| M51 | `stopped.track-play`, `stopped.track-write`, `running.track-play`, `running.track-write` | hold FUNCTION | `held.bar-number` | release to return; the pattern of the chosen bar then flashes. Running: shows only, digits are ignored | none | documented; code; emulated (MAME 0.289: ignored) |
| M52 | `held.bar-number` | 1–8, DOWN, UP, ACCENT or SLIDE | same | stopped: types the bar, largest digit first. After two digits (not counting 100 or 200) more are ignored; let go of FUNCTION to start again | none | documented; code; emulated (MAME 0.289: two digits) |
| M53 | `held.bar-number` | CLEAR | same | stopped, while held: the number of the last bar. **In `running.track-write` it sets the last bar** (H4) | none | documented (stopped); code; emulated (MAME 0.289: running) |
| M54 | `held.bar-number` | BACK | same | stopped, while held: the repeat point. **In `running.track-write` it sets it** (H4) | none | documented (stopped); code; emulated (MAME 0.289: running) |
| M55 | `held.bar-number` | DEL | same | `stopped.track-write` only: **deletes** this bar; the later ones move up, the last-bar mark too, the repeat point not (H5) | none | documented |
| M56 | `held.bar-number` | INS | same | `stopped.track-write` only: a new bar here, pattern 1A without transpose; the later ones move back, the last-bar mark too, the repeat point not (H5) | none | documented; code; emulated (MAME 0.289: 1A) |
| M57 | `stopped.pattern-write` | hold FUNCTION | `held.function` | release to return | none | documented; code; emulated (MAME 0.289) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | set the group, press 1–8 and ACCENT (A) or SLIDE (B), RUN/STOP | documented |
| T2 | Write a new pattern | `stopped.pattern-write` | choose group and section; hold 1–8 and press CLEAR; if it isn't 16 steps, hold FUNCTION and press UP (triplets) or DOWN once per step; PITCH MODE, play the notes, FUNCTION; TIME MODE, enter note, tie or rest for every step | documented |
| T3 | Change one note | `write.pitch` | TAP up to and including the wrong note, BACK, press the right one, FUNCTION. Its accent and slide are gone | documented (BACK straight after a wrong key); code |
| T4 | Add or remove accent or slide | `write.pitch` | TAP to the note and keep it held; ACCENT or SLIDE; FUNCTION at the end | documented |
| T5 | Change the timing | `write.time` | enter the steps from the first; FUNCTION keeps the rest as it was. Pitches stay in order: a removed note moves the later pitches | documented; code; emulated (MAME 0.289: FUNCTION, the order) |
| T6 | Tap the timing | `running.pattern-write` | CLEAR, then TAP within one measure of the metronome | documented |
| T7 | Use more than 16 steps | `stopped.pattern-play` | write the parts as neighbours in 1–4 or 5–8, then press the first and the last together | documented |
| T8 | Write a track | `stopped.track-write` | pick the track, CLEAR, RUN/STOP; for each bar choose a pattern (hold PITCH MODE and a key to transpose) and press TAP; at the last bar CLEAR, held for a step, then TAP; RUN/STOP | documented; code (the hold) |
| T9 | Play a track from its start | `stopped.track-play` | pick the track, CLEAR, RUN/STOP | documented |
| T10 | Change one bar | `stopped.track-write` | hold FUNCTION, type the bar, RUN/STOP, choose the pattern, TAP, RUN/STOP | documented |
| T11 | Delete or insert a bar | `stopped.track-write` | hold FUNCTION, type the bar, **check it isn't past the last one** (CLEAR shows that), press DEL or INS; after INS: RUN/STOP, choose a pattern, TAP | documented; code |
| T12 | Change track while playing | `running.track-play` | turn TRACK / PATT. GROUP to the first track of the next song; it follows after the last bar | documented |
| T13 | Tune | `stopped.pattern-play` | hold PITCH MODE and press 6, then TAP; turn TUNING to 220 Hz | documented |

## Take care

Everything is written straight into battery-backed memory; there is no undo and no way to back it up [code]. To play
without risk use PATTERN PLAY or TRACK PLAY, and stop before turning MODE.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M27 | erases at once, in about a quarter of a second, with no question. **CLEAR with any of 1–8 also held erases the pattern being edited in TIME MODE, in PITCH MODE if CLEAR goes down first, and with FUNCTION held** (there it isn't the one pressed) | documented; code; emulated (MAME 0.289) |
| H2 | M28 | setting the step count writes a rest into every counted step, so the pattern is silent until its timing is entered again; the manual sets the count first. **FUNCTION kept down after leaving PITCH or TIME MODE counts too.** Choosing another pattern in between loses the pitches too (H7) | code; emulated (MAME 0.289) |
| H3 | M30 | the timing is lost as the steps go by; RUN/STOP saves the steps not yet reached. The pitches last until another pattern is chosen (H7) | documented; code; emulated (MAME 0.289) |
| H4 | M47, M48, M53, M54 | looking up the last bar or the repeat point **while TRACK WRITE runs moves it to the bar playing**: stop first. And after a start in PATTERN WRITE, CLEAR rests out the pattern playing **wherever MODE has been turned to since**, until STOP; at TRACK WRITE it does both | code; emulated (MAME 0.289) |
| H5 | M55, M56 | at or past the last bar, DEL doesn't stop at the end: it shifts a stretch of this track and up to three after it by a bar, **including this track's bars before the one deleted**, and bar 1 is lost; INS past the last bar does the same the other way. On track 7 the whole track is scrambled. INS in a full 64-bar track overwrites bar 1 of the next track. The bar number stays when the track is changed, so it can already be past the end: press CLEAR or type the bar first | documented (the warning); code; emulated (MAME 0.289) |
| H6 | M46 | overwrites the bar at once, also from SYNC pin 4. Past the last bar it goes on writing, and after bar 64 into the next track. At the limit (256 bars from tracks 1–4, 192 from 5, 128 from 6, 64 from 7) it goes back and overwrites the first bars. A TAP pressed while a PATTERN position was running is kept, and writes as soon as MODE reaches TRACK WRITE | documented (the next track); code; emulated (MAME 0.289) |
| H7 | Pitches without timing | the pitch list is a work area shared by all patterns: a pattern stores a pitch only for steps that hold a note. Enter the timing before choosing another pattern, before switching off, and before a visit to a TRACK position, or the pitches are lost. An empty pattern takes over leftover pitches from the one chosen before it | code; emulated (MAME 0.289) |
| H8 | A run of patterns in PATTERN WRITE | PITCH MODE and TIME MODE treat the run as one pattern of up to 48 steps: adding or removing a note moves the pitches **in all the patterns after it**. Choose one pattern before editing | code; emulated (MAME 0.289) |
| H9 | A tie straight after a rest | turns that rest into a note; a tie on step 1 is stored as a note | code; emulated (MAME 0.289) |
| H10 | `service.memory-loader` | overwrites patterns and tracks from outside, one nibble per pulse; after 4096 pulses the unit starts normally. It starts only if SYNC pin 2, normally ground, is high at power-on | code; documented (the pin) |
| H11 | Batteries | they keep the memory, also when an AC adaptor is used. Change them within one minute | documented |

Harmless, but confusing: after a visit to a TRACK position another pattern is chosen than before (M2, M3); between two
positions MODE may read as PATTERN PLAY for a moment [inferred from the Service Notes' diagram].

## Remote navigation

**A script can't read the panel, choose a mode or press a button.** There is no MIDI; nothing sends out the LEDs, the
knobs or the memory [code]. What the SYNC socket takes, with the mode left as the knobs say:

| ID | Signal | What it can do | Tag |
|---|---|---|---|
| N1 | pin 1, run/stop | a level: high = run. Starts and stops what is selected; a start by itself writes nothing in any mode | documented; code; emulated (MAME 0.289: writes nothing) |
| N2 | pin 3, tempo clock | 24 pulses to a quarter note. Without it nothing plays and the LEDs stop flashing | documented (the pin); code; emulated (MAME 0.289: 6 to a step) |
| N3 | pin 4, TAP | the same as the TAP button, also while stopped. **It writes**: a track bar in `running.track-write`, a note in `running.tap-write`. Harmless while MODE stays at PATTERN PLAY or TRACK PLAY (H6) | documented (the pin); code; emulated (MAME 0.289) |
| N4 | pin 2 | ground. Never drive it (H10) | documented; inferred (why) |

So before a remote start, set MODE to PATTERN PLAY or TRACK PLAY by hand, and for a track press CLEAR.

**When lost, by hand:** press RUN/STOP until its LED is dark (with a plug in SYNC: stop the other machine), press
FUNCTION so that NORMAL MODE lights, then turn MODE. CLEAR isn't a safe way out. The manual also gives switching
POWER off as a way back after a wrong operation; pitches without timing are then lost (H7).

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most worth a try, on a memory that doesn't matter: turning MODE while running (M14–M22), CLEAR in TRACK WRITE (M47), CLEAR with 1–8 in the entry modes (H1), DEL past the last bar (H5) |
| Q2 | What MODE and TRACK / PATT. GROUP put out between two positions as they turn |
| Q3 | Whether a unit switched on with a running machine in SYNC starts by itself. The program does so in the board model, at all four MODE positions, writing nothing; what the real power-on circuit does then is not known |
| Q4 | Typing a bar number above 256, or 0: the display takes it, where it leads wasn't followed |
| Q5 | What fixture Roland used for `service.memory-loader` |


# Roland TB-303: sources

## Documents

| ID | Title | Version, date | Used for |
|---|---|---|---|
| D1 | [TB-303 Owner's Manual](https://static.roland.com/assets/media/pdf/TB-303_OM.pdf) (Roland) | 1982 | note entry and the chromatic key legends, the Pattern Play / Pattern Write / Track Play / Track Write modes, programming, accent and slide |
| D2 | NEC µCOM-43 (µPD650 family) device data | NEC, early 1980s | the CPU: ROM and RAM size, the nine ports, the TEST pin, instruction timing |
| D3 | [Roland TB-303 Service Notes](https://archive.org/details/synthmanual-roland-tb-303-service-notes) | Roland, 19 Feb 1982 | the chip complement (CPU IC8, the three µPD444C SRAMs + the 4556 chip-select IC2), the CV output as an R-2R ladder D/A (R74–90), Gate ON = +12 V, the CPU-clock (2.2 µs) and external-interrupt (1.8 ms) periods, the rear SYNC-jack pinout (RUN/STOP, GND, TEMPO CLOCK, TAP) and its wiring to the CPU, the step's stored contents (Pitch, Value, Accent, Slide), and the SLIDE (a capacitor switched into the CV path, IC12 + C35) and ACCENT (envelope boost, ACC ON/OFF) analogue-control paths |

Facts are paraphrased from these documents, not quoted. No unit was examined and no board was traced.

## Firmware builds read

| ID | Build | Size (bytes) | CRC32 | SHA-1 | Where from |
|---|---|---|---|---|---|
| B1 | TB-303 program, NEC µPD650C-**133** mask ROM | 2048 | `268a8d8b` | `7a4236b2bc9a5cd4c80c63ca1a193e03becfcb4c` | the **MAME 0.289 ROM set**, where it is listed as `d650c-133.ic8` for the [TB-303 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp). The copy read here matches those hashes |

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

See also the sibling [TR-808](../tr-808/) and the µPD650C family comparison,
[compare-upd650c-tr808-tr606-tb303.md](../compare-upd650c-tr808-tr606-tb303.md).
