# Roland TR-606: documented MIDI implementation

**None: the TR-606 has no MIDI.** It predates MIDI (1981); the stock unit has no MIDI circuit and its program has
no serial routine (documented: no MIDI in the owner's manual's specifications; code). This file restates instead
what Roland documents for the 606's external control — the **DIN SYNC** socket, the trigger outputs and the pedal
start — then where the program differs from those documents.

Facts are paraphrased, not quoted. See [sources.md](https://wiki.jamtronix.com/tr-606/sources/index.md).

## Sources

- TR-606 Owner's Manual (Roland; the Basic and Advanced courses): patterns, songs, the voices and accent, and the
  rear master/slave SYNC switch.
- The TR-606 Service Notes document the rear SYNC jack pinout and the STATUS inputs; the DIN-pin assignments below
  are taken from them.

## Conventions

None: the TR-606 has no MIDI, so there are no header bytes, IDs or checksums. The conventions of its sync interface
instead:

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Connector | one DIN **SYNC** socket (rear switch: master OUTPUT / slave INPUT), documented as **pin 1 RUN/STOP, pin 2 GND, pin 3 TEMPO CLOCK, pin 4 TAP**. The switch turns pins 1 and 3 round; pin 4 is not switched, so TAP works, and the panel's TAP comes out, in both positions. In slave the 606's start/stop and tempo follow the socket | documented |
| C2 | Clock rate | 24 pulses per quarter note | code (6, 3, 8 or 4 clocks a step for 4, 8, 3 or 6 steps a beat); agrees with the service notes' clock periods at both ends of the TEMPO range |
| C3 | Tempo source | an analogue oscillator set by the TEMPO knob. The knob is **not read by the CPU**; the ROM only counts clock edges on one port-A line and applies a software prescale | code |
| C4 | Pedal | a start/stop pedal jack | documented |
| C5 | Trigger outs | two, for the high and low tom, both analogue: +14 V in the specifications, +15 V in the text; 20 ms pulses | documented |

## Messages

None: the TR-606 has no MIDI. The signals on the DIN SYNC socket and the trigger jacks take their place.

### DIN SYNC / status lines

The sync/transport signals reach the CPU on port A while no panel column is driven (the status gate open). The
CPU's use of each bit is read from the code; the physical SYNC pin behind each bit is **documented** by the service
notes.

| ID | PA bit | Signal | 606 SYNC pin (documented) | Tag |
|---|---|---|---|---|
| D1 | 0 | START/STOP, read as a level | pin 1 (RUN/STOP) | documented; code |
| D2 | 3 | TEMPO CLOCK, counted as rising edges (24 to a quarter note) | pin 3 (TEMPO CLOCK) | documented; code |
| D3 | 2 | wired, but not used by the sequencer: the 606 has no RESET line (unlike the 808's RESET & START) | pin 5 (not named in the socket's pin list) | documented; code |
| D4 | 1 | an edge sets flag F1 — the **TAP** input (panel SW24; the 606 does have a TAP button) | pin 4 (TAP), in either position of the SYNC switch | documented; code |

### Trigger outputs

| ID | Output | Follows | Tag |
|---|---|---|---|
| T1 | the two trigger outputs (HT, LT) | the programmed high-tom and low-tom rows; the common analog voice trigger is raised on port I bit 2 inside the interrupt | documented; code |
| T2 | what drives the output circuits | analogue, from hardware: the program has no routine for them beyond the instrument bits and the common trigger | documented; inferred |

## Where the unit differs from the documents

What the program does with the documented signals, read from the code; nothing here was checked on a real unit.

| ID | Item | What the program does | Tag |
|---|---|---|---|
| X1 | START/STOP | read as a **level** (RAM `$0B` bit 0, tested at `$28C`, `$32C`, `$751`, `$7A6`); START needs no edge | code |
| X2 | RESET & START (the 808's DIN pin 4) | the 606 has **no RESET line**: port-A bit 2 is wired to pin 5 but the sequencer ignores it, so the 808's reset-and-start has no counterpart | documented; code |
| X3 | TEMPO | the TEMPO knob is not read by the CPU; the ROM only counts edges on port-A bit 3 (→ flag F0) and applies a software prescale. The internal oscillator and DIN-sync-in both arrive on this one line | code |
| X4 | DIN-sync OUT | there is **no CPU-generated DIN-sync-out routine** in the ROM; the sync-out clock/run is inferred to be hardware-derived from the same oscillator and START/STOP latch as the 808 | code; inferred |
| X5 | Cassette / tape | there is **no cassette-tape save/load routine** in the ROM | code |
| X6 | Common trigger timing | the common analog voice trigger is raised **inside the ~1.8 ms interrupt** (not from the main loop as on the 808), so every hit is aligned to the scan grid | code |
