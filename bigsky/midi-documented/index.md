# Strymon BigSky: documented MIDI implementation

What Strymon documents, restated in our own words. The user manual's one-page MIDI specification is the whole of
it: CCs, program change and bank select. No SysEx is documented beyond the Preset Dump menu item.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | [BigSky user manual, Rev D (May 2019)](https://www.strymon.net/manuals/BigSky_UserManual_RevD.pdf), p. 20–21 (Globals), p. 23 (MIDI specification) | everything on this page |
| R2 | [BigSky firmware release notes](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/) | which build added which MIDI feature |

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN and MIDI OUT; no USB | documented |
| C2 | Channel | one receive channel, 1–16, set in Globals. No omni | documented |
| C3 | Enables | Globals turn CC reception and program-change reception on and off separately | documented |
| C4 | MIDI OUT | THRU (input copied, nothing of its own), MERGE (input plus its own) or OFF (its own only); THRU and MERGE from 1.44 | documented |
| C5 | Presets | 100 banks × A, B, C = 300 presets; three MIDI banks (CC 0 = 0, 1, 2) of up to 128 programs, numbered A, B, C through each numbered bank: 00A = 0, 00B = 1, 00C = 2, 01A = 3 | documented |
| C6 | Power-on bank | always MIDI bank 0; send CC 0 before a program change for presets past 42B | documented |

## Messages

### Program change and bank

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | `Bn 00 0–2` | MIDI bank: 0 = 00A–42B, 1 = 42C–85A, 2 = 85B–99C | R1 | documented |
| M2 | `Cn pp` | load a preset in the current MIDI bank | R1 | documented; measured 30 Nov 2026 (a sequencer's program changes select presets) |

### Controls (CC, value range)

| ID | Control | CC | Range | Tag |
|---|---|---|---|---|
| K1 | TYPE encoder (machine) | 19 | 0–11 | documented |
| K2 | VALUE encoder | 20 | 0–1 | documented (what it does is not said) |
| K3 | Decay, Pre-Delay, Mix, Tone, Mod | 17, 18, 15, 3, 14 | 0–127 | documented |
| K4 | PARAM 1, PARAM 2 | 9, 16 | 0–127 | documented |
| K5 | Boost | 23 | 0–60 (±3 dB) | documented |
| K6 | Persist off/on | 22 | 0–1 | documented |
| K7 | Hold type: Freeze / Infinite | 70 | 0–1 | documented |
| K8 | Expression off/on (per preset) | 60 | 0–1 | documented |
| K9 | MIDI clock off/on (per preset) | 71 | 0–1 | documented |
| K10 | Footswitches A, B, C | 80, 82, 81 | down 0, up 127 | documented |
| K11 | Press-and-hold (Infinite / Freeze) | 97 | 0 off, 127 on | documented |
| K12 | Tap | 93 | any | documented |
| K13 | Expression pedal | 100 | 0–127 | documented |
| K14 | Bypass | 102 | 0 bypassed, 127 engaged | documented |

### Machine parameters (CC, value range)

| ID | Machine | Parameters | Tag |
|---|---|---|---|
| K15 | Room | Low End 61 (0–20), Size 59 (0–1), Diffusion 58 (0–20) | documented |
| K16 | Hall | Low End 39 (0–20), Size 40 (0–1), Mid 42 (0–20) | documented |
| K17 | Plate | Low End 69 (0–20), Size 68 (0–1) | documented |
| K18 | Spring | Low End 64 (0–20), Dwell 63 (0–3), number of springs 62 (0–2) | documented |
| K19 | Swell | Low End 65 (0–20), Rise 66 (0–22), Mode 67 (0–1) | documented |
| K20 | Bloom | Low End 31 (0–20), Length 32 (0–17), Feedback 30 (0–17) | documented |
| K21 | Cloud | Low End 38 (0–20), Diffusion 37 (0–20) | documented |
| K22 | Chorale | Vowel 33 (0–6), Resonance 34 (0–2) | documented |
| K23 | Shimmer | Shift 1 25 (0–27), Shift 2 26 (0–28), Amount 27 (0–18), Mode 28 (0–2), Low End 24 (0–20) | documented |
| K24 | Magneto | Low End 55 (0–20), Diffusion 56 (0–20), Heads 57 (0–2), Spacing 54 (0–1) | documented |
| K25 | Nonlinear | Low End 44 (0–20), Shape 46 (0–5), Diffusion 45 (0–20), Late Decay 47 (0–17), Late Level 48 (0–18), Mod Speed 43 (0–17) | documented |
| K26 | Reflections | Low End 52 (0–20), Location Y 50 (0–6), Location X 49 (0–6), Shape 51 (0–2) | documented |

### Clock and dumps

| ID | Message | Function | Tag |
|---|---|---|---|
| M3 | MIDI clock (`F8`) | with the preset's MIDI clock parameter on, sets pre-delay; on Magneto and Nonlinear it sets the decay instead. Added in 1.15, per preset from 1.44 | documented |
| M4 | Preset dump (Globals) | sends one preset or all 300 as SysEx, for another BigSky or a recorder. The format is not documented; it is the preset write of [midi-undocumented.md](https://wiki.jamtronix.com/bigsky/midi-undocumented/index.md) | documented; code (the format) |

## Where the unit differs from the documents

| ID | Item | What | Tag |
|---|---|---|---|
| X1 | Globals | a unit (1.44 or later, inferred from its menus) shows a last Globals item, `MIDIST`, that the manual does not list. Strymon describes the same item for the TimeLine and Mobius as sending the preset's parameter CCs out of MIDI OUT ([Strymon: using MIDI](https://www.strymon.net/using-midi-control-pedals-2/)); not tried on a BigSky | measured 30 Nov 2026 (seen); reported |
| X2 | Start, Stop, Continue, Song Position | not mentioned anywhere; not tried | — |
| X3 | Default channel | not given in the manual; 1 according to Strymon's MIDI articles | reported ([Strymon: using MIDI](https://www.strymon.net/using-midi-control-pedals-2/)) |
