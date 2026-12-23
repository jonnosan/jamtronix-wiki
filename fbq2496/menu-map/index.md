# Behringer FBQ2496: menu map

Every mode of the front panel and what moves between them, from Behringer's user manual (July 2013 edition). The
manual names no firmware version, no firmware has been read, and **nothing here has been seen on a unit**. The panel
has a three-digit LED display and button LEDs, no menu tree: each button opens one setting, edited with the wheel.
The map is complete for what the manual describes. No message presses a button or reads the display, but every
filter value and every mode has its own controller.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route fbq2496 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | on and off | none | documented |
| C2 | LEARN | brief: Single-Shot learning on or off; held over 1 s: AUTOLEARN | CC 20 | documented |
| C3 | PANIC | held (up to 1 s): a fast search for feedback | CC 22 | documented |
| C4 | SPEECH | more sensitive detection, for speech only (on or off) | CC 17 | documented |
| C5 | FREEZE | hold the Single-Shot and automatic filters as they are (on or off) | CC 21 | documented |
| C6 | FILTER LIFT | open or close the filter lifting time setting | CC 18 sets the value | documented |
| C7 | RESET | brief: clear the automatic filters; held: the Single-Shot filters too. In PEQ: brief clears the selected filter, held clears all parametric filters | none | documented |
| C8 | GAIN | in PEQ: the selected filter's gain | CC 16 sets the value | documented |
| C9 | PEQ | brief: parametric edit (select a filter); held: set the number of parametric filters; brief again: done | CC 11 selects, CC 13 sets the count | documented |
| C10 | FREQUENCY | in PEQ: the selected filter's centre frequency | CC 14 and CC 46 set the value | documented |
| C11 | LEFT-RIGHT | brief: the other channel (when unlinked); held: link or unlink the channels | CC 10 | documented |
| C12 | BANDWIDTH | in PEQ: the selected filter's bandwidth; in the MIDI menu: the next MIDI setting | CC 15 sets the bandwidth | documented |
| C13 | BYPASS | held: hard bypass | CC 19 | documented |
| C14 | BANDWIDTH+BYPASS | the MIDI menu | none | documented |
| C15 | wheel | changes the value being shown | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> run: POWER
    run --> learn: LEARN
    learn --> run: LEARN
    run --> autolearn: LEARN held
    autolearn --> run: after 16 s
    run --> frozen: FREEZE
    frozen --> run: FREEZE
    run --> peq: PEQ
    peq --> run: PEQ
    run --> filter_lift: FILTER LIFT
    filter_lift --> run: FILTER LIFT
    run --> midi: BANDWIDTH+BYPASS
    midi --> run: any other button
    run --> bypass: BYPASS held
    bypass --> run: BYPASS held
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `run` | `run`; filter-status LEDs lit for filters in use | (home) | nothing; SPEECH, PANIC, RESET and LEFT-RIGHT act from here | documented |
| S2 | `learn` | LEARN lit, PANIC blinking; `S 0` … `S20`, the number of Single-Shot filters | LEARN | the number of Single-Shot filters (wheel); the unit adds more as it finds feedback | documented |
| S3 | `autolearn` | LEARN blinking; a countdown `L16` … `L 0` | LEARN held over 1 s | nothing: the unit plays rising test pulses and sets Single-Shot filters | documented |
| S4 | `frozen` | `-` | FREEZE | nothing: the Single-Shot and automatic filters are held | documented |
| S5 | `peq.count` | PEQ blinking; `p 0` … `P20`, the number of parametric filters; the Single-Shot filters' LEDs lit | PEQ held | the number of parametric filters (wheel) | documented |
| S6 | `peq.select` | PEQ lit; the selected filter's number; its LED blinking | PEQ | which filter (wheel); any filter can be shown, only parametric ones changed | documented |
| S7 | `peq.frequency` | FREQUENCY blinking; the frequency, with the Hz or kHz LED | PEQ, FREQUENCY | the selected filter's centre frequency, 20 Hz–20 kHz | documented |
| S8 | `peq.bandwidth` | BANDWIDTH lit; `1/60` LED with 1–5, or 0.1–10.0 octaves | PEQ, BANDWIDTH | the selected filter's bandwidth | documented |
| S9 | `peq.gain` | GAIN lit, dB LED lit; the gain | PEQ, GAIN | the selected filter's gain, +15 to −36 dB | documented |
| S10 | `filter-lift` | FILTER LIFT blinking; `off` or the time, min LED lit | FILTER LIFT | how long an automatic filter may stay unused before it is cleared: off, 1, 5, 10, 30, 60 min | documented |
| S11 | `midi.menu` | BANDWIDTH, BYPASS and the MIDI LED blinking | BANDWIDTH+BYPASS | nothing | documented |
| S12 | `midi.enable` | `on` or `off` | BANDWIDTH+BYPASS, BANDWIDTH | MIDI on or off (wheel) | documented |
| S13 | `midi.channel` | `c 1` … `c16` | BANDWIDTH+BYPASS, BANDWIDTH x2 | the MIDI channel (wheel) | documented; inferred (that the second BANDWIDTH press brings the channel) |
| S14 | `bypass` | BYPASS lit | BYPASS held | nothing: the inputs are wired straight to the outputs by relay | documented; inferred (BYPASS lit) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `run` | | none | documented |
| M2 | any | POWER | `off` | | none | documented |
| M3 | `run` | LEARN | `learn` | | CC 20 = 1 | documented |
| M4 | `learn` | LEARN | `run` | | CC 20 = 0 | documented |
| M5 | `run` | LEARN held over 1 s | `autolearn` | clears the Single-Shot and automatic filters first | none | documented |
| M6 | `autolearn` | wait 16 s | `run` | | none | documented |
| M7 | `run` | FREEZE | `frozen` | | CC 21 = 1 | documented |
| M8 | `frozen` | FREEZE | `run` | | CC 21 = 0 | documented |
| M9 | `run` | PEQ held | `peq.count` | | none | documented |
| M10 | `peq.count` | PEQ | `run` | | none | documented; inferred (that it returns to `run`) |
| M11 | `run` | PEQ | `peq.select` | | none | documented |
| M12 | `peq.select`, `peq.bandwidth`, `peq.gain` | FREQUENCY | `peq.frequency` | | none | documented |
| M13 | `peq.select`, `peq.frequency`, `peq.gain` | BANDWIDTH | `peq.bandwidth` | | none | documented |
| M14 | `peq.select`, `peq.frequency`, `peq.bandwidth` | GAIN | `peq.gain` | | none | documented |
| M15 | `peq.*` | PEQ | `run` | | none | documented; inferred (that it returns to `run`) |
| M16 | `peq.*` | RESET | same | clears the selected parametric filter | none | documented |
| M17 | `peq.*` | RESET held | same | clears every parametric filter | none | documented |
| M18 | `run` | FILTER LIFT | `filter-lift` | | none | documented |
| M19 | `filter-lift` | FILTER LIFT | `run` | | none | documented |
| M20 | `run` | BANDWIDTH+BYPASS | `midi.menu` | | none | documented |
| M21 | `midi.menu` | BANDWIDTH | `midi.enable` | | none | documented |
| M22 | `midi.enable` | BANDWIDTH | `midi.channel` | | none | documented; inferred (the order) |
| M23 | `midi.*` | any other button | `run` | | none | documented; inferred (that it returns to `run`) |
| M24 | `run` | BYPASS held | `bypass` | | CC 19 = 1 | documented |
| M25 | `bypass` | BYPASS held | `run` | | CC 19 = 0 | inferred |
| M26 | `run` | SPEECH | same | speech mode on or off | CC 17 | documented |
| M27 | `run` | PANIC held (up to 1 s) | same | a fast search for feedback | CC 22 | documented |
| M28 | `run` | RESET | same | clears the automatic filters | none | documented |
| M29 | `run` | RESET held | same | clears the automatic and Single-Shot filters | none | documented |
| M30 | `run` | LEFT-RIGHT held | same | links or unlinks the two channels; on linking, the active channel's settings are copied to the other | CC 10 | documented |
| M31 | `run` | LEFT-RIGHT | same | when unlinked, edits the other channel | CC 10 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Ring out a room before a show | `autolearn` | leave it to finish (16 s); the PA must be up and connected | documented |
| T2 | Let the unit learn from the programme | `learn` | wait while it sets filters; LEARN to leave | documented |
| T3 | Use it as a parametric EQ | `peq.count` | wheel to the number of parametric filters (up to 20); PEQ; then per filter: wheel to it, FREQUENCY, BANDWIDTH, GAIN | documented |
| T4 | Keep the filters it has found | `frozen` | FREEZE again to release | documented |
| T5 | Set the MIDI channel | `midi.channel` | wheel; any other button | documented |
| T6 | Edit the two channels separately | `run` | hold LEFT-RIGHT; LEFT-RIGHT to swap | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `autolearn` | plays test pulses through the PA, raising the unit's gain to +15 dB to provoke feedback; clears the Single-Shot and automatic filters on entry (M5) | documented |
| K2 | `bypass` | every filter is out of circuit: feedback is no longer suppressed | documented |
| K3 | M17, M29 | clear all parametric filters, or all Single-Shot and automatic filters | documented |
| K4 | M30 | linking the channels copies one channel's settings over the other's | documented |

## Remote navigation

**No.** No documented message presses a button or reads the display. The controllers set every parametric value and
switch LEARN, FREEZE, BYPASS, SPEECH and PANIC directly ([midi-documented.md](https://wiki.jamtronix.com/fbq2496/midi-documented/index.md)), so a script needs
no navigation for what the manual covers; whether the panel and display follow those controllers is not known.

## Open questions

| ID | Question |
|---|---|
| Q1 | The order of the MIDI menu's pages, and where the menus return to: from the manual's wording only |
| Q2 | How bypass is left: the manual says only how it is entered |
| Q3 | Any power-on keys or hidden pages: no firmware read, nothing watched on a unit |
