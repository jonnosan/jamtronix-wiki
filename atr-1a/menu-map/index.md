# Antares ATR-1a Auto-Tune: menu map

For the ATR-1a software (start-up screen 1.3) as Antares's owner's manual (Rev 1.0, October 2000) describes it. Every
page the manual names is here, in its order; nothing was seen on a unit. The cursor keys move between the fields of a
page and the data knob changes the field under the cursor; that is not a move. PAGE steps through a menu's pages in
one direction only; that it wraps from the last page to the first is inferred from "cycle". The ATR-1 has the same
keys (reported: [Sound On Sound, 1998](https://www.soundonsound.com/reviews/antares-atr1)) but lacks the Make Scale
page.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Data knob | changes the field under the cursor: mode, program or song number, every value | none | documented |
| C2 | CURSOR left, right | move between fields; left on the Make Scale page starts note capture | none | documented |
| C3 | PROGRAMS (LED) | enters Program Edit from Program mode or Song Edit from Song mode; pressed again, leaves (through the save page if anything changed) | none | documented |
| C4 | PAGE | next page of the current edit menu | none | documented |
| C5 | SYSTEM (LED) | enters or leaves System Edit from anywhere; changes save themselves | none | documented |
| C6 | BYPASS (LED) | audio passes uncorrected; the LED also shows bypass set by footswitch, song step or MIDI | `F0 00 01 26 dd 02 F7` on, `… 03 F7` off | documented |
| C7 | Footswitch | bypass, or step to the next program or song step on a main screen | controller 96 (step); SysEx bypass | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power
    off --> song: power
    program --> song: mode field
    song --> program: mode field
    program --> pedit: PROGRAMS
    pedit --> capture: CURSOR left
    capture --> pedit: PAGE
    pedit --> psave: PROGRAMS
    psave --> program: PROGRAMS
    song --> sedit: PROGRAMS
    sedit --> ssave: PROGRAMS
    ssave --> song: PROGRAMS
    program --> system: SYSTEM
    song --> system: SYSTEM
    system --> program: SYSTEM
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | PROGRAM on the top line; number and name of the program below | (home) | the program by the knob; Program changes 1–50 and the step footswitch act here | documented |
| S2 | `song` | Song: number and name; Step: number and the program or step item | knob on the mode field | the song and step by the knob; program changes 1–20 and the step footswitch act here | documented |
| S3 | `pedit.speed` | Program number, Speed, (0 is fast) | PROGRAMS | speed 0–25 | documented |
| S4 | `pedit.makescale` | Prog number, a prompt to press left to make a scale from MIDI | PROGRAMS, PAGE | nothing until CURSOR left | documented |
| S5 | `pedit.scale` | the twelve note names, By: below with a * under bypassed notes | PROGRAMS, PAGE x2 | each note tune, bypass or blank | documented |
| S6 | `pedit.vibrato` | Prog number, Dpth Rt Dly over the wave and three values | PROGRAMS, PAGE x3 | wave, depth, rate, delay | documented |
| S7 | `pedit.name` | Program number, Name: | PROGRAMS, PAGE x4 | 13-character name | documented |
| S8 | `capture` | the program number and the notes played so far; Press PAGE when done | PROGRAMS, PAGE, CURSOR left | the scale, from the MIDI notes played on the receive channel | documented |
| S9 | `psave` | Prog number, Save? YES or NO, To Pgm number | PROGRAMS, PROGRAMS | save or not, and to which program | documented |
| S10 | `sedit.speed` | Song number, Speed, (0 is fast) | knob on the mode field, PROGRAMS | song speed | documented |
| S11 | `sedit.items` | Song number and four of the 15 steps with their items; the cursor scrolls the rest | knob on the mode field, PROGRAMS, PAGE | each step: a program, B, loop, E, link or 0 | documented |
| S12 | `sedit.vibrato` | Song number, Dpth Rt Dly | knob on the mode field, PROGRAMS, PAGE x2 | song vibrato | documented |
| S13 | `sedit.name` | Song number, Name: | knob on the mode field, PROGRAMS, PAGE x3 | 13-character name | documented |
| S14 | `ssave` | Song number, Save? YES or NO, To Sng number | knob on the mode field, PROGRAMS, PROGRAMS | save or not, and to which song | documented |
| S15 | `system.bass` | Bass Mode, OFF or ON | SYSTEM | bass mode | documented |
| S16 | `system.sensitivity` | Sensitivity, LCD | SYSTEM, PAGE | sensitivity 0–25, LCD contrast | documented |
| S17 | `system.footswitch` | Foot_Switch, Detune | SYSTEM, PAGE x2 | BYPASS or STEP; detune −100 to +100 cents | documented |
| S18 | `system.midi1` | Channel, Note, Sustain | SYSTEM, PAGE x3 | channel 1–16 or OMNI, Note mode, sustain | documented |
| S19 | `system.midi2` | Pgm_Chg, Bend, Mod_Whl | SYSTEM, PAGE x4 | program change, bend and mod wheel on or off | documented |
| S20 | `system.midi3` | Midi Control, Speed, Step | SYSTEM, PAGE x5 | speed controller 14–31 or OFF; step by controller 96 or OFF | documented |
| S21 | `system.midi4` | Midi Control, Vib Rate, Delay | SYSTEM, PAGE x6 | the two controllers, 14–31 or OFF | documented |
| S22 | `system.midi5` | SysEx Device Number | SYSTEM, PAGE x7 | 0–15 | documented |
| S23 | `system.owner` | Edit Owner Name: | SYSTEM, PAGE x8 | the 20-character start-up message | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `program` | last mode was Program (and from the factory) | none | documented |
| M2 | `off` | power | `song` | last mode was Song | none | documented |
| M3 | `program` | knob on the mode field | `song` | | `F0 00 01 26 dd 01 F7` | documented |
| M4 | `song` | knob on the mode field | `program` | | `F0 00 01 26 dd 00 F7` | documented |
| M5 | `program` | PROGRAMS | `pedit.speed` | | none | documented |
| M6 | `pedit.*` | PAGE | next, wraps | | none | documented; the wrap inferred |
| M7 | `pedit.makescale` | CURSOR left | `capture` | clears the program's scale first | none | documented |
| M8 | `capture` | PAGE | `pedit.scale` | ends the capture | none | documented |
| M9 | `pedit.*` | PROGRAMS | `psave` | something was changed | none | documented |
| M10 | `pedit.*` | PROGRAMS | `program` | nothing was changed | none | documented |
| M11 | `psave` | PROGRAMS | `program` | after choosing YES or NO | none | inferred (the manual does not say which key confirms) |
| M12 | `song` | PROGRAMS | `sedit.speed` | | none | documented |
| M13 | `sedit.*` | PAGE | next, wraps | | none | documented; the wrap inferred |
| M14 | `sedit.*` | PROGRAMS | `ssave` | something was changed | none | documented |
| M15 | `sedit.*` | PROGRAMS | `song` | nothing was changed | none | documented |
| M16 | `ssave` | PROGRAMS | `song` | after choosing YES or NO | none | inferred |
| M17 | `program`, `song`, `pedit.*`, `sedit.*` | SYSTEM | `system.bass` | nothing unsaved; with unsaved edits the save page comes first | none | documented; the first page inferred |
| M18 | `system.*` | PAGE | next, wraps | | none | documented; the wrap inferred |
| M19 | `system.*` | SYSTEM | `program` | in Program mode | none | documented (leaves); inferred (to the main screen) |
| M20 | `system.*` | SYSTEM | `song` | in Song mode | none | documented (leaves); inferred (to the main screen) |
| M21 | any | BYPASS | same | toggles bypass | SysEx `02` on, `03` off | documented |
| M22 | `program` | footswitch | same | footswitch set to STEP: the next program | controller 96, with Step on | documented |
| M23 | `song` | footswitch | same | footswitch set to STEP: the next non-empty step | controller 96, with Step on | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Correct to a key | `pedit.scale` | blank the notes outside the key, PROGRAMS, save | documented |
| T2 | Build a scale from a melody | `pedit.makescale` | CURSOR left, play the melody on MIDI, PAGE, then save | documented |
| T3 | Steer the target notes from a sequencer live | `system.midi1` | Note ON, and the channel the sequencer uses | documented |
| T4 | Set up several units on one MIDI line | `system.midi5` | a different device number on each | documented |
| T5 | Use the footswitch to step through a song | `system.footswitch` | STEP; then put the song's programs in `sedit.items` | documented |
| T6 | Tune to a band not at A = 440 Hz | `system.footswitch` | Detune, 4 cents per hertz | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M7 | the current program's scale is emptied before capture; ending with no notes played leaves a scale that corrects nothing | documented |
| K2 | `psave`, `ssave` | YES overwrites the program or song number chosen | documented |
| K3 | System pages | every change is saved at once, with no prompt | documented |
| K4 | MIDI page 1, Note | Note mode left on with no MIDI notes coming makes the unit pass audio uncorrected, as if broken | documented |
| K5 | Bass Mode page | bass mode left on may tune notes above A4 a fifth off | documented |

## Remote navigation

No. No message presses a key, and nothing can be read back: the unit has no MIDI Out. A script can still do the jobs
that matter on stage: choose the mode (SysEx `00`, `01`), set bypass (`02`, `03`), select a program or song by program
change (only while the main screen is shown), step with controller 96, steer the target notes, and write whole
system, program and song records ([midi-documented.md](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#sysex)). With nothing to read back, a script
cannot tell which page the panel is on; program changes do nothing while an edit page is open (inferred from their
being tied to the main screens).

## Open questions

| ID | Question |
|---|---|
| Q1 | Which key confirms the save pages, and whether a page change leaves them |
| Q2 | Whether PAGE wraps from the last page of each menu to the first |
| Q3 | Where SYSTEM returns to when it was pressed from an edit page |
| Q4 | The ATR-1's page list, and how its pages are numbered (the manual's creative-uses chapter refers to page numbers that fit the ATR-1 better than the ATR-1a) |
| Q5 | Every page here comes from the manual; none has been seen on a unit |
