# Roland TB-303: documented MIDI implementation

**None: the TB-303 has no MIDI.** It predates MIDI (1982); the stock unit has no MIDI circuit and its program has
no serial routine. This file restates instead what the 303 does expose to the outside world — its **CV/GATE**
note output and the transport state its sequencer reads on the rear **SYNC jack** — and where the firmware adds to
the documented picture. "emulated (MAME 0.289)" is explained in the [README](https://wiki.jamtronix.com/tb-303/index.md).

## Sources

The TB-303 owner's manual (note entry, the Pattern/Track modes, programming) and the TB-303 Service Notes (the
CV/GATE levels and the SYNC-jack pinout). The 303's circuit has also been analysed publicly, e.g.
[Robin Whittle's Devil Fish pages](http://www.firstpr.com.au/rwi/dfish/). Facts are paraphrased, not quoted.
Details in [sources.md](https://wiki.jamtronix.com/tb-303/sources/index.md).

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
| X4 | Tempo / step clock | enters on a port-A STATUS line (the SYNC jack's Tempo Clock pin) rather than from an internal counter (see [midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md)) | documented; code |
