# Ibanez HD1000: menu map

There are no menus. The unit is in one of three modes, shown on the LCD: bypass, delay or harmonics (pitch shift). Everything here is from
the owner's manual; nothing was watched on a unit. The manual doesn't say which mode the unit starts in, so this map takes
`delay` as home.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | INPUT | input level; pulled out for a microphone, pushed in for instrument or line | none | documented |
| C2 | BYPASS/EFFECT | switches between bypass and the effect | the FOOTSWITCH jack, with a momentary switch | documented |
| C3 | DELAY | delay mode | none | documented |
| C4 | HARMONICS | pitch-shift mode | none | documented |
| C5 | DELAY TIME MULTI | steps through the ranges ×1, ×2 and ×4 | none | documented |
| C6 | DELAY TIME UP | one step longer; hold to run; goes from the maximum to zero | none | documented |
| C7 | DELAY TIME DOWN | one step shorter; hold to run; goes from zero to the maximum | none | documented |
| C8 | PITCH | coarse shift; no shift at 12 o'clock | none | documented |
| C9 | FINE | fine shift; no shift at 12 o'clock | none | documented |
| C10 | WIDTH | modulation depth: of the delay time, or of the pitch | none | documented |
| C11 | SPEED | modulation speed, 0.03 to 10 Hz | none | documented |
| C12 | FEEDBACK | repeats, or repeated shifts; can self-oscillate near the top | none | documented |
| C13 | DRY | dry level at the MIX output | none | documented |
| C14 | EFFECT | effect level at the MIX output | none | documented |
| C15 | POWER | power on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    delay --> harmonics: HARMONICS
    harmonics --> delay: DELAY
    delay --> bypass: BYPASS/EFFECT
    harmonics --> bypass: BYPASS/EFFECT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| T1 | `delay` | "DELAY" and the time in milliseconds | (home) | delay range and time | documented; inferred (that it is home) |
| T2 | `harmonics` | "HARMONICS" and the shift in cents, with its sign | HARMONICS | PITCH, FINE | documented |
| T3 | `bypass` | "NORMAL", with the last delay time or shift still shown | BYPASS/EFFECT | the delay time or shift can be set while bypassed | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `delay` | HARMONICS | `harmonics` | | none | documented |
| M2 | `harmonics` | DELAY | `delay` | | none | documented |
| M3 | `delay`, `harmonics` | BYPASS/EFFECT | `bypass` | | FOOTSWITCH jack | documented |
| M4 | `bypass` | BYPASS/EFFECT | back | | FOOTSWITCH jack | documented; inferred (that it returns to the mode it left) |
| M5 | `delay` | DELAY TIME MULTI | same | changes the range | none | documented |
| M6 | `delay`, `bypass` | DELAY TIME UP | same | changes the time | none | documented |
| M7 | `delay`, `bypass` | DELAY TIME DOWN | same | changes the time | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| K1 | Set a delay of up to 504 ms | `delay` | DELAY TIME MULTI to ×4, then DELAY TIME UP or DOWN. Longer ranges are duller: 8, 4 and 2 kHz of bandwidth | documented |
| K2 | Shift by a set interval | `harmonics` | turn PITCH, then FINE; 100 cents is a semitone | documented |
| K3 | Get the effect without the dry sound | any | use the FEEDBACK LOOP SEND jack, or turn DRY down and use MIX | documented; inferred (the MIX way) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | FEEDBACK near its top | the unit may oscillate | documented |

Nothing stored can be erased.

## Remote navigation

No. The FOOTSWITCH jack toggles bypass and nothing reads the display back [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Which mode does the unit start in? |
| Q2 | What do DELAY and HARMONICS do while the unit is bypassed? |
