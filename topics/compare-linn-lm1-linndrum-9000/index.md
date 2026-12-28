# Linn LM-1, LinnDrum and Linn 9000: block diagrams compared

Three generations of one idea: read a recorded drum from a chip and turn it into sound with a companding converter. What changed each time is **how many
converters and clocks there are, and who sets the pitch**.

| ID | Unit | Year | Plan | Firmware looked at |
|---|---|---|---|---|
| M1 | [LM-1](https://wiki.jamtronix.com/lm-1/index.md) | 1980 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)) | a clock and converter for every drum | 3.1, start only |
| M2 | [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md), often called "LM-2" | 1982 (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) | three clocks and three converters, shared | 2.1, 3.1, in part |
| M3 | [Linn 9000](https://wiki.jamtronix.com/linn-9000/index.md) | 1984 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)) | a clock and converter for every voice, set by the processor; sampling | 5.17, 6.62, in part |

Each folder holds the evidence. No unit was tested for this page.

Rivals of the same years have their own folders: the [Oberheim DMX](https://wiki.jamtronix.com/dmx/index.md) (a clock and converter on each of eight voice cards, as on the LM-1), the [E-mu Drumulator](https://wiki.jamtronix.com/drumulator/index.md) (one shared converter) and the [Sequential Drumtraks](https://wiki.jamtronix.com/drumtraks/index.md) (six channels, a converter each).

## The sound path, side by side

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or knob]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control. In more detail: [LM-1](https://wiki.jamtronix.com/lm-1/hardware/index.md#block-diagrams), [LinnDrum](https://wiki.jamtronix.com/linndrum/hardware/index.md#block-diagrams),
[Linn 9000](https://wiki.jamtronix.com/linn-9000/hardware/index.md#block-diagrams).

**LM-1**: ten separate circuits in version 1, nine in versions 2 and 3

```mermaid
flowchart LR
  k([a pitch knob each]):::ext -.-> r["each drum: clock, EPROMs"]:::dig --> d["AM6070 each"]:::conv --> f["filter: bass, toms, congas (not version 1)"]:::ana --> m["mixer"]:::ana --> out([stereo, 12 single outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**LinnDrum**: three circuits

```mermaid
flowchart LR
  a["8 drums in turn: one fixed clock, EPROMs"]:::dig --> ad["AM6070"]:::conv --> sh["8 sample-and-holds; bass filter, hi-hat amplifier"]:::ana --> m
  s["snare, sidestick: clock, EPROMs"]:::dig --> sd["AM6070"]:::conv --> m
  t["toms, congas: clock, EPROMs"]:::dig --> td["AM6070"]:::conv --> f["filter"]:::ana --> m
  k([6 tuning knobs]):::ext -.-> s & t
  m["mixer"]:::ana --> out([stereo, single outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**Linn 9000**: separate circuits again, steered by voltages

```mermaid
flowchart LR
  c["8088, DACs"]:::conv -.->|"pitch"| r
  c -.->|"level"| d
  r["each voice: clock, EPROMs"]:::dig --> d["AM6070 each"]:::conv --> l["low-pass; filter on toms, congas"]:::ana --> m["mixer"]:::ana --> out([stereo, 18 single outs]):::ext
  i([sampling input]):::ext --> x["ADC (option)"]:::conv --> w["RAM, DMA (option)"]:::dig --> d
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

## Which stages exist as circuits

| ID | Stage | LM-1 v1 | LM-1 v2, v3 | LinnDrum | Linn 9000 | Tag and evidence |
|---|---|---|---|---|---|---|
| S1 | Sound generators | 10 | 9 | 3 | one per voice, 13 voices | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)) |
| S2 | Sample clocks | one per generator | one per generator | 3 | one per generator, and 4 for custom sounds | documented |
| S3 | Pitch set by | a knob for each drum | a knob for each drum | knobs on snare, toms and congas; the rest fixed | the processor, stored with the sequence | documented; reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| S4 | Converters (AM6070) | one per generator | one per generator | 3 | one per generator, and one inside the sampling option | documented |
| S5 | Sample-and-holds in the sound path | no | no | **8**, to separate the shared drums | no (40, but for control voltages) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| S6 | Loudness steps | 2 on five drums | 2 on five drums | up to 3 | 8, from the pads | documented; reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/), [linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| S7 | Bass filter | no | **yes**, CEM3320 | **yes**, CEM3320 | no | documented |
| S8 | Tom and conga filter | no | **yes**, CEM3320 | **yes**, CEM3320 | **yes**, CEM3320 | documented |
| S9 | Hi-hat envelope | works on the converter's reference | as version 1 | works on a CEM3360 amplifier | works on the converter's reference | documented |
| S10 | Hi-hat decay | open and closed, one knob | as version 1 | open and closed, one knob | 8 steps, stored | documented; reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| S11 | Toms and congas share | nothing | one generator for all four | one generator for all five | two generators for toms, two for congas | documented |
| S12 | Cymbals | no | no | ride, crash | two rides, two crashes | documented |
| S13 | Sampling, custom sounds in RAM | no | no | no | **yes** (option) | documented |
| S14 | Mixer | 13 faders, 3-way pan switches | as version 1 | volume and pan sliders | sliders and pan pots; levels are read and sent by the processor | documented |
| S15 | Sound processor (DSP), effects | no | no | no | no | documented |

### What each has that another lacks

| ID | Question | Answer |
|---|---|---|
| W1 | What did the LinnDrum lose from the LM-1? | A pitch knob for every drum and a converter of its own for every drum. Eight drums now run at one rate |
| W2 | What did it gain? | Ride and crash, a third tom, a sidestick, trigger inputs, tuning by voltage, sliders for pan |
| W3 | What did the 9000 bring back? | A clock and a converter for every voice |
| W4 | What is new in the 9000? | Pitch, level and hi-hat decay as voltages from the processor, so they can be stored; velocity pads; sampling; disk; MIDI |
| W5 | What do all three share? | AM6070 converters whose reference current sets the loudness, samples as raw bytes in EPROM, 48 steps to a quarter note, and an output for each drum |
| W6 | Do they share sounds? | The 9000's hi-hat and conga chips hold the LinnDrum's data ([comparison](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#sample-eproms)). The LM-1's use smaller chips |

## Processor and firmware

| ID | Item | LM-1 | LinnDrum | Linn 9000 | Tag |
|---|---|---|---|---|---|
| F1 | CPU | Z80, about 1.79 MHz | Z80, 2 MHz | 8088, 5 MHz | documented |
| F2 | Program | 6 KB | 8 KB | 80 KB | documented; code |
| F3 | Memory for patterns | 4 KB, or 8 | 8 KB | 32 KB, or 128 | documented |
| F4 | Patterns | 100 | 98, of which its manual describes 49 | 50 drum and 50 MIDI sequences | documented; code |
| F5 | MIDI | none | none | In, Out, Thru; follows MIDI clock in 6.62, not in 5.17 | documented; code |
| F6 | Sync | tape tones, clock pulses | 0–5 V square wave | tape tones, MIDI clock (6.62) | documented; code |
| F7 | Storage | cassette | cassette | cassette, floppy (option) | documented |
| F8 | Updated by | new EPROMs | new EPROMs | new EPROMs | documented |

## Not known

| ID | Question |
|---|---|
| Q1 | What the LM-1's program does beyond its manuals: it has not been read |
| Q2 | Exact sample rates: all three vary with a knob, trimmer or voltage, and none was measured |

## Sources

Each folder's sources page lists everything: [LM-1](https://wiki.jamtronix.com/lm-1/sources/index.md), [LinnDrum](https://wiki.jamtronix.com/linndrum/sources/index.md), [Linn 9000](https://wiki.jamtronix.com/linn-9000/sources/index.md). This page leans most on the
makers' service manuals, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp), [linn9000fs](https://sourceforge.net/projects/linn9000fs/), [linndrumcass](https://sourceforge.net/projects/linndrumcass/) and [joebritt/luma1](https://github.com/joebritt/luma1).
