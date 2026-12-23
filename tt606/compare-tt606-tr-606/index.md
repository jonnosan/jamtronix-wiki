# TT-606 vs TR-606: the clone and the original

The Cyclone Analogic TT-606 "Drum Drone" is a modern take on Roland's TR-606 Drumatix (1981). It keeps the
606-style analogue drum voices and the step-programming feel, but the digital side is entirely its own. This page
compares the two: the TT-606 as documented in this folder (from its MIDI traffic and editor; its firmware was not
read) against the TR-606 as read from its mask ROM (see [tr-606/](https://wiki.jamtronix.com/tr-606/index.md)).

The short version: the TR-606 is a closed 4-bit mask-ROM machine with **no MIDI** — it talks only DIN sync and
triggers, and its 32 patterns live in battery RAM reachable only by a bench fixture. The TT-606 is a MIDI
instrument running updatable firmware (Cyclone's RezOSDrum), with more voices, far more memory, and a full MIDI
backup/restore protocol. The homage is in the sound, not the firmware.

## Side by side

| ID | Dimension | TR-606 (1981) | TT-606 (Cyclone) | Tag |
|---|---|---|---|---|
| C1 | Controller | NEC **µPD650C-128**, 4-bit µCOM-43, 2 KB **mask ROM** (unchangeable) | runs Cyclone's **RezOSDrum v1.0**, an updatable OS (the chip was not identified; firmware not read) | code / documented |
| C2 | Analogue voices | **7**: BD, SD, Low/High Tom, Cymbal, Open/Closed HH, + a shared Accent | **9**: the same seven plus **Rim Shot (RS) and Clap (CP)** | documented |
| C3 | Pattern memory | **32 patterns**, 16 steps, and **8 tracks** of 64 bars (up to 256 by using the next tracks' memory), in two battery-backed SRAMs | **64 patterns** (4 pages × 16), **1–64 steps each with a fill**, **9 tracks** of up to 240 bars | documented |
| C4 | Inter-device link | **DIN sync in/out** + trigger outputs; **no MIDI** | **DIN MIDI** IN and OUT/THRU; per-voice outputs | code / documented |
| C5 | External access to patterns | **none** — the only non-panel path is a write-only factory loader needing a bench fixture (C7) | a **full MIDI SysEx backup/restore** protocol: connect, TAP-held unlock, stream patterns; 597/597 packets, confirmed on a unit | code / measured 22 Nov 2026 |
| C6 | Note numbering over MIDI | **not applicable** (no MIDI) | triggered over MIDI; the manual has **RS and CP swapped** (note 37 = clap, 39 = rimshot) | code / measured 22 Nov 2026 |
| C7 | Hidden / factory access | a **write-only loader**, entered by a line held high at reset, fills pattern RAM from the input port under an external strobe (shared design with the TR-808/TB-303) | the backup/restore protocol is serial-number-locked and refuses a restore unless TAP is held; the packet after the unlock is dropped | code / measured 22 Nov 2026 |
| C8 | Updatability | **mask ROM — not updatable** | RezOSDrum is field-updatable (not studied here) | code / — |

## What the clone kept

- **The 606 drum palette and the step-programming model** — the same analogue-style kick, snare, toms, cymbal and
  hats, programmed as 16-step patterns chained into songs/tracks. **[documented]**

## What the clone changed

- **MIDI, where there was none.** The TR-606's firmware has no MIDI code at all; the CPU only counts a sync/tempo
  clock edge on one input line and raises trigger pulses — DIN sync and triggers are its whole external world.
  The TT-606 is a MIDI instrument: it is played, clocked, backed up and restored over MIDI, with a decoded SysEx
  protocol that runs without Cyclone's own editor. **[code / measured 22 Nov 2026]**
- **Two more voices and far more memory.** RS and CP are added (C2), patterns double to 64 with variable length
  and fills, and tracks grow to 240 bars (C3) — none of which the original's 2 KB program and two small SRAMs
  could hold. **[documented]**
- **Patterns you can get at.** On the TR-606 the pattern RAM is battery-backed and reachable only from the front
  panel or a write-only bench loader; there is no way to read a pattern out. The TT-606 streams patterns both ways
  over MIDI (serial-locked), which is how its backups work. **[code / measured 22 Nov 2026]**

## What survives of the original firmware

Nothing at the code level: different processor, different memory, and a MIDI protocol the original never had. The
TT-606 is a **re-implementation of the TR-606's sound and workflow on a modern, MIDI-capable platform**, the same
relationship the Behringer TD-3 has to the TB-303 ([that comparison](https://wiki.jamtronix.com/td-3/compare-td-3-tb-303/index.md)). For how the
original's own firmware relates to its siblings, see the
[µPD650C family comparison](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md).

Full detail: [TR-606](https://wiki.jamtronix.com/tr-606/index.md) (the original, read from its mask ROM) and the rest of this
[TT-606 folder](https://wiki.jamtronix.com/tt606/index.md).
