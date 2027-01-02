# Behringer DEQ1024: menu map

Every mode of the front panel and what moves between them, from Behringer's user manual (© 2013) and one unit opened
on 2 Jan 2027. **The panel has no alphanumeric screen and no menu tree:** the 31 faders set the curve directly, and
each section control acts on its own. State is shown by the fader LEDs, a 12-LED meter and status LEDs. So the map
is flat — a normal running state, a standby state, and power. There is no remote control: the unit has no MIDI and
no data port. The map is complete for what the manual and the panel show; no firmware has been read.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route deq1024 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | mains on and off — on the **rear** panel | none | documented |
| C2 | STANDBY | mutes the outputs (the processing keeps its settings) | none | documented |
| C3 | faders 1–31 | the 31 ISO 1/3-octave band levels, one curve for both channels; each fader has an LED | none | documented |
| C4 | FADER RANGE | sets how far the faders reach: ±12 dB, ±6 dB, or 0 to −24 dB (cut only) | none | documented |
| C5 | TRUE CURVE | corrects band interaction so the response matches the fader positions | none | documented |
| C6 | BYPASS | compares the processed and unprocessed signal | none | documented |
| C7 | feedback destroyer ON/OFF | switches the automatic notch filters in or out (up to 10 per channel; not at 96 kHz) | none | documented |
| C8 | feedback destroyer RESET | held: clears the found notch filters | none | documented |
| C9 | GATE | noise-gate threshold, −60 to −10 dB; fully left = off | none | documented |
| C10 | LIMITER | limiter threshold, −6 to +9 dB; fully right = off | none | documented |
| C11 | LOW CUT | high-pass filter, 20–160 Hz, 12 dB/oct; fully left = off | none | documented |
| C12 | HIGH CUT | low-pass filter, 2.5–16 kHz, 12 dB/oct; fully right = off | none | documented |
| C13 | GAIN | master gain, −9 to +9 dB | none | documented |
| C14 | STEREO IMAGE | mono to wide; centre = normal stereo | none | documented |
| C15 | PINK NOISE | a switch: held, the built-in pink-noise generator plays and its level rises; pressed briefly again, it stops | none | documented |
| C16 | METER | a 12-LED level meter; input or output | none | documented |
| C17 | CONFIG | signal configuration: ANALOG, DIGITAL, PRE EQ or POST EQ | none | documented |
| C18 | CLOCK | held: sets the sample rate (44.1 / 48 / 96 kHz); held together with CONFIG: the digital word length (16 or 24-bit) | none | documented |
| C19 | FB INDICATOR | a switch: shows each band's feedback intensity on the fader LEDs, as an analyser | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> run: POWER
    run --> off: POWER
    run --> standby: STANDBY
    standby --> run: STANDBY
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `run` | the fader LEDs along the curve; the 12-LED meter; the section status LEDs | (home) | everything: the fader curve (C3), FADER RANGE (C4), TRUE CURVE (C5), BYPASS (C6), the feedback destroyer (C7, C8), GATE (C9), LIMITER (C10), LOW CUT (C11), HIGH CUT (C12), GAIN (C13), STEREO IMAGE (C14), PINK NOISE (C15), METER (C16), CONFIG (C17), CLOCK (C18) and FB INDICATOR (C19). A change is stored about 2 s later | documented |
| S2 | `standby` | the outputs muted; the panel otherwise as it was | STANDBY | nothing: the settings are held | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `run` | the unit restores its settings from power-off | none | documented |
| M2 | `run` | POWER | `off` | | none | documented |
| M3 | `standby` | POWER | `off` | | none | documented; inferred (that POWER cuts from any state) |
| M4 | `run` | STANDBY | `standby` | | none | documented |
| M5 | `standby` | STANDBY | `run` | | none | documented |
| M6 | `run` | any fader or section control | same | sets that control; stored about 2 s later | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Shape a signal | `run` | set FADER RANGE (C4), ride the 31 faders; add LOW CUT / HIGH CUT (C11, C12) to taste | documented |
| T2 | Ring out feedback | `run` | switch the feedback destroyer on (C7); RESET held (C8) clears the notches it has found | documented |
| T3 | Mute without losing settings | `standby` | STANDBY again to return | documented |
| T4 | Choose analogue or digital I/O | `run` | set CONFIG (C17) to ANALOG, DIGITAL, PRE EQ or POST EQ | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `off` | the relay hard-bypass passes input to output whenever the power is off | documented |
| K2 | M6 | RESET held (control C8) clears the notch filters the feedback destroyer has found; BYPASS (C6) takes the processing out of circuit | documented |

## Remote navigation

**No.** The unit has no MIDI and no data port, so nothing external can press a control or read the panel. Every
setting is made by hand on the front panel ([hardware.md](https://wiki.jamtronix.com/deq1024/hardware/index.md)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Any power-on key combination — a factory test, a reset or a hidden mode held on a fader or switch at switch-on? Nothing was read from the firmware or watched on a unit |
| Q2 | Exactly what each CONFIG position routes, at each sample rate: from the manual's wording only, not seen on a unit here |
