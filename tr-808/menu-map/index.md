# Roland TR-808: menu map

The TR-808 has no screen and no menus. The **MODE knob** says what it will do when it starts, and starting puts it into
one of six running states. The knob is only fully read while the unit is stopped: turning it while running doesn't
simply select the new mode, and from some positions it **overwrites memory** (M16–M24, and Take care).

Covers the stock unit, from the owner's manual and the CPU's program. No unit was examined; "inferred (emulator run)"
is explained in the [README](https://wiki.jamtronix.com/tr-808/index.md). The sound controls (levels, tone, decay, tuning, instrument switches, accent,
volume) don't change the state and are left out. The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

No control has a MIDI message. Three can be worked through sockets on the back, with the SYNC switch there at INPUT for
the DIN ones; see [midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md).

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | six positions: PATTERN CLEAR, PATTERN WRITE 1st PART, 2nd PART, MANUAL PLAY, PLAY, COMPOSE | none | documented |
| C2 | INSTRUMENT/TRACK | writing: which instrument the step buttons write (AC, BD, SD … CH). PLAY and COMPOSE: track 1–12 | none | documented |
| C3 | START/STOP | starts and stops | pedal jack; or DIN SYNC pin 1, which is a level (high = run) and replaces the button | documented |
| C4 | TAP | playing: an intro (stopped) or a fill (running). Writing: enters the selected instrument in real time | pedal jack; or DIN SYNC pin 5, which units from serial 010600 on may not accept at 5 V | documented; code; inferred (the 5 V doubt, from a changed resistor) |
| C5 | CLEAR | PATTERN CLEAR: erases. Writing: stores the pre-scale and, with a step, the length. PLAY and COMPOSE, stopped: arms (M14, M15) | none | documented; code |
| C6 | STEP 1–16 | playing: pick BASIC RHYTHM 1–12 or INTRO/FILL IN 1–4. Writing and running: the 16 steps | none | documented |
| C7 | BASIC VARIATION | A, AB or B | none | documented |
| C8 | I/F VARIATION | A or B, for the intro and fill rhythms | none | documented |
| C9 | AUTO FILL IN | MANUAL, or a fill every 16, 12, 8, 4 or 2 measures | none | documented |
| C10 | PRE SCALE | positions 1–4: 3, 6, 4 or 8 steps to a beat, stored with the pattern by CLEAR | none | documented; code |
| C11 | TEMPO, FINE | tempo; no effect on the state | DIN SYNC pin 3 (the clock) replaces it | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped: power on
    stopped --> running_manual_play: START
    stopped --> running_write_1: START
    stopped --> running_write_2: START
    running_write_1 --> running_write_2: turn MODE
    stopped --> running_play: START
    stopped --> running_compose_edit: START
    stopped --> running_compose_record: CLEAR, START
    running_manual_play --> running_play: PLAY
    running_manual_play --> running_compose_edit: COMPOSE (overwrites)
    running_play --> running_manual_play: MANUAL PLAY
```

Which START you get depends on the MODE knob; START/STOP leads back to `stopped` from all of them. Moves has every case.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.manual-play` | knob at MANUAL PLAY. The rhythm that will start flashes at the tempo, the other one (basic or intro/fill) is lit. After power-on: BASIC 1 and INTRO/FILL IN 1 | (home) | the basic rhythm, the intro/fill rhythm, which of them starts (TAP) | documented; code (power-on selection) |
| S2 | `stopped.pattern-clear` | knob at PATTERN CLEAR. The selected rhythm is lit **without flashing** | MODE=PATTERN CLEAR | which rhythm CLEAR will erase | documented; inferred (emulator run) |
| S3 | `stopped.write-1` | knob at 1st PART. The selected rhythm flashes, nothing else is lit | MODE=1st PART | which rhythm will be written | documented; inferred (emulator run) |
| S4 | `stopped.write-2` | knob at 2nd PART. Otherwise as 1st PART, the part lamp too: it shows the part being played, not written | MODE=2nd PART | which rhythm will be written | documented; inferred (emulator run) |
| S5 | `stopped.play` | knob at PLAY. The first rhythm of the track flashes | MODE=PLAY | the track; the variations | documented; inferred (emulator run) |
| S6 | `stopped.compose` | knob at COMPOSE. The first rhythm of the stored track flashes | MODE=COMPOSE | the track | documented; inferred (emulator run) |
| S7 | `stopped.compose-ready` | knob at COMPOSE. Looks like MANUAL PLAY: one rhythm flashes, one is lit | MODE=COMPOSE, CLEAR | the rhythm the track begins with, or an intro first (TAP); the variations | documented; inferred (emulator run) |
| S8 | `running.manual-play` | a light runs along the steps; the selected rhythms stay lit; the A or B lamp | START/STOP | the next rhythm (takes over at the end of the measure, or at beat 2 if pressed in beat 1); fills (TAP) | documented; code |
| S9 | `running.write-1` | the written steps of the chosen instrument; a light runs along them while the 1st part plays, and turns a written step briefly **dark** | MODE=1st PART, START/STOP | steps 1–16 of the 1st part; its length (CLEAR+STEP); the pre-scale (CLEAR) | documented; code |
| S10 | `running.write-2` | the same for the 2nd part. No running light until the part has a length | MODE=2nd PART, START/STOP | steps 1–16 of the 2nd part; its length (CLEAR+STEP); the pre-scale (CLEAR) | documented; code; inferred (emulator run) |
| S11 | `running.play` | the running light, and which rhythm the track is playing | MODE=PLAY, START/STOP | nothing is stored. A rhythm button replaces a measure this once; another TRACK position takes over when the track repeats | documented; code; inferred (emulator run) |
| S12 | `running.compose-edit` | as `running.play` | MODE=COMPOSE, START/STOP | a rhythm button replaces a measure **in the stored track**; its length can't change | documented; code |
| S13 | `running.compose-record` | as `running.manual-play` | MODE=COMPOSE, CLEAR, START/STOP | the new track: every measure is recorded, automatic fills too | documented; code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.*` | whatever the MODE knob is at. No key held at power-on has a special function | none | documented; code |
| M2 | `stopped.*` | MODE=MANUAL PLAY | `stopped.manual-play` | | none | documented |
| M3 | `stopped.*` | MODE=PATTERN CLEAR | `stopped.pattern-clear` | | none | documented |
| M4 | `stopped.*` | MODE=1st PART | `stopped.write-1` | | none | documented |
| M5 | `stopped.*` | MODE=2nd PART | `stopped.write-2` | | none | documented |
| M6 | `stopped.*` | MODE=PLAY | `stopped.play` | | none | documented |
| M7 | `stopped.*` | MODE=COMPOSE | `stopped.compose` | | none | documented |
| M8 | `stopped.manual-play`, `stopped.write-1`, `stopped.write-2`, `stopped.play` | START/STOP | `running.=` | | pedal; DIN pin 1 | documented |
| M9 | `stopped.compose` | START/STOP | `running.compose-edit` | without pressing CLEAR first | pedal; DIN pin 1 | documented; code |
| M10 | `stopped.compose-ready` | START/STOP | `running.compose-record` | records over the old track from measure 1 | pedal; DIN pin 1 | documented; code |
| M11 | `stopped.pattern-clear` | START/STOP | same | nothing plays, but the press is remembered: the unit **starts as soon as MODE is turned** to anything else | pedal; DIN pin 1 | code (`0x37C`, `0x381`); documented (the latch); inferred (emulator run) |
| M12 | `running.*` | START/STOP | `stopped.*` | the state the MODE knob is now at | pedal; DIN pin 1 | documented; code |
| M13 | `stopped.pattern-clear` | CLEAR | same | **erases** the selected rhythm (see H1) | none | documented; code |
| M14 | `stopped.compose` | CLEAR | `stopped.compose-ready` | turning MODE to anything but PLAY or COMPOSE cancels it | none | documented; code; inferred (emulator run) |
| M15 | `stopped.play` | CLEAR | same | the next START plays the rhythms you select, like MANUAL PLAY, instead of the track; nothing is stored | none | code; inferred (emulator run) |
| M16 | `running.write-1` | MODE=2nd PART | `running.write-2` | keeps running | none | documented |
| M17 | `running.write-2` | MODE=1st PART | `running.write-1` | keeps running | none | documented |
| M18 | `running.write-1` | MODE=any other | `running.write-2` | the pattern plays on and the panel acts as 2nd PART until STOP. Steps are still stored at PATTERN CLEAR and COMPOSE, not at MANUAL PLAY and PLAY | none | code (`0x3C9`–`0x4FA`); inferred (emulator run) |
| M19 | `running.manual-play` | MODE=PLAY | `running.play` | at the end of the measure; the track starts at measure 1 | none | code (`0x1FB`); inferred (emulator run) |
| M20 | `running.manual-play` | MODE=COMPOSE | `running.compose-edit` | the same at 1st and 2nd PART. **Overwrites memory on the way** (H3) | none | code (`0x280`); inferred (emulator run) |
| M21 | `running.play` | MODE=COMPOSE | `running.compose-edit` | the same at 1st and 2nd PART: the track plays on, but changes are now stored | none | code; inferred (emulator run) |
| M22 | `running.compose-edit` | MODE=PLAY | `running.play` | the track plays on, changes are no longer stored | none | code |
| M23 | `running.play`, `running.compose-edit` | MODE=MANUAL PLAY | `running.manual-play` | from the next measure; the same at PATTERN CLEAR | none | code (`0x1FB`); inferred (emulator run) |
| M24 | `running.manual-play` | MODE=PATTERN CLEAR | same | plays on; CLEAR does nothing, so nothing is erased | none | code; inferred (emulator run) |
| M25 | `stopped.manual-play`, `stopped.compose-ready` | TAP | same | swaps which rhythm starts: the intro or the basic one | pedal; DIN pin 5 | documented; inferred (emulator run) |
| M26 | `running.manual-play`, `running.compose-record` | TAP | same | plays the fill once, from the end of the measure, or from beat 2 if pressed in beat 1 | pedal; DIN pin 5 | documented; code |
| M27 | `running.play`, `running.compose-edit` | TAP | same | a fill, but only if pressed in beat 1; later presses are lost | pedal; DIN pin 5 | code; inferred (emulator run) |
| M28 | `running.write-1`, `running.write-2` | CLEAR+STEP | same | sets the number of steps in that part and stores the pre-scale; written steps stay | none | documented; code (`0x448`–`0x49B`) |
| M29 | `running.write-1`, `running.write-2` | CLEAR | same | stores the PRE SCALE setting with the pattern | none | documented; code (`0x448`–`0x49B`) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a rhythm | `stopped.manual-play` | press STEP 1–12; if it is lit but not flashing, TAP; START/STOP | documented |
| T2 | Start with an intro | `stopped.manual-play` | pick INTRO/FILL IN 1–4, TAP until it flashes, START/STOP | documented |
| T3 | Write a pattern | `stopped.pattern-clear` | pick the rhythm and variation, CLEAR, MODE=1st PART, START/STOP, set PRE SCALE and press CLEAR to store it, choose an instrument, press steps, START/STOP | documented |
| T4 | Set an odd length | `running.write-1` | hold CLEAR, press the last step | documented |
| T5 | Use more than 16 steps | `running.write-2` | hold CLEAR, press the last step of the 2nd part, then write it | documented |
| T6 | Compose a track | `stopped.compose` | pick the track, CLEAR, pick the first rhythm and the variations, START/STOP, change rhythms as it runs, START/STOP in the last measure | documented |
| T7 | Edit a track | `stopped.compose` | pick the track, **don't press CLEAR or a rhythm**, START/STOP, press the new rhythm at the measure to change | documented; inferred (emulator run: a rhythm pressed first lands on measure 1) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M13 | erases both parts of the pattern at once, with no second question. **A and B share their length**: clearing only A also sets B back to 16 steps with no 2nd part | documented; code; inferred (emulator run) |
| H2 | M10 | records over the old track; past 64 measures it goes on into the **next** track | documented; code |
| H3 | M20 | stop before turning MODE from MANUAL PLAY to COMPOSE or a write position. While running, the number of the playing rhythm is written over measure 1 of the track last used; if no track was used since power-on, the model wrote it over the length of BASIC RHYTHM 1 | code (`0x280`); inferred (emulator run) |
| H4 | Stopping a recording | the measure you stop in becomes the last one. If MODE is turned to PLAY before STOP, the new length is **not stored** | documented; code; inferred (emulator run) |
| H5 | Switching the power | only MANUAL PLAY and PLAY protect the memory; set the knob to one of them before switching off. Roland's service notes name switching on as a risk too, with more protection from serial 020800 | documented |

## Remote navigation

**No.** The MODE knob and the buttons can't be worked from outside, and nothing sends the LEDs or the state out
[code]. Start, stop, tempo and fills can be given through the DIN SYNC socket or the pedal jacks, so a controller can
play whatever the knob was left on. With the rear SYNC switch at INPUT the unit doesn't run on its own [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. The knob turns (M18–M24) and H3 most need it: they come from the code and a software model of the board |
| Q2 | The manual's first walk-through has rhythm 6 flashing at MANUAL PLAY; the code selects rhythm 1 at power-on |
| Q3 | What the MODE switch puts out between two positions, as it turns |
