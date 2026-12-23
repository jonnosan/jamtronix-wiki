# Lexicon PCM 80: menu map

Every mode, matrix row, question and power-on mode of the front panel, for **OS 1.10**. The pages and buttons come
from the User Guide and the power-on modes from the service manual; both were checked against the code, which also holds the
Edit matrices of all ten algorithms. Very little was seen on a unit. The code also has SysEx commands that press every button,
turn both knobs and send the display back;
**none of them has been tried on a unit**.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route pcm80 STATE` prints a
route.

## Panel

A button acts when it is **let go**. Held, it shows a line of help instead, and letting go then does nothing
[documented; code]. A pair is pressed as hold the first, press the second. The messages are for device ID 0, the
default; `7F` in place of the second `00` reaches any ID [code].

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT | moves along the row, stopping at both ends; picks the position or character in naming and assigning | `F0 06 07 00 14 00 01 00 00 00 F7` (one step right) | documented; code (the ends, remote) |
| C2 | ADJUST | changes the value shown. In the two bank modes it works the effect's own soft knob | `F0 06 07 00 14 01 01 00 00 00 F7` (one step up); as soft knob also the controller set at Control 3.5 | documented; code (remote) |
| C3 | Up | one row up (in the bank modes: 10 effects back) | `F0 06 07 00 0C 00 F7` | documented; code |
| C4 | Down | one row down (in the bank modes: 10 effects on) | `F0 06 07 00 0C 01 F7` | documented; code |
| C5 | Up+Down | to 0.0 of the matrix; in a name: clears from the cursor to the end | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| C6 | Program Banks | the preset banks; again: next bank. LED lit in this mode | `F0 06 07 00 0C 02 F7` | documented; code |
| C7 | Register Banks | the user banks, then the card's; again: next bank. LED lit in this mode | `F0 06 07 00 0C 04 F7` | documented; code |
| C8 | Edit | the running effect's parameters. LED lit in this mode, flashing while soft-row positions are assigned | `F0 06 07 00 0C 06 F7` | documented; code |
| C9 | Control | the system settings. LED lit in this mode | `F0 06 07 00 0C 08 F7` | documented; code |
| C10 | Tempo | tempo settings. The LED flashes at the tempo **in every mode** (off at Tempo 1.3), so it doesn't show this mode: there, none of the four mode LEDs is lit | `F0 06 07 00 0C 0A F7` | documented; code |
| C11 | Load/✱ | loads the effect shown; where the display has a `✱`, steps through the sub-parameters. LED lit when there is a `✱` | `F0 06 07 00 0C 03 F7` | documented; code |
| C12 | Store | stores the running effect; on some Control items it does that item's job instead | `F0 06 07 00 0C 05 F7` | documented; code |
| C13 | Compare | swaps between the edited and the stored effect. LED lit: there are edits; flashing: the stored effect is heard | `F0 06 07 00 0C 07 F7` | documented; code |
| C14 | Bypass | bypass on or off, from any page. LED lit: bypassed. What it mutes is set at Control 1.3 | `F0 06 07 00 0C 09 F7` | documented; code |
| C15 | Tap | twice: sets the tempo, from any page; once: restarts the LFO and the effect's switches | `F0 06 07 00 0C 0B F7` | documented; code (remote) |
| C16 | INPUT | analogue input level | none | documented |
| C17 | HEADROOM LEDs | input level, two columns; during the power-on tests, the number of the test in binary | can be reported, N6 | documented |
| C18 | Memory Card slot | effects and setups on a card, as extra register banks | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> bank_program: power on
    off --> power: buttons held at power on
    bank_program --> bank_register: Register Banks
    bank_register --> bank_program: Program Banks
    bank_program --> edit: Edit
    bank_program --> control: Control
    bank_program --> tempo: Tempo
    bank_program --> compare: Compare
    edit --> soft_row_assign: hold Edit on the soft row
    edit --> control: Edit on 0.0, global mix
    tempo --> control: Tempo on 0.0, global rate
    bank_program --> store_effect: Store
    edit --> store_effect: Store
    store_effect --> confirm: Store
    control --> bank_copy: Store on 2.0
    control --> format_card: Store on 2.2
    control --> store_setup: Store on 4.0
    control --> confirm: Store on 1.8
    bank_copy --> confirm: Store
    format_card --> confirm: Store
    store_setup --> confirm: Store
    power --> bank_program: boot goes on
```

## States

Edit, Control and Tempo are matrices: the lower left of the display has the place as `row.column`. Up and Down change
the row, going round; SELECT changes the column. Each mode reopens at the place you left [documented; code]. Locations
are the factory ones of OS 1.10. In "Set here", ✱ = more under Load/✱, which steps round; Up+Load or Down+Load steps
back.

Any digital input error covers the display with an `Error:` message until a button is pressed [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `bank.program` | Program LED; algorithm name above, `P0 0.0 Prime Blue` below; a `✱` before the name = shown, **not loaded**; `■` = the soft knob has a job | (home) | which preset (banks P0–P3, 50 each); ADJUST = soft knob | documented; code |
| S2 | `bank.register` | Register LED; the same with the register bank, or `C0`… for a card; `available` = empty | Register Banks | which register or card effect; ADJUST = soft knob | documented; code |
| S3 | `edit.soft-row` | Edit LED; in Pro, place `S.0`–`S.9`. `■` top left: the parameter drives a patch; top right: a patch drives it | Edit, Up to page | up to 10 chosen parameters. **In Go mode, the factory setting, this is all that Edit has** | documented; code |
| S4 | `edit.controls` | Edit LED; `0.n` | Edit, Down to page | mix, FX adjust, ✱input level and pan, FX mix, FX width, ✱soft knob; see R13 | documented; code |
| S5 | `edit.reverb-time` | `1.n` | Edit, Down to page | low and mid decay, crossover, high cut, pre-delay, ✱reflections; see R14 | documented; code |
| S6 | `edit.reverb-design` | `2.n` | Edit, Down to page | size, diffusion, shape, spin, link, ✱reverb in and out (Inverse: in only; Chorus+Rvb and M-Band+Rvb: out only); see R15 | documented; code |
| S7 | `edit.glide-fx` | `3.n`, Glide>Hall only | Edit, Down to page | glide level, ✱A and B left and right, ✱feedback, ✱cross-feedback | documented; code |
| S8 | `edit.levels` | row number in R4 | Edit, Down to page | master, then each voice (4 or 6). In Res1>Plate and Res2>Plate each has a ✱: level, then feedback | documented; code |
| S9 | `edit.delay-time` | row number in R5 | Edit, Down to page | ✱master (with clear; with glide in the 4-voice algorithms and Chorus+Rvb), then each voice | documented; code |
| S10 | `edit.chorus` | `5.n`, Chorus+Rvb only | Edit, Down to page | ✱master and ✱each voice: depth, rate | documented; code |
| S11 | `edit.filters` | `5.n`, M-Band+Rvb only | Edit, Down to page | ✱master and ✱each voice: high cut, low cut | documented; code |
| S12 | `edit.resonance` | `5.n`, Res1>Plate and Res2>Plate only | Edit, Down to page | ✱master resonance and high cut, then ✱each voice | documented; code |
| S13 | `edit.feedback` | row number in R9; in Res1>Plate and Res2>Plate it is under `edit.levels` | Edit, Down to page | master and each voice; in Glide>Hall each has a ✱: feedback, cross-feedback | documented; code |
| S14 | `edit.pitch` | `6.n`, Res1>Plate and Res2>Plate only | Edit, Down to page | Res1: assign, tuning, active, unison. Res2: ✱master (also key, scale, root, rule), then each voice | documented; code |
| S15 | `edit.panning` | row number in R11 | Edit, Down to page | master and each voice | documented; code |
| S16 | `edit.modulation` | row number in R12 | Edit, Down to page | ✱LFO, ✱AR envelope, envelopes left and right (release), ✱latch, ✱switches 1 and 2 | documented; code |
| S17 | `edit.patches` | last row; `Patch 0` with `✱Src`, `✱Dst` or `Values` | Edit, Down to page | patches 0–9: Load/✱ goes through source, destination, source values, destination values | documented; code |
| S18 | `soft-row-assign` | `Entering Soft Row assign`, then `Soft Row param:` and the position; Edit LED flashes | Edit, Up to page, hold Edit | SELECT: the position 0–9; ADJUST: the parameter that sits there | documented; code |
| S19 | `control.audio` | Control LED; `0.n` | Control, Down to page | ✱word clock (with status and error log), analogue and digital input level, auto lock, SCMS, emphasis, output level | documented; code |
| S20 | `control.system` | `1.n` | Control, Down to page | 1.0 **edit mode (Go, Pro)**, 1.1 mix mode (✱ when global), 1.2 tempo mode (✱ when global), 1.3 ✱bypass mode, 1.4 what is muted while an effect loads, 1.5 **memory protect**, 1.6 auto load, 1.7 patch update, 1.8 `Initialize` | documented; code |
| S21 | `control.card` | `2.n` | Control, Down to page | 2.0 `Bank Copy`, 2.1 `Load` (an extension from a card), 2.2 `Format` | documented; code |
| S22 | `control.midi` | `3.n` | Control, Down to page | 3.0 `Reset`, 3.1 receive, 3.2 transmit, 3.3 ✱program change, 3.4 automation (✱ when on), 3.5 ✱pedal, switches and ADJUST, 3.6 clock out, 3.7 **SysEx**, ✱device ID when on, 3.8 `Dump`, 3.9 dump speed (and sample dump size, with an extension loaded) | documented; code |
| S23 | `control.setup` | `4.n` | Control, Down to page | 4.0 `Store`, 4.1 `Load` | documented; code |
| S24 | `control.maps` | `5.0` | Control, Down to page | which effect each MIDI program number loads; SELECT runs along the numbers | documented; code |
| S25 | `control.chain` | `6.0` | Control, Down to page | chains 0–9 of effects | documented; code |
| S26 | `tempo.tempo` | **no mode LED lit**; `0.n` | Tempo, Down to page | rate (40–400 BPM), beat value, source (internal, MIDI) | documented; code |
| S27 | `tempo.tap` | no mode LED lit; `1.n` | Tempo, Down to page | tap duration, ✱tap source and level, average, tempo LED on or off | documented; code |
| S28 | `compare` | `Compare is on`, then the page you were on with the stored effect's values; Compare LED flashes | Compare | nothing: look and listen only | documented; code |
| S29 | `info` | a line of help, or the state of the thing: the running effect, the tempo, why a button won't work | hold any button | nothing | documented; code |
| S30 | `store-effect` | `Name:` above, the target location and what is in it below; `✱` marks the field | Store | Load/✱ steps name, ADJUST name, bank, location. In a name SELECT moves, ADJUST picks the character, Up and Down its kind | documented; code |
| S31 | `bank-copy` | `Card Bank copy`, `Src:` and `Dst:`; `✱` marks the field | Control, Down to page, Store | source and destination bank; Load/✱ moves between them | documented; code |
| S32 | `format-card` | `Card Name` | Control, Down to page, Store | the name: ADJUST character, SELECT position | documented; code |
| S33 | `store-setup` | the setup to store into | Control, Down to page, Store | ADJUST: one of 5 in the unit, or on the card | documented; code |
| S34 | `confirm.store-effect` | `Are you sure?` `(Press STORE)` | Store, Store | nothing | documented; code |
| S35 | `confirm.initialize` | `Are you sure?` `(Press STORE)` | Control, Down to page, Store | nothing | documented; code |
| S36 | `confirm.bank-copy` | `Are you sure?` | Control, Down to page, Store, Store | nothing | documented; code |
| S37 | `confirm.format-card` | `Are you sure?` | Control, Down to page, Store, Store | nothing | documented; code |
| S38 | `confirm.store-setup` | `Are you sure?` `(Press STORE)` | Control, Down to page, Store, Store | nothing | code |
| S39 | `power.diagnostic-card` | `Insert Diagnostic Card`, or the card's tests if one is in | power-on: Control+Tempo | nothing | documented: service manual; code |
| S40 | `power.error-log` | entry number and codes in hex, newest first | power-on: Control+Tempo, Control+Tempo | nothing; Up and Down scroll | documented: service manual; code |
| S41 | `power.extended-test` | `Extended DRAM Test`, up to two minutes | power-on: Compare | nothing | documented: service manual; code |
| S42 | `power.test-loop` | the power-on tests again and again | power-on: Up+Control | nothing | documented: service manual; code |
| S43 | `power.failure` | top red HEADROOM LEDs lit with the test number in binary; `E` and a number | power-on: a test fails | nothing; only Load/✱ is read | documented: service manual; code |
| S43a | `power.failure-stop` | `DIAGNOSTIC FAILURE OCCURRED` | power-on: a test fails, Load/✱ | nothing; the unit doesn't start by itself | documented: service manual; code |
| S44 | `power.failure-warning` | `WARNING! DO NOT CONTINUE` | power-on: a test fails, Load/✱, Up+Tempo | nothing | documented: service manual; code |
| S45 | `power.clear-memory` | `WARNING!` and a request to press Store to clear the SRAM | power-on: Down+Tap | nothing | documented: service manual; code |

**The Edit matrix by algorithm.** The row numbers, from the manual's drawings and the ROM's own tables. 4-voice = Concert Hall, Plate, Chamber,
Inverse, Infinite; each voice row is the master, then voices 1–4 (4-voice) or 1–6 (the others).

| ID | Row | 4-voice | Glide>Hall | Chorus+Rvb | M-Band+Rvb | Res1>Plate, Res2>Plate | Tag |
|---|---|---|---|---|---|---|---|
| R1 | controls, reverb time, reverb design | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | 0, 1, 2 | documented; code |
| R3 | glide FX | – | 3 | – | – | – | documented; code |
| R4 | levels | 3 | 4 | 3 | 3 | 3 | documented; code |
| R5 | delay time | 4 | 5 | 4 | 4 | 4 | documented; code |
| R6 | chorus | – | – | 5 | – | – | documented; code |
| R7 | filters | – | – | – | 5 | – | documented; code |
| R8 | resonance | – | – | – | – | 5 | documented; code |
| R9 | feedback | 5 | 6 | 6 | 6 | – | documented; code |
| R10 | pitch | – | – | – | – | 6 | documented; code |
| R11 | panning | 6 | 7 | 7 | 7 | 7 | documented; code |
| R12 | modulation, then patches | 7, then the last row | 8, then the last row | 8, then the last row | 8, then the last row | 8, then the last row | documented; code |

What varies inside the first three rows:

| ID | Row | Always there | Differs | Tag |
|---|---|---|---|---|
| R13 | controls | mix, FX adjust, ✱input level and pan, FX mix, FX width, ✱ADJUST | high cut: 4-voice and Chorus+Rvb. Voice diffusion: 4-voice and Glide>Hall. So the ✱ADJUST column is 0.7 in the 4-voice ones, 0.6 in Glide>Hall and Chorus+Rvb, 0.5 in the rest | documented; code |
| R14 | reverb time | low, mid, crossover, high cut, pre-delay (1.0–1.4), then ✱reflection level and delay | Inverse has slopes for the low and mid times. Infinite has the infinite switch at 1.5 and the rest one later. ✱Echo feedback and delay: all but Concert Hall, Inverse and Glide>Hall. ✱Post level and glide, last: 4-voice only | documented; code |
| R15 | reverb design | diffusion, and a way in or out of the reverb in the last column | Concert Hall, Glide>Hall: size, definition, depth, spin, chorus, link. Plate, Chorus+Rvb, Res1>Plate, Res2>Plate: size, attack, spin, link. Chamber, Infinite, M-Band+Rvb: size, shape, spread, spin, link. Inverse: duration, shape. Reverb width: 4-voice only | documented; code |

## Moves

"Mode buttons" go to the page last used in that mode. In Go mode the moves that need Pro are refused with a message
that points to Control 1.0.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `bank.program` | the last running effect is loaded, and by the code the last mode and place come back too, unless the effect is missing | none | documented; code (the mode) |
| M2 | `bank.*` | SELECT | `same` | one effect along | `F0 06 07 00 14 00 01 00 00 00 F7` | documented; code |
| M3 | `bank.*` | Up | `same` | 10 effects back | `F0 06 07 00 0C 00 F7` | documented; code |
| M4 | `bank.*` | Down | `same` | 10 effects on | `F0 06 07 00 0C 01 F7` | documented; code |
| M5 | `bank.*` | Up+Down | `same` | to 0.0 of the bank | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5a | `edit.*` | Up+Down | `edit.controls` | to 0.0; Pro only | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5b | `control.*` | Up+Down | `control.audio` | to 0.0 | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M5c | `tempo.*` | Up+Down | `tempo.tempo` | to 0.0 | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 01 F7` (N4) | documented; code |
| M6 | `bank.*` | Load/✱ | `same` | loads the effect shown; needless if Control 1.6 auto load is on | `F0 06 07 00 0C 03 F7` | documented; code |
| M7 | `bank.program` | Program Banks | `same` | next bank, going round | `F0 06 07 00 0C 02 F7` | documented; code |
| M8 | `bank.program` | Up+Program Banks | `same` | bank before; Down+Program Banks does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 02 F7` (N4) | documented; code |
| M9 | `bank.register` | Register Banks | `same` | next register or card bank, going round | `F0 06 07 00 0C 04 F7` | documented; code |
| M10 | `bank.register` | Up+Register Banks | `same` | bank before; Down+Register Banks does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 04 F7` (N4) | documented; code |
| M11 | `bank.register`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Program Banks | `bank.program` | – | `F0 06 07 00 0C 02 F7` | documented; code |
| M12 | `bank.program`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Register Banks | `bank.register` | – | `F0 06 07 00 0C 04 F7` | documented; code |
| M13 | `bank.*`, `control.*`, `tempo.*` | Edit | `edit.*` | in Go mode always the soft row | `F0 06 07 00 0C 06 F7` | documented; code |
| M14 | `bank.*`, `edit.*`, `tempo.*`, `soft-row-assign` | Control | `control.*` | not while comparing | `F0 06 07 00 0C 08 F7` | documented; code |
| M15 | `bank.*`, `edit.*`, `control.*`, `soft-row-assign` | Tempo | `tempo.*` | – | `F0 06 07 00 0C 0A F7` | documented; code |
| M16 | `edit.*` | Down | `next, wraps` | Pro only. Rows the algorithm hasn't got are skipped | `F0 06 07 00 0C 01 F7` | documented; code |
| M17 | `edit.*` | Up | `prev, wraps` | Pro only | `F0 06 07 00 0C 00 F7` | documented; code |
| M18 | `control.*`, `tempo.*` | Down | `next, wraps` | – | `F0 06 07 00 0C 01 F7` | documented; code (wraps) |
| M19 | `control.*`, `tempo.*` | Up | `prev, wraps` | – | `F0 06 07 00 0C 00 F7` | documented; code (wraps) |
| M20 | `edit.*`, `control.*`, `tempo.*` | Load/✱ | `same` | next sub-parameter, where there is a `✱`. At Control 2.1 and 4.1 it loads instead | `F0 06 07 00 0C 03 F7` | documented; code |
| M21 | `edit.controls` | Edit | `control.*` | to 1.1, from 0.0 mix, when the mix mode at Control 1.1 is global | `F0 06 07 00 0C 06 F7` | code |
| M22 | `edit.patches` | Edit | `edit.*` | on a source: to what that source is (the ADJUST or modulation parameter); on a destination: to that parameter; on values: to the next pair | `F0 06 07 00 0C 06 F7` | documented |
| M23 | `edit.*` | Edit | `back` | to the patch, after M22, and nothing else used since | `F0 06 07 00 0C 06 F7` | documented; code |
| M24 | `edit.*` | Up+Tempo | `same` | shows a time or rate as a tempo ratio, or back; only where the parameter can. Down+Tempo does the same | `F0 06 07 00 0C 00 F7 F0 06 07 00 0C 0A F7` (N4) | documented; code (Down+Tempo) |
| M25 | `tempo.tempo` | Tempo | `control.*` | to 1.2, from 0.0 rate, when the tempo mode at Control 1.2 is global; otherwise nothing | `F0 06 07 00 0C 0A F7` | code |
| M26 | `edit.soft-row` | hold Edit | `soft-row-assign` | Pro only | repeated, N4 | documented; code |
| M27 | `soft-row-assign` | Edit | `edit.soft-row` | Up, Down and Load/✱ also leave. If the position holds the mix and Control 1.1 is global, Edit goes to Control 1.1 instead | `F0 06 07 00 0C 06 F7` | documented; code |
| M28 | `bank.*`, `edit.*`, `tempo.*` | Compare | `compare` | only after an edit from the panel (LED lit); never in Control | `F0 06 07 00 0C 07 F7` | documented; code |
| M29 | `compare` | Compare | `back` | the edits are heard again. Meanwhile Program Banks, Register Banks, Edit and Tempo still open their modes; Up and Down in the banks, Store and Control are refused: `Not active when Compare is on` | `F0 06 07 00 0C 07 F7` | documented; code |
| M30 | `any` | Bypass | `same` | on or off | `F0 06 07 00 0C 09 F7` | documented; code |
| M31 | `any` | Tap | `same` | – | `F0 06 07 00 0C 0B F7` | documented; code (remote) |
| M32 | `bank.*`, `edit.*`, `control.*`, `tempo.*` | hold any button | `info` | – | repeated, N4 | documented; code |
| M33 | `info` | let go | `back` | – | none | documented; code |
| M34 | `bank.*`, `edit.*`, `control.*`, `tempo.*`, `soft-row-assign` | Store | `store-effect` | memory protect off, not comparing, and in Control not on an item of M36–M41 | `F0 06 07 00 0C 05 F7` | documented; code |
| M35 | `store-effect` | Store | `confirm.store-effect` | – | `F0 06 07 00 0C 05 F7` | documented; code |
| M36 | `control.system` | Store | `confirm.initialize` | on 1.8 | `F0 06 07 00 0C 05 F7` | documented; code |
| M37 | `control.card` | Store | `bank-copy` | on 2.0; memory protect off | `F0 06 07 00 0C 05 F7` | documented; code |
| M38 | `control.card` | Store | `format-card` | on 2.2; memory protect off, a card in | `F0 06 07 00 0C 05 F7` | documented; code |
| M39 | `control.setup` | Store | `store-setup` | on 4.0 | `F0 06 07 00 0C 05 F7` | documented; code |
| M40 | `control.midi` | Store | `same` | on 3.0: resets the MIDI controllers, at once | `F0 06 07 00 0C 05 F7` | documented; code |
| M41 | `control.midi` | Store | `same` | on 3.8: sends the dump chosen with ADJUST, at once | `F0 06 07 00 0C 05 F7` | documented; code |
| M42 | `bank-copy` | Store | `confirm.bank-copy` | refused if source and destination are the same bank | `F0 06 07 00 0C 05 F7` | documented; code |
| M43 | `format-card` | Store | `confirm.format-card` | – | `F0 06 07 00 0C 05 F7` | documented; code |
| M44 | `store-setup` | Store | `confirm.store-setup` | – | `F0 06 07 00 0C 05 F7` | code |
| M45 | `confirm.store-effect` | Store | `back` | **writes**, and loads the new effect | `F0 06 07 00 0C 05 F7` | documented; code |
| M46 | `confirm.initialize` | Store | `bank.program` | **wipes** the registers and setups, then starts afresh at P0 0.0 | `F0 06 07 00 0C 05 F7` | documented; code |
| M47 | `confirm.bank-copy` | Store | `control.card` | **overwrites** the destination bank | `F0 06 07 00 0C 05 F7` | documented; code |
| M48 | `confirm.format-card` | Store | `control.card` | **wipes** the card | `F0 06 07 00 0C 05 F7` | documented; code |
| M49 | `confirm.store-setup` | Store | `control.setup` | **writes** the setup, `Setup Saved` | `F0 06 07 00 0C 05 F7` | code |
| M50 | `confirm.*` | any button but Store | `back` | cancels; the button does **not** do its own job as well | `F0 06 07 00 0C 01 F7` (Down) | documented; code |
| M51 | `store-effect` | Program Banks | `bank.program` | `Store cancelled`. Register Banks, Edit, Control and Tempo cancel too, each to its own mode | `F0 06 07 00 0C 02 F7` | documented; code |
| M52 | `bank-copy`, `format-card`, `store-setup` | Control | `control.*` | nothing written. Program Banks, Register Banks, Edit and Tempo leave too, each to its own mode; from the bank copy also Up and Down | `F0 06 07 00 0C 08 F7` | code |
| M53 | `off` | power-on: Control+Tempo | `power.diagnostic-card` | hold until the display's dots go out; so for all of M53–M57 | none | documented: service manual; code |
| M53a | `power.failure`, `power.failure-stop` | Control+Tempo | `power.diagnostic-card` | at `power.failure` only for the ROM and SRAM tests | none | documented: service manual; code |
| M54 | `off` | power-on: Compare | `power.extended-test` | – | none | documented: service manual; code |
| M55 | `off` | power-on: Up+Control | `power.test-loop` | – | none | documented: service manual; code |
| M56 | `off` | power-on: Down+Tap | `power.clear-memory` | – | none | documented: service manual; code |
| M57 | `off` | power-on: Up+Bypass | `bank.program` | a quicker start: some tests are skipped | none | documented: service manual; code |
| M58 | `off` | power-on: a test fails | `power.failure` | – | none | documented: service manual; code |
| M59 | `power.diagnostic-card` | Control+Tempo | `power.error-log` | – | none | documented: service manual; code |
| M60 | `power.error-log` | Load/✱ | `power.diagnostic-card` | – | none | documented: service manual; code |
| M60a | `power.diagnostic-card` | Load/✱ | `bank.program` | the unit restarts | none | code |
| M61 | `power.extended-test` | wait | `bank.program` | the test passes | none | documented: service manual; code |
| M62 | `power.clear-memory` | Store | `bank.program` | **wipes** every register and setup and the error log; press any button, and it restarts, with up to two minutes of the extended test | none | documented: service manual; code |
| M63 | `power.clear-memory` | any button but Store | `bank.program` | cancelled | none | documented: service manual; code |
| M64 | `power.failure` | Load/✱ | `power.failure-stop` | runs the remaining tests first; not after a processor fault | none | documented: service manual; code |
| M65 | `power.failure-stop` | Up+Tempo | `power.failure-warning` | – | none | documented: service manual; code |
| M66 | `power.failure-warning` | Down+Tap | `bank.program` | starts in spite of the fault | none | documented: service manual; code |
| M67 | `power.failure` | Down | `same` | processor, ROM or SRAM faults only: an endless bus test that only the power switch ends | none | documented: service manual; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | load an effect | `bank.program` or `bank.register` | find it with SELECT, Up and Down, then Load/✱; **the new name on the display alone changes nothing** (`✱`) | documented; code |
| T2 | load an effect by MIDI | nowhere | a program change, with bank select: [midi-documented.md](https://wiki.jamtronix.com/pcm80/midi-documented/index.md). The sound drops out for about a second | measured 13 Dec 2026 (loads); measured 30 Nov 2026 (gap) |
| T3 | reach all the parameters | `control.system` | 1.0: ADJUST to Pro; then Edit | documented; code |
| T4 | put a parameter on the soft row | `soft-row-assign` | SELECT the position, ADJUST the parameter, Edit; then store the effect | documented |
| T5 | turn memory protect off | `control.system` | 1.5: ADJUST to off. It is on from the factory | documented; code |
| T6 | store an edited effect | `store-effect` | T5 first. Name it, Load/✱ to the bank and the location, Store, Store | documented; code |
| T7 | set the tempo by hand | anywhere | Tap twice. With the source at MIDI, or while comparing, Tap only restarts the LFO | documented |
| T8 | fix the mix for every effect | `control.system` | 1.1: global, then Load/✱ and set the value | documented |
| T9 | choose what Bypass does | `control.system` | 1.3: mute all, mute the input (factory), mute the output, or pass through | documented |
| T10 | send a backup | `control.midi` | 3.8: ADJUST to what, Store | documented; code |
| T11 | take SysEx, or change the device ID | `control.midi` | 3.7: on (factory); Load/✱ for the ID, 0 from the factory | documented; code (the defaults) |
| T12 | keep and recall a setup | `control.setup` | 4.0 Store, pick one, Store twice; 4.1 pick, Load/✱ | documented; code |
| T13 | factory settings without losing the registers | `control.setup` | 4.1: ADJUST back past the first setup to `Factory Settings`, Load/✱ | documented; code |
| T14 | see what is running | anywhere but a question | hold Program Banks | documented; code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `confirm.initialize`, M36, M46 | all registers and stored setups are lost. **Memory protect doesn't stop it** in the code | documented; code (the last) |
| H2 | M62 | the same from power-on, and the error log goes too | documented: service manual |
| H3 | `confirm.bank-copy`, M47 | the whole destination bank is replaced | documented; code |
| H4 | `confirm.format-card`, M48 | the card is emptied | documented; code |
| H5 | M45 | a register in use can be overwritten; only its name on the display warns you | documented |
| H6 | M49 | a stored setup is replaced, whether or not memory protect is on | code |
| H7 | M66 | a faulty unit is started: registers, and loudspeakers, are at risk | documented: service manual |
| H8 | M67, `power.test-loop` | only the power switch gets you out | documented: service manual |
| H9 | loading an effect, by panel or MIDI | the edits to the last one are lost, with no question | documented |
| H10 | the soft knob in the bank modes | turning ADJUST there changes the running effect, so it counts as an edit of its value, not a choice of effect | documented |
| H11 | output level, Control 0.6 | its two settings differ by 14 dB | documented |
| H12 | Control settings | they act at once and stay after power-off, without storing a setup | measured 29 Nov 2026 (1.1 and 3.1) |
| H13 | Anything that receives SysEx | **received dumps overwrite or delete registers, banks, maps, chains and setups even with memory protect on.** Protect guards the panel's Store only. See [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md) | code |
| H14 | Control 3.7 | switching SysEx off or changing the device ID from a script ends its own control | code |

## Remote navigation

**The code has a full remote panel: press, turn, read the display, read the LEDs. None of it has been sent to a
unit.** These commands are read from the PCM 80's own 1.10 code. They need Control 3.7 on, as it is from the factory
[documented].

| ID | What | Message | Tag |
|---|---|---|---|
| N1 | Frame | `F0 06 07 <device> <command> … F7`: `06` Lexicon, `07` the PCM 80 (the PCM 90 has `08` in [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor)); device 0–126, or `7F` for any | code |
| N2 | Press a button | `F0 06 07 00 0C <n> F7`. n: `00` Up, `01` Down, `02` Program Banks, `03` Load/✱, `04` Register Banks, `05` Store, `06` Edit, `07` Compare, `08` Control, `09` Bypass, `0A` Tempo, `0B` Tap. It sets the same bit as the real button's scan. **Never send n above `0B`**: those bits mean other things, one of which rewrites DSP registers | code |
| N3 | Turn a knob | `F0 06 07 00 14 <knob> <a> <b> <c> <d> F7`. Knob `00` SELECT, `01` ADJUST; the steps as a signed 16-bit number in four half-bytes, low first. One step left: `F0 06 07 00 14 00 0F 0F 0F 0F F7`. Large or fast repeated ADJUST turns can be accelerated; single steps aren't | code |
| N4 | Pairs, holding, timing | a pair: its two presses back to back. A hold: the press repeated faster than every 60 ms for more than 1.2 s. **So leave 200 ms or more between single presses**, or two can merge, and send none while an effect loads | code |
| N5 | Read the display | `F0 06 07 00 7F 08 00 00 00 00 00 F7`. The answer is `F0 06 07 <device> 08`, 20 characters of the top line, 20 of the bottom one, `F7`: 46 bytes. Block characters arrive as `7E`, the `✱` as `*`. A refused request gets `F0 06 07 <device> 7C F7` | code |
| N6 | Follow the panel | `F0 06 07 00 1E 02 F7` on, `F0 06 07 00 1E 00 F7` off; off after power-on. When on, the unit sends the display (as N5) whenever it changes, `1F` and four bytes when a button LED changes, and `20` and two bytes when only the headroom LEDs do, which with sound running is all the time | code |
| N7 | LEDs in `1F` | the first byte is the low 7 bits: 0 Program, 1 Load/✱, 2 Register, 4 Edit, 5 Compare, 6 Control; the second carries on with Bypass, Tempo. The next two are the headroom LEDs | code |
| N8 | First tries, the safest first | identity request; N5; N6 on and off; one SELECT step; then the mode buttons, well spaced | inferred |
| N9 | OS 1.00 | has the buttons, the knobs and requests, but not N6 | code |

Where you are: the LED bits give the mode (none of bits 0, 2, 4, 6 = Tempo), the lower left of the display the row and
column. A `✱` before the effect's name means it isn't loaded. Messages cover the display for a moment, so read twice.

To get to row 0 without a pair: send Up until the display shows row 0, then count Down from there.

When lost: Down cancels a question, then Program Banks goes home from everywhere else. Never send Store without reading the
display first.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | SysEx switched off, or the device ID changed (Control 3.7) | the unit no longer answers | **yes** | the panel; for a changed ID also messages to device `7F` | code |
| X2 | `power.*` | these run before the SysEx reader | no: buttons held at power-on | the panel, or the power switch | code; inferred |

Documented and needing no display: program changes load effects, and the controller given to ADJUST at Control 3.5
turns the soft knob. With automation on (Control 3.4) one unit passes value changes to another; the manual says the
other's mode doesn't follow.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the remote presses, knobs, display and LED messages work on a unit? Nothing in N1–N7 has been tried |
| Q7 | None of the power-on modes has been seen on a unit; they are from the service manual and the code |
| Q8 | What the text monitor on commands `0D`, `0E` and `0F` is good for ([midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md)); untried |
| Q9 | Control 2.1 loads an extension from a card; the manual leaves it for the future and no such card is known here |
