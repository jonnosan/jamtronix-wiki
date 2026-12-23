# Roland TB-303: menu map

The original TB-303 (1982) has no screen and no menus. The **MODE knob** picks PATTERN or TRACK, PLAY or WRITE;
RUN/STOP runs or stops it. PATTERN WRITE has two entry modes of its own, **PITCH MODE** and **TIME MODE**, and the
normal state between them, NORMAL MODE. MODE is read all the time, also while running, so a turn in mid-play can put
you where the same button means something else. The traps: CLEAR while running rests out the playing pattern
(M30) or cuts the track short (M47), TAP in TRACK WRITE writes a bar (M46), and deleting a bar past the end disturbs
the tracks after it (H5).

From [Roland's owner's manual](https://static.roland.com/assets/media/pdf/TB-303_OM.pdf), the Service Notes and the
CPU's program. No unit was examined. **emulated (MAME 0.289)** marks what the stock program did when run in MAME 0.289
and in a second model of the board, which agreed except where a row says the result depends on timing. MAME's TB-303 driver has no tempo clock and, going by the Service
Notes' diagram, has the memory's write line the wrong way round, so a script supplied the clock and the pattern memory,
and read the four LEDs that the driver leaves out. The other tags are the [usual ones](https://wiki.jamtronix.com/about/index.md#provenance). The
sound controls (TUNING to ACCENT, WAVEFORM) and VOLUME don't change the state and are left out. The
[TD-3](https://wiki.jamtronix.com/td-3/menu-map/index.md) has nearly the same panel but not the same behaviour. The format is explained in [the
template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

There is no MIDI. Three things can be worked through the SYNC socket; a plug in it **disconnects RUN/STOP and TEMPO**
on the panel, not TAP. Buttons with several printed names are called by the one in the first column.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | from the top: TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE | none | documented |
| C2 | TRACK / PATT. GROUP | seven positions: track 1–7, or pattern group I (1, 2), II (3, 4), III (5, 6), IV (7) | none | documented |
| C3 | RUN/STOP | runs and stops. Its LED also warns of weak batteries, by flashing | SYNC pin 1: high = run, low = stop | documented |
| C4 | TEMPO | speed; no effect on the state | SYNC pin 3, the clock | documented |
| C5 | FUNCTION | BAR: back to NORMAL MODE; held: step count and triplets (PATTERN WRITE) or the bar number (TRACK) | none | documented |
| C6 | PITCH MODE | PATTERN WRITE, stopped: note entry. Elsewhere, held: transpose | none | documented |
| C7 | TIME MODE | PATTERN WRITE, stopped: entry of notes, ties and rests | none | documented |
| C8 | 1–8 | patterns 1–8, digits, or the notes C D E F G A B C | none | documented |
| C9 | DEL, INS and the other black keys | C#, D#, F#, G#, A#; DEL and INS with FUNCTION held | none | documented |
| C10 | DOWN | TRANSPOSE DOWN, note (●), STEP, digit 9 | none | documented |
| C11 | UP | TRANSPOSE UP, tie (○), triplet, digit 0 | none | documented |
| C12 | ACCENT | accent, rest (–), pattern section A, 100 | none | documented |
| C13 | SLIDE | slide, pattern section B, 200 | none | documented |
| C14 | CLEAR | PATTERN CLEAR, BAR RESET, D.C.: erases, returns to bar 1, starts tapped timing, or marks the last bar | none | documented |
| C15 | BACK | one note back; marks a track's repeat point (the segno sign) | none | documented |
| C16 | TAP | WRITE/NEXT, D.S.: next note or step, writes a track bar, taps timing, jumps to the repeat point | SYNC pin 4 | documented |

### What each button does in each mode

"—" = nothing. "Running" is after a start in that mode; for a turn of MODE in mid-play see M14–M22.

| ID | Button | PATTERN PLAY | PATTERN WRITE, stopped | PATTERN WRITE, running | PITCH MODE | TIME MODE | TRACK PLAY | TRACK WRITE | Tag |
|---|---|---|---|---|---|---|---|---|---|
| C20 | RUN/STOP | starts, stops | starts | stops | LED only; plays once you leave | LED only; plays once you leave | starts, stops | starts, stops | documented; code; emulated (MAME 0.289: entry modes) |
| C21 | 1–8 | choose; running: the next pattern | choose | — | note | — | — | stopped: —; running: pattern for this bar | documented; code; emulated (MAME 0.289: —) |
| C22 | two of 1–4, or of 5–8 | a run of patterns | a run, **edited as one** (H8) | — | note | — | — | running: a run for the bars from here | documented; code; emulated (MAME 0.289: PATTERN WRITE, —) |
| C23 | ACCENT, SLIDE | section A, B | section A, B | — | with TAP held: accent, slide | ACCENT: rest; SLIDE: — | — | running: section A, B | documented; code; emulated (MAME 0.289: —) |
| C24 | DOWN, UP | — | — | — | held: octave down, up | note, tie | — | — | documented; code; emulated (MAME 0.289: —) |
| C25 | CLEAR | — | with 1–8: **erases** | **rests out the pattern** | leaves; with 1–8 also **erases** (H1) | leaves; with 1–8 also **erases** (H1) | stopped: bar 1; running: — | stopped: bar 1; running: **last bar here** | documented; code; emulated (MAME 0.289: entry modes, —) |
| C26 | PITCH MODE | held: transpose | → `write.pitch` | — | back to the first note | → `write.pitch` | held: shows the transpose | stopped: shows; running: sets the transpose | documented; code; emulated (MAME 0.289: —, TRACK PLAY) |
| C27 | TIME MODE | — | → `write.time` | — | → `write.time` | back to step 1 | — | — | documented; code; emulated (MAME 0.289: —, from the entry modes) |
| C28 | FUNCTION | — | held: C29, C30 | — | leaves | leaves | held: bar number | held: bar number | documented; code; emulated (MAME 0.289: —) |
| C29 | FUNCTION+DOWN, FUNCTION+UP | — | step count, triplets | — | leaves, then **step count, triplets** (H2) | leaves, then **step count, triplets** (H2) | stopped: digits 9, 0 | stopped: digits 9, 0 | documented; code; emulated (MAME 0.289: —, entry modes) |
| C30 | FUNCTION+CLEAR | — | —, but with 1–8 **erases the current pattern**, not the one pressed | — | leaves | leaves | stopped: shows the last bar | stopped: shows the last bar; running: **sets it** | documented (stopped, TRACK); code; emulated (MAME 0.289) |
| C31 | BACK, FUNCTION+BACK | — | — | — | BACK: one note back | — | stopped, with FUNCTION: shows the repeat point | the same; running: **sets it**, with or without FUNCTION | documented; code; emulated (MAME 0.289: with FUNCTION, running; —) |
| C32 | FUNCTION+DEL, FUNCTION+INS | — | — | — | leaves | leaves | — | stopped: delete, insert a bar; running: — | documented; code; emulated (MAME 0.289: —) |
| C33 | TAP | stopped: tuning note; running: kept for after STOP | — | — until CLEAR, then writes notes | next note | next step | stopped: next bar; running: D.S. | stopped: next bar, **nothing written**; running: **writes the bar** and moves on | documented; code; emulated (MAME 0.289: stopped in TRACK, —) |
| C34 | TRACK / PATT. GROUP | the group; running: when the pattern ends | the group | at STOP | once you leave | once you leave | the track, **same bar number**; running: after the last bar | the same; running: at STOP | documented; code; emulated (MAME 0.289: running, entry modes, bar number) |

While running, hold CLEAR and BACK in TRACK WRITE for a whole step (a sixteenth, 125 ms at 120 BPM): they are looked at
only once a step, and a quick press is missed [code; board model only]. The other buttons take a quick press.

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    stopped_pattern_play --> stopped_pattern_write: MODE
    stopped_pattern_play --> stopped_track_play: MODE
    stopped_track_play --> stopped_track_write: MODE
    stopped --> running: RUN/STOP
    running --> stopped: RUN/STOP
    stopped_pattern_write --> write_pitch: PITCH MODE
    stopped_pattern_write --> write_time: TIME MODE
    write_pitch --> write_time: TIME MODE
    write_time --> stopped_pattern_write: last step, or FUNCTION
    write_pitch --> stopped_pattern_write: FUNCTION
    running_pattern_write --> running_tap_write: CLEAR
    running_tap_write --> running_pattern_write: one bar with a TAP in it
    running_pattern_play --> running_track_write: MODE, at once
    running_track_play --> running_track_write: MODE, at once
```

Held buttons (`held.*`) are in the tables.

## States

The NORMAL MODE LED is lit except in `write.*` and `held.*`. "Flashes" is in time with the clock: with no clock (a plug
in SYNC and nothing sent) the LED stands still, lit or dark.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | the chosen pattern's LED (1–8) flashes, ACCENT (A) or SLIDE (B) is lit, RUN is dark. In a run of patterns the first flashes and the others are lit. After power-on: 1 and A | (home) | group, pattern, section, a run of patterns | documented; code; emulated (MAME 0.289: 1 and A) |
| S2 | `stopped.pattern-write` | as `stopped.pattern-play`; only the MODE knob tells them apart | MODE=PATTERN WRITE | which pattern is written; erasing; step count, triplets | documented; code; emulated (MAME 0.289) |
| S3 | `stopped.track-play` | the pattern of the track's current bar flashes, with its A or B | MODE=TRACK PLAY | track; the bar to start from | documented; code; emulated (MAME 0.289) |
| S4 | `stopped.track-write` | as `stopped.track-play`; only the MODE knob tells them apart. **1–8 do nothing while stopped** | MODE=TRACK WRITE | track; bar; delete or insert a bar | documented; code; emulated (MAME 0.289: 1–8) |
| S5 | `running.pattern-play` | RUN lit; the playing pattern flashes; the others of a run are lit | RUN/STOP | the next pattern or run; transpose | documented |
| S6 | `running.pattern-write` | as `running.pattern-play`, but **buttons other than CLEAR and RUN/STOP do nothing** | MODE=PATTERN WRITE, RUN/STOP | nothing until CLEAR; a TAP is remembered (H6) | documented; code; emulated (MAME 0.289: other buttons) |
| S7 | `running.track-play` | RUN lit; the bar's pattern flashes and changes as the track goes on | MODE=TRACK PLAY, RUN/STOP | the next track; a jump to the repeat point | documented |
| S8 | `running.track-write` | RUN lit; the bar's pattern flashes. **The track stays on one bar**, repeating its pattern, until TAP | MODE=TRACK WRITE, RUN/STOP | pattern and transpose for this bar; the last bar; the repeat point | documented |
| S9 | `running.tap-write` | LEDs as `running.pattern-write`; a metronome in place of the pattern, in eighth notes (quarter notes in triplets), the first one lower | MODE=PATTERN WRITE, RUN/STOP, CLEAR | the timing, by tapping TAP; with any of 1–8 held, the notes are sustained | documented |
| S10 | `write.pitch` | PITCH MODE lit, NORMAL MODE dark, all others dark until a key or TAP is pressed: then that note's key. With TAP held, also DOWN, UP, ACCENT and SLIDE as stored | MODE=PATTERN WRITE, PITCH MODE | up to 16 notes, octave, accent, slide | documented; code; emulated (MAME 0.289) |
| S11 | `write.time` | TIME MODE lit, NORMAL MODE dark; no sound. While pressed, DOWN, UP or ACCENT shows the step as note, tie or rest | MODE=PATTERN WRITE, TIME MODE | note, tie or rest, step by step | documented |
| S12 | `held.transpose` | PITCH MODE lit, NORMAL MODE dark, and one key: the transpose now set; the lower C = none | hold PITCH MODE | transpose, 0–12 semitones up | documented |
| S13 | `held.bar-number` | NORMAL MODE dark; the bar's number: hundreds (ACCENT = 100, SLIDE = 200) and tens lit, units flashing; 9 = DOWN, 0 = UP. Two equal digits share an LED that lights and flashes by turns | MODE=TRACK PLAY, hold FUNCTION | the bar, by digits | documented |
| S14 | `held.function` | NORMAL MODE dark; the pattern's LED stops flashing, lit or dark; UP lit if the pattern is in triplets, DOWN once a step count has been started | MODE=PATTERN WRITE, hold FUNCTION | step count, triplets | documented (DOWN, UP); code; emulated (MAME 0.289) |
| S15 | `service.memory-loader` | not known | unknown | nothing; fills the memory from outside and ends by itself, see [boot-and-firmware.md](https://wiki.jamtronix.com/tb-303/boot-and-firmware/index.md) | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.pattern-play` | with MODE there; at another position, that mode stopped. Pattern 1, A, bar 1. No key held at power-on does anything | none | documented; code; emulated (MAME 0.289) |
| M2 | `stopped.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | coming from a TRACK position, the bar's pattern is now the chosen one | none | documented; code; emulated (MAME 0.289: the choice) |
| M3 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | coming from a TRACK position, the bar's pattern is now the chosen one | none | documented; code; emulated (MAME 0.289: the choice) |
| M4 | `stopped.*` | MODE=TRACK PLAY | `stopped.track-play` | at the bar it was on | none | documented; code; emulated (MAME 0.289: the bar) |
| M5 | `stopped.*` | MODE=TRACK WRITE | `stopped.track-write` | at the bar it was on | none | documented; code; emulated (MAME 0.289: the bar) |
| M6 | `write.*` | MODE=any other | same | not looked at until you leave by FUNCTION; then you are in the mode the knob points to. The edit is still stored in the right pattern | none | code; emulated (MAME 0.289) |
| M7 | `stopped.*` | RUN/STOP | `running.=` | a pattern starts at its first step, a track at its current bar. Nothing is written by starting | SYNC pin 1 high, then a clock on pin 3 | documented; code; emulated (MAME 0.289) |
| M8 | `write.*` | RUN/STOP | same | RUN lights, nothing plays, entry goes on; the pattern starts when you leave by FUNCTION | SYNC pin 1, with the same effect | code; emulated (MAME 0.289) |
| M9 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | RUN/STOP | `stopped.=` | with MODE where it was; else the mode it points to. At once. Clears the transpose, and a pattern chosen in TRACK WRITE but not written | SYNC pin 1 low | documented; code; emulated (MAME 0.289: what is cleared) |
| M10 | `running.tap-write` | RUN/STOP | `stopped.pattern-write` | the steps not yet passed keep their old timing | SYNC pin 1 low | code; emulated (MAME 0.289) |
| M14 | `running.pattern-play` | MODE=PATTERN WRITE | same | goes on as PATTERN PLAY, and CLEAR does nothing, until a stop and start. The manual says not to turn MODE while running | none | code; emulated (MAME 0.289) |
| M15 | `running.pattern-play`, `running.pattern-write` | MODE=TRACK PLAY | `running.track-play` | when the pattern ends; with the bar **after** the one last current. After a start in PATTERN WRITE, see H4 | none | code; emulated (MAME 0.289) |
| M16 | `running.pattern-play`, `running.pattern-write` | MODE=TRACK WRITE | `running.track-write` | at once, at the track's last current bar, still playing the pattern. **Nothing is written by the turn**, but a TAP pressed since the last start is, now. After a start in PATTERN WRITE, see H4 | none | code; emulated (MAME 0.289) |
| M17 | `running.pattern-write` | MODE=PATTERN PLAY | same | goes on as PATTERN WRITE: CLEAR still rests out the pattern (H4) | none | code; emulated (MAME 0.289) |
| M18 | `running.track-play` | MODE=TRACK WRITE | `running.track-write` | at once; stays on the bar it has reached | none | code; emulated (MAME 0.289) |
| M19 | `running.track-write` | MODE=TRACK PLAY | `running.track-play` | at once; goes on from that bar | none | code; emulated (MAME 0.289) |
| M20 | `running.track-play`, `running.track-write` | MODE=PATTERN PLAY | `running.pattern-play` | at once; the bar's pattern repeats | none | code; emulated (MAME 0.289) |
| M21 | `running.track-play`, `running.track-write` | MODE=PATTERN WRITE | `running.pattern-play` | the same: it acts as PATTERN PLAY until a stop and start | none | code; emulated (MAME 0.289) |
| M22 | `running.tap-write` | MODE=any other | same | the metronome goes on and still rests out the pattern. **At TRACK WRITE** a TAP writes either a note or the current track bar, depending on the moment; CLEAR also sets the last bar and BACK the repeat point. Press RUN/STOP first | none | code; emulated (MAME 0.289) |
| M23 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | 1–8 | same | chooses the pattern; running: from the next measure, or when the whole run of patterns has played. Clears the transpose, so choose first, then transpose | none | documented; code; emulated (MAME 0.289: TRACK WRITE's order) |
| M24 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | ACCENT or SLIDE | same | section A or B; keeps a run and the transpose | none | documented; code; emulated (MAME 0.289: what it keeps) |
| M25 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.track-write` | hold 1–8, press another | same | a run: both and all between, lowest first, if both are in 1–4 or both in 5–8; otherwise one is chosen | none | documented; code; emulated (MAME 0.289: PATTERN WRITE) |
| M26 | `stopped.*`, `running.*` | TRACK/PATT. GROUP | same | see C34. The manual says the group can't be changed while playing; in the program it changes when the pattern ends | none | documented; code; emulated (MAME 0.289); documented and code disagree |
| M27 | `stopped.pattern-write` | hold 1–8, press CLEAR | same | **erases** the pattern: 16 rests, straight steps. Either may go down first | none | documented; code; emulated (MAME 0.289: the order) |
| M28 | `stopped.pattern-write` | FUNCTION+DOWN | same | the step count = the number of presses, 1–16, after which it starts again at 1. In triplets 1–15: the 16th press turns the pattern back to 16 straight steps. **Each press makes its step a rest** (H2) | none | documented; code; emulated (MAME 0.289: the rests, the 17th) |
| M29 | `stopped.pattern-write` | FUNCTION+UP | same | triplets, 12 steps, or fewer if a shorter count was set before. Must come before DOWN while FUNCTION is held. Back to straight: erase the pattern, or press DOWN 16 times | none | documented; code; emulated (MAME 0.289: shorter, the order) |
| M30 | `running.pattern-write` | CLEAR | `running.tap-write` | **turns each step into a rest as it goes by** (H3) | none | documented; code; emulated (MAME 0.289: step by step) |
| M31 | `running.tap-write` | TAP | same | a note at this step, its pitch the next in the list; held, or with 1–8 held: sustained. At the end of the measure it goes back to `running.pattern-write` by itself; with no TAP the metronome goes on | SYNC pin 4 | documented; code; emulated (MAME 0.289) |
| M32 | `stopped.pattern-write`, `write.time` | PITCH MODE | `write.pitch` | at the first note. Stopped only | none | documented; code; emulated (MAME 0.289) |
| M33 | `write.pitch` | PITCH MODE | same | back to the first note | none | documented; code; emulated (MAME 0.289) |
| M34 | `stopped.pattern-write`, `write.pitch` | TIME MODE | `write.time` | at step 1. Stopped only | none | documented; code; emulated (MAME 0.289) |
| M35 | `write.time` | TIME MODE | same | back to step 1 | none | documented; code; emulated (MAME 0.289) |
| M36 | `write.*` | FUNCTION | `stopped.pattern-write` | stores the edit, in under 0.1 s, also when only part was entered. CLEAR does the same, **but not with 1–8 held** (H1) | none | documented; code; emulated (MAME 0.289: CLEAR, the time) |
| M37 | `write.pitch` | 1–8 or a black key | same | stores the note **without accent and slide** and moves on; with DOWN or UP held, an octave lower or higher | none | documented |
| M38 | `write.pitch` | TAP | same | sounds the next note. While held: ACCENT, SLIDE, DOWN and UP switch on and off for that note. Past the last note, leftovers sound | SYNC pin 4 | documented; code; emulated (MAME 0.289: DOWN, UP) |
| M39 | `write.pitch` | BACK | same | one note back, **once only** after each key or TAP | none | documented; code; emulated (MAME 0.289: once) |
| M40 | `write.time` | DOWN, UP or ACCENT | same | note, tie or rest, then the next step; after the last one `stopped.pattern-write`. No effect once TAP has been used: press TIME MODE again | none | documented; code; emulated (MAME 0.289: after TAP) |
| M41 | `write.time` | TAP | same | shows the next step, changes nothing; after the last one `stopped.pattern-write`. No effect once a step has been entered | SYNC pin 4 | documented; code; emulated (MAME 0.289: after an entry) |
| M42 | `stopped.pattern-play`, `running.pattern-play`, `stopped.track-play`, `running.track-play`, `stopped.track-write`, `running.track-write` | hold PITCH MODE | `held.transpose` | release to return. In the two TRACK PLAY states and `stopped.track-write` it only shows the bar's transpose | none | documented (PATTERN PLAY, TRACK WRITE); code; emulated (MAME 0.289) |
| M43 | `held.transpose` | NOTE KEY | same | any of the 13 keys; playing: from the next measure, or after the whole run of patterns. In TRACK WRITE stored with TAP. In PATTERN PLAY gone at STOP. The manual shows it for PATTERN PLAY, then says it can't be done there | none | documented; code; emulated (MAME 0.289: what keeps it) |
| M44 | `stopped.pattern-play` | TAP | same | a tuning note: the transpose key, an octave up. With `held.transpose` at 6 it is A, 220 Hz. Pressed while playing, it sounds after STOP | SYNC pin 4 | documented; code; emulated (MAME 0.289: after STOP) |
| M45 | `stopped.track-play`, `stopped.track-write` | TAP | same | the next bar; nothing is written | SYNC pin 4 | code; emulated (MAME 0.289) |
| M46 | `running.track-write` | TAP | same | **writes** the pattern now playing, and its transpose, over this bar, at once, and goes on to the next when the pattern ends (H6) | SYNC pin 4 | documented; code; emulated (MAME 0.289: at once) |
| M47 | `running.track-write` | CLEAR | same | **makes this the last bar** (D.C.), at once; the manual follows it with TAP, which only writes the bar (H4) | none | documented; code; emulated (MAME 0.289: at once) |
| M48 | `running.track-write` | BACK | same | marks this bar as the repeat point, at once | none | documented; code; emulated (MAME 0.289: at once) |
| M49 | `running.track-play` | TAP | same | D.S.: after this bar, jumps to the repeat point. Don't use it after turning the track knob: the repeat point isn't read properly then. Stopping before the bar ends moves one bar on instead | SYNC pin 4 | documented; code; emulated (MAME 0.289: stopping) |
| M50 | `stopped.track-play`, `stopped.track-write` | CLEAR | same | back to bar 1 | none | documented |
| M51 | `stopped.track-play`, `stopped.track-write`, `running.track-play`, `running.track-write` | hold FUNCTION | `held.bar-number` | release to return; the pattern of the chosen bar then flashes. Running: shows only, digits are ignored | none | documented; code; emulated (MAME 0.289: ignored) |
| M52 | `held.bar-number` | 1–8, DOWN, UP, ACCENT or SLIDE | same | stopped: types the bar, largest digit first. After two digits (not counting 100 or 200) more are ignored; let go of FUNCTION to start again | none | documented; code; emulated (MAME 0.289: two digits) |
| M53 | `held.bar-number` | CLEAR | same | stopped, while held: the number of the last bar. **In `running.track-write` it sets the last bar** (H4) | none | documented (stopped); code; emulated (MAME 0.289: running) |
| M54 | `held.bar-number` | BACK | same | stopped, while held: the repeat point. **In `running.track-write` it sets it** (H4) | none | documented (stopped); code; emulated (MAME 0.289: running) |
| M55 | `held.bar-number` | DEL | same | `stopped.track-write` only: **deletes** this bar; the later ones move up, the last-bar mark too, the repeat point not (H5) | none | documented |
| M56 | `held.bar-number` | INS | same | `stopped.track-write` only: a new bar here, pattern 1A without transpose; the later ones move back, the last-bar mark too, the repeat point not (H5) | none | documented; code; emulated (MAME 0.289: 1A) |
| M57 | `stopped.pattern-write` | hold FUNCTION | `held.function` | release to return | none | documented; code; emulated (MAME 0.289) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | set the group, press 1–8 and ACCENT (A) or SLIDE (B), RUN/STOP | documented |
| T2 | Write a new pattern | `stopped.pattern-write` | choose group and section; hold 1–8 and press CLEAR; if it isn't 16 steps, hold FUNCTION and press UP (triplets) or DOWN once per step; PITCH MODE, play the notes, FUNCTION; TIME MODE, enter note, tie or rest for every step | documented |
| T3 | Change one note | `write.pitch` | TAP up to and including the wrong note, BACK, press the right one, FUNCTION. Its accent and slide are gone | documented (BACK straight after a wrong key); code |
| T4 | Add or remove accent or slide | `write.pitch` | TAP to the note and keep it held; ACCENT or SLIDE; FUNCTION at the end | documented |
| T5 | Change the timing | `write.time` | enter the steps from the first; FUNCTION keeps the rest as it was. Pitches stay in order: a removed note moves the later pitches | documented; code; emulated (MAME 0.289: FUNCTION, the order) |
| T6 | Tap the timing | `running.pattern-write` | CLEAR, then TAP within one measure of the metronome | documented |
| T7 | Use more than 16 steps | `stopped.pattern-play` | write the parts as neighbours in 1–4 or 5–8, then press the first and the last together | documented |
| T8 | Write a track | `stopped.track-write` | pick the track, CLEAR, RUN/STOP; for each bar choose a pattern (hold PITCH MODE and a key to transpose) and press TAP; at the last bar CLEAR, held for a step, then TAP; RUN/STOP | documented; code (the hold) |
| T9 | Play a track from its start | `stopped.track-play` | pick the track, CLEAR, RUN/STOP | documented |
| T10 | Change one bar | `stopped.track-write` | hold FUNCTION, type the bar, RUN/STOP, choose the pattern, TAP, RUN/STOP | documented |
| T11 | Delete or insert a bar | `stopped.track-write` | hold FUNCTION, type the bar, **check it isn't past the last one** (CLEAR shows that), press DEL or INS; after INS: RUN/STOP, choose a pattern, TAP | documented; code |
| T12 | Change track while playing | `running.track-play` | turn TRACK / PATT. GROUP to the first track of the next song; it follows after the last bar | documented |
| T13 | Tune | `stopped.pattern-play` | hold PITCH MODE and press 6, then TAP; turn TUNING to 220 Hz | documented |

## Take care

Everything is written straight into battery-backed memory; there is no undo and no way to back it up [code]. To play
without risk use PATTERN PLAY or TRACK PLAY, and stop before turning MODE.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M27 | erases at once, in about a quarter of a second, with no question. **CLEAR with any of 1–8 also held erases the pattern being edited in TIME MODE, in PITCH MODE if CLEAR goes down first, and with FUNCTION held** (there it isn't the one pressed) | documented; code; emulated (MAME 0.289) |
| H2 | M28 | setting the step count writes a rest into every counted step, so the pattern is silent until its timing is entered again; the manual sets the count first. **FUNCTION kept down after leaving PITCH or TIME MODE counts too.** Choosing another pattern in between loses the pitches too (H7) | code; emulated (MAME 0.289) |
| H3 | M30 | the timing is lost as the steps go by; RUN/STOP saves the steps not yet reached. The pitches last until another pattern is chosen (H7) | documented; code; emulated (MAME 0.289) |
| H4 | M47, M48, M53, M54 | looking up the last bar or the repeat point **while TRACK WRITE runs moves it to the bar playing**: stop first. And after a start in PATTERN WRITE, CLEAR rests out the pattern playing **wherever MODE has been turned to since**, until STOP; at TRACK WRITE it does both | code; emulated (MAME 0.289) |
| H5 | M55, M56 | at or past the last bar, DEL doesn't stop at the end: it shifts a stretch of this track and up to three after it by a bar, **including this track's bars before the one deleted**, and bar 1 is lost; INS past the last bar does the same the other way. On track 7 the whole track is scrambled. INS in a full 64-bar track overwrites bar 1 of the next track. The bar number stays when the track is changed, so it can already be past the end: press CLEAR or type the bar first | documented (the warning); code; emulated (MAME 0.289) |
| H6 | M46 | overwrites the bar at once, also from SYNC pin 4. Past the last bar it goes on writing, and after bar 64 into the next track. At the limit (256 bars from tracks 1–4, 192 from 5, 128 from 6, 64 from 7) it goes back and overwrites the first bars. A TAP pressed while a PATTERN position was running is kept, and writes as soon as MODE reaches TRACK WRITE | documented (the next track); code; emulated (MAME 0.289) |
| H7 | Pitches without timing | the pitch list is a work area shared by all patterns: a pattern stores a pitch only for steps that hold a note. Enter the timing before choosing another pattern, before switching off, and before a visit to a TRACK position, or the pitches are lost. An empty pattern takes over leftover pitches from the one chosen before it | code; emulated (MAME 0.289) |
| H8 | A run of patterns in PATTERN WRITE | PITCH MODE and TIME MODE treat the run as one pattern of up to 48 steps: adding or removing a note moves the pitches **in all the patterns after it**. Choose one pattern before editing | code; emulated (MAME 0.289) |
| H9 | A tie straight after a rest | turns that rest into a note; a tie on step 1 is stored as a note | code; emulated (MAME 0.289) |
| H10 | `service.memory-loader` | overwrites patterns and tracks from outside, one nibble per pulse; after 4096 pulses the unit starts normally. It starts only if SYNC pin 2, normally ground, is high at power-on | code; documented (the pin) |
| H11 | Batteries | they keep the memory, also when an AC adaptor is used. Change them within one minute | documented |

Harmless, but confusing: after a visit to a TRACK position another pattern is chosen than before (M2, M3); between two
positions MODE may read as PATTERN PLAY for a moment [inferred from the Service Notes' diagram].

## Remote navigation

**A script can't read the panel, choose a mode or press a button.** There is no MIDI; nothing sends out the LEDs, the
knobs or the memory [code]. What the SYNC socket takes, with the mode left as the knobs say:

| ID | Signal | What it can do | Tag |
|---|---|---|---|
| N1 | pin 1, run/stop | a level: high = run. Starts and stops what is selected; a start by itself writes nothing in any mode | documented; code; emulated (MAME 0.289: writes nothing) |
| N2 | pin 3, tempo clock | 24 pulses to a quarter note. Without it nothing plays and the LEDs stop flashing | documented (the pin); code; emulated (MAME 0.289: 6 to a step) |
| N3 | pin 4, TAP | the same as the TAP button, also while stopped. **It writes**: a track bar in `running.track-write`, a note in `running.tap-write`. Harmless while MODE stays at PATTERN PLAY or TRACK PLAY (H6) | documented (the pin); code; emulated (MAME 0.289) |
| N4 | pin 2 | ground. Never drive it (H10) | documented; inferred (why) |

So before a remote start, set MODE to PATTERN PLAY or TRACK PLAY by hand, and for a track press CLEAR.

**When lost, by hand:** press RUN/STOP until its LED is dark (with a plug in SYNC: stop the other machine), press
FUNCTION so that NORMAL MODE lights, then turn MODE. CLEAR isn't a safe way out. The manual also gives switching
POWER off as a way back after a wrong operation; pitches without timing are then lost (H7).

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most worth a try, on a memory that doesn't matter: turning MODE while running (M14–M22), CLEAR in TRACK WRITE (M47), CLEAR with 1–8 in the entry modes (H1), DEL past the last bar (H5) |
| Q2 | What MODE and TRACK / PATT. GROUP put out between two positions as they turn |
| Q3 | Whether a unit switched on with a running machine in SYNC starts by itself. The program does so in the board model, at all four MODE positions, writing nothing; what the real power-on circuit does then is not known |
| Q4 | Typing a bar number above 256, or 0: the display takes it, where it leads wasn't followed |
| Q5 | What fixture Roland used for `service.memory-loader` |
