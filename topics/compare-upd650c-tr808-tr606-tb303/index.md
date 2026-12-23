# The Roland µPD650C family: TR-808, TR-606 and TB-303 firmware compared

Three early-1980s Roland instruments share one microcontroller: the NEC **µPD650C**, a 4-bit mask-ROM MCU of the
NEC µCOM-43 family, 2 KB of internal program ROM, no external address bus.

| ID | Machine | Year | ROM part | What it is |
|---|---|---|---|---|
| M1 | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | 1980 | µPD650C-085 | 11-voice analogue drum machine |
| M2 | [TR-606](https://wiki.jamtronix.com/tr-606/index.md) | 1981 | µPD650C-128 | 7-voice analogue drum machine |
| M3 | [TB-303](https://wiki.jamtronix.com/tb-303/index.md) | 1982 | µPD650C-133 | monophonic bass synth / sequencer |

All three programs were read from the mask-ROM images in the MAME 0.289 ROM set and cross-compared byte-for-byte
and instruction-for-instruction (the mnemonic stream, ignoring operand bytes). The surprising headline: **Roland
shared almost no actual code between the three firmwares.** They share the *silicon*, the *programming idioms* and
the *hardware conventions* of the µPD650C, but each program was written bespoke for its instrument.

## How much byte-identical code? Very little

| ID | Comparison | Bytes identical (of 2048) |
|---|---|---|
| B1 | all three | 56 (2.7 %) |
| B2 | TR-808 vs TR-606 | 98 (4.8 %) |
| B3 | TR-808 vs TB-303 | 94 (4.6 %) |
| B4 | TR-606 vs TB-303 | 85 (4.2 %) |

Those few per cent are not scattered noise; they cluster in two places. **[code]**

### The one sizeable shared block is NEC's, not Roland's

The only run of ≥ 6 byte-identical bytes at the **same address** across machines is the 49-byte tail at
`0x7CF–0x7FF`. It is byte-identical between the TR-808 and TR-606, and identical on the TB-303 **except the very
first byte** (`0x7CF` is `00`/`NOP` on the 808 and 606, `48`/`RT` on the 303). On every machine the last
*reachable* instruction is a jump at `0x7CD`, and nothing branches past it — the tail is never executed. It
decodes as coherent code (port reads and adds, fixed `0101`/`1010` patterns written to ports, a three-deep
call chain, a `JPA`/`CZP` pair) and sits past the µPD650C's rated 2000 program bytes. The most likely explanation
is that it is **NEC's own mask-ROM chip-test routine**, placed by NEC in the top of every µPD650C die, rather than
anything Roland wrote. **[code; purpose inferred]** (The related NEC µPD553/D553 is reported to expose a factory
TEST mode that streams ROM bytes out of the ports, consistent with such a block — see the TR-808 notes and
[lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools). **[reported]**)

So the single biggest "shared firmware" between these machines is almost certainly a property of the chip, not
evidence that Roland reused a drum-machine routine in the bass synth.

## What Roland genuinely reused: idioms, re-assembled per machine

The real family resemblance is at the level of *technique*. The same code patterns appear in all three, but at
different addresses and with different operands — i.e. the same idea re-assembled for each instrument, not a
copied binary block. (No run of ≥ 16 bytes is byte-identical at a *different* address in any pair, but many
instruction-sequence matches are. **[code]**)

| ID | Shared idiom | Where it shows | Provenance |
|---|---|---|---|
| I1 | **Interrupt context save `XHR; XLS; XAZ`** — swap DP-high↔R, DP-low↔S, ACC↔Z into shadow registers at the interrupt vector `0x03C`. Identical three-instruction prologue on all three; restored symmetrically before `EI; RT`. | `0x03C` on all three | code |
| I2 | **"Open the scan gate, read the input port"** — after the save, the 808 and TB-303 continue byte-identically (`LI 15; LDZ 7; OP` to drive the mux port high, then `IA`); the TR-606 inserts its common-trigger pulse *first* and reaches the same gate-open read a few instructions later. | `0x03F–0x042` (808/303 identical) | code |
| I3 | **16-way computed jump (`JPA`) with 4-byte dispatch slots** — a scan-slot counter in internal RAM indexes `JPA` into a page of slots; the slot table uses the `TPB n; JCP; JCP; NOP` cell pattern to test one port bit per slot. The same construct drives the panel scan on every machine (and a second `JPA` page elsewhere). | 808, 606, 303 | code |
| I4 | **Zero-page call table (`CZP`)** — short calls into a table of routines at `0x000+4n`. All three use the mechanism; the *vectors* differ completely (the first ROM bytes are unique per machine). | `0x000` region | code |
| I5 | **Table-driven bit-test decode (`… TMB; JCP; TMB; LI; LI …`)** — a chain that tests RAM bits and loads small constants to pick a branch/mode. One such sequence of ten instructions appears in **all three** images (at different addresses). | 808, 606, 303 | code |
| I6 | **External-SRAM nibble access** — no address bus, so a 10/12-bit address is latched one nibble at a time onto output ports, data moves through port C, and port I carries the write strobe (and the chip enable on the 808 and 606; the 303 selects chips with port E through a 4556). The same primitive routines (`read = strobe + IP`, `write = OP + strobe`) appear on all three. | 808, 606, 303 | code |
| I7 | **Status-gate input multiplexing** — driving all scan-select bits to one state reads a separate STATUS/sync group on the input port; the firmware edge-detects transport/clock lines there against a stored snapshot. | 808, 606, 303 | code |

These are the fingerprints of one engineering team (and one CPU's idiom set) rather than shared source files.

## Where the three diverge: bespoke per instrument

Everything that defines the instrument is written fresh. The two drum machines share the address order but fill the memory
differently: the 808 step is 12 bits over three chips, with parts and variations; the 606 step is 8 bits in two halves of one
chip.

| ID | Dimension | TR-808 | TR-606 | TB-303 | Prov |
|---|---|---|---|---|---|
| D1 | Voices / output | 11 analogue voices; **common trigger** pulsed from the **main loop** | 7 analogue voices; common trigger raised **inside the ~1.8 ms interrupt** (every hit quantised to the scan grid) | monophonic; **pitch-CV DAC** (6 bits on ports D/F, latched by port I bit 1) + **GATE** (port I bit 2) | code |
| D2 | External RAM | 4 × µPD444 (4096 nibbles) | 2 × µPD444C (2048 nibbles) | 3 × µPD444C (3072 nibbles) behind a 4556 chip-select | reported (MAME) / code |
| D3 | Pattern address layout | pattern in A3–A0, step in A7–A4 | the same: pattern in A3–A0, step in A7–A4 | 12-bit: step in A3–A0, pattern in A6–A4, A7 = note or flags, section, group and chip on port E | documented / code |
| D4 | Step encoding | instrument bits packed per step | 2 nibbles = 7 voices + accent; instrument code picks the bit (b0, b1) and the half of the chip (b2) | **two parallel planes** selected by port F bit 3: the note (value `15` = rest) and the flags DOWN, UP, ACCENT, SLIDE | code |
| D5 | Mode handling | MODE from a column selector | MODE read as a 2-bit code from a panel column: bit 0 = write, bit 1 = track | the MODE knob is read directly; the mode LEDs are a RAM cell sent out on port C | code |
| D6 | Reset factory loader | present; **halts** in a one-instruction loop after the fill | present; **rejoins** normal operation after the fill | present; **goes on** to normal operation after 4096 strobes | code |
| D7 | Inter-device sync | DIN sync in/out + triggers | DIN sync in/out + triggers | **DIN sync in** (run/stop, clock, tap) + CV/GATE out; no sync output | documented / code |

Even the shared factory-loader idea (D6) — hold a test pin high at reset, then write-only-fill the whole pattern
RAM from the input port under an external strobe — is coded three different ways. All three are write-only with
no read-back and need a bench fixture; none is reachable from the panel. **[code; its use as the factory pattern
loader inferred]**

## What this says about the lineage

- The µPD650C gave Roland a fixed toolkit — the interrupt save sequence, the `JPA`/`CZP` dispatch style, the
  port-latched external-RAM access — and all three teams built on that toolkit. That is the real inheritance.
- But the **TB-303 is not a "606 with a different voice board" in firmware terms.** Its sequencer data model
  (two-plane steps with an explicit rest marker, a pitch-CV path) is its own design, and it shares *less* code
  with either drum machine than the two drum machines share with each other.
- The two drum machines are closer to each other than to the 303 and number their pattern memory the same way (D3), but the
  programs agree in only 98 of 2,048 bytes, so 808→606 was still a re-write, not a port.
- The one thing that is byte-identical across all three is the part Roland did not write.

## Method and reproducibility

The comparison is a byte-for-byte and mnemonic-for-mnemonic diff of the three mask-ROM images (per-address
agreement, maximal same-address identical runs, relocated identical blocks, and shared instruction-mnemonic runs
with operands ignored). The disassembler it relies on was independently checked against MAME's own µCOM-4
disassembler on all 65,536 (opcode, next-byte) pairs. The TB-303 findings were additionally cross-checked by
running its ROM in MAME 0.289 (whose `roland_tb303.cpp` models part of the hardware). No ROM image is
redistributed here; each is identified only by size and hash in the per-machine `sources.md`.

## Prior art

- MAME drivers: [roland_tr808.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp),
  [roland_tr606.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp),
  [roland_tb303.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp) (the 303 driver
  models the CPU, matrix, RAM decode and interrupt, but not the clock, pitch latch or gate; the 606 and 808 drivers are
  CPU-only skeletons).
- TB-303 reverse engineering: [furrtek/GB303](https://github.com/furrtek/GB303).
- µPD650C-socket replacement firmwares, whose scan-matrix maps corroborate the port assignments:
  [djphazer/OS-303](https://github.com/djphazer/OS-303), [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808).
- µCOM-4 tooling and the µPD553 TEST-mode report: [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools).

Per-machine detail: [TR-808](https://wiki.jamtronix.com/tr-808/index.md) · [TR-606](https://wiki.jamtronix.com/tr-606/index.md) · [TB-303](https://wiki.jamtronix.com/tb-303/index.md).
