# AVE-100: hardware

No schematic or service manual has been seen. Everything below is read from the V1.2.0 firmware image, unless tagged
otherwise.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIC/LINE (XLR) | in | XLR / 1/4" combo | mono (balanced/unbalanced not stated) | Mic preamp, 2.14 kΩ, switchable 48 V phantom |
| IO2 | MIC/LINE (jack) | in | same combo socket | mono (balanced/unbalanced not stated) | 1 MΩ, skips the preamp |
| IO3 | OUTPUT LEFT, RIGHT | out | 2 × 1/4" | mono (balanced/unbalanced not stated) each | 100 Ω |
| IO4 | Headphones | out | 3.5 mm TRS | stereo (balanced/unbalanced not stated) | 32 Ω |
| IO5 | AUX IN | in | 3.5 mm TRS | stereo (balanced/unbalanced not stated) | Backing track |
| IO6 | OTG | in, out | USB (type not stated) | USB audio | whether it can power the unit: not stated |
| IO7 | 9V | in | DC barrel (9 V) | DC power | Centre negative, at least 500 mA |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

One processor does all the processing. The analogue stages and the converters have not been identified; two stereo pairs in and one out are read from the code, and which pair takes which input is inferred.

```mermaid
flowchart LR
  mic(["MIC/LINE combo"]):::ext --> pre["mic preamp (XLR only), GAIN, 48 V"]:::ana --> ad["A/D, 2 stereo pairs"]:::conv --> cpu["i.MX RT10xx"]:::dig --> da["D/A, stereo"]:::conv --> out["output drivers"]:::ana --> o(["OUTPUT L and R, headphones"]):::ext
  aux(["AUX IN"]):::ext --> ad
  cpu <--> usb(["OTG: USB audio"]):::ext
  cpu <--> ram["SDRAM"]:::dig
  fl["QSPI flash"]:::dig -.-> cpu
  pan(["knobs, switches, pads, keys"]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the i.MX RT, stock firmware

From the V1.2.0 code (see [Audio path](#audio-path)). The place of mic compression and anti-feedback in the voice chain is inferred, and so is where the looper sits.

```mermaid
flowchart LR
  v["voice, mono"]:::dig --> d["anti-feedback, compression"]:::dig --> pc["pitch correction"]:::dig --> hm["harmony"]:::dig --> fx["echo and reverb"]:::dig --> mix["output mix"]:::dig --> o["D/A"]:::conv
  fx <--> lp["looper"]:::dig
  aux["AUX, Vocal Erase"]:::dig --> duck["ducker"]:::dig --> mix
  up["USB playback"]:::dig --> duck
  det["pitch detector, key"]:::dig -.-> pc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. No published custom firmware.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | none: it processes the voice; the looper plays back what was recorded | digital | code; documented |
| BB2 | Pitch correction | detector, then a ratio limited to about ±1.15 semitones (see [Pitch correction](#pitch-correction)) | digital | code |
| BB3 | Harmony | one voice made from the corrected voice: +3rd, unison or +6th | digital | code; documented |
| BB4 | Echo and reverb | echo at a fixed 397 ms, the knob setting level and feedback; reverb | digital | code; documented |
| BB5 | Looper | up to about a minute, in SDRAM; lost at power-off | digital | code; documented |
| BB6 | Dynamics | anti-feedback in three strengths; mic compression | digital | documented; inferred (the order) |
| BB7 | Filters | inside the pitch detector and the harmony voice; no user filter or EQ | digital | code |
| BB8 | Conversion | 44.1 kHz; converter parts not identified | converter | code |
| BB9 | Input and output stages | mic preamp with 48 V; the jack side of the combo skips it | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NXP i.MX RT1050 / 1060 / 1064 class, Arm Cortex-M7. The start-up code is NXP's, and it configures 16 FlexRAM banks, which only those parts have | code; the part family inferred |
| H2 | Clock | not set by the application (the boot loader does it) | code |
| H3 | On-chip RAM | FlexRAM split as 224 KB ITCM, 256 KB DTCM, 32 KB OCRAM | code |
| H4 | External memory | SDRAM at 0x80000000, about 26 MB of it zeroed at start-up (probably the looper's buffer); FlexSPI flash at 0x60000000, probably 8 MB | code; inferred (looper, flash size) |
| H5 | Audio | 44.1 kHz, blocks of 16 frames, through SAI1: two stereo converter pairs in, one stereo pair out, plus USB playback | code |
| H6 | Inputs and outputs | XLR/6.35 mm combo (the 6.35 mm side bypasses the mic preamp), 48 V switch, two mono 6.35 mm outputs, 3.5 mm stereo headphones, 3.5 mm AUX IN, USB, 9 V DC centre-negative | documented |
| H7 | Load | the vocal chain runs about 117 to 120 million instructions per second whatever the settings, as harmony and effects are computed even when turned down: about a fifth of a 528 to 600 MHz Cortex-M7 at one instruction per cycle. Cycles not measured | code; run in an emulator, 22 Dec 2026 |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | i.MX RT10xx | everything | | code; inferred (exact part) |
| C2 | SDRAM | looper and data tables | 0x80000000 | code |
| C3 | QSPI flash on FlexSPI | boot loader, application, settings, pad calibration | 0x60000000 | code |

## Memory map

From the start-up code and the image's scatter-load table.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | 0x60000000–0x6000FFFF | boot loader (update mode); not in the update file | inferred |
| M2 | 0x60010000 | the application: vector table first. Most code is copied to ITCM at 0x400 at start-up | code |
| M3 | 0x00000400 | ITCM: most of the code, stored uncompressed in the image | code |
| M4 | 0x20000000 | DTCM: initialised data (compressed in the image), including the USB descriptors and the scale table at 0x200021B0; zeroed RAM from 0x20002800 | code |
| M5 | 0x80000000 | SDRAM: data tables, then about 26 MB zeroed | code |
| M6 | flash 0x100000 | settings: 128 slots of 0x200 bytes, first byte 0xA5 | code |
| M7 | flash 0x111000 | the two pads' calibration values | code |

## Audio path

| ID | Point | Tag |
|---|---|---|
| A1 | The SAI1 interrupt (0xE808) moves 16 frames at a time. Three stereo inputs reach the processing: AUX IN, the mic/line input (summed to mono), and USB playback | code; which converter pair is which inferred from the processing |
| A2 | **Everything is summed into one stereo output**, sent to both output jacks and the headphones alike: processed voice, AUX and USB playback | code |
| A3 | The USB recording carries processed voice plus AUX, **not** USB playback | code |
| A4 | AUX and USB playback share a ducker that lowers them under the voice when it is enabled | code |
| A5 | Vocal Erase works on AUX only: left minus right | code |
| A6 | KeyLearn listens to the mic, AUX and USB playback summed, left side | code |
| A7 | Just before the per-sample call at 0x15594 the inputs sit as floats: voice 0x20002D00, AUX left/right 0x20002D08 / 0x20002D0C, USB playback left/right 0x20002D10 / 0x20002D14 | code |

## Pitch correction

| ID | Point | Tag |
|---|---|---|
| P1 | **Detector** (0x5308): the voice is filtered and taken every 8th sample (5512.5 Hz), in blocks of 120; each new pitch comes from two blocks (43.5 ms), every 21.8 ms. Lags 6 to 75, about 73.5 to 919 Hz; a YIN-like difference function. It runs in a low-priority timer interrupt (GPT1, 0x9740) | code |
| P2 | Above about 840 Hz the detector reads low (an 880 Hz tone reads about 848); within 82 to 350 Hz a steady tone reads within 3 cents | code; run in an emulator, 22 Dec 2026 |
| P3 | **Target** (0x98B0): the pitch in semitones from the key root (0–11); Natural snaps to the nearest of the mode's 7 degrees, Chromatic to the nearest semitone. The result is one ratio, target ÷ detected | code |
| P4 | **Nine modes** in a table at 0x200021B0: major, natural minor, harmonic minor, melodic minor, dorian, phrygian, lydian, mixolydian, locrian. Only major and natural minor can be selected | code |
| P5 | **The ratio is clamped to 0.9357–1.0687** (about ±1.15 semitones; constants at ITCM 0x2D10 / 0x2D14) | code; confirmed in an emulator, 22 Dec 2026 |
| P6 | With the Auto-Tune knob full up the ratio changes within a fraction of a millisecond, but vibrato on a held note is not flattened: it comes out about as deep as it went in, because the detector lags the voice | code; run in an emulator, 22 Dec 2026 |
| P7 | KeyLearn (0x16828) scores 24 keys (12 major, 12 minor), shows the best as a root and major/minor, then clears: a one-off key estimate, not a note follower | code |
| P8 | Harmony (+3rd, unison, +6th) is computed all the time; its knob sets only its level | code; run in an emulator, 22 Dec 2026 |

## Sources

No schematic or service manual. The firmware build and the manual are listed in [sources.md](https://wiki.jamtronix.com/ave-100/sources/index.md).
