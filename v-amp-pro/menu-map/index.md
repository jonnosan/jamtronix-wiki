# Behringer V-AMP PRO and BASS V-AMP PRO: menu map

For the software described in the user's manuals ([A1, A2](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md#sources)): V-AMP PRO manual 1.1 and the
later BASS edition. Complete for what the manuals describe: presets and banks, store, the five EDIT functions, the
tuner and its reference pitch, configuration, digital out, the panel dumps and the power-on reset. Every row is from
the manuals; nothing was watched on a unit. Where the BASS differs, the row says so.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | on and off | none | documented |
| C2 | GAIN | amp gain; with DRIVE on (BASS), the drive amount | CC 12 | documented |
| C3 | VOLUME | preset volume; with DRIVE on (BASS), boost | CC 16 | documented |
| C4 | BASS | bass; with TAP held (BASS), DEEP | CC 15 | documented |
| C5 | MID | mid; with TAP held (BASS), mid shift or shape | CC 14 | documented |
| C6 | TREBLE | treble; with TAP held, PRESENCE | CC 13; CC 17 | documented |
| C7 | AMPS | amp model 1–16; with TAP held, 17–32 | CC 19, CC 61 | documented |
| C8 | A | a preset in the bank; in EDIT, the MIDI page | program change | documented |
| C9 | B | a preset; in EDIT, DRIVE | program change | documented |
| C10 | C | a preset; in EDIT, CABINETS | program change | documented |
| C11 | D | a preset; in EDIT, REVERB (V-AMP PRO) or X-OVER (BASS) | program change | documented |
| C12 | E | a preset; in EDIT, NOISE GATE (V-AMP PRO) or DENOISER (BASS) | program change | documented |
| C13 | TUNER | tuner on and off; leaves EDIT and the set-up pages (EXIT) | program change 127 | documented |
| C14 | BANK DOWN | previous bank; with BANK UP, EDIT | none | documented |
| C15 | BANK UP | next bank; with BANK DOWN, EDIT | none | documented |
| C16 | TAP | tap tempo; held, the second function of a knob | CC 64 | documented |
| C17 | EFFECTS selector | one of 16 effect presets | CC 20 | documented |
| C18 | REVERB (V-AMP PRO) or COMPRESSOR (BASS) | reverb amount, or compression; with TAP held (BASS), attack | CC 18 | documented |
| C19 | EFFECTS | effect amount, all the way down for bypass; with TAP held, the second effect parameter | none stated | documented |
| C20 | MASTER | overall level, not stored | none | documented |
| C21 | LINE IN | processes the LINE IN return instead of INPUT | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    off --> clear: power-on with D+E
    clear --> preset: both arrows
    preset --> edit: both arrows
    edit --> edit_midi: A
    edit --> edit_drive: B
    edit --> edit_cabinets: C
    edit --> edit_reverb: D
    edit --> edit_gate: E
    edit_midi --> preset: TUNER
    preset --> tuner: TUNER
    tuner --> preset: TUNER
    preset --> config: D+E
    config --> preset: TUNER
    preset --> digital_out: A+B
    digital_out --> preset: TUNER
    edit_midi --> sending: hold A
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the bank number 1–25, the lit preset key | (home) | the preset (A–E), the bank (arrows), knob settings | documented |
| S2 | `edit` | the EDIT MODE LED on | BANK DOWN+BANK UP | | documented |
| S3 | `edit.midi` | the MIDI channel | BANK DOWN+BANK UP, A | channel (arrows); MIDI THRU (TAP) | documented |
| S4 | `edit.drive` | drive on or off | BANK DOWN+BANK UP, B | drive (arrows); wah with EFFECTS | documented |
| S5 | `edit.cabinets` | the cabinet number, or `-` for none | BANK DOWN+BANK UP, C | cabinet (arrows) | documented |
| S6 | `edit.reverb` | the reverb type (V-AMP PRO); the X-over frequency (BASS) | BANK DOWN+BANK UP, D | type or frequency (arrows) | documented |
| S7 | `edit.gate` | the noise gate threshold (V-AMP PRO); the denoiser threshold (BASS) | BANK DOWN+BANK UP, E | threshold (arrows) | documented |
| S8 | `tuner` | the note played | TUNER | | documented |
| S9 | `tuner-ref` | `40` for 440 Hz, and so on | TUNER, BANK DOWN+BANK UP | reference pitch 425–455 Hz (arrows) | documented |
| S10 | `config` | the configuration name | D+E | configuration (arrows) | documented |
| S11 | `digital-out` | `SP` or `AE`, rate LEDs | A+B | format (TAP), rate (arrows) | documented |
| S12 | `sending` | `d` | BANK DOWN+BANK UP, A, A | | documented |
| S13 | `clear` | `CL` | power-on: D+E | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `preset` | the last preset used | none | documented |
| M2 | `off` | power-on: D+E | `clear` | | none | documented |
| M3 | `clear` | BANK DOWN+BANK UP | `preset` | restores every factory preset | none | documented |
| M4 | `preset` | BANK DOWN+BANK UP | `edit` | | none | documented |
| M5a | `edit`, `edit.drive`, `edit.cabinets`, `edit.reverb`, `edit.gate` | A | `edit.midi` | | none | documented |
| M5b | `edit`, `edit.midi`, `edit.cabinets`, `edit.reverb`, `edit.gate` | B | `edit.drive` | | none | documented |
| M5c | `edit`, `edit.midi`, `edit.drive`, `edit.reverb`, `edit.gate` | C | `edit.cabinets` | | none | documented |
| M5d | `edit`, `edit.midi`, `edit.drive`, `edit.cabinets`, `edit.gate` | D | `edit.reverb` | | none | documented |
| M5e | `edit`, `edit.midi`, `edit.drive`, `edit.cabinets`, `edit.reverb` | E | `edit.gate` | | none | documented |
| M6 | `edit`, `edit.*` | TUNER | `preset` | leaves EDIT | none | documented |
| M7 | `edit.midi` | A | `sending` | held until `d` shows: sends every preset | none | documented |
| M8 | `edit.midi` | A | same | tapped: sends the current preset | none | documented |
| M9 | `preset` | TUNER | `tuner` | | program change 127 | documented |
| M10 | `tuner` | TUNER | `preset` | | program change 127 | documented |
| M11 | `tuner` | BANK DOWN+BANK UP | `tuner-ref` | | none | documented |
| M12 | `tuner-ref` | TUNER | `tuner` | the pitch is kept; TAP also leaves | none | documented |
| M13 | `preset` | D+E | `config` | | CC 84 sets it | documented |
| M14 | `config` | TUNER | `preset` | | none | documented |
| M15 | `preset` | A+B | `digital-out` | | CC 88 sets it | documented |
| M16 | `digital-out` | TUNER | `preset` | | none | documented |
| M17 | `preset` | A | same | hold about 2 s to store the edited preset to A in the bank shown (likewise B–E) | none | documented |
| M18 | `sending` | (dump sent) | `edit.midi` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `edit.midi` | start the recorder, hold A until `d` | documented |
| T2 | Restore a backup | `edit.midi` | play the dump in; every preset is overwritten | documented |
| T3 | Store an edit | `preset` | pick the bank, hold the preset key about 2 s | documented |
| T4 | Get one factory preset back | `preset` | after editing, hold both arrows until `Pr`, then store | documented |
| T5 | Back up by script, without the panel | — | request each preset with SysEx `60 pp` ([X4](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X4)) | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `edit.midi` | a SysEx dump received while the MIDI page is open overwrites every preset | documented |
| TC2 | `clear` | M3 replaces every preset with the factory set | documented |
| TC3 | M17 | overwrites the chosen preset | documented |

## Remote navigation

No. Program change and controllers select presets and set every parameter, and SysEx reads and writes presets, but no
message presses a key or reads the display. CC 81 sets characters at positions 0–15 by the charts, which was not traced
in the code.

## Open questions

| ID | Question |
|---|---|
| Q1 | What EDIT shows before a page key is pressed |
| Q2 | Where CC 81's characters appear, and whether build 2.2.3 handles it |
| Q3 | How `sending` ends |
