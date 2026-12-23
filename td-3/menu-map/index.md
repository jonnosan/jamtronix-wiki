# Behringer TD-3: menu map

The TD-3 has no screen. The **MODE switch** picks one of four modes (TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN
WRITE), START/STOP runs or stops it, and PATTERN WRITE has two entry modes of its own, **PITCH MODE** and **TIME MODE**.
Small settings pages open with two buttons at once. The traps are in PATTERN WRITE, where a short press can wipe a
pattern's timing (M33, M40); in ACCENT and SLIDE as the A and B buttons (H10); and in MODE, which isn't read while a pattern plays (M12).

From Behringer's Quick Start Guide (V5.0) and the panel code of firmware **1.3.7**; the same code in **1.2.6** was
compared, and differences are named. The guide covers the everyday path; RAND, COPY, PASTE, CH, D.S. and the step
number are printed on the panel but not explained in it. `documented (label)` marks those. **Almost nothing here has
been checked by hand on a unit**; what has is tagged `measured`. The sound and distortion controls are left out: the
processor doesn't read them. The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

No button, switch or knob can be worked over MIDI. Where a setting has a message of its own, see Remote navigation.
Buttons with several printed names are called by the one in the first column.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE, clockwise. Not read while a pattern plays in the two PATTERN modes | none | documented; code |
| C2 | TRACK/PATTERN GROUP | seven positions: track 1–7, or group I (1, 2), II (3, 4), III (5, 6), IV (7) | none | documented |
| C3 | START/STOP | runs and stops. Does nothing in PITCH MODE and TIME MODE | Start, Stop and Continue, if the clock comes from that port (M17–M19) | documented; code |
| C4 | FUNCTION | pressed: back to normal mode. Held: the second function of another button; in the TRACK modes the step number (BAR) | none | documented; code |
| C5 | PITCH MODE | PATTERN WRITE, stopped: note entry. Elsewhere, held: transpose | none | documented; code |
| C6 | TIME MODE | PATTERN WRITE, stopped: entry of notes, ties and rests | none | documented; code |
| C7 | 1–8 | PATTERN 1–8, SELECTOR 1–8, or the notes C D E F G A B C | none. No message selects a pattern; `77` and `78` read and write them | documented |
| C8 | DEL, INS, CH, COPY, PASTE | the black keys C#, D#, F#, G#, A#; the printed functions work with FUNCTION held | none | documented (DEL, INS); documented (label); code |
| C9 | DOWN | TRANSPOSE DOWN in PITCH MODE, NOTE in TIME MODE, STEP with FUNCTION, digit 9 | none | documented; code (the digit) |
| C10 | UP | TRANSPOSE UP in PITCH MODE, TIE in TIME MODE, triplet with FUNCTION, digit 0 | none | documented; code (the digit) |
| C11 | ACCENT | accent in PITCH MODE, REST in TIME MODE, pattern section A, 100 in a number | none | documented; code (the number) |
| C12 | SLIDE | slide in PITCH MODE, pattern section B, 200 in a number | none | documented; code (the number) |
| C13 | CLEAR | D.C., BAR RESET: erases, starts tapped timing, returns a track to step 1, or marks its last step | none | documented |
| C14 | BACK | one note back in PITCH MODE; marks a track's repeat point (the segno sign) | none | documented (PITCH MODE); code |
| C15 | WRITE/NEXT | TAP, D.S.: next note or step, writes a track step, taps timing, jumps to the repeat point | none | documented; code (D.S.) |
| C16 | TEMPO | speed, with the clock source at INT. No effect on the state | none; a MIDI clock replaces it | documented; code |

**Press times** [code]: CLEAR, START/STOP, BACK and WRITE/NEXT act about 75 ms after the press, and only if still held,
because each is half of a pair (RAND, SYNC). "Together" means within those 75 ms.

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    off --> service_tuning_tone: FUNCTION and 6 held
    off --> service_panel_test: FUNCTION and COPY held
    stopped_pattern_play --> stopped_pattern_write: MODE
    stopped_pattern_write --> stopped_track_play: MODE
    stopped_track_play --> stopped_track_write: MODE
    stopped --> running: START/STOP
    running --> stopped: START/STOP
    stopped_pattern_write --> write_pitch: PITCH MODE
    stopped_pattern_write --> write_time: TIME MODE
    write_pitch --> write_time: TIME MODE
    write_time --> stopped_pattern_write: last step, or FUNCTION
    running_pattern_write --> running_tap_write: CLEAR
    stopped --> settings_sync: BACK and WRITE/NEXT
    stopped --> settings_channel_out: FUNCTION and CH
    settings_channel_out --> settings_channel_in: SLIDE
```

Held buttons (`held.*`) and the `service.*` states that only a message can open are in the tables.

## States

The NORMAL MODE LED is lit except in `write.*`, `held.transpose`, `settings.*` and the service tests. "Flashing" follows the beat. With the clock source
on MIDI or USB and no clock arriving, the LEDs that would flash stay lit instead [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | the selected pattern's LED flashes; ACCENT (A) or SLIDE (B) lit; START/STOP dark. After power-on: pattern 1 | (home) | group, pattern 1–8, A or B, a run of patterns | documented; code (pattern 1) |
| S2 | `stopped.pattern-write` | the same; only MODE tells them apart | MODE=PATTERN WRITE | which pattern is written; step count; triplet; copy, paste, clear, random | documented; code |
| S3 | `stopped.track-play` | the pattern of the track's current step flashes, with its A or B | MODE=TRACK PLAY | track; step to start from | documented; code |
| S4 | `stopped.track-write` | the same; but a step typed with FUNCTION shows the old pattern until START or CLEAR | MODE=TRACK WRITE | track; step; delete and insert a step. **Patterns can't be chosen while stopped** | documented; code |
| S5 | `running.pattern-play` | START/STOP lit; the playing pattern's LED flashes, the rest of a run is lit. No step lights | START/STOP | the next pattern or run; transpose (held) | documented; code |
| S6 | `running.pattern-write` | the same | MODE=PATTERN WRITE, START/STOP | as `running.pattern-play`, without the transpose; step count, triplet, paste, random | documented; code |
| S7 | `running.track-play` | START/STOP lit; the step's pattern flashes and changes as the track goes on | MODE=TRACK PLAY, START/STOP | the next track; jump to the repeat point | documented; code |
| S8 | `running.track-write` | the same, but **the track stays on one step** and repeats it | MODE=TRACK WRITE, START/STOP | pattern and transpose for this step; the last step; the repeat point | documented; code |
| S9 | `running.tap-write` | START/STOP lit and a metronome in place of the pattern, the first beat an octave lower than the others | MODE=PATTERN WRITE, START/STOP, CLEAR | the timing, by tapping WRITE/NEXT; held = the note is sustained | documented; code |
| S10 | `write.pitch` | PITCH MODE lit, NORMAL MODE dark; the key LED of a note while it sounds; DOWN or UP lit for an octave down or up. Stepping through: ACCENT and SLIDE show that note's | MODE=PATTERN WRITE, PITCH MODE | up to 16 notes with octave; accent and slide | documented; code |
| S11 | `write.time` | TIME MODE lit, NORMAL MODE dark; no sound. DOWN, UP or ACCENT shows the step as note, tie or rest | MODE=PATTERN WRITE, TIME MODE | note, tie or rest for each step | documented; code |
| S12 | `held.transpose` | PITCH MODE lit, NORMAL MODE dark, and the key LED of the transpose now set (the lower C = none) | hold PITCH MODE | transpose, 0–12 semitones up (1.2.6 doesn't keep 12 in a track, H12); gone again at STOP | documented; code |
| S13 | `held.step-number` | the track's step as a number: tens lit, units blinking; 9 = DOWN, 0 = UP, 100 = ACCENT, 200 = SLIDE | MODE=TRACK PLAY, hold FUNCTION | the step, 1–250, by digits | documented (choosing one of 1–8); code |
| S14 | `held.function` | PATTERN WRITE with FUNCTION held: PITCH MODE lit; in a triplet pattern TIME MODE and UP too; while a step count is being entered only DOWN, and UP in a triplet pattern | MODE=PATTERN WRITE, hold FUNCTION | step count, triplet, copy, paste | code; documented (what it sets) |
| S15 | `settings.sync` | 1–8 all lit; the clock source (1–4) and clock rate (5–8) flash. Closes after 3 s | BACK+WRITE/NEXT | 1 INT, 2 MIDI (DIN), 3 USB, 4 TRIG; 5 1PPs, 6 2PPQ, 7 24PPQ, 8 48PPQ | documented; code |
| S16 | `settings.channel-out` | CH and ACCENT lit, and the MIDI **out** channel as a number, shown as in `held.step-number`. Closes after 3 s, or 5 s from the last digit | FUNCTION+CH | out-channel 1–16 | code; documented (label) |
| S17 | `settings.channel-in` | the same with SLIDE lit: the MIDI **in** channel | FUNCTION+CH, SLIDE | in-channel 1–16; 17 = omni | code |
| S18 | `service.tuning-tone` | no sweep of lights; POWER green, 6 and ACCENT lit; a repeating A | power-on: FUNCTION+6 | DOWN or UP: an octave lower or higher; 6: back; ACCENT: repeat on or off; SLIDE: a steady note | code |
| S19 | `service.panel-test` | no sweep of lights; every LED lit | power-on: FUNCTION+COPY | each button's LED goes dark once it has been pressed; POWER blinks off when TEMPO has been to both ends, and when all positions of MODE, or of TRACK/PATTERN GROUP, have been seen | code |
| S20 | `service.remote-test` | all dark but POWER, which steps through its three colours; after a button press, only that button's LED. CLEAR, BACK and WRITE/NEXT turn POWER green, red and amber | remote: test mode on | nothing; buttons only report over USB | code; measured 15 Dec 2026 (the reports); reported ([303patterns.com](https://303patterns.com/td3-midi.html), POWER) |
| S21 | `service.calibration` | nothing changes, but no button works and notes are ignored | remote: calibration on | the five CV points, by message only | code; measured 15 Dec 2026 (entered and left) |
| S22 | `service.poly-chain` | POWER red, green while a note plays (amber = normal) | remote: Poly Chain master | nothing on the panel; set up by messages. Back to normal by itself after about 10 s if the set-up isn't finished; a finished chain comes back after power-off | documented; code (kept after power-off) |
| S23 | `service.firmware-loader` | all LEDs lit | remote: firmware loader | nothing | reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.pattern-play` | with MODE there; at another position, that mode stopped. First a sweep of lights, about 4 s, in which buttons are ignored | none | documented; code |
| M2 | `off` | power-on: FUNCTION+6 | `service.tuning-tone` | both held before switching on; leave by switching off | none | code |
| M3 | `off` | power-on: FUNCTION+COPY | `service.panel-test` | both held before switching on; leave by switching off | none | code |
| M4 | `stopped.*`, `write.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | leaves PITCH MODE and TIME MODE and keeps the edits, but see H8 | none | documented; code (from `write.*`) |
| M5 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | | none | documented |
| M6 | `stopped.*`, `write.*` | MODE=TRACK PLAY | `stopped.track-play` | keeps the track step it was on. From `write.*`: press FUNCTION first (H8) | none | documented; code |
| M7 | `stopped.*`, `write.*` | MODE=TRACK WRITE | `stopped.track-write` | keeps the track step it was on. From `write.*`: press FUNCTION first (H8) | none | documented; code |
| M8 | `running.track-play` | MODE=TRACK WRITE | `running.track-write` | at once, without stopping: the track stays on the step it has reached, and WRITE/NEXT now writes. Turning MODE clears the transpose | none | code |
| M9 | `running.track-write` | MODE=TRACK PLAY | `running.track-play` | at once; the track goes on from that step | none | code |
| M10 | `running.track-play`, `running.track-write` | MODE=PATTERN PLAY | `running.pattern-play` | at once; after that MODE isn't read until STOP | none | code |
| M11 | `running.pattern-play`, `running.pattern-write`, `running.tap-write` | START/STOP after turning MODE | `stopped.*` | the mode that MODE points to now | none | code |
| M12 | `running.pattern-play`, `running.pattern-write`, `running.tap-write` | MODE=any other | same | **not read until STOP**, and then it takes effect | none | code |
| M13 | `stopped.*` | START/STOP | `running.=` | a pattern starts at its first step, a track at the step it was left on. Clock source MIDI, USB or TRIG: the LED lights, but nothing plays until a clock arrives | none | documented; code |
| M14 | `write.*` | START/STOP | same | ignored; press FUNCTION first. MIDI Start is ignored too | none | documented (the step before); code |
| M15 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | START/STOP | `stopped.=` | if MODE hasn't moved. Clears the transpose | none | documented; code |
| M16 | `running.tap-write` | START/STOP | `stopped.pattern-write` | stores the timing as it is, with rests where nothing was tapped | none | code |
| M17 | `stopped.*` | remote: start | `running.=` | clock source MIDI: on DIN only; USB: on USB only; INT and TRIG: ignored. It starts on the first `F8`, and needs them all the time | `FA F8` | code; measured 15 Dec 2026 (DIN); documented (the messages) |
| M18 | `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | remote: stop | `stopped.=` | the same ports. In `running.tap-write`, 1.3.7 stores the timing as M16 does | `FC` | code; measured 15 Dec 2026 (DIN) |
| M19 | `stopped.*` | remote: continue | `running.=` | the same ports; goes on from where `FC` stopped it. After START/STOP it begins at the first step | `FB` | code |
| M20 | `stopped.pattern-play`, `stopped.pattern-write` | 1–8 | same | selects the pattern. Not in the TRACK modes | none | documented; code |
| M21 | `stopped.pattern-play`, `stopped.pattern-write` | ACCENT or SLIDE | same | section A or B, for a whole run of patterns. **Press 1–8 again before editing (H10)** | none | documented; code |
| M22 | `running.pattern-play`, `running.pattern-write`, `running.track-write` | 1–8, ACCENT or SLIDE | same | takes over when the playing pattern or run ends. Ignored in `running.track-play` | none | documented; code |
| M23 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.pattern-write`, `running.track-write` | hold 1–8, press another | same | a run: both patterns and all between, in order, repeating. `running.track-write`: one WRITE/NEXT then writes a step for each | none | documented; code (TRACK WRITE) |
| M24 | `stopped.*`, `running.*` | TRACK/PATTERN GROUP | same | playing a pattern: the new group from the next pattern on, and the transpose is cleared; `running.track-play`: the new track when this one has ended; `running.track-write`: ignored until STOP; `running.tap-write`: another group stores the timing and stops. In `write.*` the pattern being edited is swapped at once and unsaved edits are lost. **The step number stays when the track changes** | none | documented (stopped); code |
| M25 | `stopped.pattern-write`, `write.time` | PITCH MODE | `write.pitch` | stopped only. Starts at the first note | none | documented; code |
| M26 | `write.pitch` | PITCH MODE | same | back to the first note; drops an octave lock | none | documented; code |
| M27 | `stopped.pattern-write`, `write.pitch` | TIME MODE | `write.time` | stopped only. Starts at step 1 | none | documented; code |
| M28 | `write.time` | TIME MODE | same | back to step 1 | none | documented; code |
| M29 | `write.*` | FUNCTION | `stopped.pattern-write` | on release. **The edits are stored up to half a second later** (H8). Not while a note key is held, nor if it was used for M36 | none | documented; code |
| M30 | `stopped.pattern-play`, `running.pattern-play`, `running.track-write` | hold PITCH MODE | `held.transpose` | release to return. `running.pattern-write`: nothing | none | documented; code |
| M31 | `stopped.track-play`, `running.track-play` | hold PITCH MODE | `held.transpose` | only shows the transpose stored in the step; 1.3.7 only | none | code |
| M32 | `held.transpose` | NOTE KEY | same | any of the 13 keys; from the next start of the pattern | none | documented |
| M33 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+DOWN | same | the number of steps = the number of presses, up to 16 (15 in triplets), when FUNCTION is let go. **Turns every step into a rest** (H2) | none | documented; code (the rests, the limits, playing) |
| M34 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+UP | same | triplets, 12 steps. No button turns it off again; clearing the pattern does | none | documented; code (12 steps, not off) |
| M35 | `write.pitch` | NOTE KEY | same | stores the note without accent or slide and moves on; holding DOWN or UP shifts it an octave. After WRITE/NEXT or another note it is **inserted**: the later notes move up one, their accents and slides don't. Straight after BACK it replaces. The first note after PITCH MODE can do either. Past the step count it only sounds | a note on the in-channel does the same, see N5 | documented; code (inserting) |
| M36 | `write.pitch` | FUNCTION+DOWN | same | locks the lower octave, FUNCTION+UP the higher one, until DOWN, UP or PITCH MODE is pressed | none | code |
| M37 | `write.pitch` | WRITE/NEXT | same | sounds the next note; stops at the step count, so it also passes unused entries. While held: ACCENT and SLIDE switch on or off, DOWN and UP move the note an octave | none | documented (accent, slide); code |
| M38 | `write.pitch` | BACK | same | one note back, **once only** after each WRITE/NEXT or note | none | documented; code (once) |
| M39 | `stopped.pattern-write` | hold 1–8, press CLEAR | same | **erases** that pattern at once (H1); also CLEAR held, then 1–8 | none | documented; code |
| M40 | `running.pattern-write` | CLEAR | `running.tap-write` | **wipes the timing** (H3). 1.2.6: clock source INT only. 1.3.7: any but TRIG at 1PPs or 2PPQ. Not with FUNCTION or 1–8 held | none | documented; code |
| M41 | `running.tap-write` | WRITE/NEXT | same | a note at this step; held: sustained. All other buttons but START/STOP are ignored. When the pattern comes round after the first tap, it stores the timing and goes on as `running.pattern-write` by itself | none | documented; code (the end) |
| M42 | `write.time` | DOWN, UP or ACCENT | same | note, tie or rest, then the next step (UP on step 1 gives a note); after the last step `stopped.pattern-write`. No effect once WRITE/NEXT has been used: press TIME MODE again | none | documented; code |
| M43 | `write.time` | WRITE/NEXT | same | shows the next step, changes nothing; after the last step `stopped.pattern-write`. No effect once a step has been entered | none | documented; code |
| M44 | `stopped.pattern-write`, `running.pattern-write` | hold FUNCTION | `held.function` | release to return | none | code |
| M45 | `stopped.*`, `running.pattern-play`, `running.pattern-write`, `running.track-play`, `running.track-write` | FUNCTION+COPY | same | copies the current pattern to a buffer that is lost at power-off | none | documented (label); code |
| M46 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+PASTE | same | **overwrites** the selected pattern at once (H4). Nothing happens without a COPY before it | none | documented (label); code |
| M47 | `stopped.pattern-write`, `running.pattern-write` | CLEAR+START/STOP | same | RAND: **overwrites** the selected pattern with a random one (H4). The four groups use four different recipes | none | documented (label); code |
| M48 | `stopped.pattern-write`, `running.pattern-write` | FUNCTION+CLEAR+START/STOP | same | shuffles the order of the pattern's notes, stored at once; timing, accents and slides stay (H4) | none | code |
| M49 | `stopped.pattern-play` | WRITE/NEXT | same | a tuning note for about 6 s: the transpose key, an octave up. With `held.transpose` at 6 it is A, 220 Hz | none | documented; code (6 s) |
| M50 | `stopped.track-play`, `stopped.track-write` | CLEAR | same | back to step 1. 1.2.6 in TRACK WRITE: neither the LEDs nor the selected pattern follow until START | none | documented; code |
| M51 | `stopped.track-play`, `stopped.track-write`, `running.track-play`, `running.track-write` | hold FUNCTION | `held.step-number` | release to return | none | documented (stopped); code |
| M52 | `held.step-number` | 1–8, DOWN, UP, ACCENT or SLIDE | same | types the step, each digit on release with FUNCTION still held. While playing it moves the track there: play goes on at the step after it. DOWN = 9, UP = 0; ACCENT first = 100, SLIDE first = 200. A 0 straight after ACCENT ends at 250; type 105 as ACCENT, 5 | none | documented (1–8); code |
| M53 | `held.step-number` | CLEAR | same | stopped, while held: the number of the track's last step | none | code |
| M54 | `held.step-number` | BACK | same | stopped, while held: the step marked for D.S. | none | code |
| M55 | `stopped.track-write` | FUNCTION+DEL | same | **deletes** the current step (H5). Deleting the last one doesn't shorten the track: old data moves in | none | documented; code |
| M56 | `stopped.track-write` | FUNCTION+INS | same | inserts a step here: pattern 1A, no transpose. Replace it with M57 | none | documented; code (1A) |
| M57 | `running.track-write` | WRITE/NEXT | same | writes the pattern and transpose over the current step (12 is lost on 1.2.6) and moves to the next (H5) | none | documented; code |
| M58 | `stopped.track-write` | WRITE/NEXT | same | writes the **selected** pattern and the transpose now set, and moves on. That isn't always what the step holds (H11) | none | code |
| M59 | `running.track-write` | CLEAR | same | the next WRITE/NEXT becomes the last step, now or after a stop. Nothing shows it, and it can't be taken back | none | documented; code |
| M60 | `running.track-write` | BACK | same | marks the current step as the repeat point (segno), stored at once | none | documented (label); code |
| M61 | `running.track-play` | WRITE/NEXT | same | D.S.: after this pattern the track jumps to the repeat point, if that lies before the last step | none | documented (label); code |
| M62 | `stopped.*` | BACK+WRITE/NEXT | `settings.sync` | in any MODE | none | documented; code |
| M63 | `settings.sync` | 1–8 | same | stored at once; restarts the 3 s | `1B` and `1A`, see N3 | documented; code |
| M64 | `settings.*` | wait | back | 3 s; 5 s after a channel digit. Most other buttons close it too, **and also do their own job** | none | documented (sync); code |
| M65 | `stopped.*` | FUNCTION+CH | `settings.channel-out` | in any MODE; then let go of FUNCTION, or the digits also go to the track step in the TRACK modes, and in PATTERN WRITE to the step count and triplet (H2) | none | documented (label); code |
| M66 | `settings.channel-out` | SLIDE | `settings.channel-in` | | none | code |
| M67 | `settings.channel-in` | ACCENT | `settings.channel-out` | | none | code |
| M68 | `settings.channel-out`, `settings.channel-in` | 1–8, DOWN or UP | same | channel 1–8, DOWN = 9; 10–16: press 1, then UP (0) or 1–6; omni, in-channel only: 1, then 7. Stored at once | `0E`, see N3 | code |
| M69 | `settings.channel-out`, `settings.channel-in` | FUNCTION+CH | back | START/STOP closes it too, and starts | none | code |
| M70 | `stopped.*`, `running.*`, `write.*` | remote: test mode on | `service.remote-test` | stops the sequencer (H7). While running: over USB only | `F0 00 20 32 00 01 0A 50 01 F7` | code; measured 15 Dec 2026 |
| M71 | `service.remote-test` | remote: test mode off | `stopped.*` | | `F0 00 20 32 00 01 0A 50 00 F7` | code; measured 15 Dec 2026 |
| M72 | `stopped.*`, `running.*` | remote: calibration on | `service.calibration` | stops the sequencer (H7). While running: over USB only | `F0 00 20 32 00 01 0A 03 10 F7` | code; measured 15 Dec 2026 |
| M73 | `service.calibration` | remote: normal mode | `stopped.*` | no button leaves it, and only USB works: in calibration DIN is ignored | `F0 00 20 32 00 01 0A 03 00 F7` | code; measured 15 Dec 2026 |
| M74 | `stopped.*` | remote: Poly Chain master | `service.poly-chain` | only the first step of the set-up, which lapses after about 10 s; see T18 in [midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md) | `F0 00 20 32 00 01 0A 03 20 F7` | code |
| M75 | `service.poly-chain` | remote: normal mode | `stopped.*` | | `F0 00 20 32 00 01 0A 03 00 F7` | code |
| M76 | `stopped.*` | remote: firmware loader | `service.firmware-loader` | H6 | `F0 00 20 32 00 01 0A 03 30 F7` | code; reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | set the group, press 1–8, then ACCENT (A) or SLIDE (B), START/STOP | documented |
| T2 | Write a new pattern | `stopped.pattern-write` | choose A or B, **then 1–8**, hold that button and press CLEAR; **step count first** (FUNCTION+DOWN once per step); PITCH MODE, play the notes; TIME MODE, enter note, tie or rest for every step; it returns by itself | documented; code (the order matters) |
| T3 | Change one note | `write.pitch` | WRITE/NEXT up to and including the wrong note, BACK, press the right one | documented |
| T4 | Add or remove accent or slide | `write.pitch` | WRITE/NEXT to the note and keep it held; ACCENT or SLIDE | documented |
| T5 | Change the timing | `write.time` | enter every step from the first; there is no skipping over one | documented; code |
| T6 | Tap the timing | `running.pattern-write` | CLEAR, then tap WRITE/NEXT with the metronome | documented |
| T7 | Turn triplets off | `stopped.pattern-write` | clear the pattern and write it again, or write it over SysEx with the triplet flag at 0 | code |
| T8 | Copy a pattern | `stopped.pattern-write` | choose the source, FUNCTION+COPY; choose the target, FUNCTION+PASTE | code |
| T9 | Write a track | `stopped.track-write` | pick the track, CLEAR, START/STOP; for each step choose a pattern (hold PITCH MODE and a key to transpose) and press WRITE/NEXT; at the last pattern CLEAR, then WRITE/NEXT; START/STOP | documented |
| T10 | Play a track from its start | `stopped.track-play` | pick the track, CLEAR, START/STOP | documented |
| T11 | Delete or insert a track step | `stopped.track-write` | hold FUNCTION, type the step, press DEL or INS | documented |
| T12 | Set the clock source | `settings.sync` | 1–4; 5–8 for the rate of SYNC IN pulses | documented |
| T13 | Set the MIDI channels | `settings.channel-out` | let go of FUNCTION, type the out-channel; SLIDE, type the in-channel | code |
| T14 | Tune | `stopped.pattern-play` | hold PITCH MODE and press 6, then WRITE/NEXT; turn TUNE to 220 Hz | documented |

## Take care

Patterns and tracks are written to permanent memory, mostly at once; there is no undo. Tracks can't be backed up.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M39 | erases the pattern with no question: 16 rests, triplets off. **In PITCH MODE and TIME MODE, CLEAR held with any of 1–8 does the same to the pattern being edited** | documented; code |
| H2 | M33 | setting the step count makes every step a rest, so the pattern is silent until its timing is entered again. The guide sets the count first but doesn't say why. The same happens on the channel page in PATTERN WRITE if FUNCTION is still held: DOWN for digit 9 sets **one step, all rests**; UP for 0 sets triplets | code |
| H3 | M40 | one press of CLEAR while playing in PATTERN WRITE empties the timing, and START/STOP stores what has been tapped. Only switching off before the pattern has come round after a tap keeps the old timing. The guide advises playing in PATTERN PLAY for this reason | code; documented (the advice) |
| H4 | M46, M47, M48 | the selected pattern is overwritten at once, also while playing. RAND is CLEAR and START/STOP pressed together in PATTERN WRITE | code |
| H5 | M55, M57 | the track is changed at once. After M59, the next WRITE/NEXT, even in a later run, cuts the track there | documented; code |
| H6 | `service.firmware-loader` | the unit restarts in its update mode. It accepts this under **any** Behringer model number; see [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md) | code; reported |
| H7 | `service.remote-test`, `service.calibration` | after a session using both, the sequencer wouldn't start from its button or from MIDI until the unit was switched off and on | measured 15 Dec 2026 |
| H8 | Edits not stored yet | changes made in PITCH MODE and TIME MODE, and the step count, are stored up to half a second after normal mode is back. Switching off, another group, or another of 1–8 before that loses them. ACCENT or SLIDE before that stores them **over the other section**, and turning MODE to a TRACK mode **over the pattern of the track's step** | code |
| H9 | SysEx 58, 7D, 0D 40 and 70 | overwrite all 64 patterns with random ones; reset the settings; save the CV calibration; put the pitch CV at full scale and ignore MIDI until power-off (the last is inferred). No question asked; see [midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md) | code |
| H10 | ACCENT or SLIDE to choose A or B, then an edit | **edits the wrong pattern.** The button changes where edits are stored but doesn't load that pattern: with 1A chosen, SLIDE and then PITCH MODE, TIME MODE, a step count, triplets or a shuffle works on 1A's data and **stores it over 1B**. The same after a visit to a TRACK mode. Press 1–8 again first. Erasing and PASTE are safe | code |
| H11 | M58 | overwrites the step with the selected pattern and transpose. Right after turning MODE or after STOP the transpose is none, and after typing a step, DEL or INS the pattern is the old step's. To step through without changes use FUNCTION and the digits | code |
| H12 | Tracks on firmware 1.2.6 | a transpose of 12 (the top C) isn't kept in a track step; on loading, such a step becomes pattern 1A. 1.3.7 keeps it | code |

Harmless, but confusing: the two power-on states ignore START/STOP and MIDI, and end only at power-off. A track that is
started past its last step plays on through old steps up to 250 [code].

## Remote navigation

**Not between modes.** No message turns MODE, presses a button, or selects a pattern or a track [code]. A script can
start and stop whatever is selected, change the settings and rewrite the patterns. In normal use it can't read the
LEDs, the switches or the selected pattern. The messages are explained in
[midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md).

| ID | What | How | Tag |
|---|---|---|---|
| N1 | Where is it? | operation mode (normal, calibration, Poly Chain): `F0 00 20 32 00 01 0A 02 F7`, answered on USB. Reads normal while a Poly Chain is being set up. Not MODE, the pattern, the track, or PITCH and TIME MODE | code; measured 15 Dec 2026 |
| N2 | Is it running? | clock source INT or TRIG: the unit sends `FA` and `F8` while it runs, All Notes Off and `FC` when it stops. MIDI or USB: neither, only the notes of its pattern | code; measured 15 Dec 2026 (DIN: notes, no `FC`) |
| N3 | Settings without the panel | read all: `F0 00 20 32 00 01 0A 75 F7`. Write: clock source `1B <0–3>`, rate `1A <0–3>`, channels `0E 00 <out 0–15> <in 0–16>`. On DIN, SysEx is dropped while the sequencer runs, in TIME MODE and in calibration. **A new source or rate stops the sequencer.** The unit also sends the settings on USB, unasked, after each change made in `settings.*` | code; measured 15 Dec 2026 (`75`, `1B`) |
| N4 | Patterns without the panel | `77` reads and `78` writes any of the 64, on USB only. If it is the selected one, the change is heard at once (stopped) or at its next start (playing). Triplets can be turned off this way | code; measured 15 Dec 2026 (read, write and read back) |
| N5 | Notes in PITCH MODE | with a person at `write.pitch`, notes on the in-channel, DIN or USB, are stored like key presses: 24–60; 61–72 become the top C; others are ignored (after the transpose setting). Velocity above the accent threshold stores an accent; overlapping notes store a slide. Keys pressed in PITCH MODE are sent as notes | code |
| N6 | Notes otherwise | played, 24–72, when the sequencer is stopped; ignored while it runs and in TIME MODE, where 1.2.6 ignores controllers too | code; measured 15 Dec 2026 (played when stopped) |
| N7 | Reading MODE and the track switch | only in `service.remote-test`, which stops the sequencer and has the risk in H7. On entry it sends `A2` with MODE (14 bits, low 7 first): below 1184 PATTERN WRITE, below 1952 PATTERN PLAY, below 2816 TRACK PLAY, else TRACK WRITE; and `A1` with TRACK/PATTERN GROUP, running backwards from 7 (about 515) to 1 (about 3584) | code; measured 15 Dec 2026 (the values) |

**When lost, by hand:** press START/STOP until its LED is dark, press FUNCTION (the NORMAL MODE LED lights), then turn
MODE. If START/STOP does nothing, look at the PITCH MODE and TIME MODE LEDs. If no button works, it is in test or
calibration mode: send M71 and M73, or switch it off and on.

### Traps for a script

Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `service.remote-test`, `service.calibration` | the message out works, but the sequencer can stay dead afterwards (H7); in calibration DIN is ignored | **yes** | M71 or M73 over USB, then power off and on | code; measured 15 Dec 2026 |
| X2 | `service.firmware-loader` | the unit waits for an update | **yes** | unknown; power off and on is untried | reported ([303patterns.com](https://303patterns.com/td3-midi.html)) |
| X3 | `service.tuning-tone`, `service.panel-test` | endless loops that read no MIDI | no: buttons held at power-on | switch off | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Most rows tagged `code` have not been tried on a unit. The ones most worth a try: the A and B buttons (H10, on a pattern that doesn't matter), the channel page (M65–M68), D.S. (M60, M61), the note that is inserted (M35), the step count that silences a pattern (M33) |
| Q2 | Whether a power-on combination reaches the firmware loader. The program has only M2 and M3; the loader runs before it and can't be read |
| Q3 | No factory reset from the panel was found. At switch-on the program restores the default settings only if its settings memory is blank, and then fills all 64 patterns with **random** ones |
| Q4 | Turning MODE from a playing track to PATTERN WRITE passes PATTERN PLAY on the way, and may stop there (M10) |
| Q5 | Which of test mode and calibration mode left the sequencer dead (H7) |
| Q6 | The code has a second board variant, on which the colours of POWER would differ |
