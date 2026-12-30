# MFB Tanzbär (mk1): hardware

From the [Tanzbär user manual](https://r2.gear4music.com/media/21/210442/download_210442.pdf) (EN, Sep 2013) unless a
row says otherwise. No service manual, schematic or board photo was found, so no chip is named here.

## I/O

All rows: documented (Tanzbär user manual, p. 7–8, 26–27), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Power | in | DC jack | 12 V DC from the supplied adaptor; current and polarity not stated | an ON/OFF switch beside it |
| IO2 | MIDI In 1 | in | 5-pin DIN | notes and CCs | keyboards, pads |
| IO3 | MIDI In 2 | in | 5-pin DIN | MIDI clock only | |
| IO4 | MIDI Out | out | 5-pin DIN | notes of all tracks, clock | |
| IO5 | Main out | out | jack | the mix | a plugged instrument out takes its sounds out of the mix |
| IO6 | Instrument outs, six | out | stereo jacks, each two mono sounds | BD (left BD1, right BD2), SD/RS, HH/CY (left open and closed hi-hat, right cymbal), CP (stereo: its attacks spread), TO/CO (the three toms or congas spread across), CB/CL (left claves, right cowbell) | insert (Y) cables; a stereo cable for CP |
| IO7 | CV1, CV2, CV3 | out | jack, top panel | CV1 lead pitch, CV2 bass pitch, CV3 bass filter (or any CV per step) | |
| IO8 | Gate 1, Gate 2 | out | jack, top panel | the two note tracks' gates; each can be inverted | |
| IO9 | Start, Sync | in or out | jack, top panel | start/stop and clock; inputs or outputs (Shift + Sync); start/stop as a pulse or a level (setup 9) | 3 V levels, so not every vintage unit will accept them |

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

The drum voices are analogue (documented: the manual calls the sound generation real analogue). The controller and
whatever turns its settings into control voltages are not identified, so they are drawn as one box each (inferred).

```mermaid
flowchart LR
  panel([keys, knobs, MIDI In 1 and 2]):::ext -.-> cpu["controller, part not identified"]:::dig
  cpu -.-> dac["CV and trigger outputs (not identified)"]:::conv
  dac -.-> voices["14 analogue drum voices"]:::ana
  dac -.-> synth["two simple synth voices"]:::ana
  dac -.-> cv([CV1-3, Gate 1-2]):::ext
  cpu -.-> sync([Start, Sync, MIDI Out]):::ext
  voices --> mix["mixer, level knobs"]:::ana --> out([main out, six instrument outs]):::ext
  synth --> mix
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
    seq["patterns, tracks, accent, bend, flam, shuffle"]:::dig -.-> trig["triggers, per-step sound settings"]:::dig
  end
  midi([MIDI, Sync, Start]):::ext -.-> seq
  trig -.-> voice["analogue voices"]:::ana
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
| K1 | Drum voices | BD1, BD2, SD, RS, CY, OH, HH, CL, CP, three toms that switch to congas, CB, MA; the manual counts 17 instruments, the toms and congas apart | analogue | documented |
| K2 | Per-step sound | each step of a drum track can hold its own knob settings (Step and Jam modes); the controller must set the voices' parameters, so they are under its control | analogue voices, digital settings | documented; mechanism inferred |
| K3 | Hidden parameter | BD1 has 16 attack transients, CP 16, each tom a tom/conga and noise switch, CB 16 tunings: chosen on the step keys, not knobs | not stated | documented |
| K4 | Bend | a pitch bend per step on BD1, BD2, SD and the toms | not stated | documented |
| K5 | Synth voices | two very simple voices, lead (CV1) and bass (CV2/3), one parameter each, to hear the note tracks without outside gear; tuned together on setup 2 (a 440 Hz tone) | not stated | documented |
| K6 | Levels | a level knob per instrument and a master knob, not stored | analogue | documented |
| K7 | Filters, LFO, effects | no LFO or effects; the bass voice's filter takes CV3 | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Instruments | 14 drum tracks (17 sounds counting toms and congas) and two note tracks | documented |
| P2 | Patterns | 144: sets A, B, C of three banks of 16 | documented |
| P3 | Steps | 1–32 per pattern; per-track length 1–16 in Record mode | documented |
| P4 | Scale | 32nds, 16th triplets, 16ths, 8th triplets | documented |
| P5 | Tempo | about 60–180 BPM on the Data knob with Shift; no readout | documented |
| P6 | Accent | three levels per step | documented |
| P7 | Price at launch | €840 | reported ([Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | controller: sequencer, panel, MIDI, CV; owners' reports of an Atmel USB driver for updates ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md#U2)) suggest an Atmel part with USB, unconfirmed | — | inferred |
| H2 | not identified | whatever makes the control voltages and the per-step voice settings | — | inferred |

## Memory map

Not found: no image has been read and no part is identified.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | CPU address space | not found | inferred (nothing known) |

## Sources

The user manual (sockets, voices, sequencer, CV/gate interface) and the [Sound On Sound review, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar).
Details in [sources.md](https://wiki.jamtronix.com/tanzbar/sources/index.md).
