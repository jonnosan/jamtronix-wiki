# Roland TR-808: undocumented MIDI

**There is no MIDI surface on a stock TR-808**: no MIDI circuit, no serial routine in the program, and no other
data port (documented; code). What this file records instead is everything the uPD650C-085 program does through
its real external lines (the four DIN SYNC / pedal signals and one port line) that no Roland document describes,
and the sequencer behaviour that the code explains and the owner's manual does not.

Nothing here was tried on a real TR-808. "inferred (emulator run)" means the stock program was run on a software
model of the board (see the [README](https://wiki.jamtronix.com/tr-808/index.md)). OM / SN page references are to the owner's manual and the
service notes ([sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md)).

## Summary

- **No MIDI, no SysEx, no remote panel.** The only externally drivable inputs are the four sync lines (START/STOP,
  TAP/FILL IN, RESET & START, TEMPO CLOCK) and, at reset only, port line PB0. (code)
- **A hidden factory RAM loader**: with PB0 held high at reset, the CPU fills all 4,096 nibbles of pattern RAM
  from the four sync lines, one nibble per PB0 strobe, then halts. It needs a fixture; no panel key can raise PB0
  at that moment. The TR-606 program has the same loader. (code; inferred (emulator run))
- **An unreached 49-byte tail** shared byte for byte with the TR-606 image, coherent code that looks like a chip
  test. (code; purpose inferred)
- **Three MODE codes the switch cannot produce** are still decoded, one of them a second track mode. (code;
  inferred (emulator run))
- **The sequencer's undocumented rules**, from the code, most also run on the model: one step write per step, TAP
  quantisation, fills of one beat or less that never end, PLAY running the compose code, auto fill recorded into
  tracks, the TRACK knob re-read at the loop point, a level-sensitive RESET line, the trigger pulsing only while
  running.

### Standing goals

| ID | Goal | Present? | Detail | Tag |
|---|---|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**; **absent** as a panel or power-on test mode | the factory RAM loader (L1–L8 below) and the unreached test-like tail (K1–K4). Before the main loop only PB0 is read, with no panel column driven; the only key combinations decoded are the documented CLEAR uses and TAP; there is no RAM test and no diagnostic LED pattern. The service notes give only analogue adjustments (SN p.14) | code; inferred (emulator run, coverage); documented (SN p.14) |
| G2 | Remote panel: read the screen | **absent** | the 808 has no screen, and nothing sends LED or memory state out. The outputs are the LED matrix, two lamps, and the trigger and instrument lines; the trigger outs and multi outs expose pattern rows only by playing them | code (every output port and its uses) |
| G3 | Remote panel: inject a key | **absent** as such | the only drivable inputs are the four sync lines (in write modes TAP is real-time entry into the selected instrument, which is the nearest thing to a remote key) and the write-only loader, which needs a fixture on PB0 | code |
| G4 | Anything else undocumented | **present** | the tables under Messages | code; inferred (emulator run) |

## Messages

No MIDI messages: the TR-808 has no MIDI. The undocumented "messages" are signals on the sync lines and the
behaviour behind the panel.

### The factory RAM loader (sync lines + PB0)

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Entry | at reset, with all scan columns high (PH = 1111), the program tests PB0 (`0x0CF`–`0x0D3`). If it is high, the interrupt is never enabled and the loader runs instead of the sequencer | code |
| L2 | Setup | the loader (`0x239`–`0x23E`, `0x2B9`–`0x2BD`) zeroes the RAM address held in `$03` (PD: A3–A0), `$04` (PE: A9–A8 and chip select) and `$05` (PF: A7–A4) | code |
| L3 | Strobe | for each nibble it waits for PB0 high, then low (`0x4B4`–`0x4B9`) | code |
| L4 | Data | it then reads **port A**, which with no column driven carries the four sync lines: DIN pin 1 (bit 0), pin 5 (bit 1), pin 4 (bit 2), pin 3 (bit 3), and writes it to RAM (sub_53E) | code; the pin order from SN p.8 as we read it (see Q1) |
| L5 | Address order | it steps PF, then PE, then PD (`0x6F4`–`0x6FD`) | code |
| L6 | End | after 4,096 writes it halts in a one-instruction loop at `0x6FE`. Nothing is read back out | code |
| L7 | On the model | strobed nibbles land in RAM in that order; with the MODE switch on MANUAL PLAY the switch's write cut blocks them | inferred (emulator run) |
| L8 | What it was for | loading the factory patterns at Roland, through DIN SYNC plus a PB0 strobe. The service notes' production change 4b names CPU pin 37 (PB0) in a fix at DIN pin 2, but their schematic shows pin 2 only to ground through R21: a lead, not a finding | inferred; documented (SN p.15, p.8) |

The TR-606 program carries the same loader (`0x0F7` → `0x7C0`), stepping its address in the order PF, PD, PE
(code, from the 606 image; not run).

### The unreached tail

| ID | Item | Detail | Tag |
|---|---|---|---|
| K1 | Where | `0x7CF`–`0x7FF`, 49 bytes, past the 2,000 bytes NEC rates the part for | code; documented (NEC data book) |
| K2 | Shared | byte-identical to the same range of the TR-606 image, although the two images agree in only 98 of 2,048 positions overall. The TB-303 image has it too, but for the first byte ([family comparison](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md)) | code (byte comparison of the two images) |
| K3 | What it is | coherent code: port reads and adds, `5` / `A` (0101 / 1010) patterns written to ports, a three-deep call chain `0x7E8` → `0x7F3` → `0x7F8` → `0x7FD` (the uCOM-43's full stack), a `JPA` to `OCD $00` + `CZP $000`. Nothing jumps in, and `0x7CD` is a `JMP`, so it is never reached | code |
| K4 | Purpose | most likely NEC's chip test. Running it through the TEST pin is **not** supported by what is known: [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) reports that the related uPD553's TEST mode puts ROM bytes out on ports C and D and runs no code, and NEC's data book only labels pin 20 a factory test pin | inferred; reported ([lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools)); documented (NEC data book p.161) |

### MODE codes the switch cannot produce

The MODE switch gives codes 1, 3, 5, 6 and 7 (hardware.md, panel encoders). The program also decodes the others
(code; inferred (emulator run); "development leftover" inferred). Harmless with the stock switch.

| ID | Code | Acts as | Tag |
|---|---|---|---|
| M1 | 0 | MANUAL PLAY | code; inferred (emulator run) |
| M2 | 4 | PATTERN WRITE 1ST PART | code; inferred (emulator run) |
| M3 | 2 | a second track mode that keeps entries in columns 13–15 only, with its length at RAM chip 3, A3–A0 = 0, A9–A8 = 3 (sub_566 `0x56E`–`0x574`, sub_5C8 `0x5D6`–`0x5E0`, sub_52E) | code; inferred (emulator run) |

Dead code: `0x6CC`–`0x6DA`, an inverse variant of the "no 2nd part" test of sub_6C3, has no caller (code).

### Panel and key handling

| ID | Behaviour | Detail | Tag |
|---|---|---|---|
| P1 | **One step write per step** | a step-key write happens only at a step's first clock and only if a key lock (flag F1) is clear. The write sets F1 (`0x3E4`, and `0x3DC` whenever CLEAR is held); F1 is released at clock 3 or 5 only if all four key cells are empty (`0x49C`–`0x4A4`). The interrupt re-latches a held key, so presses latched after clock 1 and still in the cells at the last release check are dropped. On the model, 16 presses at 60/100 ms gave 10 writes, at 10/10 ms gave 1 | code; inferred (emulator run) |
| P2 | Debounce | the code has the key lock of P1 and no three-sample debounce. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) reports dropped fast presses (consistent with P1) and a debounce of three samples 7.6 ms apart | code; reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| P3 | Key cells | each interrupt slot latches its column's keys into a key cell **only if the cell is empty**; when the cell is full the slot jumps past the store (JCP at `0x055` / `0x075` / `0x08D` / `0x0A5`) and leaves it. Cells are emptied only by the main program (sub_5A8). [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)'s emulator notes (`src/d650/emu/ucom4_hle.h`) model a slot that zeroes a full cell instead | code |
| P4 | Chords | the lowest key wins, both for rhythm keys (lowest per column, then lowest overall, sub_600) and step keys (sub_67D), so a chord writes one step. On the model, a chord of steps 3 and 7 wrote step 3 | code (`0x600`–`0x630`, `0x67D`–`0x69A`); inferred (emulator run) |
| P5 | When rhythm keys are read | every 11 ms while stopped (a timer), on every pass of the write-mode stopped loop, and at every clock from 3 on while running | code |
| P6 | **Tempo flash while stopped** | the selected rhythm's LED flashes once per beat at the set tempo (lit 16, dark 8 of 24 clocks; sub_554, driven by TEMPO CLOCK edges). On the model: 1,001 / 500 / 250 ms at 60 / 120 / 240 BPM | code; inferred (emulator run) |
| P7 | **Chase LED is 2 clocks long** | toggled at clock 1 (sub_666), redrawn from clock 3 (sub_631): 41.7 ms at 120 BPM on the model. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) models it the same way | code; inferred (emulator run); reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| P8 | Write-mode LEDs | the selected instrument's steps are drawn at clock 2 (sub_766) | code |
| P9 | A/B and 1ST/2ND lamps | RC-averaged from PE1 / PE0 (SN p.8); the program parks PE at `$0E` between RAM accesses (bit 0 part, bit 1 variation), so on the model PE1 is high 99 % of the time with B, about 33 % with AB, 0 % with A | documented (SN p.8); code (sub_020, sub_549); inferred (emulator run) |

### Writing quirks

The byte-level effect of each write path is in [file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md).

| ID | Behaviour | Detail | Tag |
|---|---|---|---|
| W1 | **TAP is quantised** | TAP is checked at clocks 1, 3 and 5 of each step, so a tap after the last check lands on the next step (6 clocks per step: clocks 1–4 → this step, 5–6 → next; 3 clocks per step: 1–2 / 3). A new note found at clock 3 or 5 is sounded at once (`0x41F`–`0x443`) | code (sub_700); inferred (emulator run, tap-position sweep) |
| W2 | **CLEAR of variation B arms the intro** | it leaves F1 = 1 (`0x396`), and the stopped MANUAL loop copies F1 to the fill request (`0x14C`), so the next START plays the INTRO/FILL IN rhythm once first. Not after clearing A or AB | code; inferred (emulator run: after CLEAR-B, START played rhythm 13 for one measure, then the basic rhythm) |
| W3 | **START does nothing in PATTERN CLEAR** | the running loop is entered only for other MODE codes (`0x37C` / `0x381`). The press is kept by a latch outside the CPU, so the unit starts as soon as MODE is turned to another position | code; inferred (emulator run) |
| W4 | **STOP keeps the partial measure** | when composing, STOP writes the track length and also the rhythm of the measure STOP fell in (`0x303`–`0x307` → `0x323`, sub_5A0), with or without CLEAR | code |
| W5 | **TRACK re-read at the loop point** | in track PLAY and edit, the program re-reads the TRACK knob when it loops (`0x2A9`–`0x2AD`, sub_566), so turning TRACK changes the track at the loop point | code (not run) |
| W6 | **PLAY runs the compose code** | MODE code 3 means both PLAY and COMPOSE (the CPU cannot tell them apart); it always takes the compose path, calling sub_5A0 at each measure end, which pulses the write line. In PLAY the MODE switch's second deck cuts that line (SN p.8), so the owner's manual's memory protection holds (OM p.5). The result: in PLAY a rhythm key pressed in beat 1 replaces that measure live, a key after beat 1 replaces the next measure (`0x2B4`), neither is stored; and CLEAR before START in PLAY plays the manual selections for that run | code; documented (SN p.8, OM p.5); inferred (emulator run) |
| W7 | Write line in PLAY | follows from W6: the CPU's write line should pulse once per measure while running in PLAY, but the switch blocks it. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) reports the line low only in PATTERN CLEAR (a sampled measurement with a held step key, in `src/d650/emu/d650_host.h`); that fits this code, since a held key writes once and the PLAY pulse is short and only while running | code; reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)); inferred |
| W8 | **Turning MODE while running doesn't select the new mode** | there are two running loops: the write loop (`0x3C9`–`0x4FA`) looks only at MODE bit 0, the play loop (`0x157`–`0x2B7`) only at bit 1, and the rest of the knob is read after STOP. Turned from MANUAL PLAY to COMPOSE or a write position, the unit **writes the playing rhythm's number into track memory** (`0x280`, sub_5A0). Every case is in [menu-map.md](https://wiki.jamtronix.com/tr-808/menu-map/index.md) M16–M24 | code; inferred (emulator run) |

### Sequencer behaviour

| ID | Behaviour | Detail | In the owner's manual? | Tag |
|---|---|---|---|---|
| B1 | Step engine | `$0C` counts TEMPO CLOCK edges: clock 1 plays (sub_69B) and moves the chase; clock 2 nothing; clock 3 on keys and LEDs; the step ends at the clocks-per-step value in `$1C`; part and measure ends at `0x1A0`–`0x237` | in effect | code |
| B2 | First-beat rule | in the 1st part, when the step reaches one beat (sub_522), the rhythm is re-selected (`0x1B2`–`0x1CF`): a change made in beat 1 takes over at beat 2 of the same measure | yes (OM p.11) | code; inferred (emulator run, every step at three pre-scales) |
| B3 | **TAP in beat 1** | the same check applies a pending fill, so a TAP in beat 1 starts the fill at beat 2 of that measure, not at the measure's end | **differs** (OM p.14) | code; inferred (emulator run) |
| B4 | **Fills of one beat or less never end** | the fill request is cleared only at the first-beat check (`0x1CC`) or at stop, and the part-end test (`0x1AE`) comes first, so a fill whose 1st part is one beat or shorter loops; holding TAP repeats fills. 3- and 4-step fills loop on the model, 5 returns | extends OM p.22 note 3 (fills shorter than a quarter note cannot be programmed) | code; inferred (emulator run) |
| B5 | Rhythms of one beat or less | never reach the first-beat check, so in a track mode a key override (`$0A` bit 0) is never released until stop | no | code; inferred (emulator run, 4-step rhythms) |
| B6 | Auto fill | a measure counter (`$19` / `$1A`, 0–47) and a compare chain request a fill on measures N, 2N, …; an armed intro presets 47 so the intro is not counted (`0x504`–`0x50C`) | positions yes (OM p.14) | code; inferred (emulator run, all positions) |
| B7 | **Auto fill is recorded** | auto fill also runs while composing from the start, and the fill is written into the track (`0x285` → `0x20C`); track playback and edit skip it. Composing with AUTO FILL 2 recorded 2, 13, 2, 13 on the model | no | code; inferred (emulator run) |
| B8 | Auto-fill count after a mode change | switching from a track mode to MANUAL PLAY while running zeroes the count at the next manual measure end (`0x200`–`0x209`) | no | code (effect not run) |
| B9 | Variation | switched at measure end (`0x1D9`–`0x1EE`); AB restarts on A after stop (`0x0F6`–`0x0FD`); I/F rhythms use I/F VARIATION, and the basic variation is restored at `0x1C6` | yes (OM p.14) | code; inferred (emulator run) |
| B10 | **Write modes play both parts** | the MODE part bit only picks where keys write and what the LEDs show (`0x024`, `0x766`); a 4 + 2-step rhythm played 1.1–1.4 then 2.1–2.2 | no | code; inferred (emulator run) |
| B11 | **RESET & START is a level** | DIN pin 4 held high while running holds the counters at 0 (midi-documented.md X2) | no (pin not in the OM) | code; inferred (emulator run) |
| B12 | **Trigger only while running** | no trigger pulse at all while stopped (midi-documented.md X9) | contradicts SN p.3 | code; inferred (emulator run) |
| B13 | Track continuation | at 64 measures recording moves on to the next track, and after track 12 it wraps to track 1 (`0x5C2`–`0x5C4`, sub_52E) | no | code (not run) |
| B14 | `$12` scratch window | sub_766 rewrites `$12` (the copy of the INSTRUMENT knob) in place with interrupts off (`0x77C`–`0x77F`) and leaves it for up to 7.6 ms until the interrupt rewrites it; a latent hazard, no fault seen in TAP tests at 300–500 BPM on the model | no | code; inferred (emulator run); hazard inferred |
| B15 | Interrupts off | only around the trigger pulse (`0x6B7`–`0x6BB`, `0x43F`–`0x443`) and the `$12` scratch, so the pulse width is fixed while the delay to it varies | no | code |

## How it was found

- The 2,048-byte image was disassembled with a small uCOM-43 disassembler written for this read, ported from
  [MAME's uCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) and checked
  against MAME's own disassembler, compiled from source, on all 65,536 opcode / next-byte pairs. Ghidra has no
  uCOM-43 processor module.
- The flow was followed from reset (`0x000`), the interrupt (`0x03C`) and its `JPA` slots. Every port access was
  listed, which is how the complete set of inputs (four sync lines, PB0 at reset, the panel matrix) and outputs
  was established.
- The program was then run on a software model of the main board, built for this read on a uCOM-43 instruction
  emulator with [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) semantics and cycle counts: panel matrix and encoders, the sync lines, the tempo clock, the
  four RAM chips, the MODE switch's write cut, and a log of the trigger line. Each behaviour above tagged
  "inferred (emulator run)" is an experiment on that model (timing, layout, clear, step counts, play, fill, auto
  fill, variation, track, reset, the loader, MODE codes, LEDs, lamps, keys, code coverage).
- Most findings were derived a second time by an independent linear decoder built from [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) opcode table, and
  the DIN and encoder wiring was re-read from a 300 dpi rendering of the service notes' schematic page.
- Roland's TR-606 program was read beside it (not run) to separate what is the 808's own from what the two
  share.

## Open questions

Each needs a real TR-808.

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Are status bits 1 and 2 TAP/FILL IN and RESET & START (the code and our reading of SN p.8), or TAP and FILL IN ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808))? | meter CPU pins 34 and 35 while pressing TAP and pulsing DIN pin 4 |
| Q2 | The minimum clock-to-trigger delay: about 1.1–1.3 ms (one sample, the code) or 2.9 ms ([Tubbutec](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/))? | scope DIN pin 3 against CPU pin 32 |
| Q3 | Does the trigger line (pin 32) pulse while stopped (SN p.3: yes; the code: no)? | scope CPU pin 32 while stopped |
| Q4 | Does the write line (pin 30) pulse once per measure while running in PLAY, as the code predicts? | scope pin 30, running in PLAY |
| Q5 | Where PB0's row line and the TEST pin (20) go on the board, and how Roland's fixture fed the loader (DIN SYNC plus a PB0 strobe is inferred; SN p.15 change 4b ties pin 37 to DIN pin 2) | off line: trace the schematic sheets; on a unit: a board photo |
| Q6 | Is the `0x7CF`–`0x7FF` tail NEC's test code? The TB-303 has it too (K2) | compare the uPD553 images listed by [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) for the same bytes |
