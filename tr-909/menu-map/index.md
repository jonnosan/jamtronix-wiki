# Roland TR-909: menu map

The TR-909 has no menus: its buttons choose one of five modes, the LEDs show which, and a three-digit display shows the
measure, the tempo or a number being typed. Modes can only be changed while the unit is **stopped**, apart from STEP
and TAP. Holding a button opens a short-lived view or a second function; letting go ends it.

Covers the stock unit, from the owner's manual, the service notes and the key handling in the v4.0 program. v1.0 handles
the keys the same way, apart from START in MIDI sync (H11) and the factory reload (M3). **No unit was examined**: what
the LEDs show is read from the code, and most of it was also checked by running the two program images off line in a
simple model of the CPU board [tagged code, like the reading]. All modes are covered. The sound knobs, TOTAL ACCENT and
VOLUME don't change the state and are left out. The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

In this page `hold X` is pressing X and keeping it down, `release X` is letting go, and `X+Y` is holding X and pressing
Y. STEP 1–16 are the sixteen main keys. After `SHIFT+…`, **keep SHIFT down** until the last key of the sequence.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | START | starts from the beginning. Nothing while running, nor while SHIFT, SCALE, INSTRUMENT SELECT, SHUFFLE/FLAM or LAST STEP is held | `FA` | documented; code (when it is ignored) |
| C2 | STOP/CONT | stops; stopped, carries on from there. The same five buttons block it | `FC` stops, `FB` continues | documented; code (the blocking) |
| C3 | START/STOP pedal | starts from the beginning, or stops; it never continues | `FA`, `FC` | documented; code (no continue) |
| C4 | TRACK 1–4 | Track Play; with SHIFT, Track Write | `F3 00`–`F3 03` for Bank I, `F3 04`–`F3 07` for Bank II: Track Play only | documented |
| C5 | PATTERN 1–3 | Pattern Play; with SHIFT, Pattern Write. The number is the pattern group | none | documented |
| C6 | TEMPO / STEP | held: shows the tempo. With SHIFT: step write | none | documented |
| C7 | BACK / TAP | one measure back. With SHIFT: tap write | none | documented |
| C8 | FWD / BANK I | one measure on. With SHIFT: Bank I | none | documented |
| C9 | AVAILABLE MEAS / BANK II | held: how many measures are free. With SHIFT: Bank II | none | documented |
| C10 | CYCLE/GUIDE / LAST MEAS | cycle on and off, or the guide click in tap write: one setting, one LED. With SHIFT: the last measure of the track | none | documented; code (one setting) |
| C11 | TAPE SYNC / TEMPO MODE | tape sync on and off. With SHIFT: the sync mode, INT → MIDI → DIN → INT | none | documented |
| C12 | ENTER / CARTRIDGE / TOTAL ACCENT | confirms; stores a measure; turns the cartridge on and off; stands for TOTAL ACCENT in Pattern Write | none | documented; code (off again) |
| C13 | EXT INST | with SHIFT only: writes external instruments instead of the 909's own | none | documented |
| C14 | STEP 1–16 | play voices, choose patterns or write steps, by mode (C20). With SHIFT: 1–9 and 0 (key 10), COPY, INS, DEL, SAVE, VERIFY, LOAD (11–16) | notes 35–51 play the voices; they don't write | documented; code (not written) |
| C15 | SCALE | while writing: steps to a beat. **Also sets the last step to 16 (12 for triplets) and the shuffle to none** | none | documented; code (the shuffle) |
| C16 | LAST STEP, SHUFFLE/FLAM | while writing, held with a STEP key: the length; shuffle (1–7) and flam spacing (9–16). In Track Play: the MIDI channels | none | documented |
| C17 | INSTRUMENT SELECT | step write, running: held with a STEP key, or two for flam or open hi-hat: what the keys write | none | documented |
| C18 | CLEAR | held with a STEP key: erases a pattern (stopped) or an instrument (tap write, running). Step write: M36 | none | documented |
| C19 | TEMPO knob | tempo, 37–290. No effect after TEMPO+TRACK (M16) until the knob is freed, nor in MIDI, DIN or tape sync | `F8` clock, in MIDI sync | documented; code |

### What each button does in each mode

"—" = nothing. START, STOP/CONT and TEMPO (held) work in all of them. With the cartridge on (`stopped.cartridge`) the
Track Play column applies, except that the mode buttons, SHIFT+COPY and the tape functions do nothing [code].

**Step write, tap write and Pattern Play, once running, don't look at SHIFT when a STEP key is pressed**: SHIFT+number, COPY,
INS, DEL, SAVE, VERIFY and LOAD act as the bare STEP key, which in step and tap write changes the pattern [code].

| ID | Button | Track Play, stopped | Track Write, stopped and running | Pattern Play, stopped | Pattern Write, stopped | Step write, running | Tap write, running | Track or Pattern Play, running | Tag |
|---|---|---|---|---|---|---|---|---|---|
| C20 | STEP 1–16 | play the voices | choose the pattern | choose the pattern | choose the pattern | write steps | play and write voices | Track: play the voices. Pattern: choose the next pattern | documented; code |
| C21 | two STEP keys at once | open hi-hat (13 and 14) | a run of patterns | a run of patterns | a run of patterns | — (with INSTRUMENT SELECT: flam) | flam, open hi-hat | Pattern: a run of patterns | documented; code (flam by tapping) |
| C22 | TRACK 1–4 | choose the track | → Track Play; running: — | → Track Play | → Track Play | — | — | — | documented (stopped); code (the rest) |
| C23 | PATTERN 1–3 | → Pattern Play | choose the group | choose the group | → Pattern Play | — | — | Pattern: the next group. Track: — | documented; code (—, and leaving Pattern Write) |
| C24 | BACK, FWD | move | move | — | — | — | — | — | documented (Track Write); code |
| C25 | AVAILABLE MEAS | — | free measures | — | — | — | — | — | documented (Track Write); code (—) |
| C26 | CYCLE/GUIDE | cycle | — | — | guide | — | guide | Track: cycle. Pattern: — | documented; code (—) |
| C27 | TAPE SYNC | on, off | — | on, off | — | — | — | — | documented (Track Play); code (the rest) |
| C28 | ENTER | cartridge on, off | stores the pattern in the measure | — | with STEP keys held: chain | with INSTRUMENT SELECT: total accent | **writes total accent** on the step playing, or external accent with EXT INST lit | — | documented; code (tap write, —) |
| C29 | LAST STEP | transmit channel | — | — | — | length | **the STEP key writes a voice** (H14) | — | documented; code (—; documented and code disagree on tap write) |
| C30 | SHUFFLE/FLAM | receive channel | — | — | — | shuffle, flam | **the STEP key writes a voice** (H14) | — | documented; code (—) |
| C31 | SCALE | — | — | — | — | scale | scale | — | documented; code (—) |
| C32 | CLEAR | — | — | — | with STEP: erases the pattern | erases the chosen instrument as it passes | with STEP: erases that instrument | — | documented; code (step write, —) |
| C33 | SHIFT+TRACK | → Track Write | another track; running: — | → Track Write | → Track Write | — | — | — | documented (Track Play); code |
| C34 | SHIFT+PATTERN | → Pattern Write | — | → Pattern Write | another group | — | — | — | documented (stopped, mode not named); code |
| C35 | SHIFT+STEP, SHIFT+TAP | → Pattern Write | — | → Pattern Write | change over | change over | change over | — | documented (Pattern Write, stopped); code (the rest) |
| C36 | SHIFT+BANK I or II | changes bank | — | — | only inside a pattern copy | — | — | — | documented; code (—) |
| C37 | SHIFT+LAST MEAS, SHIFT+number | finds a measure | finds a measure | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C38 | SHIFT+COPY | to or from the cartridge | measures; running: — | — | a pattern | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C39 | SHIFT+INS, SHIFT+DEL | — | insert, delete | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C40 | SHIFT+SAVE, VERIFY, LOAD | tape, with the cartridge off | — | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented (tape); code (where) |
| C41 | SHIFT+TEMPO MODE | sync mode | sync mode; running: — | sync mode | sync mode | — | — | — | documented (stopped); code |
| C42 | SHIFT+EXT INST | — | — | — | on, off | — | — | — | documented; code (—) |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_track_play: power on
    off --> version_check: TRACK 1 held
    stopped_track_play --> stopped_track_write: SHIFT+TRACK
    stopped_track_play --> stopped_pattern_play: PATTERN
    stopped_track_play --> stopped_step_write: SHIFT+PATTERN
    stopped_track_play --> stopped_cartridge: ENTER
    stopped_track_play --> shift_tape_save: SHIFT+SAVE
    shift_tape_save --> tape_save: ENTER
    stopped_track_write --> stopped_track_play: TRACK
    stopped_pattern_play --> stopped_step_write: SHIFT+PATTERN
    stopped_pattern_play --> stopped_track_play: TRACK
    stopped_step_write --> stopped_pattern_play: PATTERN
    stopped_step_write --> stopped_tap_write: SHIFT+TAP
    stopped_step_write --> stopped_track_play: TRACK
    stopped_track_play --> running_track_play: START
    stopped_track_write --> running_track_write: START
    stopped_pattern_play --> running_pattern_play: START
    stopped_step_write --> running_step_write: START
    stopped_tap_write --> running_tap_write: START
    running_step_write --> running_tap_write: SHIFT+TAP
```

STOP/CONT leads from every `running` state back to the `stopped` state of the same name.

## States

How to read the LEDs:

- **TRACK and PATTERN buttons** tell the modes apart: a steady light is Play, a blinking one is Write. In the two Track
  modes both a TRACK and a PATTERN LED are lit; in the two Pattern modes only a PATTERN LED is, and the display is
  blank [code; documented (the blinking group in Pattern Write)].
- **STEP 1–16**, except in step write running: the pattern now selected blinks; the others of a chain or a run are
  steady. While running, a light also moves along the keys [code; documented (the moving light)].
- The SCALE LEDs show the scale of the selected pattern. The BANK LED is steady [code].
- Blinking follows the tempo, once a beat. **With MIDI, DIN or tape sync chosen and no clock coming in, nothing
  blinks**, so Play and Write look alike [code; inferred (the look)].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.track-play` | TRACK and PATTERN LED steady; the display shows the measure: `1`, or `0` for an empty track. After power-on: Bank I, track 1, sync INT | (home) | the track, bank and measure; cycle; tape sync; the sync mode; the MIDI channels | documented; code (the LEDs) |
| S2 | `stopped.cartridge` | as `stopped.track-play`, with the ENTER LED lit: the tracks now play **from the cartridge**. **The other modes can't be reached from here**: ENTER first | ENTER | as `stopped.track-play`. A tempo is stored in the cartridge | documented; code |
| S3 | `stopped.track-write` | TRACK LED **blinking**, PATTERN LED steady; the display shows the measure | SHIFT+TRACK | the pattern in each measure; insert, delete, copy | documented; code (the LEDs) |
| S4 | `stopped.pattern-play` | PATTERN LED steady, TRACK and STEP/TAP LEDs dark; display blank | PATTERN | the pattern, a run of patterns; tape sync | documented; code (the LEDs) |
| S5 | `stopped.step-write` | PATTERN LED **blinking**, STEP LED lit; display blank | SHIFT+PATTERN | the pattern; chains; EXT INST; guide; clearing and copying patterns | documented; code (the LEDs) |
| S6 | `stopped.tap-write` | as `stopped.step-write`, with the TAP LED in place of STEP | SHIFT+TAP | the same | documented; code (the LEDs) |
| S7 | `running.track-play` | as stopped, with the moving light; the measure counts up | START | cycle. Nothing is stored | documented; code |
| S8 | `running.cartridge` | as `running.track-play`, with the ENTER LED lit | ENTER, START | cycle. Pulling the cartridge out stops it and goes back to `stopped.track-play` | documented; code |
| S9 | `running.track-write` | TRACK LED blinking, the moving light. The chosen pattern repeats: **the measure number stands still** until ENTER, FWD or BACK | SHIFT+TRACK, START | as `stopped.track-write`, without copy | documented; code |
| S10 | `running.pattern-play` | PATTERN LED steady, the moving light. A newly chosen pattern is steady until it takes over at the next measure, then blinks | PATTERN, START | the next pattern, group or run | documented; code (the LEDs) |
| S11 | `running.step-write` | the steps of the chosen instrument: bright = accent, dim = normal; the moving light. Steps past the last one are dark. **Flam steps are dark** unless flam is chosen; with flam chosen only they are lit. Nothing shows which instrument is chosen: hold INSTRUMENT SELECT | SHIFT+PATTERN, START | steps; scale, last step, shuffle, flam; the instrument (bass drum on entering the mode) | documented; code (flam, dark steps, the first instrument) |
| S12 | `running.tap-write` | TAP LED lit; the moving light and the pattern's key, not its steps | SHIFT+TAP, START | voices as you play them; total accent; scale; guide | documented; code (the LEDs, total accent) |
| S13 | `hold.tempo` | the tempo; a single `0` in the **middle** = MIDI sync, on the **left** = DIN sync | hold TEMPO | Track Play, sync INT: ENTER stores the tempo with the track (M14) | documented; code (in every mode) |
| S14 | `hold.receive-channel` | MIDI receive channel 1–16, or `0` for omni | hold SHUFFLE/FLAM | STEP 1–16 sets the channel and turns omni off | documented; code |
| S15 | `hold.transmit-channel` | MIDI transmit channel 1–16 | hold LAST STEP | STEP 1–16 sets the channel and sends omni off and poly on | documented; code |
| S16 | `hold.available` | the number of free measures in the bank | SHIFT+TRACK, hold AVAILABLE MEAS |  | documented; code |
| S17 | `hold.instrument` | the keys of the chosen instrument. Bass to high tom and closed hi-hat: the accent key bright and the normal one dim in the code; the manual says the accent key is the dimmer. Both bright = flam, or open hi-hat. ENTER lit = total accent | SHIFT+PATTERN, START, hold INSTRUMENT SELECT | what STEP 1–16 write | documented; code (documented and code disagree on the dim key) |
| S18 | `hold.shuffle-flam` | two keys lit: shuffle (1–7) and flam spacing (9–16) | SHIFT+PATTERN, START, hold SHUFFLE/FLAM | shuffle, flam spacing; key 8 does nothing | documented; code (key 8) |
| S19 | `shift.number` | the number typed, last three digits | SHIFT+number | the measure to go to | documented; code |
| S20 | `shift.last-measure` | the number of the last measure | SHIFT+LAST MEAS |  | documented; code |
| S21 | `shift.copy-measures` | the number typed; at first the display is unchanged | SHIFT+TRACK, SHIFT+COPY | first measure, ENTER, last measure, ENTER | documented; code |
| S22 | `shift.copy-pattern` | at first the destination, blinking; then the **source** you choose: its key steady, its PATTERN LED blinking, its BANK LED | SHIFT+PATTERN, SHIFT+COPY | source bank, group and pattern | documented; code |
| S23 | `shift.tape-save` | key 14 (SAVE) the only STEP key lit; display blank until a file number is typed | SHIFT+SAVE | file number 0–999 | documented; code |
| S24 | `shift.tape-verify` | key 15 (VERIFY) the only STEP key lit; the display shows the last file number saved or loaded | SHIFT+VERIFY | file number | documented; code |
| S25 | `shift.tape-load` | key 16 (LOAD) the only STEP key lit; display blank until a file number is typed | SHIFT+LOAD | file number; none = the first file found | documented; code |
| S26 | `shift.cartridge` | key 11 (COPY) the only STEP key lit | SHIFT+COPY | SAVE or LOAD | code; documented (the keys) |
| S27 | `shift.cartridge-save` | key 11 lit, key 14 blinking, both BANK LEDs dark. Once a bank is chosen: its LED and ENTER | SHIFT+COPY, SAVE | the cartridge bank | code; documented (the keys) |
| S28 | `shift.cartridge-load` | key 11 lit, key 16 blinking, then as `shift.cartridge-save` | SHIFT+COPY, LOAD | the cartridge bank | code; documented (the keys) |
| S29 | `tape.save` | no LED lit but the SCALE LEDs: the bottom two = pilot tone (about 6 s), the bottom and the third = data (about 13 s); then the file number for 0.6 s | SHIFT+SAVE, ENTER |  | documented; code |
| S30 | `tape.verify` | SCALE LEDs only: the bottom one = waiting, bottom two = pilot found, bottom and third = reading | SHIFT+VERIFY, ENTER |  | documented; code |
| S31 | `tape.load` | as `tape.verify` | SHIFT+LOAD, ENTER |  | documented; code |
| S32 | `version-check` | one key blinks, once a beat, while TRACK 1 is held: 1 = v1.0, 4 = v4.0; the service notes give key 2 for Ver. 2 | power-on: TRACK 1 |  | documented (key 2, the blinking); code |

## Moves

`stopped.*` covers the six stopped states and `running.*` the six running ones. "Remote" messages are for the sync mode
INT unless a row says otherwise.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: nothing held | `stopped.track-play` | Bank I, track 1, INT, channels 10 (omni) and 11, cartridge off. None of these are remembered | none | documented; code |
| M2 | `off` | power-on: TRACK 1 | `version-check` |  | none | documented; code |
| M3 | `off` | power-on: TRACK 1+PATTERN 1 | `stopped.track-play` | no other button of that row down. **v1.0 replaces Bank I with the factory patterns; v4.0 does nothing** | none | documented; code |
| M4 | `version-check` | release TRACK 1 | `stopped.track-play` |  | none | code |
| M5 | `stopped.track-play`, `stopped.cartridge` | TRACK | same | chooses the track and goes to measure 1 | `F3 00` (track 1 of Bank I; C4) | documented |
| M6 | `stopped.track-write`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | TRACK | `stopped.track-play` |  | `F3 00` (track 1 of Bank I; C4) | documented; code (from Track Write and Pattern Write) |
| M7 | `stopped.track-play`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | SHIFT+TRACK | `stopped.track-write` | at measure 1 | none | documented (Track Play); code |
| M8 | `stopped.track-play`, `stopped.step-write`, `stopped.tap-write` | PATTERN | `stopped.pattern-play` | not from Track Write, where it chooses the group | none | documented; code |
| M9 | `stopped.track-play`, `stopped.pattern-play` | SHIFT+PATTERN | `stopped.step-write` | the step or tap write last used: step after power-on, otherwise it may be `stopped.tap-write` | none | documented; code (last used) |
| M10 | `stopped.track-play`, `stopped.pattern-play`, `stopped.tap-write` | SHIFT+STEP | `stopped.step-write` | keeps the pattern group | none | documented (Pattern Write); code |
| M11 | `stopped.track-play`, `stopped.pattern-play`, `stopped.step-write` | SHIFT+TAP | `stopped.tap-write` | keeps the pattern group | none | documented (Pattern Write); code |
| M12 | `stopped.track-play` | ENTER | `stopped.cartridge` | a cartridge is plugged in, TEMPO is not held. Goes to measure 1, and may correct the cartridge's track ends (H7) | none | documented; code |
| M13 | `stopped.cartridge` | ENTER | `stopped.track-play` | the same; so does pulling the cartridge out | none | code; documented (in the service notes' fault guide) |
| M14 | `stopped.track-play`, `stopped.cartridge` | TEMPO+ENTER | same | stores the tempo with the track, at once. INT only, with TAPE SYNC off: with it on, nothing is stored and ENTER turns the cartridge on or off | none | documented; code (INT only, tape sync) |
| M15 | `stopped.track-play`, `stopped.cartridge` | SHIFT+BANK I | same | the same track number, measure 1; BANK II likewise | `F3 00` (with its track 1; `F3 04` for Bank II) | documented; code |
| M16 | `stopped.track-play`, `stopped.cartridge` | TEMPO+TRACK | same | chooses the track and recalls its tempo; the knob then does nothing (T15). A track with none stored gives 37 | none | documented; code (37) |
| M16a | `stopped.track-write`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | TEMPO+TRACK | `stopped.track-play` | as M16 | none | code |
| M17 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | FWD | same | one measure on. It stops at the last; in Track Write only ENTER goes on to the empty measure after it. BACK: one back, as far as 1 | none | documented; code (the ends) |
| M18 | `stopped.*` | START | `running.=` | from Track Play, not on an empty track. From measure 1 in Track Play, from the start of the pattern elsewhere. With MIDI, DIN or tape sync: H11 | `FA` | documented; code |
| M19 | `stopped.*` | STOP/CONT | `running.=` | carries on where it stopped, or from the measure you went to | `FB` | documented; code |
| M20 | `running.*` | STOP/CONT | `stopped.=` | at once. Also turns tape sync off | `FC` | documented; code |
| M21 | `running.track-play`, `running.cartridge` | the track ends | `stopped.=` | cycle off, INT. In MIDI or DIN sync it goes quiet and ignores the panel until the external stop, or STOP/CONT | none | documented; code (MIDI and DIN) |
| M22 | `running.step-write` | SHIFT+TAP | `running.tap-write` | keeps running | none | code |
| M23 | `running.tap-write` | SHIFT+STEP | `running.step-write` | keeps running | none | code |
| M24 | `stopped.*`, `running.*` | hold TEMPO | `hold.tempo` | not while tape sync is on | none | documented; code |
| M25 | `hold.tempo` | release TEMPO | back |  | none | documented; code |
| M26 | `stopped.track-play`, `stopped.cartridge` | hold SHUFFLE/FLAM | `hold.receive-channel` |  | none | documented |
| M27 | `running.step-write` | hold SHUFFLE/FLAM | `hold.shuffle-flam` |  | none | documented |
| M28 | `hold.receive-channel`, `hold.shuffle-flam` | release SHUFFLE/FLAM | back |  | none | documented; code |
| M29 | `stopped.track-play`, `stopped.cartridge` | hold LAST STEP | `hold.transmit-channel` |  | none | documented |
| M30 | `hold.transmit-channel` | release LAST STEP | back |  | none | documented; code |
| M31 | `stopped.track-write`, `running.track-write` | hold AVAILABLE MEAS | `hold.available` |  | none | documented; code (running) |
| M32 | `hold.available` | release AVAILABLE MEAS | back |  | none | documented; code |
| M33 | `running.step-write` | hold INSTRUMENT SELECT | `hold.instrument` |  | none | documented |
| M34 | `hold.instrument` | release INSTRUMENT SELECT | back |  | none | documented; code |
| M35 | `stopped.step-write`, `stopped.tap-write` | CLEAR+STEP 1–16 | same | **erases** that pattern at once, whichever key goes down first. With two STEP keys held it erases nothing | none | documented; code (the order) |
| M36 | `running.step-write` | hold CLEAR | same | **erases** the chosen instrument from each step the light passes. With a normal/accent voice chosen it leaves flams, with flam chosen the rest | none | code |
| M37 | `running.tap-write` | CLEAR+STEP 1–16 | same | **erases** that voice from each step the light passes, while both are held; CLEAR+ENTER does it to total accent | none | documented; code (total accent) |
| M38 | `stopped.step-write`, `stopped.tap-write` | STEP 1–16+ENTER | same | two keys held: chains them and all between. One key held: takes it out of its chain | none | documented |
| M39 | `stopped.track-write`, `running.track-write` | ENTER | same | **stores the chosen pattern in the measure shown**, over what was there, and moves on; a chain or run fills several measures. `0` while ENTER is held: no room | none | documented; code |
| M40 | `stopped.track-write`, `running.track-write` | SHIFT+INS, ENTER | same | inserts the chosen pattern, chain or run before the measure shown. `0` = no room | none | documented; code |
| M41 | `stopped.track-write`, `running.track-write` | SHIFT+DEL, ENTER | same | **deletes** the measure shown; with a number, or LAST MEAS, before ENTER: up to and including that one | none | documented; code |
| M42 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | SHIFT+number | `shift.number` | 0 is key 10 | none | documented; code (running) |
| M42a | `stopped.track-play`, `stopped.cartridge` | SHIFT+number, ENTER | same | goes to that measure | song position `F2`, two data bytes, low first; INT or not | documented; code |
| M43 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | SHIFT+LAST MEAS | `shift.last-measure` |  | none | documented; code (Track Play, running) |
| M44 | `shift.number`, `shift.last-measure` | ENTER | back | at that measure, or at the last if there are fewer. Then STOP/CONT, **not START**, plays from it | none | documented; code (the limit) |
| M45 | `stopped.track-write` | SHIFT+COPY | `shift.copy-measures` | the copy goes in before the measure shown | none | documented; code |
| M46 | `shift.copy-measures` | ENTER, ENTER | `stopped.track-write` | a number before each ENTER; none before the second = one measure. `000` until SHIFT is released: refused, as into the middle of itself | none | documented; code |
| M47 | `stopped.step-write`, `stopped.tap-write` | SHIFT+COPY | `shift.copy-pattern` | choose the **destination** first | none | documented |
| M48 | `shift.copy-pattern` | ENTER | back | **overwrites the destination** at once | none | documented; code |
| M49 | `stopped.track-play` | SHIFT+SAVE | `shift.tape-save` | refused while the cartridge is on; the same for VERIFY and LOAD | none | documented; code (the refusal) |
| M50 | `stopped.track-play` | SHIFT+VERIFY | `shift.tape-verify` |  | none | documented |
| M51 | `stopped.track-play` | SHIFT+LOAD | `shift.tape-load` |  | none | documented |
| M52 | `shift.tape-save` | ENTER | `tape.save` | saves the current bank only | none | documented |
| M53 | `shift.tape-verify` | ENTER | `tape.verify` | changes nothing in memory | none | documented; code |
| M54 | `shift.tape-load` | ENTER | `tape.load` | replaces the current bank (H3) | none | documented |
| M55 | `tape.*` | STEP 1 | `stopped.track-play` | cancels; **looks just like a successful end**. So do STEP 9 while the bottom two SCALE LEDs are lit, and **SHIFT** while the bottom and third are | none | documented (STEP 1); code (the look, the other keys) |
| M56 | `tape.*` | finished | `stopped.track-play` | by itself, at measure 1 | none | documented; code |
| M57 | `stopped.track-play` | SHIFT+COPY | `shift.cartridge` | a cartridge is plugged in and **ENTER is not lit** | none | documented (the service notes; the owner's manual says to light ENTER first); code |
| M58 | `shift.cartridge` | SAVE | `shift.cartridge-save` |  | none | documented |
| M59 | `shift.cartridge` | LOAD | `shift.cartridge-load` |  | none | documented |
| M60 | `shift.cartridge-save`, `shift.cartridge-load` | BANK I | same | chooses the **cartridge's** bank, or BANK II; needed before ENTER. The 909's own bank is the one that was current | none | documented; code |
| M61 | `shift.cartridge-save` | ENTER | `stopped.track-play` | overwrites that cartridge bank and compares it. `000` for 0.6 s = not the same; try the protect switch | none | documented; code (the compare) |
| M62 | `shift.cartridge-load` | ENTER | `stopped.track-play` | overwrites the 909's current bank | none | documented; code |
| M63 | `shift.*` | release SHIFT | back | cancels: whatever was typed is dropped | none | code |
| M64 | `stopped.*` | SHIFT+TEMPO MODE | same | INT → MIDI → DIN → INT. While SHIFT is held the display shows the new one, as in `hold.tempo`. Turns tape sync off on leaving INT | none | documented; code |
| M65 | `stopped.track-play`, `stopped.cartridge`, `stopped.pattern-play` | TAPE SYNC | same | on or off; its LED shows it. INT only | none | documented; code (Pattern Play) |
| M66 | `stopped.track-play`, `stopped.cartridge`, `running.track-play`, `running.cartridge`, `stopped.step-write`, `stopped.tap-write`, `running.tap-write` | CYCLE/GUIDE | same | cycle in Track Play, guide click in tap write; the setting stays on from one mode to the other | none | documented; code |
| M67 | `stopped.step-write`, `stopped.tap-write` | SHIFT+EXT INST | same | on or off; its LED shows it. Off again on leaving Pattern Write | none | documented; code (off again) |
| M68 | `running.step-write` | SCALE | same | next scale; also resets the last step and the shuffle (C15) | none | documented; code |
| M69 | `running.tap-write` | SCALE | same | the same | none | documented; code |
| M70 | `running.step-write` | LAST STEP+STEP 1–16 | same | sets the length. Steps beyond it are kept, but not played or shown. Not in tap write: H14 | none | documented; code (kept) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a track | `stopped.track-play` | SHIFT+BANK I or II, TRACK 1–4, START. CYCLE/GUIDE to repeat it | documented |
| T2 | Start a track at measure 25 | `shift.number` | SHIFT still down: 2, 5, ENTER; release SHIFT; STOP/CONT | documented |
| T3 | Play a pattern, or several in a row | `stopped.pattern-play` | PATTERN 1–3, then one STEP key, or the first and last together; START | documented |
| T4 | Write a pattern step by step | `stopped.step-write` | CLEAR+STEP to empty it, START, SCALE and LAST STEP+STEP, then INSTRUMENT SELECT+STEP and press steps. Bass drum, snare, toms and closed hi-hat: once = normal, twice = accent, three times = off. The other voices, total accent and flam: once = on, twice = off | documented |
| T5 | Write flam | `running.step-write` | INSTRUMENT SELECT with both keys of the drum, press steps, SHUFFLE/FLAM+STEP 9–16 for the spacing | documented |
| T6 | Write total accent | `running.step-write` | INSTRUMENT SELECT+ENTER, press steps. In tap write, ENTER on the beat does it too (external accent if EXT INST is lit): the manual says it can't be written there | documented; code (documented and code disagree on tap write) |
| T7 | Play a pattern in by hand | `stopped.tap-write` | CLEAR+STEP, START, CYCLE/GUIDE for a click, tap; CLEAR+STEP while running to remove a voice | documented |
| T8 | Write for an external instrument | `stopped.step-write` | SHIFT+EXT INST until its LED is lit, START, INSTRUMENT SELECT+STEP 1–16 (notes 36–51), press steps. No flam | documented |
| T9 | Use Pattern Write in the other bank | `stopped.track-play` | SHIFT+BANK II, then SHIFT+PATTERN: the bank can't be changed from the Pattern modes | documented; code |
| T10 | Copy a pattern | `shift.copy-pattern` | before SHIFT+COPY, choose the destination. Then BANK, PATTERN and STEP of the source, ENTER. **Copies only the 909's own voices, or only the external ones if EXT INST is lit**, with scale, length, shuffle and flam | documented; code (which voices) |
| T11 | Write a track from nothing | `stopped.track-write` | SHIFT+DEL, LAST MEAS, ENTER; release SHIFT; START; choose a pattern, ENTER, for each measure; STOP/CONT | documented |
| T12 | Change a measure | `running.track-write` | FWD or SHIFT+number, ENTER to reach it, choose the pattern, ENTER | documented |
| T13 | Copy measures | `shift.copy-measures` | before SHIFT+COPY, go to the measure to insert before. Then first measure, ENTER, last measure, ENTER | documented |
| T14 | Save a bank to the cartridge | `shift.cartridge-save` | before it, SHIFT+BANK for the 909's bank, and the protect switch at OFF. Then BANK I or II for the cartridge's, ENTER | documented |
| T15 | Get the TEMPO knob back after a recalled tempo | `hold.tempo` | keep TEMPO down and turn the knob through its range: it catches when it passes the recalled tempo. Or press TRACK alone. The manual says this erases the stored tempo; in the code it stays | documented; code (documented and code disagree on the erasing) |
| T16 | Follow a MIDI or DIN clock | `stopped.track-play` | SHIFT+TEMPO MODE until the display shows `0` in the middle (MIDI) or on the left (DIN) | documented |
| T17 | Follow a sync track on tape | `stopped.track-play` | sync mode INT, TAPE SYNC, start the tape, START **while the steady pilot tone is playing**. STOP/CONT leaves tape sync | documented |
| T18 | Go back to omni | `off` | no button does it: switch off and on, or send control change 125, value 0, on the receive channel | code; documented (omni at power-on) |

## Take care

Patterns and tracks are changed in battery-backed memory **as you make the edit**: there is no save step and no undo
[code; documented (the backup)].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M3 | on v1.0, wipes Bank I, patterns and tracks, and puts in the factory patterns. On v4.0 nothing happens | documented; code |
| H2 | M35, M36, M37, M48 | erase or overwrite patterns at once. M35 erases only the 909's own voices and resets scale, length, shuffle and flam; with EXT INST lit it erases only the external ones and leaves those settings | code; documented (the external side) |
| H3 | `tape.load`, M54 | replaces the whole current bank, **byte by byte as it reads**: cancelling (M55: **a touch of SHIFT is enough while the data is read**), or a reading error, leaves a mix of old and new. Verify a tape before you need it | documented (the replacing); code |
| H4 | M62 | replaces the whole current bank from the cartridge, without comparing it afterwards | documented; code |
| H5 | M61 | replaces a whole bank of the cartridge | documented; code |
| H6 | M39, M41 | ENTER in Track Write replaces the measure shown, even if you only meant to move on: use FWD for that. DEL takes one measure if no number is typed | documented; code |
| H7 | Turning the cartridge on, changing its track or bank, and storing a tempo while it is on | all write to **the cartridge** unless its protect switch is on. Turning it on corrects track ends that are out of range, so a blank, damaged or TR-707 cartridge is altered. Its patterns can't be edited in place | code; documented (the switch, on the cartridge's sheet) |
| H8 | Switching off in Track Write | part of the track area is out of place while a track is edited. Press a TRACK button first. If you didn't, the program tries to finish the edit at the next power-on | code |
| H9 | Units with the first ROM (no version on its label) | editing tracks 1–3 while track 4 is empty, then choosing a later track for writing, can lose patterns. Roland's cure is to store a measure in track 4 of both banks: SHIFT+TRACK 4, ENTER, TRACK 4, SHIFT+BANK II, SHIFT+TRACK 4, ENTER | documented |
| H10 | The cartridge slot | put a cartridge in or take it out, and switch the power, only with its protect switch at ON | documented (the cartridge's sheet) |
| H11 | Starting with MIDI or DIN sync on | the manual says only the external unit can start and stop. In the code the panel still works, but **between START and the first clock it is dead**, except STOP/CONT. MIDI, v4.0: START waits in silence for a MIDI Start or Continue, then clocks. DIN, and MIDI on v1.0: it starts as soon as clocks come | documented; code (documented and code disagree) |
| H12 | STEP 1 during a SysEx dump | breaks the transfer off and restarts the program. A bank being received stays half replaced | code |
| H13 | SHIFT with a STEP key while step write or tap write runs | SHIFT is ignored and the STEP key writes: no SAVE, COPY or DEL happens, and the pattern changes | code |
| H14 | LAST STEP or SHUFFLE/FLAM with a STEP key while tap write runs | the STEP key writes a voice. The manual says the last step can be set here; in the code only in step write | documented; code (documented and code disagree) |

## Remote navigation

**Partly: the transport and Track Play, nothing else.** No message presses a button or reads the display or the LEDs
[code; see [midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md#standing-goals)].

- **Getting home:** send `FC` to stop, then `F3 00` to `F3 07`. From any stopped mode this goes to Track Play, bank and
  track included; while running it is ignored [documented; code]. With SHIFT held it goes to Track Write instead [code].
- **Reaching the other modes** takes a hand on the panel. A controller can then start, stop and continue whichever mode
  the unit was left in, with `FA`, `FC` and `FB` [code].
- **Finding a measure:** song position (`F2`, two data bytes, low first), only in Track Play and stopped [documented;
  code]. A position inside a measure is kept, to the 16th. Past the end of the track it goes to the last measure with cycle
  off, and `FB` is then refused, though `FA` still works; with cycle on it wraps round the track [code].
- **Knowing where it is:** MIDI OUT gives hints. The unit sends song select when Track Play is entered from the panel or
  its track or bank changes (but not by SHIFT+BANK until a TRACK button has been pressed, after power-on or a received `F3`), song
  position when a measure is chosen by number, and Start, Continue and Stop unless it is
  in MIDI sync [code]. It also passes on what it receives, so a message coming back may be your own [code]. A refused
  dump request also tells something: `F0 41 51 F7` is answered with `F0 41 70 F7` unless the unit is in Track Play and
  stopped, and otherwise **starts a bank dump** [documented; code].
- **v1.0 only:** System Reset, byte FF, restarts the unit in its power-on state; v4.0 ignores it [code].
- **When lost at the panel:** STOP/CONT; if only SCALE LEDs are lit, STEP 1, unless a tape is loading (H3); release everything;
  ENTER if its LED is lit; TRACK 1.

There is nothing a script can walk into and not leave: it reaches only Track Play and the transport. Two waits look like one:
after `FA` in MIDI sync on v4.0 the unit is silent until clocks come, and after a track ends in MIDI or DIN sync it needs `FC`
or STOP/CONT [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. What most needs it: the bright and dim keys of S17, START in MIDI sync (H11), total accent in tap write (T6) a half-finished tape load (H3), and the extra keys that cancel a tape operation (M55), which rest on how the key rows are wired |
| Q2 | The first ROM and Ver. 2: no image of either is known, so only their documented behaviour is given |
