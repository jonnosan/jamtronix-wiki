# Akai XE8: hardware

No service manual, schematic or board photo was found. Connectors and specifications are from Akai's
[operator's manual](https://www.manualslib.com/manual/999905/Akai-Xe8.html) and a
[Music Technology review](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT MIX | out | 1/4" jack | mono unbalanced: all 16 sounds mixed | documented |
| IO2 | OUTPUT INDIVIDUAL 1–8 | out | eight 1/4" jacks | mono unbalanced each; every sound also stays on the mix | documented; reported (mono, on the mix too: [Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)) |
| IO3 | PHONES (front) | out | 1/4" stereo jack | the mono mix on both sides; level by VOLUME | documented |
| IO4 | MIDI IN, OUT, THRU | in; out | 5-pin DIN | MIDI | documented |
| IO5 | EXTERNAL SLOT 1 (front), 2 (rear) | in | card slots | Akai ROM sound cards; never inserted or pulled with the power on | documented |
| IO6 | Power | in | mains lead | AC mains, 120, 220 or 240 V by region; no DC input | documented |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

No chip is identified; the boxes are the functions the manual names. Digital up to the converters, analogue after.

```mermaid
flowchart LR
  midi([MIDI, panel]):::ext -.-> cpu["CPU, not identified; battery-backed RAM"]:::dig
  cpu -.-> eng["custom sound IC, 8 voices"]:::dig
  rom["1 MB internal ROM"]:::dig --> eng
  cards([2 card slots, 1 MB each]):::ext --> eng
  eng --> dac["16-bit conversion"]:::conv --> outs([mix, 8 individual, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound IC, stock firmware

```mermaid
flowchart LR
  note([note, velocity]):::ext -.-> mod["key or velocity modulation"]:::dig
  smp["sample: forward or reverse"]:::dig --> pitch["tune, fine tune, pitch sweep"]:::dig --> amp["level, hold, decay"]:::dig --> out["mix and one individual output"]:::conv
  mod -.-> pitch
  mod -.-> amp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 8 notes at once from 16-bit linear PCM at 32 or 44 kHz | digital, a custom IC | documented |
| K2 | Pitch | coarse −8 to +7, fine tune; a decaying pitch sweep up or down, with depth and time each scaled by key or velocity | digital | documented |
| K3 | Level | volume, a hold time of 4 ms steps, a decay; key or velocity scaling | digital | documented |
| K4 | Output assign | free (to the output with the lowest decay level) or fixed per sound; sounds sharing an output cut each other | digital | documented |
| K5 | Filter, effects | none | — | documented (none listed) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | not known |
| P2 | Sound | 16-bit linear PCM, 32 or 44 kHz; 8 notes; a custom IC | documented |
| P3 | Sample memory | internal ROM, 16 sounds, 1 MB; each card up to 16 sounds, 1 MB; 3 MB in all | documented; reported (1 MB per card: [Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)) |
| P4 | User memory | 32 programs of 16 sounds, battery-backed; the lithium battery lasts about 3 years | documented |
| P5 | Display | two 2-digit 7-segment LEDs (DATA, SOUND NO) | documented |
| P6 | Size, weight | 483 × 44 × 300 mm, 3.6 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | CPU | — | not known |
| H2 | not identified ("custom-designed IC") | sound | — | documented (that it is custom) |
| H3 | µPD78C10, 2 × TMP82C37, TMW4007, TMW4008 | the XR10's CPU, DMA and gate arrays: a lead for the XE8, not seen in one | `7F00`–`7FFF` on the XR10 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)); the XE8 link inferred |

## Memory map

Not known for the XE8. The XR10's, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)
(reported), for comparison once a board is seen. MAME gives the addresses and marks the TMW4007 at `7F00` and the TMW4008 at `7F80`; which chip answers each range below is inferred from those marks:

| ID | Address range | Contents (XR10) | Tag |
|---|---|---|---|
| A1 | `0000`–`7FFF` | program ROM | reported |
| A2 | `7F01`–`7F1F` | per-voice ROM bank and rate (TMW4007, inferred) | reported |
| A3 | `7F40`–`7F6F` | the two DMA controllers | reported |
| A4 | `7F80`–`7FC5` | volumes, envelope rates, key on/off, LEDs (TMW4008, inferred) | reported |
| A5 | `8000`–`FFFF` | battery-backed RAM | reported |

## Sources

Akai's operator's manual, a review, and MAME's XR10 driver for the comparison. Full list in [sources.md](https://wiki.jamtronix.com/xe8/sources/index.md).
