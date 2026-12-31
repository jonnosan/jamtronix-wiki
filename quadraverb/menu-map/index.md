# Alesis QuadraVerb Plus: menu map

Every page, power-on mode and hidden screen of the front panel, for software **2.03** of the QuadraVerb Plus. The screen
texts, the page order and the key handling are read from the code, then compared with the owner's manual and the Plus
addendum. **Only one thing was measured on a unit: program changes (N4)**; everything else is untried. The other image
studied calls itself 2.01 on its start-up screen and has the same pages in the same order.

**The plain QuadraVerb** has configurations 1 to 5 of this map, without the multi-tap delay, panning and tremolo. Its
own software was not read: for it the pages come from the owner's manual, and everything tagged only `code` is open.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route quadraverb STATE` prints a
route. Routes are for the configuration named in the step: which pages a button has depends on it.

| ID | Configuration, as on the CONFIG page | REVERB | DELAY | PITCH | EQ | MOD | Where | Tag |
|---|---|---|---|---|---|---|---|---|
| F1 | 1 `EQ→PCH→DL→REVERB` | yes | yes | yes | 3 bands | yes | both | documented; code |
| F2 | 2 `LEZLIE→DL→REVERB` | yes | yes | the Lezlie | 1 page, the horn level | yes | both | documented; code |
| F3 | 3 `GRAPHIC EQ→DELAY` | not used | yes | not used | 11 bands | yes | both | documented; code |
| F4 | 4 `5BAND EQ→PCH→DLY` | not used | yes, and multi-tap | yes | 5 bands | yes | both (multi-tap: Plus) | documented; code |
| F5 | 5 `3 BAND EQ→REVERB` | yes | not used | the reverb's chorus | 3 bands | yes | both | documented; code |
| F6 | 6 `RING→DL→REVERB` | yes | yes | the ring modulator | not used | yes | Plus | documented; code |
| F7 | 7 `RESONATOR→DL→REV` | yes | yes | the resonators | not used | yes | Plus | documented; code |
| F8 | 8 `SAMPLING` | not used | the sampler | not used | starts and stops the sample | not used | Plus | documented; code |

MIX, MIDI, STORE, CONFIG and NAME work in all eight. A button that is not used shows `NOT USED IN THIS` /
`CONFIGURATION` for about 2 seconds and puts the page before back [code].

## Panel

The sixteen buttons are two arrow pairs (PAGE, VALUE) and twelve lettered buttons. `A+B` = hold A, press B.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM | the PROGRAM page (printed PROG). Held: the other buttons become digits, C5 | `F0 00 00 0E 02 01 00 00 F7` | documented; code (digits, remote) |
| C2 | REVERB, DELAY, PITCH, EQ, MIDI, CONFIG, MIX, MOD, NAME | the **first** page of that section, also when pressed again. The LED shows the section you are in | one message each, see Moves | documented; code (always the first page, remote) |
| C3 | PAGE up, PAGE down | the next or previous page; stops at both ends. Some screens have two pages that differ only in the cursor | none; a message opens any page directly, N2 | documented; code |
| C4 | VALUE up, VALUE down | changes the value, at once and audibly; harder = faster. **Both together: the default** (on the PROGRAM page: program 00). A press on a page of the effect marks the program edited, even at the end of the range; on the MIDI and STORE pages it doesn't, and on PROGRAM it loads a program | none; a message sets the value, N5 | documented; code (edited mark, program 00) |
| C5 | PROGRAM + two digits | loads a program: hold PROGRAM, press two of REVERB 1, DELAY 2, PITCH 3, EQ 4, MIDI 5, CONFIG 6, MIX 7, MOD 8, NAME 9, BYPASS 0. The digits are printed by the buttons. Letting go after one digit loads nothing | N4 | documented; code |
| C6 | STORE | the STORE pages; pressed there: **writes at once**. On the SEND MIDI PROG pages: sends the dump | none writes; N8 stores by SysEx | documented; code |
| C7 | BYPASS | direct sound only, on or off. If the direct level is 0 or DIRECT SIGNAL is POST-EQ it mutes. Not stored; a program change leaves it as it is; off after power-on. Configuration 8: records | none | documented; code |
| C8 | INPUT, OUTPUT | levels; not stored | none | documented |
| C9 | Level LEDs | −18, −12, −6 dB, Clip | none | documented |
| C10 | BYPASS jack | a footswitch that does what BYPASS does | none | documented |
| C11 | PROGRAM ADVANCE jack | a footswitch: the next program of the FOOTSWITCH RANGE, round and round. Edits are dropped | none | documented; code (edits) |

### What each button does in each mode

| ID | Where | REVERB … NAME | PAGE | VALUE | STORE | BYPASS | Tag |
|---|---|---|---|---|---|---|---|
| B1 | parameter pages, configurations 1–7 | first page of the section | next, previous | the value | opens STORE | bypass | documented; code |
| B2 | `program` | the section | up: compare, if edited (not in configuration 8) | **loads the next program, edits are lost** | opens STORE | bypass | documented; code |
| B3 | PROGRAM held | digits 1–9 (STORE is none) | up: credits | loads the next or previous program, as usual | opens STORE | digit 0 | code |
| B4 | `compare` | back to the edits, then the section | back to the edits | back to the edits, then **loads another program, so they are lost** | back to the edits, opens STORE | bypass, still comparing | code; documented (that any button returns) |
| B5 | `store.*` | the section | the four STORE pages | location or factory program | **writes** | bypass | documented; code |
| B6 | `midi.send`, `midi.send-to` | the section | next, previous | what to send, or to where | sends the dump | bypass | documented; code |
| B7 | `tap.time`, `.volume`, `.panning`, `.feedback` | the section, but DELAY: next tap, same page | next, previous | the value for this tap | opens STORE | bypass | documented; code |
| B8 | any page, configuration 8 | the section, but EQ: starts or stops the sample | as ever | as ever | as ever | **records a new sample** | documented; code (any page) |
| B9 | `sampling.waiting` | ends the wait, then the section | ends the wait | ends the wait | ends the wait | ends the wait, `SAMPLING ABORTED` | code |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power on
    off --> power: buttons held at power on
    program --> compare: PAGE up when edited
    program --> version: PAGE up with PAGE down
    program --> credits: PROGRAM with PAGE up
    program --> edit: REVERB DELAY PITCH EQ MIX MOD
    program --> tap: DELAY, multi-tap
    program --> midi: MIDI
    program --> store: STORE
    program --> config: CONFIG
    program --> name: NAME
    edit --> store: STORE
    edit --> program: PROGRAM
    compare --> edit: any section button
    edit --> sampling: BYPASS, configuration 8
    sampling --> edit: PAGE or a section button
    store --> program: STORE on RECALL ALL
    power --> program: by itself
```

## States

A slash separates the two lines of the display; `xx` stands for the value. "Set here" has the range; both VALUE
buttons together give the default. The paths start at the PROGRAM page, but every section button works from every
page. Ranges are the code's. The manual's charts give 0 to 99 for the LFO speed and depth, and the addendum for the
panning and tremolo speeds; the code has 1 to 99: documented and code disagree.

"Opened by SysEx" is a complete message that should put that page on the display and change nothing. The message layout
and the page numbers are in [Bob Page's notes of 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy)
[reported; code]; leaving out the value is read from the code only [code; untried]. It needs
SYSEX ENABLE ON. It is ignored if the present configuration has no such page; if the present type has other pages, the
page with that number opens.

### Program pages

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S1 | `program` | `PROGRAM xx` / `"the name"`; a `.` after the number means edited since it was loaded | (home) | the program, 00–99, loaded at once | `F0 00 00 0E 02 01 00 00 F7` | documented; code |
| S2 | `compare` | `PROGRAM xx` / `* COMPARING *` | PROGRAM, PAGE up | nothing. You hear the stored program; the edits are kept aside. Only with an edited program, and not when it is in configuration 8 | no | documented; code |
| S3 | `version` | `SOFTWARE VERSION` / `NUMBER: 2.03` | PROGRAM, PAGE up+PAGE down | nothing; goes by itself | no | code |
| S4 | `credits` | blank in 2.03; scrolling credits in 2.01 | PROGRAM+PAGE up | nothing; goes by itself | no | code |

### REVERB: configurations 1, 2, 6, 7

HALL has no density page, so every page after it is one press and one number lower. REVERSE ends at `high-decay`.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S5 | `edit.reverb.type` | `REVERB TYPE:` / the choice | REVERB | PLATE 1, ROOM 1, CHAMBER 1, HALL 1, REVERSE 1 | `F0 00 00 0E 02 01 01 00 F7` | documented; code |
| S6 | `edit.reverb.input-1` | `REVERB INPUT 1:` / the choice | REVERB, PAGE up | PRE-EQ, POST-EQ, PITCH OUTPUT, DELAY MIX INPUT; in 2: PRE-LEZLIE, LEZLIE OUTPUT, DELAY MIX INPUT; in 6: PRE-RING, RING OUTPUT, …; in 7: PRE-RESONATOR, RESONATOR OUTPUT, … | `F0 00 00 0E 02 01 01 01 F7` | documented; code |
| S7 | `edit.reverb.input-2` | `REVERB INPUT 2:` / the choice | REVERB, PAGE up x2 | PITCH OUTPUT, DELAY OUTPUT; in 2, 6, 7: LEZLIE, RING or RESONATOR OUTPUT instead of PITCH OUTPUT | `F0 00 00 0E 02 01 01 02 F7` | documented; code |
| S8 | `edit.reverb.input-mix` | `REVERB INPUT MIX` / `1 ←xx→ 2` | REVERB, PAGE up x3 | balance of the two inputs: 99 to input 1 … 0 … 99 to input 2 | `F0 00 00 0E 02 01 01 03 F7` | documented; code |
| S9 | `edit.reverb.predelay` | `REVERB PREDELAY:` / `xxx milliseconds` | REVERB, PAGE up x4 | 1–140 ms | `F0 00 00 0E 02 01 01 04 F7` | documented; code |
| S10 | `edit.reverb.predelay-mix` | `PREDELAY MIX:` / `PRE ←xx→ POST` | REVERB, PAGE up x5 | reverb input before and after the predelay: 99 PRE … 0 … 99 POST | `F0 00 00 0E 02 01 01 05 F7` | documented; code |
| S11 | `edit.reverb.decay` | `REVERB DECAY:` / `xx` | REVERB, PAGE up x6 | 0–99; for REVERSE the page is `REVERB REVERSE` / `TIME: xx` | `F0 00 00 0E 02 01 01 06 F7` | documented; code |
| S12 | `edit.reverb.diffusion` | `REVERB DIFFUSION` / `AMOUNT: x` | REVERB, PAGE up x7 | 1–9 | `F0 00 00 0E 02 01 01 07 F7` | documented; code |
| S13 | `edit.reverb.density` | `REVERB DENSITY:` / `x` | REVERB, PAGE up x8 | 1–9; **HALL has no such page** | `F0 00 00 0E 02 01 01 08 F7` | documented; code |
| S14 | `edit.reverb.low-decay` | `LOW FREQUENCY` / `DECAY: -xx` | REVERB, PAGE up x9 | −60 to 0 | `F0 00 00 0E 02 01 01 09 F7` (HALL: page `08`) | documented; code |
| S15 | `edit.reverb.high-decay` | `HIGH FREQUENCY` / `DECAY: -xx` | REVERB, PAGE up x10 | −60 to 0; last page for REVERSE | `F0 00 00 0E 02 01 01 0A F7` (HALL: page `09`) | documented; code |
| S16 | `edit.reverb.gate` | `REVERB GATE:` / `OFF` | REVERB, PAGE up x11 | OFF, ON | `F0 00 00 0E 02 01 01 0B F7` (HALL: page `0A`) | documented; code |
| S17 | `edit.reverb.gate-hold` | `REVERB GATE HOLD` / `TIME:  xx` | REVERB, PAGE up x12 | 0–99 | `F0 00 00 0E 02 01 01 0C F7` (HALL: page `0B`) | documented; code |
| S18 | `edit.reverb.gate-release` | `REVERB GATE` / `RELEASE TIME: xx` | REVERB, PAGE up x13 | 0–99 | `F0 00 00 0E 02 01 01 0D F7` (HALL: page `0C`) | documented; code |
| S19 | `edit.reverb.gate-level` | `REVERB GATED` / `LEVEL:  xx%` | REVERB, PAGE up x14 | 0–99 % | `F0 00 00 0E 02 01 01 0E F7` (HALL: page `0D`) | documented; code |

### REVERB: configuration 5

The same exceptions for HALL and REVERSE.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S20 | `edit.reverb-5.type` | `REVERB TYPE:` / the choice | REVERB | PLATE 2, ROOM 2, CHAMBER 2, HALL 2, REVERSE 2 | `F0 00 00 0E 02 01 01 00 F7` | documented; code |
| S21 | `edit.reverb-5.input` | `REVERB INPUT:` / the choice | REVERB, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 01 01 F7` | documented; code |
| S22 | `edit.reverb-5.predelay` | `REVERB PREDELAY:` / `xxx milliseconds` | REVERB, PAGE up x2 | 1–140 ms | `F0 00 00 0E 02 01 01 02 F7` | documented; code |
| S23 | `edit.reverb-5.predelay-mix` | `PREDELAY MIX:` / `PRE ←xx→ POST` | REVERB, PAGE up x3 | reverb input before and after the predelay: 99 PRE … 0 … 99 POST | `F0 00 00 0E 02 01 01 03 F7` | documented; code |
| S24 | `edit.reverb-5.decay` | `REVERB DECAY:` / `xx` | REVERB, PAGE up x4 | 0–99; for REVERSE the page is `REVERB REVERSE` / `TIME: xx` | `F0 00 00 0E 02 01 01 04 F7` | documented; code |
| S25 | `edit.reverb-5.diffusion` | `REVERB DIFFUSION` / `AMOUNT: x` | REVERB, PAGE up x5 | 1–9 | `F0 00 00 0E 02 01 01 05 F7` | documented; code |
| S26 | `edit.reverb-5.density` | `REVERB DENSITY:` / `x` | REVERB, PAGE up x6 | 1–9; **HALL has no such page** | `F0 00 00 0E 02 01 01 06 F7` | documented; code |
| S27 | `edit.reverb-5.low-decay` | `LOW FREQUENCY` / `DECAY: -xx` | REVERB, PAGE up x7 | −60 to 0 | `F0 00 00 0E 02 01 01 07 F7` (HALL: page `06`) | documented; code |
| S28 | `edit.reverb-5.high-decay` | `HIGH FREQUENCY` / `DECAY: -xx` | REVERB, PAGE up x8 | −60 to 0; last page for REVERSE | `F0 00 00 0E 02 01 01 08 F7` (HALL: page `07`) | documented; code |
| S29 | `edit.reverb-5.gate` | `REVERB GATE:` / `OFF` | REVERB, PAGE up x9 | OFF, ON | `F0 00 00 0E 02 01 01 09 F7` (HALL: page `08`) | documented; code |
| S30 | `edit.reverb-5.gate-hold` | `REVERB GATE HOLD` / `TIME:  xx` | REVERB, PAGE up x10 | 0–99 | `F0 00 00 0E 02 01 01 0A F7` (HALL: page `09`) | documented; code |
| S31 | `edit.reverb-5.gate-release` | `REVERB GATE` / `RELEASE TIME: xx` | REVERB, PAGE up x11 | 0–99 | `F0 00 00 0E 02 01 01 0B F7` (HALL: page `0A`) | documented; code |
| S32 | `edit.reverb-5.gate-level` | `REVERB GATED` / `LEVEL:  xx%` | REVERB, PAGE up x12 | 0–99 % | `F0 00 00 0E 02 01 01 0C F7` (HALL: page `0B`) | documented; code |

### DELAY

The pages depend on the configuration and on DELAY TYPE (MONO DELAY, STEREO DELAY, PING PONG DELAY). In configurations 1
and 4 they are `edit.delay` or, for STEREO, `edit.delay-stereo`; in 2, 6 and 7 the two `-mix` groups; in 3 the two
`-graphic` groups.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S33 | `edit.delay.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY; MULTI TAP DELAY too in configuration 4 | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S34 | `edit.delay.input` | `DELAY INPUT 1:` / the choice | DELAY, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S35 | `edit.delay.mix` | `DELAY INPUT MIX:` / `1 ←xx→ PITCH` | DELAY, PAGE up x2 | balance of delay input 1 and the pitch output: 99 … 0 … 99 | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S36 | `edit.delay.time` | `DELAY TIME:` / `xxx milliseconds` | DELAY, PAGE up x3 | 1–800 ms; configuration 4: to 1500; PING PONG: half of that (400 or 750) | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S37 | `edit.delay.feedback` | `DELAY FEEDBACK:` / `xx%` | DELAY, PAGE up x4 | 0–99 % | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S38 | `edit.delay-stereo.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY; MULTI TAP DELAY too in configuration 4 | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S39 | `edit.delay-stereo.input` | `DELAY INPUT 1:` / the choice | DELAY, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S40 | `edit.delay-stereo.mix` | `DELAY INPUT MIX:` / `1 ←xx→ PITCH` | DELAY, PAGE up x2 | balance of delay input 1 and the pitch output: 99 … 0 … 99 | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S41 | `edit.delay-stereo.left-time` | `LEFT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x3 | 1–400 ms; configuration 4: to 750 | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S42 | `edit.delay-stereo.left-feedback` | `DELAY FEEDBACK` / `LEFT:   xx%` | DELAY, PAGE up x4 | 0–99 % | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S43 | `edit.delay-stereo.right-time` | `RIGHT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x5 | 1–400 ms; configuration 4: to 750 | `F0 00 00 0E 02 01 02 05 F7` | documented; code |
| S44 | `edit.delay-stereo.right-feedback` | `DELAY FEEDBACK` / `RIGHT:  xx%` | DELAY, PAGE up x6 | 0–99 % | `F0 00 00 0E 02 01 02 06 F7` | documented; code |
| S45 | `edit.delay-mix.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S46 | `edit.delay-mix.mix` | `DELAY INPUT MIX:` / `IN ←xx→ LEZLIE` | DELAY, PAGE up | balance of input and Lezlie output: 99 … 0 … 99; `IN ←xx→ RING` in 6, `IN←xx→RESONATOR` in 7 | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S47 | `edit.delay-mix.time` | `DELAY TIME:` / `xxx milliseconds` | DELAY, PAGE up x2 | 1–800 ms, PING PONG to 400; **configuration 7: 720 and 320** | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S48 | `edit.delay-mix.feedback` | `DELAY FEEDBACK:` / `xx%` | DELAY, PAGE up x3 | 0–99 % | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S49 | `edit.delay-mix-stereo.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S50 | `edit.delay-mix-stereo.mix` | `DELAY INPUT MIX:` / `IN ←xx→ LEZLIE` | DELAY, PAGE up | balance of input and Lezlie output: 99 … 0 … 99; `IN ←xx→ RING` in 6, `IN←xx→RESONATOR` in 7 | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S51 | `edit.delay-mix-stereo.left-time` | `LEFT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x2 | 1–400 ms; **configuration 7: to 320** | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S52 | `edit.delay-mix-stereo.left-feedback` | `DELAY FEEDBACK` / `LEFT:   xx%` | DELAY, PAGE up x3 | 0–99 % | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S53 | `edit.delay-mix-stereo.right-time` | `RIGHT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x4 | 1–400 ms; **configuration 7: to 320** | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S54 | `edit.delay-mix-stereo.right-feedback` | `DELAY FEEDBACK` / `RIGHT:  xx%` | DELAY, PAGE up x5 | 0–99 % | `F0 00 00 0E 02 01 02 05 F7` | documented; code |
| S55 | `edit.delay-graphic.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S56 | `edit.delay-graphic.input` | `DELAY INPUT:` / the choice | DELAY, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 02 01 F7` | code |
| S57 | `edit.delay-graphic.time` | `DELAY TIME:` / `xxxx millisecs` | DELAY, PAGE up x2 | 1–1500 ms; PING PONG: to 750 | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S58 | `edit.delay-graphic.feedback` | `DELAY FEEDBACK:` / `xx%` | DELAY, PAGE up x3 | 0–99 % | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S59 | `edit.delay-graphic-stereo.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S60 | `edit.delay-graphic-stereo.input` | `DELAY INPUT:` / the choice | DELAY, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 02 01 F7` | code |
| S61 | `edit.delay-graphic-stereo.left-time` | `LEFT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x2 | 1–750 ms | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S62 | `edit.delay-graphic-stereo.left-feedback` | `DELAY FEEDBACK` / `LEFT:   xx%` | DELAY, PAGE up x3 | 0–99 % | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S63 | `edit.delay-graphic-stereo.right-time` | `RIGHT DELAY TIME` / `xxx milliseconds` | DELAY, PAGE up x4 | 1–750 ms | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S64 | `edit.delay-graphic-stereo.right-feedback` | `DELAY FEEDBACK` / `RIGHT:  xx%` | DELAY, PAGE up x5 | 0–99 % | `F0 00 00 0E 02 01 02 05 F7` | documented; code |

### DELAY: the multi-tap delay (Plus, configuration 4)

Only with DELAY TYPE at MULTI TAP DELAY. DELAY TIME, VOLUME, PANNING and FEEDBACK are for one tap, chosen
at `tap.number`; on those four pages DELAY steps the tap.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S65 | `tap.type` | `DELAY TYPE:` / the choice | DELAY | MONO DELAY, STEREO DELAY, PING PONG DELAY, MULTI TAP DELAY | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S66 | `tap.input` | `DELAY INPUT 1:` / the choice | DELAY, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S67 | `tap.mix` | `DELAY INPUT MIX:` / `1 ←xx→ PITCH` | DELAY, PAGE up x2 | balance of delay input 1 and the pitch output: 99 … 0 … 99 | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S68 | `tap.number` | `TAP NUMBER:` / `x` | DELAY, PAGE up x3 | which tap the next four pages show: 1–8 | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S69 | `tap.time` | `TAP x DELAY TIME` / `xxxx millisecs` | DELAY, PAGE up x4 | 1–1500 ms, per tap, counted from the tap before; the eight together stop at 1500 | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S70 | `tap.volume` | `TAP x VOLUME:` / `xx` | DELAY, PAGE up x5 | 0–99, per tap | `F0 00 00 0E 02 01 02 05 F7` | documented; code |
| S71 | `tap.panning` | `TAP x PANNING:` / `LEFT ←xx→ RIGHT` | DELAY, PAGE up x6 | 99 left … 0 … 99 right, per tap | `F0 00 00 0E 02 01 02 06 F7` | documented; code |
| S72 | `tap.feedback` | `TAP x FEEDBACK:` / `xx%` | DELAY, PAGE up x7 | 0–99 %, per tap | `F0 00 00 0E 02 01 02 07 F7` | documented; code |
| S73 | `tap.master` | `MASTER FEEDBACK:` / `xx%` | DELAY, PAGE up x8 | 0–99 %; scales the feedback of all the taps | `F0 00 00 0E 02 01 02 08 F7` | documented; code |

### DELAY: the sampler (Plus, configuration 8)

In configuration 8 BYPASS records and EQ plays from **every** page. The sample is not part of a program: no store or
dump holds it [code], so expect to lose it at power-off and with another configuration [inferred]. The paths of the
`sampling` states start with configuration 8 already chosen.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S74 | `edit.sample.playback` | `SAMPLE PLAYBACK:` / the choice | DELAY | LOOPING, ONE SHOT, AUDIO TRIGGER | `F0 00 00 0E 02 01 02 00 F7` | documented; code |
| S75 | `edit.sample.start` | `SAMPLE START:` / `x.xx SECONDS` | DELAY, PAGE up | 0.00–1.50 s | `F0 00 00 0E 02 01 02 01 F7` | documented; code |
| S76 | `edit.sample.length` | `SAMPLE LENGTH:` / `x.xx SECONDS` | DELAY, PAGE up x2 | 0.05–1.55 s | `F0 00 00 0E 02 01 02 02 F7` | documented; code |
| S77 | `edit.sample.audio-record` | `AUDIO TRIGGER` / `SAMPLING: OFF` | DELAY, PAGE up x3 | OFF, ON; ON: recording waits for sound | `F0 00 00 0E 02 01 02 03 F7` | documented; code |
| S78 | `edit.sample.midi` | `MIDI TRIGGER:` / the choice | DELAY, PAGE up x4 | OFF, GATED, ONE SHOT | `F0 00 00 0E 02 01 02 04 F7` | documented; code |
| S79 | `edit.sample.low-limit` | `MIDI TRIGGER` / `LOW LIMIT: xxx` | DELAY, PAGE up x5 | 0–127; lowest note that plays | `F0 00 00 0E 02 01 02 05 F7` | documented; code |
| S80 | `edit.sample.base` | `MIDI TRIGGER` / `BASE: xxx` | DELAY, PAGE up x6 | 0–127; the note with the original pitch; 60 by default | `F0 00 00 0E 02 01 02 06 F7` | documented; code |
| S81 | `edit.sample.high-limit` | `MIDI TRIGGER` / `HIGH LIMIT: xxx` | DELAY, PAGE up x7 | 0–127; highest note that plays | `F0 00 00 0E 02 01 02 07 F7` | documented; code |
| S82 | `sampling.recording` | `SAMPLING........` | BYPASS | nothing; 1.55 s at most, then the sample is kept | no | documented; code |
| S83 | `sampling.waiting` | `WAITING FOR` / `AUDIO THRESHOLD` | BYPASS | nothing; with AUDIO TRIGGER ON. The sound that lights the −18 dB LED starts the recording | no | documented; code |
| S84 | `sampling.ready` | `PUSH EQ TO TRIG.` / `SAMPLE PLAYBACK` | BYPASS, wait | nothing; after a recording, or when a loop is stopped | no | documented; code |
| S85 | `sampling.looping` | `PUSH EQ TO STOP` / `SAMPLE PLAYBACK` | EQ | nothing; with SAMPLE PLAYBACK at LOOPING | no | documented; code |

### PITCH: configurations 1 and 4

`edit.chorus` for MONO and STEREO CHORUS, `edit.flange` for MONO and STEREO FLANGE, `edit.detune` for PITCH DETUNE,
`edit.phaser` for PHASE SHIFTER.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S86 | `edit.chorus.mode` | `PITCH MODE:` / the choice | PITCH | MONO CHORUS, STEREO CHORUS, MONO FLANGE, STEREO FLANGE, PITCH DETUNE, PHASE SHIFTER | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S87 | `edit.chorus.input` | `PITCH INPUT:` / the choice | PITCH, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S88 | `edit.chorus.wave` | `LFO WAVESHAPE:` / the choice | PITCH, PAGE up x2 | TRIANGLE, SQUARE | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S89 | `edit.chorus.speed` | `LFO SPEED:` / `xx` | PITCH, PAGE up x3 | 1–99 | `F0 00 00 0E 02 01 03 03 F7` | documented; code |
| S90 | `edit.chorus.depth` | `LFO DEPTH:` / `xx` | PITCH, PAGE up x4 | 1–99 | `F0 00 00 0E 02 01 03 04 F7` | documented; code |
| S91 | `edit.chorus.feedback` | `PITCH FEEDBACK:` / `xx%` | PITCH, PAGE up x5 | 0–99 % | `F0 00 00 0E 02 01 03 05 F7` | documented; code |
| S92 | `edit.flange.mode` | `PITCH MODE:` / the choice | PITCH | MONO CHORUS, STEREO CHORUS, MONO FLANGE, STEREO FLANGE, PITCH DETUNE, PHASE SHIFTER | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S93 | `edit.flange.input` | `PITCH INPUT:` / the choice | PITCH, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S94 | `edit.flange.speed` | `LFO SPEED:` / `xx` | PITCH, PAGE up x2 | 1–99 | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S95 | `edit.flange.depth` | `LFO DEPTH:` / `xx` | PITCH, PAGE up x3 | 1–99 | `F0 00 00 0E 02 01 03 03 F7` | documented; code |
| S96 | `edit.flange.feedback` | `PITCH FEEDBACK:` / `xx%` | PITCH, PAGE up x4 | 0–99 % | `F0 00 00 0E 02 01 03 04 F7` | documented; code |
| S97 | `edit.flange.trigger` | `TRIGGER FLANGE:` / `OFF` | PITCH, PAGE up x5 | OFF, ON; ON: a loud input restarts the sweep | `F0 00 00 0E 02 01 03 05 F7` | documented; code |
| S98 | `edit.detune.mode` | `PITCH MODE:` / the choice | PITCH | MONO CHORUS, STEREO CHORUS, MONO FLANGE, STEREO FLANGE, PITCH DETUNE, PHASE SHIFTER | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S99 | `edit.detune.input` | `PITCH INPUT:` / the choice | PITCH, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S100 | `edit.detune.amount` | `DETUNE AMOUNT:` / `+xx` | PITCH, PAGE up x2 | −99 to +99 | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S101 | `edit.phaser.mode` | `PITCH MODE:` / the choice | PITCH | MONO CHORUS, STEREO CHORUS, MONO FLANGE, STEREO FLANGE, PITCH DETUNE, PHASE SHIFTER | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S102 | `edit.phaser.input` | `PITCH INPUT:` / the choice | PITCH, PAGE up | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S103 | `edit.phaser.speed` | `PHASER SPEED:` / `xx` | PITCH, PAGE up x2 | 1–99 | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S104 | `edit.phaser.depth` | `PHASER DEPTH:` / `xx` | PITCH, PAGE up x3 | 1–99 | `F0 00 00 0E 02 01 03 03 F7` | documented; code |

### PITCH: configurations 2, 5, 6, 7

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S105 | `edit.lezlie.separation` | `LEZLIE STEREO` / `SEPARATION: xx` | PITCH | 0–99 | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S106 | `edit.lezlie.motor` | `LEZLIE MOTOR` / `CONTROL: OFF` | PITCH, PAGE up | OFF, ON; the rotors turn or stop | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S107 | `edit.lezlie.speed` | `LEZLIE SPEED:` / the choice | PITCH, PAGE up x2 | SLOW, FAST | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S108 | `edit.reverb-chorus.switch` | `REVERB CHORUS:` / `OFF` | PITCH | OFF, ON; configuration 5. OFF: this is the only page | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S109 | `edit.reverb-chorus.wave` | `LFO WAVESHAPE:` / the choice | PITCH, PAGE up | TRIANGLE, SQUARE | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S110 | `edit.reverb-chorus.speed` | `LFO SPEED:` / `xx` | PITCH, PAGE up x2 | 1–99 | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S111 | `edit.reverb-chorus.depth` | `LFO DEPTH:` / `xx` | PITCH, PAGE up x3 | 1–99 | `F0 00 00 0E 02 01 03 03 F7` | documented; code |
| S112 | `edit.ring.shift` | `SPECTRUM SHIFT:` / `xxxHz` | PITCH | 1–300 Hz | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S113 | `edit.ring.output-mix` | `RING MOD. OUTPUT` / `MIX:  DOWN←xx→UP` | PITCH, PAGE up | balance of the down- and up-shifted signal at the output: 99 … 0 … 99 | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S114 | `edit.ring.effects-mix` | `DEL/REVERB INPUT` / `MIX:  DOWN←xx→UP` | PITCH, PAGE up x2 | the same balance for what feeds delay and reverb: 99 … 0 … 99 | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S115 | `edit.resonator.gate` | `RESONATOR GATE` / `MODE:` and the choice | PITCH | CONTINUOUS, MIDI GATED; GATED: each resonator sounds only while its MIDI note is held | `F0 00 00 0E 02 01 03 00 F7` | documented; code |
| S116 | `edit.resonator.decay` | `RESONATOR DECAY:` / `xx` | PITCH, PAGE up | 0–99 | `F0 00 00 0E 02 01 03 01 F7` | documented; code |
| S117 | `edit.resonator.tune-1` | `RESONATOR 1 TUNE` / `+xx SEMI TONE` | PITCH, PAGE up x2 | −24 to +36 semitones | `F0 00 00 0E 02 01 03 02 F7` | documented; code |
| S118 | `edit.resonator.tune-2` | `RESONATOR 2 TUNE` / `+xx SEMI TONE` | PITCH, PAGE up x3 | −24 to +36 semitones | `F0 00 00 0E 02 01 03 03 F7` | documented; code |
| S119 | `edit.resonator.tune-3` | `RESONATOR 3 TUNE` / `+xx SEMI TONE` | PITCH, PAGE up x4 | −24 to +36 semitones | `F0 00 00 0E 02 01 03 04 F7` | documented; code |
| S120 | `edit.resonator.tune-4` | `RESONATOR 4 TUNE` / `+xx SEMI TONE` | PITCH, PAGE up x5 | −24 to +36 semitones | `F0 00 00 0E 02 01 03 05 F7` | documented; code |
| S121 | `edit.resonator.tune-5` | `RESONATOR 5 TUNE` / `+xx SEMI TONE` | PITCH, PAGE up x6 | −24 to +36 semitones | `F0 00 00 0E 02 01 03 06 F7` | documented; code |

### EQ

Three bands in configurations 1 and 5 (`edit.eq`), five in 4, eleven in 3, the horn level only in 2. The gain pages show
two decimals.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S122 | `edit.eq.low-freq` | `LOW EQ FREQUENCY` / `xxxHz` | EQ | 20–999 Hz | `F0 00 00 0E 02 01 04 00 F7` | documented; code |
| S123 | `edit.eq.low-gain` | `LOW EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 01 F7` | documented; code |
| S124 | `edit.eq.mid-freq` | `MID EQ FREQUENCY` / `xxxxHz` | EQ, PAGE up x2 | 200–9999 Hz | `F0 00 00 0E 02 01 04 02 F7` | documented; code |
| S125 | `edit.eq.mid-width` | `MID EQ BANDWIDTH` / `x.xx OCTAVES` | EQ, PAGE up x3 | 0.20–2.55 octaves | `F0 00 00 0E 02 01 04 03 F7` | documented; code |
| S126 | `edit.eq.mid-gain` | `MID EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up x4 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 04 F7` | documented; code |
| S127 | `edit.eq.high-freq` | `HI EQ FREQUENCY` / `xxxxxHz` | EQ, PAGE up x5 | 2000–18000 Hz | `F0 00 00 0E 02 01 04 05 F7` | documented; code |
| S128 | `edit.eq.high-gain` | `HI EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up x6 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 06 F7` | documented; code |
| S129 | `edit.eq-5.low-freq` | `LOW EQ FREQUENCY` / `xxxHz` | EQ | 20–999 Hz | `F0 00 00 0E 02 01 04 00 F7` | documented; code |
| S130 | `edit.eq-5.low-gain` | `LOW EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 01 F7` | documented; code |
| S131 | `edit.eq-5.low-mid-freq` | `LOW MID EQ FREQ` / `xxxHz` | EQ, PAGE up x2 | 20–500 Hz | `F0 00 00 0E 02 01 04 02 F7` | documented; code |
| S132 | `edit.eq-5.low-mid-width` | `LOW MID EQ WIDTH` / `x.xx OCTAVES` | EQ, PAGE up x3 | 0.20–2.55 octaves | `F0 00 00 0E 02 01 04 03 F7` | documented; code |
| S133 | `edit.eq-5.low-mid-gain` | `LOW MID EQ AMP` / `xx.xxdB` | EQ, PAGE up x4 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 04 F7` | documented; code |
| S134 | `edit.eq-5.mid-freq` | `MID EQ FREQUENCY` / `xxxxHz` | EQ, PAGE up x5 | 200–9999 Hz | `F0 00 00 0E 02 01 04 05 F7` | documented; code |
| S135 | `edit.eq-5.mid-width` | `MID EQ BANDWIDTH` / `x.xx OCTAVES` | EQ, PAGE up x6 | 0.20–2.55 octaves | `F0 00 00 0E 02 01 04 06 F7` | documented; code |
| S136 | `edit.eq-5.mid-gain` | `MID EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up x7 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 07 F7` | documented; code |
| S137 | `edit.eq-5.high-mid-freq` | `HIGH MID EQ FREQ` / `xxxxxHz` | EQ, PAGE up x8 | 2000–18000 Hz | `F0 00 00 0E 02 01 04 08 F7` | documented; code |
| S138 | `edit.eq-5.high-mid-width` | `HIGH MID EQ WDTH` / `x.xx OCTAVES` | EQ, PAGE up x9 | 0.20–2.55 octaves | `F0 00 00 0E 02 01 04 09 F7` | documented; code |
| S139 | `edit.eq-5.high-mid-gain` | `HIGH MID EQ AMP` / `xx.xxdB` | EQ, PAGE up x10 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 0A F7` | documented; code |
| S140 | `edit.eq-5.high-freq` | `HI EQ FREQUENCY` / `xxxxxHz` | EQ, PAGE up x11 | 2000–18000 Hz | `F0 00 00 0E 02 01 04 0B F7` | documented; code |
| S141 | `edit.eq-5.high-gain` | `HI EQ AMPLITUDE` / `xx.xxdB` | EQ, PAGE up x12 | −14.00 to +14.00 dB | `F0 00 00 0E 02 01 04 0C F7` | documented; code |
| S142 | `edit.eq-graphic.16hz` | `GRAPH` / `16Hz` | EQ | −14 to +14 dB | `F0 00 00 0E 02 01 04 00 F7` | documented; code |
| S143 | `edit.eq-graphic.32hz` | `GRAPH` / `32Hz` | EQ, PAGE up | −14 to +14 dB | `F0 00 00 0E 02 01 04 01 F7` | documented; code |
| S144 | `edit.eq-graphic.62hz` | `GRAPH` / `62Hz` | EQ, PAGE up x2 | −14 to +14 dB | `F0 00 00 0E 02 01 04 02 F7` | documented; code |
| S145 | `edit.eq-graphic.126hz` | `GRAPH` / `126Hz` | EQ, PAGE up x3 | −14 to +14 dB | `F0 00 00 0E 02 01 04 03 F7` | documented; code |
| S146 | `edit.eq-graphic.250hz` | `GRAPH` / `250Hz` | EQ, PAGE up x4 | −14 to +14 dB | `F0 00 00 0E 02 01 04 04 F7` | documented; code |
| S147 | `edit.eq-graphic.500hz` | `GRAPH` / `500Hz` | EQ, PAGE up x5 | −14 to +14 dB | `F0 00 00 0E 02 01 04 05 F7` | documented; code |
| S148 | `edit.eq-graphic.1khz` | `GRAPH` / `1KHz` | EQ, PAGE up x6 | −14 to +14 dB | `F0 00 00 0E 02 01 04 06 F7` | documented; code |
| S149 | `edit.eq-graphic.2khz` | `GRAPH` / `2KHz` | EQ, PAGE up x7 | −14 to +14 dB | `F0 00 00 0E 02 01 04 07 F7` | documented; code |
| S150 | `edit.eq-graphic.4khz` | `GRAPH` / `4KHz` | EQ, PAGE up x8 | −14 to +14 dB | `F0 00 00 0E 02 01 04 08 F7` | documented; code |
| S151 | `edit.eq-graphic.8khz` | `GRAPH` / `8KHz` | EQ, PAGE up x9 | −14 to +14 dB | `F0 00 00 0E 02 01 04 09 F7` | documented; code |
| S152 | `edit.eq-graphic.16khz` | `GRAPH` / `16KHz` | EQ, PAGE up x10 | −14 to +14 dB | `F0 00 00 0E 02 01 04 0A F7` | documented; code |
| S153 | `edit.eq-rotor` | `HIGH ROTOR LEVEL` / `+xx dB` | EQ | −20 to +6 dB; the treble horn of the Lezlie. The only page | `F0 00 00 0E 02 01 04 00 F7` | documented; code |

### MIX

`edit.mix` and `edit.mix-post` are for configurations 1 and 4: DIRECT SIGNAL at PRE-EQ has other pages than at POST-EQ.
Configuration 5 has the same split. The levels go from 0 to 99.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S154 | `edit.mix.signal` | `DIRECT SIGNAL:` / the choice | MIX | PRE-EQ, POST-EQ, POST-EQ PANNING, POST-EQ TREMOLO | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S155 | `edit.mix.direct` | `DIRECT SIGNAL` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S156 | `edit.mix.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S157 | `edit.mix.pitch` | `PITCH OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S158 | `edit.mix.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x4 | 0–99 | `F0 00 00 0E 02 01 08 04 F7` | documented; code |
| S159 | `edit.mix.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x5 | 0–99; configuration 1 only | `F0 00 00 0E 02 01 08 05 F7` | documented; code |
| S160 | `edit.mix-post.signal` | `DIRECT SIGNAL:` / the choice | MIX | PRE-EQ, POST-EQ, POST-EQ PANNING, POST-EQ TREMOLO | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S161 | `edit.mix-post.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S162 | `edit.mix-post.eq` | `EQ OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S163 | `edit.mix-post.pitch` | `PITCH OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S164 | `edit.mix-post.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x4 | 0–99 | `F0 00 00 0E 02 01 08 04 F7` | documented; code |
| S165 | `edit.mix-post.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x5 | 0–99; configuration 1 only | `F0 00 00 0E 02 01 08 05 F7` | documented; code |
| S166 | `edit.mix-post.depth` | `EQ PANNING DEPTH` / `xx` | MIX, PAGE up x6 | 0–99; Plus, with PANNING or TREMOLO; the second shows `EQ TREMOLO DEPTH` | `F0 00 00 0E 02 01 08 06 F7` (configuration 4: page `05`) | documented; code |
| S167 | `edit.mix-post.speed` | `EQ PANNING SPEED` / `xx` | MIX, PAGE up x7 | 1–99; as the page before | `F0 00 00 0E 02 01 08 07 F7` (configuration 4: page `06`) | documented; code |
| S168 | `edit.mix-5.signal` | `DIRECT SIGNAL` / `SELECT:` and the choice | MIX | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S169 | `edit.mix-5.direct` | `DIRECT SIGNAL` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S170 | `edit.mix-5.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S171 | `edit.mix-5.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S172 | `edit.mix-5-post.signal` | `DIRECT SIGNAL` / `SELECT:` and the choice | MIX | PRE-EQ, POST-EQ | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S173 | `edit.mix-5-post.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S174 | `edit.mix-5-post.eq` | `EQ OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S175 | `edit.mix-5-post.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S176 | `edit.mix-lezlie.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX | 0–99 | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S177 | `edit.mix-lezlie.lezlie` | `LEZLIE OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S178 | `edit.mix-lezlie.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S179 | `edit.mix-lezlie.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S180 | `edit.mix-graphic.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX | 0–99 | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S181 | `edit.mix-graphic.eq` | `EQ OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S182 | `edit.mix-graphic.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S183 | `edit.mix-ring.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX | 0–99 | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S184 | `edit.mix-ring.direct` | `DIRECT SIGNAL` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S185 | `edit.mix-ring.ring` | `RING MOD. OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S186 | `edit.mix-ring.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S187 | `edit.mix-ring.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x4 | 0–99 | `F0 00 00 0E 02 01 08 04 F7` | documented; code |
| S188 | `edit.mix-resonator.master` | `MASTER EFFECTS` / `LEVEL:  +xx` | MIX | 0–99 | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S189 | `edit.mix-resonator.direct` | `DIRECT SIGNAL` / `LEVEL:  +xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |
| S190 | `edit.mix-resonator.resonator` | `RESONATOR OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x2 | 0–99 | `F0 00 00 0E 02 01 08 02 F7` | documented; code |
| S191 | `edit.mix-resonator.delay` | `DELAY OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x3 | 0–99 | `F0 00 00 0E 02 01 08 03 F7` | documented; code |
| S192 | `edit.mix-resonator.reverb` | `REVERB OUTPUT` / `LEVEL:  +xx` | MIX, PAGE up x4 | 0–99 | `F0 00 00 0E 02 01 08 04 F7` | documented; code |
| S193 | `edit.mix-sampling.direct` | `DIRECT SIGNAL` / `LEVEL:  +xx` | MIX | 0–99 | `F0 00 00 0E 02 01 08 00 F7` | documented; code |
| S194 | `edit.mix-sampling.sample` | `SAMPLE PLAYBACK` / `SIGNAL LEVEL:+xx` | MIX, PAGE up | 0–99 | `F0 00 00 0E 02 01 08 01 F7` | documented; code |

### MOD: all configurations but 8

Eight slots of three pages [documented; code]. One page of the manual counts six.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S195 | `edit.mod.source-1` | `MOD 1 SOURCE:` / the value | MOD | PITCH BEND, AFTER TOUCH, NOTE NUMBER, NOTE VELOCITY, CONTROLLER 000–121 | `F0 00 00 0E 02 01 09 00 F7` | documented; code |
| S196 | `edit.mod.target-1` | `MOD 1 TARGET:` / the value | MOD, PAGE up | a parameter; the whole list has 112 | `F0 00 00 0E 02 01 09 01 F7` | documented; code |
| S197 | `edit.mod.amount-1` | `MOD 1 AMPLITUDE:` / the value | MOD, PAGE up x2 | −99 to +99 | `F0 00 00 0E 02 01 09 02 F7` | documented; code |
| S198 | `edit.mod.source-2` | `MOD 2 SOURCE:` / the value | MOD, PAGE up x3 | as slot 1 | `F0 00 00 0E 02 01 09 03 F7` | documented; code |
| S199 | `edit.mod.target-2` | `MOD 2 TARGET:` / the value | MOD, PAGE up x4 | as slot 1 | `F0 00 00 0E 02 01 09 04 F7` | documented; code |
| S200 | `edit.mod.amount-2` | `MOD 2 AMPLITUDE:` / the value | MOD, PAGE up x5 | as slot 1 | `F0 00 00 0E 02 01 09 05 F7` | documented; code |
| S201 | `edit.mod.source-3` | `MOD 3 SOURCE:` / the value | MOD, PAGE up x6 | as slot 1 | `F0 00 00 0E 02 01 09 06 F7` | documented; code |
| S202 | `edit.mod.target-3` | `MOD 3 TARGET:` / the value | MOD, PAGE up x7 | as slot 1 | `F0 00 00 0E 02 01 09 07 F7` | documented; code |
| S203 | `edit.mod.amount-3` | `MOD 3 AMPLITUDE:` / the value | MOD, PAGE up x8 | as slot 1 | `F0 00 00 0E 02 01 09 08 F7` | documented; code |
| S204 | `edit.mod.source-4` | `MOD 4 SOURCE:` / the value | MOD, PAGE up x9 | as slot 1 | `F0 00 00 0E 02 01 09 09 F7` | documented; code |
| S205 | `edit.mod.target-4` | `MOD 4 TARGET:` / the value | MOD, PAGE up x10 | as slot 1 | `F0 00 00 0E 02 01 09 0A F7` | documented; code |
| S206 | `edit.mod.amount-4` | `MOD 4 AMPLITUDE:` / the value | MOD, PAGE up x11 | as slot 1 | `F0 00 00 0E 02 01 09 0B F7` | documented; code |
| S207 | `edit.mod.source-5` | `MOD 5 SOURCE:` / the value | MOD, PAGE up x12 | as slot 1 | `F0 00 00 0E 02 01 09 0C F7` | documented; code |
| S208 | `edit.mod.target-5` | `MOD 5 TARGET:` / the value | MOD, PAGE up x13 | as slot 1 | `F0 00 00 0E 02 01 09 0D F7` | documented; code |
| S209 | `edit.mod.amount-5` | `MOD 5 AMPLITUDE:` / the value | MOD, PAGE up x14 | as slot 1 | `F0 00 00 0E 02 01 09 0E F7` | documented; code |
| S210 | `edit.mod.source-6` | `MOD 6 SOURCE:` / the value | MOD, PAGE up x15 | as slot 1 | `F0 00 00 0E 02 01 09 0F F7` | documented; code |
| S211 | `edit.mod.target-6` | `MOD 6 TARGET:` / the value | MOD, PAGE up x16 | as slot 1 | `F0 00 00 0E 02 01 09 10 F7` | documented; code |
| S212 | `edit.mod.amount-6` | `MOD 6 AMPLITUDE:` / the value | MOD, PAGE up x17 | as slot 1 | `F0 00 00 0E 02 01 09 11 F7` | documented; code |
| S213 | `edit.mod.source-7` | `MOD 7 SOURCE:` / the value | MOD, PAGE up x18 | as slot 1 | `F0 00 00 0E 02 01 09 12 F7` | documented; code |
| S214 | `edit.mod.target-7` | `MOD 7 TARGET:` / the value | MOD, PAGE up x19 | as slot 1 | `F0 00 00 0E 02 01 09 13 F7` | documented; code |
| S215 | `edit.mod.amount-7` | `MOD 7 AMPLITUDE:` / the value | MOD, PAGE up x20 | as slot 1 | `F0 00 00 0E 02 01 09 14 F7` | documented; code |
| S216 | `edit.mod.source-8` | `MOD 8 SOURCE:` / the value | MOD, PAGE up x21 | as slot 1 | `F0 00 00 0E 02 01 09 15 F7` | documented; code |
| S217 | `edit.mod.target-8` | `MOD 8 TARGET:` / the value | MOD, PAGE up x22 | as slot 1 | `F0 00 00 0E 02 01 09 16 F7` | documented; code |
| S218 | `edit.mod.amount-8` | `MOD 8 AMPLITUDE:` / the value | MOD, PAGE up x23 | as slot 1 | `F0 00 00 0E 02 01 09 17 F7` | documented; code |

### MIDI: all configurations

These settings are for the whole unit, not for a program, and no dump holds them [code].

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S219 | `midi.channel` | `MIDI CHANNEL:` / `xx` | MIDI | 1–16, OMNI; OMNI after initialising | `F0 00 00 0E 02 01 05 00 F7` | documented; code |
| S220 | `midi.program-change` | `MIDI PROGRAM` / `CHANGE: ON` | MIDI, PAGE up | OFF, ON, TABLE; ON after initialising. Not OFF: a program chosen at the panel is also sent | `F0 00 00 0E 02 01 05 01 F7` | documented; code |
| S221 | `midi.table-in` | `PROGRAM TABLE` / `xxx = yy`, cursor left | MIDI, PAGE up x2 | the incoming number to look at, 000–127 | `F0 00 00 0E 02 01 05 02 F7` | documented; code |
| S222 | `midi.table-out` | `PROGRAM TABLE` / `xxx = yy`, cursor right | MIDI, PAGE up x3 | the program it loads, 00–99 | `F0 00 00 0E 02 01 05 03 F7` | documented; code |
| S223 | `midi.thru` | `MIDI THRU` / `ON` | MIDI, PAGE up x4 | OFF, ON; ON after initialising | `F0 00 00 0E 02 01 05 04 F7` | documented; code |
| S224 | `midi.sysex` | `SYSEX ENABLE` / `OFF` | MIDI, PAGE up x5 | OFF, ON; **OFF after initialising**. OFF: no dump goes out or comes in, and no remote control | `F0 00 00 0E 02 01 05 05 F7` | documented; code |
| S225 | `midi.send` | `SEND MIDI PROG:` / `xx TO yy`, cursor left | MIDI, PAGE up x6 | what to send: 00–99, EDIT, ALL DATA. Moves both numbers | `F0 00 00 0E 02 01 05 06 F7` | documented; code |
| S226 | `midi.send-to` | `SEND MIDI PROG:` / `xx TO yy`, cursor right | MIDI, PAGE up x7 | the place it goes to in the receiver. **Left out when ALL DATA is chosen**; opening it by SysEx then lands on a neighbouring page. Opening the first MIDI page sets the choice back to the current program | `F0 00 00 0E 02 01 05 07 F7` | documented; code |
| S227 | `midi.foot-first` | `FOOTSWITCH RANGE` / `xx THROUGH yy`, cursor left | MIDI, PAGE up x8 | first program of the advance footswitch | `F0 00 00 0E 02 01 05 08 F7` | documented; code |
| S228 | `midi.foot-last` | `FOOTSWITCH RANGE` / `xx THROUGH yy`, cursor right | MIDI, PAGE up x9 | last program; may be lower than the first, then it steps down | `F0 00 00 0E 02 01 05 09 F7` | documented; code |

### STORE, CONFIG, NAME: all configurations

The location on the first page and "into" on the third are one value.

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S229 | `store.program` | `STORE PROGRAM AT` / `LOCATION: xx` | STORE | where to store, 00–99; starts at the program loaded last, unless VALUE has changed it on a STORE page since | `F0 00 00 0E 02 01 06 00 F7` | documented; code |
| S230 | `store.recall-from` | `RECALL ALESIS` / `PROG xx INTO yy`, cursor left | STORE, PAGE up | the factory program, 00–89 | `F0 00 00 0E 02 01 06 01 F7` | documented; code |
| S231 | `store.recall-to` | `RECALL ALESIS` / `PROG xx INTO yy`, cursor right | STORE, PAGE up x2 | the location it overwrites, 00–99 | `F0 00 00 0E 02 01 06 02 F7` | documented; code |
| S232 | `store.recall-all` | `RECALL ALL 90` / `ALESIS PROGRAMS` | STORE, PAGE up x3 | nothing | `F0 00 00 0E 02 01 06 03 F7` | documented; code |
| S233 | `config` | `CONFIGURATION:` / one of the eight texts above | CONFIG | the configuration, at once; **any VALUE press also resets the EQ** (H6) | `F0 00 00 0E 02 01 07 00 F7` | documented; code (the EQ: code) |
| S234 | `name` | `EDIT NAME:` / `"the name"` | NAME | the 14 characters: PAGE moves the cursor, VALUE changes the letter, both VALUE buttons give a space | `F0 00 00 0E 02 01 0A 00 F7` (last byte before `F7`: cursor `00`–`0D`) | documented; code |

### Buttons held at power-on

Hold both buttons while switching on. None of the three is in the manual or the addendum. A footswitch held down in the
BYPASS jack should count as BYPASS [code; untried].

| ID | State | You see | Path | Set here | Opened by SysEx | Tag |
|---|---|---|---|---|---|---|
| S235 | `power.initialise` | the normal start-up screens | power-on: BYPASS+STORE | resets the settings and the edit buffer (H4) | no | code |
| S236 | `power.factory` | the normal start-up screens | power-on: BYPASS+PROGRAM | writes all 100 program locations (H3) | no | code |
| S237 | `power.diagnostics` | `QUAD DIAGNOSTICS` / `TESTING RAM...`, then `ALL RAM OK`, `TESTING EPROM...`, `EPROM OK`, `LED TEST`, `MIDI IN/OUT TEST`, `MIDI IN/OUT OK`, `CLIP LED TEST`; or `ERROR IN RAM`, `ERROR IN EPROM`, `MIDI I/O ERROR` | power-on: BYPASS+CONFIG | nothing | no | code |

### Short messages

| ID | Display | When | Tag |
|---|---|---|---|
| E1 | `ALESIS` / `QUADRAVERB Plus`, then `(C) 1989 ALESIS` / `CORPORATION` | power-on | code |
| E2 | `NOT USED IN THIS` / `CONFIGURATION` | a section button that has no pages here; about 2 seconds | code |
| E3 | `PROGRAM STORED`; `ALESIS PROGRAM` / `STORED`; `ALL ALESIS` / `PROGRAMS STORED` | after STORE on a STORE page | documented (the first); code |
| E4 | `MIDI DATA DUMP` / `IN PROGRESS` | a dump goes out; nothing is received meanwhile | code |
| E5 | `LOADING` / `MIDI DATA ...` | a dump comes in | code |
| E6 | `MIDI INPUT` / `BUFFER OVERFLOW` | more arrived than it could take; the data is incomplete | code; inferred |

## Moves

"The page before" means the one that was showing when the section button was pressed. The remote messages are read from
the code and untried; all of them need SYSEX ENABLE ON, which is off after initialising.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `program` | PROGRAM was showing at switch-off; otherwise the page that was, with the edits that were (inferred from the code) | none | documented; code; inferred |
| M2 | `off` | power-on: BYPASS+STORE | `power.initialise` |  | none | code |
| M3 | `off` | power-on: BYPASS+PROGRAM | `power.factory` |  | none | code |
| M4 | `off` | power-on: BYPASS+CONFIG | `power.diagnostics` |  | none | code |
| M5 | `power.initialise` | wait | `program` |  | none | code |
| M6 | `power.factory` | wait | `program` |  | none | code |
| M7 | `power.diagnostics` | wait | `program` | all tests passed: it restarts, with the page that was. On an error it waits for STORE first | none | code |
| M8 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PROGRAM | `program` | remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 00 00 F7` | documented; code (remote: code) |
| M9 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | REVERB | `edit.reverb.type` | configuration 1, 2, 6 or 7; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 01 00 F7` | documented; code (remote: code) |
| M10 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | REVERB | `edit.reverb-5.type` | configuration 5; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 01 00 F7` | documented; code (remote: code) |
| M11 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay.type` | configuration 1 or 4, type MONO or PING PONG; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M12 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay-stereo.type` | configuration 1 or 4, type STEREO; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M13 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay-mix.type` | configuration 2, 6 or 7, type MONO or PING PONG; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M14 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay-mix-stereo.type` | configuration 2, 6 or 7, type STEREO; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M15 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay-graphic.type` | configuration 3, type MONO or PING PONG; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M16 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.delay-graphic-stereo.type` | configuration 3, type STEREO; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M17 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `tap.type` | configuration 4, type MULTI TAP; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M18 | `program`, `compare`, `edit.*`, `tap.type`, `tap.input`, `tap.mix`, `tap.number`, `tap.master`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | `edit.sample.playback` | configuration 8; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 02 00 F7` | documented; code (remote: code) |
| M19 | `tap.time`, `tap.volume`, `tap.panning`, `tap.feedback` | DELAY | same | the page stays; the next tap shows, after 8 tap 1 (the addendum counts `tap.number` in; the code doesn't) | none | documented; code |
| M20 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.chorus.mode` | configuration 1 or 4, a chorus mode; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M21 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.flange.mode` | configuration 1 or 4, a flange mode; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M22 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.detune.mode` | configuration 1 or 4, PITCH DETUNE; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M23 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.phaser.mode` | configuration 1 or 4, PHASE SHIFTER; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M24 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.lezlie.separation` | configuration 2; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M25 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.reverb-chorus.switch` | configuration 5; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M26 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.ring.shift` | configuration 6; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M27 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | `edit.resonator.gate` | configuration 7; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 03 00 F7` | documented; code (remote: code) |
| M28 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | EQ | `edit.eq.low-freq` | configuration 1 or 5; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 04 00 F7` | documented; code (remote: code) |
| M29 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | EQ | `edit.eq-rotor` | configuration 2; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 04 00 F7` | documented; code (remote: code) |
| M30 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | EQ | `edit.eq-graphic.16hz` | configuration 3; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 04 00 F7` | documented; code (remote: code) |
| M31 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | EQ | `edit.eq-5.low-freq` | configuration 4; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 04 00 F7` | documented; code (remote: code) |
| M32 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix.signal` | configuration 1 or 4, DIRECT SIGNAL at PRE-EQ; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M33 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-post.signal` | configuration 1 or 4, DIRECT SIGNAL at any POST-EQ; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M34 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-5.signal` | configuration 5, PRE-EQ; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M35 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-5-post.signal` | configuration 5, POST-EQ; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M36 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-lezlie.master` | configuration 2; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M37 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-graphic.master` | configuration 3; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M38 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-ring.master` | configuration 6; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M39 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-resonator.master` | configuration 7; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M40 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIX | `edit.mix-sampling.direct` | configuration 8; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 08 00 F7` | documented; code (remote: code) |
| M41 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MOD | `edit.mod.source-1` | not in configuration 8; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 09 00 F7` | documented; code (remote: code) |
| M42 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MIDI | `midi.channel` | remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 05 00 F7` | documented; code (remote: code) |
| M43 | `program`, `compare`, `edit.*`, `tap.*`, `midi.channel`, `midi.program-change`, `midi.table-in`, `midi.table-out`, `midi.thru`, `midi.sysex`, `midi.foot-first`, `midi.foot-last`, `config`, `name`, `sampling.ready`, `sampling.looping` | STORE | `store.program` | shows the last location used: the program loaded last, or what VALUE set on a STORE page since; remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 06 00 F7` | documented; code (remote: code) |
| M44 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | CONFIG | `config` | remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 07 00 F7` | documented; code (remote: code) |
| M45 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | NAME | `name` | remote: SYSEX ENABLE ON; untested | `F0 00 00 0E 02 01 0A 00 F7` | documented; code (remote: code) |
| M46 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | REVERB | same | configuration 3, 4 or 8: `NOT USED IN THIS` / `CONFIGURATION` for about 2 seconds, then the page before | none (the message is ignored) | code |
| M47 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | DELAY | same | configuration 5: `NOT USED IN THIS` / `CONFIGURATION` for about 2 seconds, then the page before | none (the message is ignored) | code |
| M48 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | PITCH | same | configuration 3 or 8: `NOT USED IN THIS` / `CONFIGURATION` for about 2 seconds, then the page before | none (the message is ignored) | code |
| M49 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | EQ | same | configuration 6 or 7: `NOT USED IN THIS` / `CONFIGURATION` for about 2 seconds, then the page before | none (the message is ignored) | code |
| M50 | `program`, `compare`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | MOD | same | configuration 8: `NOT USED IN THIS` / `CONFIGURATION` for about 2 seconds, then the page before | none (the message is ignored) | code |
| M51 | `edit.reverb.*`, `edit.reverb-5.*` | PAGE up | next | PLATE, ROOM, CHAMBER. HALL: one press less to any page after density. REVERSE: no gate pages | none (send the page's own message, see States) | documented; code |
| M52 | `edit.mix-post.*` | PAGE up | next | configuration 4 has no reverb page: one press less to depth and speed, which only PANNING and TREMOLO have | none (send the page's own message, see States) | documented; code |
| M53 | `edit.delay.*`, `edit.delay-stereo.*`, `edit.delay-mix.*`, `edit.delay-mix-stereo.*`, `edit.delay-graphic.*`, `edit.delay-graphic-stereo.*`, `edit.sample.*`, `edit.chorus.*`, `edit.flange.*`, `edit.detune.*`, `edit.phaser.*`, `edit.lezlie.*`, `edit.reverb-chorus.*`, `edit.ring.*`, `edit.resonator.*`, `edit.eq.*`, `edit.eq-5.*`, `edit.eq-graphic.*`, `edit.mix.*`, `edit.mix-5.*`, `edit.mix-5-post.*`, `edit.mix-lezlie.*`, `edit.mix-graphic.*`, `edit.mix-ring.*`, `edit.mix-resonator.*`, `edit.mix-sampling.*`, `edit.mod.*`, `tap.*`, `midi.*`, `store.*` | PAGE up | next | stops at the last page | none (send the page's own message, see States) | documented; code |
| M54 | `edit.*`, `tap.*`, `midi.*`, `store.*` | PAGE down | prev | stops at the first page | none (send the page's own message, see States) | documented; code |
| M55 | `name` | PAGE up | same | the cursor goes one character right; PAGE down: left | none (send the page's own message, see States) | documented; code |
| M56 | `program` | PAGE up | `compare` | the program is edited (`.` after the number); otherwise nothing happens, nor in configuration 8 | none | documented; code |
| M57 | `compare` | PAGE up | `program` | back to the edits; PAGE down does it too | none | documented; code |
| M58 | `compare` | BYPASS | same | bypass on or off; still comparing | none | code |
| M59 | `program` | PAGE up+PAGE down | `version` |  | none | code |
| M60 | `program` | PROGRAM+PAGE up | `credits` |  | none | code |
| M61 | `version`, `credits` | wait | `program` |  | none | code |
| M62 | `edit.delay.type` | VALUE up | `edit.delay-stereo.type` | from MONO (configuration 1, 4); changes the sound | none (N5 sets it) | documented; code |
| M63 | `edit.delay-stereo.type` | VALUE down | `edit.delay.type` | to MONO; VALUE up: to PING PONG; changes the sound | none (N5 sets it) | documented; code |
| M64 | `edit.delay.type` | VALUE up | `tap.type` | from PING PONG, configuration 4; changes the sound | none (N5 sets it) | documented; code |
| M65 | `tap.type` | VALUE down | `edit.delay.type` | to PING PONG; changes the sound | none (N5 sets it) | documented; code |
| M66 | `edit.delay-mix.type` | VALUE up | `edit.delay-mix-stereo.type` | from MONO; changes the sound | none (N5 sets it) | documented; code |
| M67 | `edit.delay-mix-stereo.type` | VALUE down | `edit.delay-mix.type` | to MONO; VALUE up: to PING PONG; changes the sound | none (N5 sets it) | documented; code |
| M68 | `edit.delay-graphic.type` | VALUE up | `edit.delay-graphic-stereo.type` | from MONO; changes the sound | none (N5 sets it) | documented; code |
| M69 | `edit.delay-graphic-stereo.type` | VALUE down | `edit.delay-graphic.type` | to MONO; VALUE up: to PING PONG; changes the sound | none (N5 sets it) | documented; code |
| M70 | `edit.chorus.mode` | VALUE up | `edit.flange.mode` | from STEREO CHORUS; changes the sound | none (N5 sets it) | documented; code |
| M71 | `edit.flange.mode` | VALUE up | `edit.detune.mode` | from STEREO FLANGE; changes the sound | none (N5 sets it) | documented; code |
| M72 | `edit.detune.mode` | VALUE up | `edit.phaser.mode` | changes the sound | none (N5 sets it) | documented; code |
| M73 | `edit.phaser.mode` | VALUE down | `edit.detune.mode` | changes the sound | none (N5 sets it) | documented; code |
| M74 | `edit.detune.mode` | VALUE down | `edit.flange.mode` | to STEREO FLANGE; changes the sound | none (N5 sets it) | documented; code |
| M75 | `edit.flange.mode` | VALUE down | `edit.chorus.mode` | from MONO FLANGE; changes the sound | none (N5 sets it) | documented; code |
| M76 | `edit.mix.signal` | VALUE up | `edit.mix-post.signal` | from PRE-EQ; changes the sound | none (N5 sets it) | documented; code |
| M77 | `edit.mix-post.signal` | VALUE down | `edit.mix.signal` | from POST-EQ; changes the sound | none (N5 sets it) | documented; code |
| M78 | `edit.mix-5.signal` | VALUE up | `edit.mix-5-post.signal` | changes the sound | none (N5 sets it) | documented; code |
| M79 | `edit.mix-5-post.signal` | VALUE down | `edit.mix-5.signal` | changes the sound | none (N5 sets it) | documented; code |
| M80 | `config` | VALUE up | same | the next configuration, at once, with its own pages; VALUE down: the one before. **Resets the EQ** (H6) | none (N6 sets it) | documented; code (the EQ: code) |
| M81 | `store.program` | STORE | back | **writes the location at once**; `PROGRAM STORED`; then the page before STORE | none | documented; code |
| M82 | `store.recall-from`, `store.recall-to` | STORE | same | **writes the location at once** and loads it; `ALESIS PROGRAM STORED` | none | documented; code (loads it, stays: code) |
| M83 | `store.recall-all` | STORE | `program` | **writes 00–89 at once**; then program 00 | none | documented; code |
| M84 | `midi.send`, `midi.send-to` | STORE | same | sends the dump, `MIDI DATA DUMP` / `IN PROGRESS`; nothing is sent with SYSEX ENABLE OFF. The STORE pages don't open | none (N7 asks for any dump) | documented; code |
| M85 | `edit.sample.*`, `edit.mix-sampling.*`, `program`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | BYPASS | `sampling.recording` | configuration 8, AUDIO TRIGGER OFF; a sample already there is recorded over | none | documented; code |
| M86 | `edit.sample.*`, `edit.mix-sampling.*`, `program`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready`, `sampling.looping` | BYPASS | `sampling.waiting` | configuration 8, AUDIO TRIGGER ON | none | documented; code |
| M87 | `sampling.waiting` | wait | `sampling.recording` | a sound lights the −18 dB LED | none | documented; code |
| M88 | `sampling.waiting` | BYPASS | back | `SAMPLING ABORTED`, which stays until a button redraws the page. Every other button ends the wait too, and then does its own job | none | code |
| M89 | `sampling.waiting` | PROGRAM | `program` |  | none | code |
| M90 | `sampling.recording` | wait | `sampling.ready` | playback at ONE SHOT or AUDIO TRIGGER | none | code |
| M91 | `sampling.recording` | wait | `sampling.looping` | playback at LOOPING: the loop starts at once | none | code |
| M92 | `edit.sample.*`, `edit.mix-sampling.*`, `program`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready` | EQ | `sampling.looping` | configuration 8, playback at LOOPING | none (a MIDI note can, see N9) | documented; code |
| M93 | `edit.sample.*`, `edit.mix-sampling.*`, `program`, `midi.*`, `store.*`, `config`, `name`, `sampling.ready` | EQ | same | configuration 8, playback at ONE SHOT or AUDIO TRIGGER: plays once, the screen doesn't change | none (a MIDI note can, see N9) | documented; code |
| M94 | `sampling.looping` | EQ | `sampling.ready` | the loop stops | none | documented; code |
| M95 | `program`, `edit.*`, `tap.*`, `midi.*`, `store.*`, `config`, `name` | BYPASS | same | configurations 1–7: bypass on or off, from every page | none | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a program | `program` | VALUE; or hold PROGRAM and press two digits (C5) | documented; code |
| T2 | See whether a program is edited | `program` | a `.` after the number | documented |
| T3 | Hear the stored version | `program` | PAGE up; PAGE down to return to the edits. Not in configuration 8 | documented; code |
| T4 | Store a program | `store.program` | VALUE to the location, STORE. No question is asked | documented |
| T5 | Copy a program | `store.program` | load it, choose another location, STORE | documented; inferred |
| T6 | Drop the edits | `program` | load the program again: VALUE up, VALUE down (from 99: down, up) | code |
| T7 | Get one factory program back | `store.recall-from` | VALUE to the program, PAGE up, VALUE to the location, STORE | documented |
| T8 | Get all factory programs back | `store.recall-all` | STORE; overwrites 00–89 (H2) | documented; code |
| T9 | Change the order of the effects | `config` | VALUE; do it before the EQ, which it resets | documented; code |
| T10 | Name a program | `name` | VALUE for the letter, PAGE for the next one, then store it | documented |
| T11 | One parameter back to its default | the page | both VALUE buttons | documented |
| T12 | Set the MIDI channel | `midi.channel` | VALUE | documented |
| T13 | Map incoming program numbers | `midi.program-change` | TABLE; then the number at `midi.table-in` and its program at `midi.table-out` | documented |
| T14 | Let a script in | `midi.sysex` | VALUE up: ON | documented |
| T15 | Back up everything over MIDI | `midi.send` | SYSEX ENABLE ON first; VALUE up to ALL DATA, start the recorder, STORE | documented |
| T16 | Load a backup | `midi.sysex` | ON; then send it. **It overwrites without a question** (H7) | documented (ON); code |
| T17 | Step programs with a footswitch | `midi.foot-first` | first program, PAGE up, last program | documented |
| T18 | Control a parameter over MIDI | `edit.mod.source-1` | source, PAGE up, target, PAGE up, amount | documented |
| T19 | Record a sample | `edit.sample.audio-record` | configuration 8. OFF: BYPASS records at once. ON: BYPASS, then play | documented |
| T20 | Play it from a keyboard | `edit.sample.midi` | GATED or ONE SHOT, then the base note and limits | documented |
| T21 | Play the resonators from a keyboard | `edit.resonator.gate` | configuration 7; GATED to hear them only while a key is held; all tunes at 0 | documented |
| T22 | Read the software version | `program` | hold one PAGE button, press the other | code |
| T23 | Test the unit | `power.diagnostics` | a MIDI cable from OUT to IN for its MIDI test; read H5 first | code |

## Take care

There is no memory protect and no question before any write [code].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M81, M82 | the program in that location is overwritten at the first press of STORE on a STORE page. The location is normally the program loaded last: **STORE pressed twice overwrites it**. But a location changed earlier and not used is still there, and is then the one overwritten. This holds, from any page but the SEND MIDI PROG pair | documented; code |
| H2 | M83 | all 90 factory programs are written over locations 00–89. The manual says edited programs 00 to 99 go; the code leaves 90–99 alone: documented and code disagree | documented; code |
| H3 | `power.factory` | the factory programs go to 00–89, `BLANK PROGRAM` (effects level 0) to 90–99, and the settings are reset as in H4. No user program is left. **One button away from H4: PROGRAM here, STORE there**; nothing asks, and only the usual start-up screens show | code |
| H4 | `power.initialise` | the edit buffer becomes BASIC PROGRAM and the MIDI settings their defaults, so SYSEX ENABLE is OFF. The 100 programs stay. The unit also does this by itself at power-on if it finds its memory invalid | code |
| H5 | `power.diagnostics` | no sound and no MIDI control while it runs; then the unit restarts. The RAM test puts back what it found | code |
| H6 | any VALUE press on the CONFIG page | the low, mid and high EQ (or all eleven bands) go back to flat and default frequencies, even if the configuration doesn't change. Only in the edit buffer. The multi-tap type becomes PING PONG if the new configuration has a delay without it. Changing the configuration or DELAY TYPE also cuts delay times to the new limit; changing back doesn't restore them | code |
| H7 | a SysEx dump received while SYSEX ENABLE is ON | one program is written straight into the location it names, all programs over all 100; **any number from `65` to `7F` counts as all**. Data is written as it arrives, so a dump cut short leaves a half-overwritten program and the LOADING screen. Nothing on the panel asks or prevents it; there is no checksum. SYSEX ENABLE OFF is the only guard | code |
| H8 | choosing another program: VALUE on the PROGRAM page, digits, MIDI program change, footswitch, SysEx | unstored edits are lost without a question. Power-off keeps them, from the code: the edit buffer and the page are in the memory that is kept | code; inferred |
| H9 | VALUE while comparing | the compare ends and the press then loads the next program, so the edits are lost. Leave with PAGE down | code |
| H10 | the advance footswitch, with edits | as H8 | code |
| H11 | BYPASS in configuration 8 | replaces the sample, from every page | documented; code |

## Remote navigation

**A script can open any page by SysEx and read all parameter values, but it can't read the display, press a button,
or store with the panel's STORE.** All of it is read from the code of 2.03; the commands `01`–`03` are also in
[Bob Page's notes](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy),
written about the plain QuadraVerb. Of all this only program changes (N4) were tried on a unit.

| ID | What | Message | Tag |
|---|---|---|---|
| N1 | Before anything | SYSEX ENABLE must be ON, at the panel. There is no device number or channel: every QuadraVerb on the cable obeys | reported; code |
| N2 | Open a page | `F0 00 00 0E 02 01 <section> <page> F7`; section: `00` program, `01` reverb, `02` delay, `03` pitch, `04` EQ, `05` MIDI, `06` store, `07` config, `08` mix, `09` mod, `0A` name; page from `00`. It ends a compare and returns to the edits. Opening a STORE page writes nothing | code |
| N3 | Where am I? | **can't be asked.** No message gives the page, the LEDs or the display. So open a known page instead of asking | code |
| N4 | Load a program | a program change on the unit's channel: with PROGRAM CHANGE ON, 0–99 load 00–99 and 100–127 load 00–27; with TABLE, through the table; with OFF, nothing. It switches at once and cuts the tail of the old program. It drops the edits. The display stays in its section. Or `F0 00 00 0E 02 01 00 00 <v1> <v2> 00 F7` with the program coded as in N5, also with program change OFF; unless that is OFF, the unit also sends a program change out | documented; measured 30 Nov 2026 (number n loads program n, at once, tail cut); code (the rest) |
| N5 | Set a value | `F0 00 00 0E 02 01 <section> <page> <v1> <v2> <v3> F7`: opens the page, then sets it. For a value v up to 255: v1 = v÷2, v2 = 64 if v is odd, v3 = 0. For lists and levels v counts from 0: a list's first choice is 0, a balance of −99 is 0. For times and frequencies v is the number shown (1 ms = 1). REVERB INPUT 1 in configurations 2, 6 and 7 counts from 1. A value above 255 (times, frequencies, EQ gains) has two bytes; the code takes the low byte first, Bob Page's notes say the high one | reported; code |
| N6 | Set the configuration | 1: `F0 00 00 0E 02 01 07 00 00 00 00 F7`, 2: `F0 00 00 0E 02 01 07 00 00 40 00 F7`, 3: `F0 00 00 0E 02 01 07 00 01 00 00 F7`, 4: `F0 00 00 0E 02 01 07 00 01 40 00 F7`, 5: `F0 00 00 0E 02 01 07 00 02 00 00 F7`, 6: `F0 00 00 0E 02 01 07 00 02 40 00 F7`, 7: `F0 00 00 0E 02 01 07 00 03 00 00 F7`, 8: `F0 00 00 0E 02 01 07 00 03 40 00 F7`. Expect the EQ reset of H6 | reported; code |
| N7 | Read the values | `F0 00 00 0E 02 03 <nn> F7`; nn `00`–`63` a stored program, `64` the edit buffer, `65` (and anything up to `7F`) all. The answer is the same with command `02`: 155 bytes for one program, 128 bytes of data packed in 147. It holds the configuration and every parameter, not the program number, the page, the bypass or the MIDI settings | reported; code |
| N8 | Edit and store without the panel | `F0 00 00 0E 02 02 64 <147 bytes> F7` replaces the edit buffer, which counts as edited. **`65` or higher overwrites all 100 programs.** `02` with `00`–`63` writes that location at once, loads it and drops the edits. So storing an edit = read `64`, send it back as the location | reported; code |
| N9 | Play | note on and off work the resonators (configuration 7) and the sampler (configuration 8, MIDI TRIGGER not OFF). Pitch bend, aftertouch, notes and controllers 0–121 reach what the MOD slots point at | documented; code |
| N10 | Follow the panel | each VALUE press at the panel sends the N5 message for it. It needs SYSEX ENABLE ON. The code leaves out the PROGRAM, MIDI and STORE pages; the notes of 1989 report them for the PROGRAM page too. PAGE and section buttons send nothing. Choosing a program sends a program change, unless PROGRAM CHANGE is OFF | reported; code |
| N11 | Command `04` | writes raw data into the effects chip; the effect is unpredictable until the next program load or parameter change. Not needed for navigation; don't send it | code |

Rules for a script:

- **Lost?** Send `F0 00 00 0E 02 01 00 00 F7`: the PROGRAM page, with the edits kept. It works from every page, but not
  from `sampling.waiting` or the power-on modes, nor with SYSEX ENABLE OFF. By hand: PROGRAM.
- **Is it listening?** Ask for the edit buffer (N7). No answer: SysEx is off, or the unit waits for a sample.
- Read the edit buffer first: the configuration and the types in it say which pages exist.
- Keep the edits: read the edit buffer before any program change, and send it back to `64` afterwards.
- One message at a time; leave time between them. The unit shows an overflow message when too much arrives.
- The panel can't be pressed, so compare, bypass, recording, the version screen and recalling factory programs need a
  hand.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | SYSEX ENABLE set to OFF | no SysEx is taken any more, so it can't be switched on again by SysEx | **yes**: a value sent to section `05` page `05`. Opening that page without a value is harmless | the panel: `midi.sysex`, VALUE up | reported; code |
| X2 | `sampling.waiting` | the wait for sound doesn't read MIDI | no: it takes BYPASS | a sound above −18 dB, or any button | code |
| X3 | `power.*` | these run before MIDI is read. On an error the diagnostics wait for STORE | no: buttons held at power-on | wait; STORE after an error | code |
| X4 | MIDI PROGRAM CHANGE at OFF, or another channel | program changes stop working | yes: section `05` pages `00` and `01` | set them back by SysEx, which has no channel | code |
| X5 | command 04 sent | the effect is unpredictable | yes | load a program: program change or N4 | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Apart from program changes nothing on this page has been tried on a unit: screens, order, timing, the power-on buttons and the messages all wait for a try. |
| Q2 | Does a message that stops after the page number (N2) open the page without changing the value? Two readings of the code say so. |
| Q3 | Is the low byte of a two-byte value really first (N5)? The code takes and sends it so; Bob Page's notes say the other way. |
| Q4 | The plain QuadraVerb: do its power-on buttons, digits, version screen and page messages work the same? Its software was not read. |
| Q5 | Is RECALL ALL really limited to 00–89 on every version (H2)? |
| Q6 | When exactly is the sample lost? Neither the manual nor the code read so far says it outright. |
| Q7 | Three page texts are in the code but on no page list: `REVERB SUBTYPE:`, `PITCH PREDELAY:` and `INITIAL PITCH`. No way to reach them was found. |
| Q8 | How long do the short messages stay? The manual gives about 2 seconds for PROGRAM STORED, and the code uses the same delay for E2. |
| Q9 | What the MOD target list offers in each configuration is not listed here. |
