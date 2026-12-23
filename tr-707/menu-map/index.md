# Roland TR-707 and TR-727: menu map

There are no menus. The unit is always in one of five modes: **TRACK PLAY, TRACK WRITE, PATTERN PLAY, STEP WRITE, TAP
WRITE**, named on the LCD. Four habits explain most surprises:

- **Modes are changed while stopped.** Running, only STEP WRITE and TAP WRITE swap with each other; TRACK and PATTERN
  do nothing.
- **The same buttons mean different things by mode**, and again while running. [Buttons by mode](#buttons-by-mode)
  has both tables.
- **Function pages last only while SHIFT is held.** Let go before ENTER and nothing happens.
- **Sync, MIDI, cartridge and tape are reached only from TRACK PLAY, stopped.**

This one map covers both models. The TR-727's version 1.0 program has the same panel code; it differs in voice
names ([Voices](#voices)), the demo, the factory MIDI notes and the voice behind the trigger socket.

No unit was examined: everything is from the owner's manuals, the service notes and an off-line read of the program
([which build](https://wiki.jamtronix.com/tr-707/index.md)). Where those disagree, both are given. The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

Labels with an outlined background are the functions you get while holding SHIFT. The map uses the label for the
function: `SHIFT+COPY` is SHIFT held, then main key 11.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Main keys 1–16 | pads, pattern numbers, steps or voices, by mode. With SHIFT: 1–9 and 10 (= 0) are digits, 11 COPY, 12 INSERT, 13 DELETE, 14 SAVE, 15 VERIFY, 16 LOAD | pads only: notes, in TRACK PLAY ([note map](https://wiki.jamtronix.com/tr-707/midi-documented/index.md)) | documented; code |
| C2 | TRACK | TRACK PLAY. With SHIFT: TRACK WRITE | none | documented; code |
| C3 | PATTERN | PATTERN PLAY. With SHIFT: STEP WRITE, or swaps STEP and TAP WRITE | none | documented; code |
| C4 | PATTERN GROUP A–D | the group of 16 patterns. With SHIFT: TRACK NUMBER I–IV | track only: `F3 00` to `F3 03`, TRACK PLAY stopped | documented; code |
| C5 | START | starts from the beginning. Ignored while running | `FA`, in MIDI sync only | documented; code |
| C6 | STOP/CONT | stops; when stopped, goes on from where it stopped | `FC` and `FB`, in MIDI sync only | documented; code |
| C7 | ENTER (ACCENT) | ends an entry; writes a bar in TRACK WRITE; the accent in the write modes and on pads. With SHIFT: CARTRIDGE, next memory bank | none | documented; code |
| C8 | SHIFT | hold for the outlined functions. Does nothing while running, except in STEP WRITE and TAP WRITE | none | documented; code |
| C9 | CLEAR | hold with a key to erase: a pattern, a voice or a track | none | documented; code |
| C10 | SCALE (BACK) | write modes: steps per beat, four choices. Track modes: one bar back | none | documented; code |
| C11 | LAST STEP (FWD) | write modes: hold with a key for the pattern's length. Track modes: one bar on | none | documented; code |
| C12 | INSTRUMENT/GUIDE (LAST MEAS) | write modes: hold with a key to choose the voice; in TAP WRITE, running, the guide sound on and off. Track modes: the last bar | none | documented; code |
| C13 | SHUFFLE/FLAM | hold with a key for shuffle, flam interval, or a flam on a pad. With SHIFT: MIDI CH | none | documented; code |
| C14 | TEMPO/MEAS | track modes: digits show the tempo or the bar. With SHIFT: SYNC MODE | none | documented; code |
| C15 | TEMPO knob, ACCENT slider, level sliders, VOLUME | sound and speed; no effect on the state | none | documented |
| C16 | START/STOP pedal socket (rear) | stopped: starts from the beginning. Running: stops. It never continues | none | documented; code |
| C17 | Cartridge slot | an M-64C adds banks 2 and 3 | none | documented |

### The LCD

| ID | Indicator | Meaning | Tag |
|---|---|---|---|
| D1 | Grid, 10 rows × 16 steps | the selected pattern. Most rows hold two voices: a steady dot is one, a flashing dot the other ([Voices](#voices)). On the ACCENT row steady is strong, flashing is weak. A flam is steady | documented; code |
| D2 | Three digits with MEASURE | the bar number; blank in TRACK PLAY if the track is empty (TRACK WRITE shows 1) | documented; code |
| D3 | Three digits with TEMPO | beats per minute, or the clock source: `S-d` DIN, `S-t` tape, `S-n` MIDI | documented; code |
| D4 | Mode words | TRACK PLAY, TRACK WRITE, PATTERN PLAY, STEP WRITE or TAP WRITE | documented; code |
| D5 | TRACK I–IV | the selected track. Lit in all modes, the pattern modes too | documented; code |
| D6 | Triangle beside a row | STEP WRITE only: the voice the step keys write. Flashing = normal, steady = flam | documented; code |
| D7 | `---` | entry refused; release SHIFT | documented; code |

The track modes start on MEASURE. The pattern modes always show TEMPO, and TEMPO/MEAS does nothing there. [code]

### The LEDs

| ID | LED | Meaning | Tag |
|---|---|---|---|
| L1 | Main keys, not writing steps | the selected pattern blinks with the tempo clock; the rest of a block or chain is steady. With an outside clock that has stopped, the blink should stop too | documented; code; inferred (the stopped blink) |
| L2 | Main keys, STEP WRITE running | the written steps of the chosen voice; accents too | documented; code |
| L3 | Main keys, running | a light walks along the steps. It **inverts** the LED it passes, so a lit one goes dark for a moment | documented (the light); code |
| L4 | Main keys, SHUFFLE/FLAM held in STEP WRITE | the settings: shuffle on 1–5, flam interval on 9–13 | documented; code |
| L5 | PATTERN GROUP | the group of the selected pattern | documented; code |
| L6 | Scale | the scale of the pattern shown, in every mode | documented; code |
| L7 | CARTRIDGE | dark = bank 1 (internal), red = bank 2, green = bank 3 | documented; code |
| L8 | All dark | tape working, key assignment open, or a [bulk dump](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md) under way or stuck | documented (tape, key assignment); code |

### Voices

| ID | LCD row | Keys | TR-707: steady, flashing | TR-727: steady, flashing | Tag |
|---|---|---|---|---|---|
| V1 | 1 | 16, 15 | ride, crash cymbal | star chime, quijada | documented; code |
| V2 | 2 | 12 or 13, 14 | closed, open hi-hat | short, long whistle | documented; code |
| V3 | 3 | 10, 11 | hand clap, tambourine | cabasa, maracas | documented; code |
| V4 | 4 | 8, 9 | rim shot, cowbell | hi, low agogo | documented; code |
| V5 | 5 | 7 | hi tom | low timbale | documented; code |
| V6 | 6 | 6 | mid tom | hi timbale | documented; code |
| V7 | 7 | 5 | low tom | low conga | documented; code |
| V8 | 8 | 3, 4 | snare 1, 2 | mute, open hi conga | documented; code |
| V9 | 9 | 1, 2 | bass drum 1, 2 | hi, low bongo | documented; code |
| V10 | 10 | ENTER | accent | accent | documented; code |

Two voices of one row can't share a step. Flams are for keys 3–7.

## Overview

```mermaid
stateDiagram-v2
    off --> track_play_stopped: power on
    track_play_stopped --> track_play_running: START
    track_play_stopped --> sync: SHIFT+SYNC MODE
    track_play_stopped --> midi: SHIFT+MIDI CH
    track_play_stopped --> cartridge: SHIFT+COPY
    track_play_stopped --> tape: SHIFT+SAVE, VERIFY, LOAD
    track_play_stopped --> track_write: SHIFT+TRACK
    track_play_stopped --> pattern_play: PATTERN
    track_play_stopped --> step_write: SHIFT+PATTERN
    step_write --> tap_write: SHIFT+PATTERN
    off --> test: CLEAR+INSTRUMENT held
```

When stopped, TRACK leads back to TRACK PLAY from every mode.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `track-play.stopped` | TRACK PLAY, the track number, the bar number with MEASURE. After power-on: track I, bar 1, bank 1 | (home) | the track, the bar, the memory bank; pads can be played | documented; code (power-on) |
| S2 | `track-play.running` | the bar number counts; the light walks; the LEDs show the pattern of each bar | START | nothing. Pads can be played on top | documented; code |
| S3 | `track-play.bar-number` | the digits you type, with MEASURE | SHIFT+digit | the bar to go to | documented; code |
| S4 | `sync.din` | TRACK PLAY, `S-d` with TEMPO | SHIFT+SYNC MODE | clock, start and stop come from DIN SYNC | documented; code |
| S5 | `sync.tape` | `S-t` with TEMPO | SHIFT+SYNC MODE x2 | clock from the tape socket | documented; code |
| S6 | `sync.midi` | `S-n` with TEMPO | SHIFT+SYNC MODE x3 | clock, start and stop come from MIDI | documented; code |
| S7 | `midi.settings` | left digit `n`, then the channel. **A bar above the `n` = OMNI on** | SHIFT+MIDI CH | channel (main key 1–16); OMNI (ENTER); **without any display**: send notes instead of sounding (INSTRUMENT), note table A or B for sending (LAST STEP) | documented; code |
| S8 | `midi.key-assign` | main key and group LEDs all dark; the LCD still shows `n` and the channel | SHIFT+MIDI CH, SHIFT+MIDI CH | which received notes play which voice | documented; code (the LCD) |
| S9 | `cartridge.copy` | `-` and the selected bank, which is the **destination**; with a source chosen, source-destination, as `1-2` | SHIFT+COPY | the source bank (main key 1–3) | documented; code |
| S10 | `tape.save` | left digit `S`, then the file number if you type one | SHIFT+SAVE | file number 1–99, or none | documented; code |
| S11 | `tape.verify` | left digit like a `U`, then the file number | SHIFT+VERIFY | file number, or none = the first found | documented; code |
| S12 | `tape.load` | left digit `L`, then the file number | SHIFT+LOAD | file number, or none = the first found | documented; code |
| S13 | `tape.working` | all LEDs dark; dots run along the fifth row. Reading: `P` = passing another file, `F` = found, `Err` = error | SHIFT+SAVE, ENTER | nothing; the panel and MIDI are dead but for main key 1 | documented; code |
| S14 | `track-write.stopped` | TRACK WRITE, the track, the bar number | SHIFT+TRACK | the pattern for each bar | documented; code |
| S15 | `track-write.running` | the selected pattern loops; **the bar number doesn't move** until ENTER | SHIFT+TRACK, START | as stopped | documented; code |
| S16 | `track-write.bar-number` | the digits you type | SHIFT+TRACK, SHIFT+digit | the bar to go to | documented; code |
| S17 | `track-write.copy` | the current bar, then the bars you type. COPY pressed again, SHIFT still held: the **number of free bars** in memory | SHIFT+TRACK, SHIFT+COPY | first bar, ENTER, last bar; LAST MEAS can stand for a number | documented; code (when the free bars show) |
| S18 | `track-write.insert` | no change | SHIFT+TRACK, SHIFT+INSERT | nothing; it inserts the selected pattern or chain | documented; code (no change) |
| S19 | `track-write.delete` | the bar number, then what you type | SHIFT+TRACK, SHIFT+DELETE | the last bar to delete, or LAST MEAS; none = this bar only | documented; code |
| S20 | `pattern-play.stopped` | PATTERN PLAY, the tempo, the pattern on the grid | PATTERN | the pattern, or a block (two keys together) | documented; code |
| S21 | `pattern-play.running` | the light walks; the pattern loops | PATTERN, START | the next pattern or block; it takes over when the present one ends | documented; code |
| S22 | `step-write.stopped` | STEP WRITE, the triangle flashing at the chosen voice, the selected **pattern** on the key LEDs | SHIFT+PATTERN | which pattern; erase and chain; scale, length, shuffle, flam, voice. **No steps** | documented; code |
| S23 | `step-write.running` | STEP WRITE, the **steps** of the chosen voice on the key LEDs, the light walking over them | SHIFT+PATTERN, START | steps 1–16 of the chosen voice; voice, scale, length, shuffle, flam | documented; code |
| S24 | `step-write.copy` | the pattern to copy from: the grid and LEDs follow your choice | SHIFT+PATTERN, SHIFT+COPY | the source (group and main key) | documented; code |
| S25 | `tap-write.stopped` | TAP WRITE, no triangle, the selected pattern on the key LEDs | SHIFT+PATTERN, SHIFT+PATTERN | as `step-write.stopped` | documented; code |
| S26 | `tap-write.running` | TAP WRITE, the light walking; what you tap appears on the grid | SHIFT+PATTERN, SHIFT+PATTERN, START | hits, accents and flams in time; scale and length | documented; code |
| S27 | `tap-write.copy` | as `step-write.copy` | SHIFT+PATTERN, SHIFT+PATTERN, SHIFT+COPY | the source | documented; code |
| S28 | `test.leds` | one LED after another, round and round | power-on: CLEAR+INSTRUMENT | nothing | documented; code |
| S29 | `test.all-on` | all LEDs and the whole LCD lit | power-on: CLEAR+INSTRUMENT, ENTER | nothing | documented; code |
| S30 | `test.keys` | a dot for each button held, on LCD rows 8 and 9; the digits read the ACCENT slider as 1–16 | power-on: CLEAR+INSTRUMENT, ENTER, ENTER | nothing | documented; code |
| S31 | `cartridge-boot` | unknown: the unit runs whatever the cartridge holds | power-on: CLEAR+INSTRUMENT | unknown | code |

**Where am I?** The mode word and whether the light walks settle most cases. Two things don't show:

- The clock source is kept through every mode change and shows only on the TEMPO display. If START does nothing, press
  TRACK, then TEMPO/MEAS: `S-d` or `S-n` means the unit is waiting for another machine. Only switching off or SHIFT+SYNC
  MODE ends it (tape sync also ends with STOP, at the end of the track and when the cartridge is pulled). [code]
- Sending notes instead of sounding has no indicator: silent playing in TRACK PLAY may be that. It is off again after
  switching on. [code]

## Moves

`SHIFT+digit` means main keys 1–10 while SHIFT stays down. On every page opened with SHIFT, hold it until ENTER. With
an outside clock selected, a move to `track-play.stopped` ends in the matching `sync` state, and the digits may show the
bar instead of `S-d`, `S-t` or `S-n` until you press TEMPO/MEAS.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `track-play.stopped` | always track I, bar 1, bank 1, internal clock | none | documented; code |
| M2 | `off` | power-on: TRACK+TRACK NUMBER I | `track-play.stopped` | **erases everything** and restores the demo (H1) | none | documented; code |
| M3 | `off` | power-on: CLEAR+INSTRUMENT | `test.leds` | no cartridge in the slot | none | documented; code |
| M4 | `off` | power-on: CLEAR+INSTRUMENT | `cartridge-boot` | with a cartridge in the slot (H2) | none | code (`$C0AB`) |
| M5 | `test.leds` | ENTER | `test.all-on` | | none | documented; code |
| M6 | `test.all-on` | ENTER | `test.keys` | | none | documented; code |
| M7 | `test.*`, `cartridge-boot` | power-off | `off` | the test has no other way out | none | documented; code; inferred (from `cartridge-boot`) |
| M8 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped` | TRACK | `track-play.stopped` | at bar 1 | none | documented; code (`$C64A`) |
| M9 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped`, `sync.*` | SHIFT+TRACK | `track-write.stopped` | at bar 1 | none | documented; code |
| M10 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped`, `sync.*` | PATTERN | `pattern-play.stopped` | | none | documented; code |
| M11 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `tap-write.stopped`, `sync.*` | SHIFT+PATTERN | `step-write.stopped` | always STEP WRITE first. Coming from a track mode, **you now edit the pattern of the current bar** (H9) | none | documented; code |
| M12 | `step-write.stopped` | SHIFT+PATTERN | `tap-write.stopped` | | none | documented; code |
| M13 | `step-write.running` | SHIFT+PATTERN | `tap-write.running` | keeps running | none | documented; code |
| M14 | `tap-write.running` | SHIFT+PATTERN | `step-write.running` | keeps running | none | documented; code |
| M15 | `track-play.stopped` | START | `track-play.running` | from bar 1; nothing if the track is empty | none | documented; code |
| M16 | `track-play.stopped` | STOP/CONT | `track-play.running` | from the bar shown | none | documented; code |
| M17 | `track-play.running` | STOP/CONT | `track-play.stopped` | internal clock or tape sync; tape sync ends with it | none | documented; code |
| M18 | `track-play.running` | end of track | `track-play.stopped` | it stops by itself, back at bar 1 | none | documented; code |
| M19 | `track-write.stopped` | START | `track-write.running` | STOP/CONT goes on from where it stopped | none | documented; code |
| M20 | `track-write.running` | STOP/CONT | `track-write.stopped` | | none | documented; code |
| M21 | `pattern-play.stopped` | START | `pattern-play.running` | as M19 | none | documented; code |
| M22 | `pattern-play.running` | STOP/CONT | `pattern-play.stopped` | | none | documented; code |
| M23 | `step-write.stopped` | START | `step-write.running` | as M19 | none | documented; code |
| M24 | `step-write.running` | STOP/CONT | `step-write.stopped` | | none | documented; code |
| M25 | `tap-write.stopped` | START | `tap-write.running` | as M19 | none | documented; code |
| M26 | `tap-write.running` | STOP/CONT | `tap-write.stopped` | | none | documented; code |
| M27 | `track-play.stopped` | SHIFT+SYNC MODE | `sync.din` | | none | documented; code |
| M28 | `sync.din` | SHIFT+SYNC MODE | `sync.tape` | | none | documented; code |
| M29 | `sync.tape` | SHIFT+SYNC MODE | `sync.midi` | | none | documented; code |
| M30 | `sync.midi` | SHIFT+SYNC MODE | `track-play.stopped` | internal clock; the digits show the tempo | none | documented; code |
| M31 | `sync.midi` | MIDI start | `track-play.running` | MIDI sync starts the other modes too. The panel's START, STOP/CONT and the pedal are ignored | `FA`; with no clock it starts but doesn't move | documented; code (`$EC54-$EC5E`) |
| M32 | `sync.din` | DIN start | `track-play.running` | the start line goes high; panel and pedal are ignored | none | documented; code (`$EC54-$EC5E`) |
| M33 | `sync.tape` | START | `track-play.running` | press it before the pilot tone changes | none | documented; code |
| M34 | `track-play.stopped`, `sync.*` | SHIFT+digit | `track-play.bar-number` | | none | documented; code |
| M35 | `track-play.bar-number` | ENTER | `track-play.stopped` | at that bar; a number past the end gives the last bar | none; but see N3 | documented; code |
| M36 | `track-play.bar-number` | release SHIFT | `track-play.stopped` | cancelled, the old bar | none | code |
| M37 | `track-play.stopped`, `sync.*` | SHIFT+MIDI CH | `midi.settings` | | none | documented; code |
| M38 | `midi.settings` | release SHIFT | `track-play.stopped` | changes are kept at once | none | code |
| M39 | `midi.settings` | SHIFT+MIDI CH | `midi.key-assign` | the second press; SHIFT may then be released | none | documented; code |
| M40 | `midi.key-assign` | ENTER | `track-play.stopped` | the only way out | none | documented; code |
| M41 | `midi.key-assign` | CLEAR | same | empties the whole note map (H8) | none | documented; code |
| M42 | `midi.key-assign` | INSTRUMENT | same | puts the factory note map back | none | documented; code |
| M43 | `track-play.stopped`, `sync.*` | SHIFT+COPY | `cartridge.copy` | | none | documented; code |
| M44 | `cartridge.copy` | ENTER | `track-play.stopped` | **overwrites the whole destination bank** (H3). Refused (`---`) with no cartridge, no source, or source = destination | none | documented; code |
| M45 | `cartridge.copy` | release SHIFT | `track-play.stopped` | nothing copied | none | code |
| M46 | `track-play.stopped`, `sync.*` | SHIFT+CARTRIDGE | same | bank 1, 2, 3, 1; nothing without a cartridge. Needs care (H10) | none | documented; code |
| M47 | `track-play.stopped` | SHIFT+SAVE | `tape.save` | internal clock only | none | documented; code (`$D108`) |
| M48 | `track-play.stopped` | SHIFT+VERIFY | `tape.verify` | internal clock only | none | documented; code (`$D108`) |
| M49 | `track-play.stopped` | SHIFT+LOAD | `tape.load` | internal clock only | none | documented; code (`$D108`) |
| M50 | `tape.save`, `tape.verify` | ENTER | `tape.working` | | none | documented; code |
| M51 | `tape.load` | ENTER | `tape.working` | **overwrites the internal memory** as it reads (H4) | none | documented; code |
| M52 | `tape.save`, `tape.verify`, `tape.load` | release SHIFT | `track-play.stopped` | cancelled | none | code |
| M53 | `tape.working` | main key 1 | `track-play.stopped` | also happens by itself at the end. After `Err` it goes on listening until you press this | none | documented; code |
| M54 | `track-write.stopped` | SHIFT+digit | `track-write.bar-number` | | none | documented; code |
| M55 | `track-write.bar-number` | ENTER | `track-write.stopped` | at that bar | none | documented; code |
| M56 | `track-write.bar-number`, `track-write.copy`, `track-write.insert`, `track-write.delete` | release SHIFT | `track-write.stopped` | cancelled | none | code |
| M57 | `track-write.stopped` | SHIFT+COPY | `track-write.copy` | | none | documented; code |
| M58 | `track-write.copy` | ENTER | `track-write.stopped` | the second ENTER copies; later bars move up. Refused (`---`) if memory is too small if the current bar is the first of the range or lies inside it, if a bar number is past the end of the track, or if the last comes before the first. It copies within the selected track only: choosing another track for the source, as the manual allows, has no effect in the code | none | documented; code |
| M59 | `track-write.stopped` | SHIFT+INSERT | `track-write.insert` | | none | documented; code |
| M60 | `track-write.insert` | ENTER | `track-write.stopped` | later bars move up. With all 998 bars used nothing happens, and no `---` shows | none | documented; code |
| M61 | `track-write.stopped` | SHIFT+DELETE | `track-write.delete` | | none | documented; code |
| M62 | `track-write.delete` | ENTER | `track-write.stopped` | removes the bars (H6) | none | documented; code |
| M63 | `track-write.stopped`, `track-write.running` | ENTER | same | **replaces the bar shown** with the selected pattern or chain and goes to the next (H6). With all 998 bars used it can't add one at the end, and shows nothing | none | documented; code |
| M64 | `track-write.stopped` | CLEAR+TRACK NUMBER | same | **erases that track** and selects it (H5). Without SHIFT | none | documented; code |
| M65 | `track-play.stopped`, `track-write.stopped`, `sync.*` | SHIFT+TRACK NUMBER | same | selects track I–IV, bar 1 | `F3 00` to `F3 03`, TRACK PLAY only | documented; code |
| M66 | `step-write.stopped` | SHIFT+COPY | `step-write.copy` | choose the destination pattern first | none | documented; code |
| M67 | `tap-write.stopped` | SHIFT+COPY | `tap-write.copy` | choose the destination pattern first | none | documented; code |
| M68 | `step-write.copy` | ENTER | `step-write.stopped` | **replaces** the destination pattern (H7) | none | documented; code |
| M69 | `tap-write.copy` | ENTER | `tap-write.stopped` | **replaces** the destination pattern (H7) | none | documented; code |
| M70 | `step-write.copy` | release SHIFT | `step-write.stopped` | nothing copied, but the **source** pattern stays selected | none | code |
| M71 | `tap-write.copy` | release SHIFT | `tap-write.stopped` | as M70 | none | code |
| M72 | `step-write.stopped`, `tap-write.stopped` | CLEAR+main key | same | **erases that pattern** (H5) | none | documented; code |
| M73 | `tap-write.running` | CLEAR+main key | same | erases that voice, and the other one of its row, at the steps that pass while held. CLEAR+ENTER erases accents in the same way | none | documented; code |
| M74 | `track-play.running` | MIDI stop | `track-play.stopped` | only in MIDI sync, which stays on (`sync.midi`); STOP/CONT on the panel is ignored | `FC` | documented; code |
| M75 | `track-play.running` | DIN stop | `track-play.stopped` | only in DIN sync, which stays on (`sync.din`): the start line goes low | none | documented; code |

### Buttons by mode

"—" = nothing happens. Stopped, with START and STOP/CONT as in Moves:

| ID | Button, stopped | TRACK PLAY | TRACK WRITE | PATTERN PLAY | STEP WRITE, TAP WRITE | Tag |
|---|---|---|---|---|---|---|
| B1 | Main key | plays the voice; hold ENTER for accent, SHUFFLE/FLAM for flam | selects the pattern; two together: a block | selects the pattern; two together: a block | selects the pattern | documented; code |
| B2 | PATTERN GROUP | — | selects the group | selects the group | selects the group | documented; code |
| B3 | ENTER | — | writes the bar, goes to the next | — | hold two keys + ENTER: chain; hold one + ENTER: takes it out of its chain | documented; code |
| B4 | CLEAR | — | + TRACK NUMBER: erases the track | — | + main key: erases the pattern | documented; code |
| B5 | SCALE (BACK) | a bar back; BACK held first, then FWD: fast back | the same | — | next scale | documented; code |
| B6 | LAST STEP (FWD) | a bar on; FWD held first, then BACK: fast forward | the same | — | + main key: length | documented; code |
| B7 | INSTRUMENT (LAST MEAS) | shows the last bar's number while held | goes to the bar **after** the last | — | + main key or ENTER: the voice to write; the same key again (3–7): flam | documented; code (what differs between the track modes) |
| B8 | SHUFFLE/FLAM | with a main key only: flam | — | — | + 1–5: shuffle; + 9–13: flam interval | documented (STEP WRITE); code (TAP WRITE) |
| B9 | TEMPO/MEAS | tempo or bar | tempo or bar | — | — | documented; code |
| B10 | SHIFT+digit | bar number | bar number | — | — | documented; code |
| B11 | SHIFT+COPY | copies a cartridge bank | copies bars | — | copies a pattern | documented; code |
| B12 | SHIFT+INSERT, DELETE | — | inserts, deletes bars | — | — | documented; code |
| B13 | SHIFT+SAVE, VERIFY, LOAD | tape | — | — | — | code; documented (the functions) |
| B14 | SHIFT+TRACK NUMBER | selects the track | selects the track | — | — | documented; code |
| B15 | SHIFT+SYNC MODE, MIDI CH, CARTRIDGE | clock, MIDI, bank | — | — | — | documented, with contradictions (below); code |
| B16 | SHIFT+INSTRUMENT | — | — | — | swaps which voice of row 8 takes the flam; nothing shows it | documented; code |

B7 needs the digits to be on MEASURE; on TEMPO it does nothing [code].

Running:

| ID | Button, running | TRACK PLAY | TRACK WRITE | PATTERN PLAY | STEP WRITE | TAP WRITE | Tag |
|---|---|---|---|---|---|---|---|
| B17 | Main key | plays the voice | next pattern, from the next bar | next pattern, when this one ends | **step on or off**; on the accent: weak, strong, off | records the voice | documented; code |
| B18 | ENTER | accent for a pad | writes the bar, goes to the next | — | with INSTRUMENT: chooses the accent. **Alone: writes into the next pattern (H14)** | records an accent; again: strong, weak | documented; code |
| B19 | PATTERN GROUP | — | next group | next group | — | — | documented; code |
| B20 | INSTRUMENT | — | — | — | + main key: the voice; again (3–7): flam | alone: guide sound on or off | documented; code |
| B21 | CLEAR + main key or ENTER | — | — | — | — | erases the voice, or the accents, as they pass | documented; code |
| B22 | SCALE; LAST STEP + key | — | — | — | scale; length. Not LAST STEP + ENTER (H14) | scale; length | documented; code |
| B23 | SHUFFLE/FLAM + key | flam on a pad | — | — | 1–5 shuffle, 9–13 flam interval | flam on keys 3–7 | documented; code |
| B24 | TEMPO/MEAS | tempo or bar | tempo or bar | — | — | — | documented; code |
| B25 | SHIFT + anything | — | — | — | PATTERN: TAP WRITE; INSTRUMENT: as B16 | PATTERN: STEP WRITE; INSTRUMENT: as B16 | documented; code |
| B26 | TRACK, PATTERN, START | — | — | — | — | — | code |

In the write modes the pattern can't be changed while running: stop first [code].

### Where the manual and the code disagree

| ID | Point | Manual | Code | Tag |
|---|---|---|---|---|
| A1 | OMNI: how it shows | a bar above the `n` while it is on | the same, so there is **no disagreement about the display** | documented; code |
| A2 | OMNI and key assignment: where | both: TRACK WRITE on p.43 and p.45, TRACK PLAY on p.44, in the operation table (p.53) and in the display figures | only TRACK PLAY, stopped | documented; code (`$D210-$D2FE`) |
| A3 | Clock source: where | TRACK PLAY (p.38), TRACK WRITE (the operation table at the end) | only TRACK PLAY, stopped | documented; code |
| A4 | Insert and copy: where the new bars go | the text says after the chosen bar; its worked examples put them in front of it | **in front of** the chosen bar | documented; code |
| A5 | Guide sound in TAP WRITE | heard as soon as you press START | off after switching on, until INSTRUMENT is pressed while running | documented; code |
| A6 | Setting the length | the operation table starts the rhythm first | works stopped too | documented; code |
| A7 | Shuffle | makes the bounce louder | changes only the timing ([file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md)) | documented; code |
| A8 | Giving a voice a note that another voice has | the other voice loses it and the new one gets it | the first send only frees the note, the second assigns it | documented; code (`$D2B6-$D2EA`) |
| A9 | Copying bars from another track | allowed (p.28) | copies only within the selected track | documented; code |
| A10 | STOP after editing bars in TRACK WRITE | reads as if it finishes the job (p.22) | the bars are only put back in order when you leave the mode (H11) | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a track | `track-play.stopped` | SHIFT+TRACK NUMBER, START | documented |
| T2 | Play from a bar | `track-play.bar-number` | type the number, ENTER, then STOP/CONT (START would go to bar 1) | documented |
| T3 | Write a pattern by steps | `step-write.stopped` | choose the group and pattern, CLEAR+that key to erase it, START, INSTRUMENT+voice, press steps | documented |
| T4 | Write by tapping | `tap-write.stopped` | choose the pattern, START, tap; INSTRUMENT for the guide sound | documented; code |
| T5 | Correct a hit | `step-write.running` | INSTRUMENT+voice, press the step | documented |
| T6 | Set length or scale | `step-write.stopped` | LAST STEP+key, or SCALE until the right LED lights | documented; code |
| T7 | Write a flam | `step-write.running` | INSTRUMENT held, voice key twice (triangle steady), then the steps; SHUFFLE/FLAM+10–13 for the interval, 9 = off | documented |
| T8 | Chain patterns for a longer bar | `step-write.stopped` | hold the first and last key, ENTER. They must be neighbours in one group | documented |
| T9 | Copy a pattern | `step-write.stopped` | choose the **destination**, hold SHIFT: COPY, source group and key, ENTER | documented |
| T10 | Write a track | `track-write.stopped` | SHIFT+TRACK NUMBER, CLEAR+that track, then pattern and ENTER for each bar | documented |
| T11 | Add to the end of a track | `track-write.stopped` | LAST MEAS, pattern, ENTER | documented |
| T12 | Delete bars | `track-write.stopped` | go to the first bar, hold SHIFT: DELETE, the last bar's number or LAST MEAS, ENTER | documented |
| T13 | Set the MIDI channel or OMNI | `midi.settings` | main key = channel; ENTER = OMNI on or off; release SHIFT | documented; code |
| T14 | Change which note plays a voice | `midi.key-assign` | hold the voice's main key and send the note; ENTER to leave. A note already in use is only freed the first time: send it again | documented; code (the second send) |
| T15 | Save to a cartridge | `track-play.stopped` | SHIFT+CARTRIDGE to bank 2 or 3 (red or green), protect switch off, hold SHIFT: COPY, 1, ENTER, protect switch on | documented |
| T16 | Load from a cartridge | `track-play.stopped` | at bank 1 (LED dark) hold SHIFT: COPY, 2 or 3, ENTER. Overwrites bank 1 | documented |
| T17 | Save to tape | `tape.save` | file number if wanted; start the recorder; ENTER; then check with `tape.verify` | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M2 | erases **all patterns and tracks**, then puts the demo back. The MIDI channel, OMNI and the note map stay | documented (the restore); code |
| H2 | `cartridge-boot` | undocumented. The unit runs the cartridge's memory as a program: with patterns in it, anything can happen. Take the cartridge out before using the test mode | code (`$C0AB`); inferred (the result) |
| H3 | M44 | replaces all patterns and tracks of the destination, the bank **selected now**. At bank 1 that is the internal memory. The unit can't tell whether the cartridge is write-protected | documented; code |
| H4 | M51 | the internal memory is overwritten while the tape plays, whatever bank is selected. A load stopped or failed half-way leaves a mixture; after a failure it goes back to listening and takes the next file. Nothing checks the memory until the next power-on | documented (loading replaces); code; inferred (the mixture) |
| H5 | M64, M72 | erased at once, with no question. M72 also resets length, scale, shuffle, flam and the chain link | documented; code |
| H6 | M62, M63 | the old bars are gone. Pressing ENTER in TRACK WRITE to "confirm" anything overwrites a bar | documented; code |
| H7 | M68, M69 | the destination pattern is replaced | documented; code |
| H8 | M41 | no received note plays anything until notes are assigned again or INSTRUMENT restores the factory map | documented; code |
| H9 | Going from TRACK PLAY to STEP WRITE | the pattern being edited is the one the current bar uses, after power-on the first of track I. Choose your own pattern before pressing steps or CLEAR | code |
| H10 | M46 | bank 2 and 3 are not copies: writing there changes the cartridge. Choosing a bank whose track data is damaged empties **its tracks** and sets the MIDI channel, OMNI and note map back to factory | documented (used in place); code (`$D916`); inferred (the MIDI reset) |
| H11 | Switching off in TRACK WRITE | **track data is lost**: the bars are kept moved about in memory until you leave the mode, and STOP doesn't put them back. Press TRACK first | documented; code |
| H12 | Pulling the cartridge | **in TRACK WRITE with bank 2 or 3 selected it overwrites the internal memory**, from the end of the current track upward, and the display stays on TRACK WRITE. In TRACK PLAY the unit stops and returns to bank 1 with nothing changed. The manual wants it inserted only in TRACK PLAY, stopped, protect switch on | documented (the manual's rule); code; inferred (the result: the program run on an emulator) |
| H13 | Bulk dump over MIDI | a lone handshake message can freeze the panel, LEDs dark, until more data comes or the power is cycled ([midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md)) | code |
| H14 | ENTER in STEP WRITE, running | **pressed alone it writes a hit or accent on step 1 of the next pattern**, and nothing shows it. Hold INSTRUMENT first to choose the accent. LAST STEP + ENTER sets the length to 1 and changes the scale; in Ver.0 it can make the program run away | code; inferred (the result: the program run on an emulator) |
| H15 | Changing the batteries | do it **with the unit switched on**, about once a year, or the memory is lost; and don't switch on again straight after switching off | documented |

## Remote navigation

**No.** No message works SHIFT, the mode buttons or ENTER, and nothing reports the mode, the LCD or the LEDs [code].
What can be done from outside:

| ID | What | How | Limits | Tag |
|---|---|---|---|---|
| N1 | Start, continue, stop | `FA`, `FB`, `FC`, with `F8` clock | only after MIDI sync was chosen by hand; it is lost at power-off. Works in any mode | documented; code |
| N2 | Choose the track | `F3 00` to `F3 03` | TRACK PLAY, stopped | documented; code |
| N3 | Choose the bar | `F2`, 16 counts to a bar: `F2 00 00` = bar 1, `F2 10 00` = bar 2 | TRACK PLAY, stopped | documented; code |
| N4 | Play the pads | notes on the MIDI channel, factory 10 | TRACK PLAY only | documented; code |
| N5 | OMNI off, on | `B9 7C 00`, `B9 7D 00` (for channel 10) | the unit's own channel only, and only in TRACK PLAY; kept after power-off | documented; code |

After switching on, the unit is always in TRACK PLAY with track I, so N2–N4 work with no hand on the panel [code].
Details of the messages: [midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md), [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most useful to try: A4 (where inserted bars land), A5 (the guide sound), L1 (the blink without a clock) |
| Q2 | Version 0 of the TR-707 program answers the buttons in the same way, with two differences read in the code: choosing a pattern or group while stopped doesn't rewind the step position, and a step can run away (H14). Neither has been seen on a unit |
| Q3 | Whether an outside start while a SHIFT page is open disturbs the page, as the code suggests |
| Q4 | Whether the unit still plays what an interrupted tape load leaves behind (H4) |
| Q5 | What `cartridge-boot` does with an ordinary data cartridge |
