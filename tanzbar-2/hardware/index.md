# MFB Tanzbär 2: hardware

From the Tanzbär 2 operating manual ([EN](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf),
Dec 2018) unless a row says otherwise. No service manual, schematic or board photo was found, so no chip is named.

## I/O

All rows: documented (Tanzbär 2 manual, p. 8–9), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Power | in | micro-USB | 5 V DC; the panel drawing prints 5 V, 0.5 A | |
| IO2 | USB | in/out | USB | USB-MIDI | sample transfer and pattern dump also; not the OS update |
| IO3 | MIDI Out/Thru | out | 5-pin DIN | MIDI, or the input passed through (MIDI Thru) | |
| IO4 | MIDI In | in | 5-pin DIN | MIDI | the only port the update takes |
| IO5 | Audio out | out | 6.3 mm TRS | the mix, for an insert cable to two 6.3 mm TS plugs | so a stereo pair on one jack (inferred) |
| IO6 | Individual outs, twelve | out | 3.5 mm mono | Synth, Kick 1, Snare 1, Kick 2, Snare 2, Tom/Conga 1–3, Voice 1–3, Hi-hat | names from the panel drawing |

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

The analogue section (synth, kicks, snares, toms) and the sample section with its analogue filters are documented;
the parts are not. The controller, the sample memory and the converters are drawn as single boxes (inferred).

```mermaid
flowchart LR
  panel([keys, knobs, faders, MIDI, USB]):::ext -.-> cpu["controller, part not identified"]:::dig
  cpu -.-> lcd([LCD]):::ext
  cpu -.-> ana["analogue section: synth, kicks, snares, toms"]:::ana
  flash["sample memory"]:::dig --> dac["sample converter (not identified)"]:::conv
  cpu -.-> flash
  dac --> vcf["sample voices' filters"]:::ana
  ana --> mix["faders, mixer"]:::ana
  vcf --> mix --> out([audio out, twelve outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the controller, stock firmware

The program has not been read, so the controller is one box.

```mermaid
flowchart LR
  subgraph CPU["controller program (not read)"]
    direction LR
    seq["patterns, four bars, chains, accents, flams, LFOs"]:::dig -.-> trig["triggers, per-step sounds"]:::dig
    smp["sample playback"]:::dig
  end
  midi([MIDI, USB]):::ext -.-> seq
  trig -.-> voice["analogue voices"]:::ana
  smp --> filt["sample filters"]:::ana
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Analogue drums | Kick 1 (attack, decay, tune), Kick 2 (decay), Snare 1 (snappy, snappy decay, tune), Snare 2 (snappy), Tom/Conga 1–3 (tune); more parameters on DATA1–DATA4 | analogue | documented |
| K2 | Bass synth | a sequenced monophonic voice: decay, cutoff, resonance, envelope; glide; played from the step keys as a keyboard | analogue, by the panel's name "analog filters + bass synthesizer" | documented |
| K3 | Sample instruments | Voice 1–3 (tune, cutoff, decay), closed and open hi-hat, Crash 1/2, Clap/Perc 1, Rim/Perc 2, Ride/Perc 3 (decay); 16 samples each on the Sample key | sample playback, analogue filters on the voices | documented |
| K4 | User samples | every sample instrument's samples can be replaced over MIDI or USB, up to 8 s each; a full memory is not signalled | flash (inferred) | documented |
| K5 | LFOs | one per instrument (one each for the paired ones like Clap/Perc 1): rate, amount, eight waves (saw up, saw down, pulse, sine, and one-shot forms of each), a target chosen on DATA4 | not stated | documented |
| K6 | Levels | a fader per voice group and a master fader; mutes shown on the faders' lights | analogue | documented |
| K7 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Instruments | eight analogue (synth, two kicks, two snares, three toms/congas) and eight sample-based voices, some with alternate sounds (Clap/Perc 1 and so on) | documented |
| P2 | Patterns | 99 locations, 01–16 MFB's presets; 16 chains | documented |
| P3 | Bars | four, A–D, each a 16-step bar; their order can be set | documented |
| P4 | Scale | 32nds, 16th triplets, 16ths, 8th triplets, 8ths | documented |
| P5 | Accent | four levels | documented |
| P6 | Flam | 16 settings | documented |
| P7 | Price at launch | €979 | reported ([gearnews](https://www.gearnews.com/tanzbar-2-the-hybrid-drum-computer-from-mfb-is-ready-to-make-beats)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | controller: sequencer, panel, LCD, MIDI, USB, sample playback | — | inferred (nothing known) |
| H2 | not identified, perhaps two chips | sample memory; the third-party uploader numbers slots 80 and up on a second flash chip ([linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app)) | — | reported; part not known |

## Memory map

Not found: no image has been read and no part is identified.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | CPU address space | not found | inferred (nothing known) |

## Sources

The two editions of the manual; [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) for the
sample memory. Details in [sources.md](https://wiki.jamtronix.com/tanzbar-2/sources/index.md).
