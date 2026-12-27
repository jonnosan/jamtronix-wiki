# Novation Drum Station, A-Station, Bass Station and Bass Station II: circuits and firmware compared

Four Novation boxes, two ways of making sound. The Bass Stations have a circuit for each stage of a classic synthesiser. The Drum
Station and A-Station have none of them: a processor calculates the sound, and the only audio circuits are the converters
and what surrounds them.

| ID | Unit | Year | Sound made by | Firmware read |
|---|---|---|---|---|
| M1 | [Bass Station](https://wiki.jamtronix.com/bass-station/index.md) (the Rack here, unless a row says otherwise) | 1993 keyboard, 1995 Rack, 1997 Super (reported) | analogue circuits, one voice | Rack v1.5 |
| M2 | [Drum Station](https://wiki.jamtronix.com/drum-station/index.md) | 1995 (reported) | a DSP: 22 drum voices, 8 at once | 1.2, 1.3 |
| M3 | [A-Station](https://wiki.jamtronix.com/a-station/index.md) | 2001 (reported) | a DSP: 8 voices | 2.1.02, 1.0.06 |
| M4 | [Bass Station II](https://wiki.jamtronix.com/bass-station-2/index.md) | 2013 (reported) | analogue circuits, one voice | v1.605, 4.14, 4.14.19, 4.15 |

Each folder holds the evidence, mostly in its hardware and firmware pages. No Bass Station or Bass Station II was tested for this page.

## The sound path, side by side

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Only what the sound passes through is drawn. More detail, and what
runs inside the chips: [Bass Station](https://wiki.jamtronix.com/bass-station/hardware/index.md#block-diagrams),
[Drum Station](https://wiki.jamtronix.com/drum-station/hardware/index.md#block-diagrams).

**Bass Station Rack**

```mermaid
flowchart LR
  o["2 oscillators"]:::ana --> m["mixer"]:::ana --> f["filter"]:::ana --> v["amplifier"]:::ana --> out([mono out]):::ext
  i([Filter Input]):::ext --> m
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**Bass Station II**

```mermaid
flowchart LR
  o["2 oscillators, sub, noise, ring mod"]:::ana --> m["mixer"]:::ana --> f["filter with overdrive"]:::ana --> v["amplifier, distortion"]:::ana --> out([mono out]):::ext
  i([Ext In]):::ext --> m
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**Drum Station**

```mermaid
flowchart LR
  r["sample ROM"]:::dig --> d["DSP: ADSP-2181"]:::dig --> c["4 stereo DACs"]:::conv --> a["output stages"]:::ana --> out([stereo and 6 single outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**A-Station**

```mermaid
flowchart LR
  i([Input]):::ext --> t["input gain"]:::ana --> x["ADC"]:::conv --> d["DSP: DSP56362"]:::dig --> c["DAC"]:::conv --> a["output stage"]:::ana --> out([stereo out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

## Which stages exist as circuits

**Yes** = there is a circuit for it. **Code** = the box does it, but as a calculation. **No** = the box doesn't do it.

| ID | Stage | Bass Station Rack | Drum Station | A-Station | Bass Station II | Tag and evidence |
|---|---|---|---|---|---|---|
| S1 | Oscillators | **yes, 2** (a CPU timer sets the pitch) | code, or samples | code, 3 a voice | **yes, 2** | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); code (Drum Station); documented (the others) |
| S2 | Sub-oscillator | no (Super: yes) | no | no | **yes** | documented |
| S3 | Noise | no (Super: yes) | samples | code | **yes** | code (Drum Station); documented (the others) |
| S4 | Ring modulator | no (Super: yes) | no | code | **yes** | documented |
| S5 | Mixer | **yes** | code | code | **yes** | reported ([Zen Instruments](https://zeninstruments.blogspot.com/2017/09/novation-bass-station-schematic.html)); code; documented |
| S6 | Filter | **yes**, low-pass, 12 or 24 dB | code, on one drum only | code, low-pass, 12 or 24 dB | **yes**, low, band and high-pass, plus Acid type | as S5 |
| S7 | Amplifier (VCA) | **yes** | code | code | **yes** | as S5 |
| S8 | Overdrive, distortion | no (Super: yes) | code, on every drum | code | **yes** | documented; code (Drum Station) |
| S9 | Envelopes | code, 2, sent as voltages | code | code, 3 | described as analogue; not traced | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); code; documented |
| S10 | LFO | code, 1, sent as voltages | no | code, 2 | 2; which way is not traced | as S9 |
| S11 | Control voltages for the stages above | **yes**: one DAC, eight sample-and-holds | not needed | not needed | needed; the circuit is not traced | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); inferred |
| S12 | Effects | no (Super: chorus, panning) | no | code: delay, reverb, chorus, vocoder | no, beyond S8 | documented |
| S13 | Sound processor (DSP) | no | **yes**, ADSP-2181 | **yes**, DSP56362 | none found | measured (Drum Station's marking); reported ([polynominal.com](https://www.polynominal.com/novation-a-station/index.html)); code |
| S14 | Sample ROM | no | **yes**, 512 KB | no | no | measured (Drum Station); documented |
| S15 | Audio DACs | no | **yes**, four AD1859 | **yes**, part unknown | no | measured (Drum Station); inferred (the others) |
| S16 | Audio input | **yes**, into the filter | no | **yes**, through a converter | **yes**, into the mixer | documented; inferred (the converter) |
| S17 | CV and gate | **yes**, in and out | no | no | no | documented |
| S18 | DIN Sync output | no | **yes** | no | no | documented |

### What each has that another lacks

| ID | Question | Answer |
|---|---|---|
| W1 | What does the Bass Station Rack have that the Drum Station doesn't? | Every analogue stage: two oscillators, mixer, filter, amplifier, and the DAC with eight sample-and-holds that steers them. Also a filter input, and CV and gate sockets |
| W2 | And the other way round? | A DSP, a sample ROM, four stereo DACs, eight separate outputs instead of one, and DIN Sync |
| W3 | What do they share? | The CPU family. The Drum Station we opened even has a CPU **marked "NOVATION BASS STATION"** (measured 20 Dec 2026) |
| W4 | Drum Station and A-Station? | The same plan: a small CPU for panel and MIDI, a DSP for all sound. The A-Station adds an audio input; the Drum Station adds sample ROM and separate outputs |
| W5 | Bass Station and Bass Station II? | The same plan: one analogue voice under a CPU. The II adds sub-oscillator, noise, ring modulator, more filter types and distortion, and drops CV and gate |

## Firmware

| ID | Item | Bass Station Rack | Drum Station | A-Station | Bass Station II | Tag and evidence |
|---|---|---|---|---|---|---|
| F1 | CPU | MN1880 family, 8-bit | MN1880 family, 8-bit | H8/300H, 16/32-bit | Arm Cortex-M3, 32-bit | code |
| F2 | Program size | 32 KB | 32 KB, plus the DSP's 2,535 words | 42 KB, the DSP's 2,474 words included | about 55 KB | code |
| F3 | Kept in | EPROM | EPROM; the DSP's program is in the sample ROM | flash, two copies; runs from RAM | the CPU's own flash | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)); measured (Drum Station); code |
| F4 | What the CPU does for the sound | envelopes, LFO, glide and oscillator timing, all the time | sends a drum's settings and a start bit, then the DSP works alone | loads the DSP at power-on, then sends it settings | sets and calibrates the analogue voice | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); code |
| F5 | Updated by | a new chip | a new chip | SysEx over MIDI | SysEx over MIDI or USB | documented; code |
| F6 | If an update fails | put the old chip back | put the old chip back | the factory copy can't be overwritten and starts by itself | a separate loader, not read | inferred; code |
| F7 | Check on the program at start | none | none | sum, name and version | not known; the loader does it | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); code |
| F8 | Tuning the analogue parts | by itself at every power-on | nothing to tune | nothing to tune | calibration stored in flash; a power-on key pair measures it again | documented; code |
| F9 | SysEx after `F0 00 20 29` | `01`, then the dump type ([list](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md#sysex)) | `02 01` | `01 40` | `00 33` | code |
| F10 | CC 105, 106, 107 | filter frequency, resonance, depth | bass drum controls; the manual says the numbers match the Bass Station's | filter frequency, resonance, depth | different: 105 is the modulation envelope's release, 106 the filter slope | documented |
| F11 | User sounds | 60 | 15 | 200 | 64 | documented; code |
| F12 | Modified firmware | none known | [1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4/index.md): new DSP programs over MIDI | [3.0.05](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md#3004-and-3005-dsp-programs-of-your-own): SysEx monitor + DSP programs | none known; the update's checksum is not solved | code; measured (both of ours) |

### What that means for running one's firmware on another

- **Bass Station Rack code on a Drum Station**: the CPU family matches, but the chips sit at other addresses and stages S1 and
  S5 to S7 are missing, so the ROM as it stands makes no sound there (inferred). A DSP program has to stand in for the voice.
- **A-Station and Bass Station II**: other CPU families, so neither runs the others' code (code).

## Not known

| ID | Question |
|---|---|
| Q1 | Bass Station II: whether its envelopes and LFOs are circuits or calculated. The manual calls them analogue; no schematic was found |
| Q2 | A-Station: its converters, and whether its analogue side does more than set levels |
| Q3 | The output stages of the Drum Station and A-Station: neither board has been traced |
