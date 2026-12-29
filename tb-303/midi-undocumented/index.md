# Roland TB-303: undocumented MIDI

**There is no MIDI surface on a stock TB-303**: no MIDI circuit, no serial routine, and no other data port. What
this file records instead is everything the µPD650C-133 program does that no Roland document describes — the
hidden service loader, the LED map, the pattern and track memory, the pitch, gate, accent and slide outputs, the clock input,
and the unreached ROM tail.

Nothing here was tried on a real TB-303; "emulated (MAME 0.289)" means the stock program was seen running in
MAME 0.289 (see the [README](https://wiki.jamtronix.com/tb-303/index.md)).

## Summary

- **No MIDI, no SysEx, no remote panel.** The only externally drivable inputs are the STATUS
  lines (Run/Stop, Tap and the tempo/step clock, carried on the rear SYNC jack) and, at reset only, port B bit 0.
  (code; documented)
- **A hidden line-gated service loader**: with port B bit 0 (SYNC pin 2) high at power-on, the CPU fills all pattern and track
  memory from the STATUS lines, one nibble per strobe, write-only. After 4096 strobes it ends by itself and the unit starts
  normally. It needs a fixture; no panel key can raise that line. The [TR-808](https://wiki.jamtronix.com/tr-808/index.md) and TR-606 programs have the same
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

### The line-gated service loader (reset + port B bit 0)

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Entry | at reset, after the STATUS group is selected (port H = 15), the program tests port B bit 0 at `$0AB`. Low → `JMP $17F` (the normal loop); **high → the loader at `$0AE`**. By the Service Notes' diagram the line is SYNC pin 2, through 15K, with 22 ohms to ground | code; documented (the line) |
| L2 | Address | the loop (`$0AE`–`$0C9`) drives a 3-nibble external-RAM address from RAM `$03`/`$04`/`$05` onto ports D/E/F | code |
| L3 | Strobe | for each nibble, port B bit 0 goes high, then low | code |
| L4 | Data | it reads port A after the strobe falls, SYNC pins 1, 4, 5, 3 = bits 0–3, and writes the nibble to pattern memory | code; documented (the pins) |
| L5 | End | the address counts port D, then F, then E. After **4096 strobes** (the first 1024 select no chip, the other 3072 fill the whole memory) it goes on to the normal program at `$17F`. Write-only | code |
| L6 | What it is | a **factory-only loader** needing an external fixture: a panel key cannot raise port B bit 0 with the status gate open. The [TR-808](https://wiki.jamtronix.com/tr-808/index.md) and TR-606 have the same kind of loader. It **overwrites every pattern and track** | code; inferred |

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
that protect the shared D/E/F/C/I ports. So the **tempo/step clock enters on a port-A STATUS line** (read with port
H = 15), not from an internal counter. The Service Notes' diagram gives the lines: SYNC pin 1 Run/Stop → port A bit 0, pin 4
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
