# Future Retro Zillion

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Future Retro (2014) |
| I2 | Model(s) covered | Zillion: a single-track algorithmic MIDI sequencer modelled on the Triadex Muse (counters and a 32-bit shift register), with no sound of its own; MIDI in, thru and out, a 2-line display, four soft keys, +/− and a circular touch pad |
| I3 | Firmware studied | **none read.** The original OS and V1.02 as documented |
| I4 | Units examined | none for this write-up: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manual and the V1.02 addendum restated; no chart or SysEx is published | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not yet studied (no firmware read) | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the firmware sits in a socketed, pre-programmed processor (U2); the part is not identified | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | updates are a chip swap; the power-on reset; the serial-number display | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | one saved setup and 83 user scales in non-volatile memory; not decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: 16 modes chosen on the touch pad, the save and reset prompts, from the manual; no script can navigate it | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **No stored patterns**: the sequence is computed live from counters and a 32-bit shift register, as in the Triadex Muse; melody, rhythm, velocity and theme each take their bits from chosen counters or register taps, and the theme feeds the register back | documented |
| F2 | The shift register's feedback is one of **36 "parity" types** per soft key; which logic each number selects is not published ([elektronauts thread](https://www.elektronauts.com/t/future-retro-zillion/16404?page=2)) | documented (36 types); reported (the AND/OR/XOR reading) |
| F3 | **The firmware is in a socketed, pre-programmed processor (U2)**: an update is a chip swap, with no update over MIDI | documented ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), seen as a search excerpt only) |
| F4 | **Holding − at power-on** resets everything and shows the **unit's serial number** while held | documented |
| F5 | MIDI in takes clock (follow Start, Stop and tempo) and notes (enter scale notes or transpose); no program change, CC or SysEx is documented; Continue and Song Position Pointer are not mentioned | documented |
| F6 | No alternative firmware, firmware file, schematic, SysEx or reverse-engineering project was found; the processor part is not identified | inferred (searched 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Future Retro Zillion: documented MIDI implementation

What the maker documents, restated. There is no MIDI implementation chart and no SysEx document.

## Sources

The Zillion owner's manual (2014) and the two-page addendum (the RND source and OS V1.02's channel modes). Details in
[sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | DIN MIDI IN, MIDI THRU (a copy of everything at IN), MIDI OUT; no USB | documented |
| N2 | Channels | four MIDI OUT channel slots and four MIDI IN channel slots on the soft keys; one of each is active, and switching slots live moves the output to another channel | documented |
| N3 | Sync | Internal or External clock, crossed with what MIDI OUT sends (notes only, or notes and clock): four settings in the Sync mode | documented |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on/off | the generated melody, on the active MIDI OUT channel; velocity from the Velocity part (16 even steps) | manual | documented |
| T2 | Clock | when the Sync setting includes clock out | manual | documented |
| T3 | Channel from the pattern (V1.02) | MIDI OUT channel modes **VL1** (the Velocity part picks the channel, velocity fixed at 127), **VL2** (it picks both), **THM** (the Theme part picks it), **RND** (a random channel 1–16) | addendum | documented |

### Received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Clock, Start, Stop | with External sync, the master's Start and Stop start and stop it and its clock sets the tempo; the display shows that sync is external and the internal tempo can't be edited | manual | documented |
| R2 | Note on | on the active MIDI IN channel, while the Note, Pitch or X (global transpose) field of Program mode is selected, whatever mode is showing: enters a scale pitch or the transpose | manual | documented |

## Where the unit differs from the documents

Nothing has been checked on a unit. Not documented either way: whether Start and Stop are sent with clock out, and
whether Continue or Song Position Pointer do anything. Counters reset on stop and start (documented), so it plays
from the top (inferred).


# Future Retro Zillion: undocumented MIDI

**No firmware has been read for this device yet**, so nothing here comes from the code. The firmware is only in the
processor itself (no update file exists), so a read needs the part identified first.

## Summary

- Against the usual targets: **test mode**: none known (the only documented power-on key is the reset, which shows
  the serial number); **screen read** and **button press** over MIDI: none known. **Not yet looked**: no code read.
- No SysEx is documented, so a settings backup over MIDI is not available (documented: absence).

## Messages

None found yet.

## How it was found

Not yet studied.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware handle any SysEx (an identity reply, a settings dump)? |
| Q2 | With clock out on, does it pass the master's clock through or make its own, and does it send Start and Stop? |
| Q3 | Does it act on Continue or Song Position Pointer? |
| Q4 | Which logic does each of the 36 parity types apply? |


# Future Retro Zillion: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | four soft keys under a 2-line display, + and − keys, a circular touch pad (modes when no soft key is held; fast value changes while one is held), one tempo LED | documented |
| H2 | I/O | DIN MIDI IN, THRU, OUT; no USB, CV, gate or audio | documented |
| H3 | Power | 9 V DC, centre positive, 45 mA; a slide power switch | documented |
| H4 | Processor | a socketed, pre-programmed part at U2 that holds the firmware; type not identified | documented ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), search excerpt) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | U2, not identified | processor with the firmware | — | documented (its role) |

No teardown, schematic or board photo was found.

## Memory map

Not known: no firmware has been read and no schematic is published.

## Sources

The owner's manual and the chip installation instructions (details in [sources.md](sources.md)). No schematic.


# Future Retro Zillion: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | The firmware is inside a socketed, pre-programmed processor (U2); a new OS comes as a new chip ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), seen as a search excerpt only) | documented |
| B2 | Versions: the original OS, and **V1.02**, which adds the VL1, VL2, THM and RND MIDI OUT channel modes; the addendum also adds the RND source | documented |
| B3 | No firmware file is published that we could find, so the only copy is in the chip; whether the part allows its memory to be read out is unknown | inferred |

## Boot sequence

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | none | the last saved setup and user scales are recalled | documented |
| K2 | − | **hard reset**: factory settings, and every note of every user scale set to C2; the **serial number** shows while − is held. Nothing is stored until a save | documented |

No test mode is documented.

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Open the unit and swap the processor at U2 for the new one (no update over MIDI) | documented (search excerpt) |
| U2 | Recovery: fit the old chip again | inferred |
| U3 | Custom firmware would need the part identified, and either its code read out or a new firmware written from scratch | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which processor is at U2, and is its memory read-protected? |
| Q2 | Where the version number shows (none is documented) |


# Future Retro Zillion: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](boot-and-firmware.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Non-volatile memory | one setup (every mode's four slots and sources) and user scales 17–99 | Save Everything (Playback, +, +); recalled at power-on | documented |

Edits are lost at power-off unless saved (documented). There is no card, and no SysEx dump is documented, so nothing
leaves the unit.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | User scale | 8 notes, each a pitch; scales 17–99 | documented (contents); not decoded |
| F2 | Setup | tempo, swing, direction, loop, transpose, scale choice (four slots each), the melody/rhythm/velocity/theme sources, the parity types, MIDI channels, sync | documented (contents); not decoded |


# Future Retro Zillion: menu map

The front panel's 16 modes and its save and reset prompts, from the owner's manual and the V1.02 addendum;
**nothing was watched on a unit and no firmware was read.** The map is complete: every mode is one page whose four
soft keys pick a slot or a source. Touching the circular pad (no soft key held) jumps to the mode at that position:
mode 1 at one o'clock, then clockwise. The paths below name the mode touched.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route zillion STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Power switch (rear) | power | none | documented |
| C2 | Touch pad, no soft key held | choose a mode by position (16 around the circle) | none | documented |
| C3 | Touch pad, a soft key held | change that value fast (clockwise up, anticlockwise down; crossing 12 o'clock jumps about 50) | none | documented |
| C4 | Soft keys 1–4 | choose a slot or source; held, edit it (the change takes effect on release); in Playback: Stop, Start, Hold, Step | Start/Stop from the master's clock in External sync | documented |
| C5 | +, − | step the selected value; in Playback, open the save (+) or soft reset (−) prompt and answer it | none | documented |
| C6 | LED | blinks on quarter notes | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> playback: power
    off --> hard_reset: − held
    hard_reset --> playback: − released
    playback --> save: +
    save --> playback: + or −
    playback --> soft_reset: −
    soft_reset --> playback: + or −
    playback --> mode: touch pad
    mode --> playback: touch Playback
```

## States

### Playback and prompts

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `playback` | top line: the playback state and the note being generated | (home) | Stop, Start (restarts if playing), Hold (mutes notes, the algorithm keeps running), Step | documented |
| S2 | `save` | `Save Everything?` | + | + saves the setup and user scales; − cancels | documented |
| S3 | `soft-reset` | `Initialize Setup` | − | + loads the factory setup (user scales kept); − cancels | documented |
| S4 | `hard-reset` | the unit's serial number | power-on: − | nothing: factory setup and every user-scale note to C2 | documented |

### Modes (one page each)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `mode.tempo` | four tempos, a triangle on the active one; `Sync To External` instead when synced | Tempo | 25–250 BPM | documented |
| S6 | `mode.swing` | four swing values | Swing | 50–75 % | documented |
| S7 | `mode.direction` | four arrows, the playing one solid | Direction | forward or back, taken in turn at each loop point | documented |
| S8 | `mode.loop` | four loop points (`b` beats, `B` bars) | Loop | 1–16 beats, 1–64 bars, or `FRE` | documented |
| S9 | `mode.transpose` | four transpose values | Transpose | up to 36 semitones, added to X | documented |
| S10 | `mode.scale` | the scale's name or user number | Scale | four scale slots, 1–16 preset, 17–99 user | documented |
| S11 | `mode.program` | Select, Note, Pitch, X | Program | edit user scales 17–99 (pitch per note), the global transpose X; MIDI notes can enter Note, Pitch or X | documented |
| S12 | `mode.melody` | four sources (`C` counters, `S` register taps, OFF, ON, RND) | Melody | 3 bits pick the scale note, the 4th the octave | documented |
| S13 | `mode.rhythm` | two sources, density, gate type | Rhythm | the rest/note/sustain states, density 0–255, GT1/GT2/S/H | documented |
| S14 | `mode.velocity` | four sources | Velocity | a 4-bit velocity | documented |
| S15 | `mode.theme` | four sources | Theme | the bit fed into the shift register | documented |
| S16 | `mode.shift-register` | the register's state (blank while stopped), four parity types | Shift Register | 1–36 per soft key | documented |
| S17 | `mode.midi-out` | four MIDI OUT channels | MIDI Out | 1–16; with V1.02 also VL1, VL2, THM, RND | documented |
| S18 | `mode.midi-in` | four MIDI IN channels | MIDI In | 1–16 | documented |
| S19 | `mode.sync` | top line internal or external; bottom line notes, or notes and clock | Sync | the four combinations, with + and − | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `playback` | the saved setup is recalled | none | documented |
| M2 | `off` | power-on: − | `hard-reset` | | none | documented |
| M3 | `hard-reset` | − released | `playback` | | none | inferred |
| M4 | `playback` | + | `save` | | none | documented |
| M5 | `save` | + | `playback` | saves | none | documented; inferred (where it returns) |
| M6 | `save` | − | `playback` | cancels | none | documented; inferred (where it returns) |
| M7 | `playback` | − | `soft-reset` | | none | documented |
| M8 | `soft-reset` | + | `playback` | factory setup loaded | none | documented; inferred (where it returns) |
| M9 | `soft-reset` | − | `playback` | cancels | none | documented; inferred (where it returns) |
| M10 | any | Playback | `playback` | touch the pad's Playback position, no soft key held | none | documented |
| M11 | any | Tempo | `mode.tempo` | touch the pad at that mode | none | documented |
| M12 | any | Swing | `mode.swing` | | none | documented |
| M13 | any | Direction | `mode.direction` | | none | documented |
| M14 | any | Loop | `mode.loop` | | none | documented |
| M15 | any | Transpose | `mode.transpose` | | none | documented |
| M16 | any | Scale | `mode.scale` | | none | documented |
| M17 | any | Program | `mode.program` | | none | documented |
| M18 | any | Melody | `mode.melody` | | none | documented |
| M19 | any | Rhythm | `mode.rhythm` | | none | documented |
| M20 | any | Velocity | `mode.velocity` | | none | documented |
| M21 | any | Theme | `mode.theme` | | none | documented |
| M22 | any | Shift Register | `mode.shift-register` | | none | documented |
| M23 | any | MIDI Out | `mode.midi-out` | | none | documented |
| M24 | any | MIDI In | `mode.midi-in` | | none | documented |
| M25 | any | Sync | `mode.sync` | | none | documented |
| M26 | `playback` | soft key 2 | same | starts, or restarts from the top | Start, with External sync | documented |
| M27 | `playback` | soft key 1 | same | stops; counters reset | Stop, with External sync | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Keep the current settings | `save` | + | documented |
| T2 | Follow an external clock | `mode.sync` | + or − to an External setting | documented |
| T3 | Enter a scale from a keyboard | `mode.program` | select Note, play the notes, + after each | documented |
| T4 | Start from the factory setup | `soft-reset` | + | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `hard-reset` | factory setup and every user scale's notes set to C2 (stored only when saved) | documented |
| K2 | `soft-reset` | the setup returns to factory (user scales kept), once + is pressed | documented |
| K3 | `off` | anything unsaved is lost at power-off | documented |

## Remote navigation

No. MIDI in carries only clock, Start, Stop and notes (for scale entry and transpose); no message changes mode, and
nothing about the panel is sent back. Playback is one touch away from any mode, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | Where the save and reset prompts return to (assumed Playback) |
| Q2 | Whether the hard reset needs a save to stick (the manual implies so) |
| Q3 | Whether any hidden page or test mode exists: no firmware was read |


# Future Retro Zillion: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Zillion owner's manual | 2014, 36 pages | [Future Retro](https://cdn.shopify.com/s/files/1/0991/7189/3538/files/Zillion_Owners_Manual.pdf) (linked from [future-retro.com](https://www.future-retro.com/)) | the modes, MIDI, sync, saving and resets |
| D2 | Zillion addendum | 2 pages: the RND source; OS V1.02 | [Future Retro](https://cdn.shopify.com/s/files/1/0991/7189/3538/files/zillionaddendumv102.pdf) | V1.02's MIDI OUT channel modes, RND |
| D3 | Zillion chip installation instructions | — | [manualmachine.com copy](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions) (refuses scripts; read as a search excerpt) | the socketed processor at U2 |

## Firmware builds read

None. No firmware file is published.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [elektronauts: Future Retro Zillion thread](https://www.elektronauts.com/t/future-retro-zillion/16404?page=2) | owners on the algorithm: the shift register and its AND/OR/XOR feedback |
| A2 | [CDM, 2014](https://cdm.link/2014/06/zillion-generative-step-sequencer-future-retro-loads-possibilities-performance-tools/) | the launch |

We found no alternative firmware, firmware file, schematic, teardown, SysEx specification or reverse-engineering
project. The device is not listed on [altstrument.org](https://altstrument.org/).
