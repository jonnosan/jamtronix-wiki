# Alesis SR18: menu map

How to get to every screen of an SR18 running **V1.02**, and what each button does there. The pages, their order, the
dialogs and the key handling were read from the firmware and compared with Alesis' reference manual and quick start
guide; where those disagree, the row says so. All modes, menus and questions are covered. Almost nothing here has been
stepped through on a unit: the few rows tagged "measured" say what was seen.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route sr18 STATE` prints a
route.

## Panel

No control has a MIDI message: **on stock firmware there is no remote panel** (see [Remote navigation](#remote-navigation)). In this
page `hold X` is pressing X and keeping it down, and `release X` is letting go; `X+Y` is holding X and pressing Y.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATTERN/SONG | on a mode's main screen: changes between Pattern and Song mode. **From a menu it first goes to a main screen** (M27–M30) | none | documented (the first); code (the second) |
| C2 | PTN PLAY | Pattern Play mode. It opens the mode but doesn't close it: PATTERN/SONG does | none | documented (opening); code (leaving) |
| C3 | STEP EDIT | step edit of the pattern, or of the Song in Song mode; again to leave | none | documented; code |
| C4 | RECORD SETUP | opens and closes its menu; in Song mode, the Song name page instead | none | documented; code |
| C5 | DRUM SET, SYSTEM SETUP, EFFECTS | each opens and closes its menu, in every mode. A menu opens on **the page last used since power-on**. The manual offers EFFECTS in Pattern Mode only | none | code; documented (apart from EFFECTS elsewhere) |
| C6 | PAGE UP / PAGE DOWN | next / previous page, **stopping at both ends**. On a name page they move the letter cursor; in step edit, the step; while playing, see M44 and M74 | none | documented; code (the ends) |
| C7 | VALUE, INC / DEC | change the value shown; on the main screens, the pattern or Song | none | documented |
| C8 | Numbers 0–9 | enter a value; a number not finished within 2 s is dropped | none | documented |
| C9 | REC | **also the "yes" or ENTER button**. Its LED is lit while recording, and blinks while a question waits for it or in Practice mode | none | documented; code (Practice) |
| C10 | PLAY | starts, pauses, carries on. The code also blinks a PLAY light when Practice is about to turn into recording; only the XR20 has one (the SR18's only lights are REC and TEMPO) | none | documented; code (the light) |
| C11 | STOP | stops and goes back to the start. Pressed again at the start: MIDI panic | none | documented; code |
| C12 | A, B, FILL | choose the part. While playing, A or B is queued until it comes in (the code blinks a light there, which only the XR20 has); FILL comes in at once (M131) | none | documented; code (the light) |
| C13 | PRESET/USER | changes between preset and user patterns, or kits on any Drum Set or Effects page. The screen shows `USER` for user | none | documented; code (kits) |
| C13a | PRESET/USER on an empty user slot | a user pattern slot with no pattern, or with one that has no notes, shows and plays a factory pattern from the sound ROM instead: user 00 gives World 2 (109 BPM), user 01 Regaton2 (105 BPM); only those two were looked at | none | measured 28 Dec 2026 |
| C14 | ERASE | held: asks what to erase | none | documented |
| C15 | SAVE/COPY | held: asks where to save | none | documented |
| C16 | DRUMS, PERC, BASS | choose the layer that the pads play and that the menu pages edit. MUTE+layer mutes it. BASS held: transpose | none | documented |
| C17 | TAP TEMPO | tapped: sets the tempo. Held with VALUE, INC/DEC or a number: the same, **only on screens that show the tempo** (not in menus or pattern step edit) | none | documented; code (where it works) |
| C18 | PAD 1–12 | play; on a page with a pad number, also choose the pad; in Pattern Play, start patterns | none | documented |
| C19 | ROLL | held with a pad: a roll | none | documented |
| C20 | START/STOP footswitch | starts when stopped, stops when playing | none | documented; code |
| C21 | COUNT/A/B/FILL footswitch | FILL while playing, TAP TEMPO while stopped | none | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power-on
    off --> version: hold SYSTEM SETUP
    off --> restore: hold SAVE/COPY
    off --> reinit: hold SAVE/COPY and ERASE
    off --> download: hold REC
    version --> pattern: PATTERN/SONG
    reinit --> pattern: by itself
    pattern --> song: PATTERN/SONG
    song --> pattern: PATTERN/SONG
    pattern --> pattern_play: PTN PLAY
    song --> pattern_play: PTN PLAY
    pattern_play --> pattern: PATTERN/SONG
    pattern --> step_edit: STEP EDIT
    step_edit --> pattern: STEP EDIT
    pattern --> demo: PATTERN/SONG+PLAY
    demo --> pattern: STOP
    pattern --> record_setup: RECORD SETUP
    pattern --> drum_set: DRUM SET
    pattern --> effects: EFFECTS
    pattern --> system_setup: SYSTEM SETUP
    song --> song_setup: RECORD SETUP
    pattern --> save_pattern: hold SAVE/COPY
    pattern --> erase_pattern: hold ERASE
    song --> save_song: hold SAVE/COPY
```

Drum Set, Effects and System Setup open from every mode; Record Setup opens from all but Song mode.

## States

"You see" gives the two lines of text, with `#` for a value. The manuals add signs at the edges of the display:
`PATTERN`, `SONG`, `PATTERN PLAY`, `STEP EDIT`, `RECORD SETUP`, `DRUM SET` or `SYSTEM SETUP` for where you are, `USER`
for a user pattern, and bottom right the page number (in a menu) or the tempo (on a main screen) [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.stopped` | the pattern's name, or `EMPTY PATT`, or `NO NAME`; its number; the tempo | (home) | **at power-on always preset pattern 00, part A**, so press PRESET/USER before recording or erasing. Pattern 00–99, A, B, FILL, PRESET/USER, layer, tempo | code; documented |
| S2 | `pattern.playing` | `BEAT ###` / the pattern. With a pattern queued: `### NEXT` / `PATT##` | PLAY | the next pattern or part (queued); tempo | code; documented |
| S3 | `pattern.practice` | as stopped, with the metronome running and the **REC LED blinking**. The pads play but nothing is recorded | PRESET/USER, REC | | documented; code (the LED) |
| S4 | `pattern.recording` | as playing, with the REC LED lit | PRESET/USER, REC+PLAY | pads record; ROLL; quantize, swing and the rest from Record Setup | documented; code |
| S5 | `refused.record` | `CANT REC` / `PRESET` | REC | a preset pattern can't be recorded | code |
| S6 | `refused.erase` | `NO ERASE` / `PRESET` | hold ERASE | a preset pattern can't be erased | code |
| S7 | `transpose.octave` | `TRANSPOS` / `## OCT` | hold BASS | octave of the bass pads, −1 to +1 | code; documented |
| S8 | `transpose.pattern` | `PATTRANS` / `###` | hold BASS, PAGE UP | transpose the pattern's bass part, −12 to +12 semitones; stored with the pattern when saved | code; documented |
| S9 | `save-pattern.save` | `SAVE TO` / `PATT##` | hold SAVE/COPY | destination: a user pattern; it offers the **same number**, so a preset saved straight away overwrites the user pattern of that number. Saves all its parts | code; documented |
| S10 | `save-pattern.copy` | `COPY TO` / `PATT##` | hold SAVE/COPY, PAGE UP | destination pattern and its part (A, B, FILL). Copies the part shown only, **in working memory**: save the destination too (H5) | code; documented |
| S11 | `save-pattern.append` | `APPND TO` / `PATT##` | hold SAVE/COPY, PAGE UP x2 | destination pattern; it must have the same time signature; in working memory, as COPY TO | code; documented |
| S12 | `erase-pattern.main` | `PATTERN` / `ERASE?` | PRESET/USER, hold ERASE | | code; documented |
| S13 | `erase-pattern.fill` | `FILL` / `ERASE?` | PRESET/USER, FILL, hold ERASE | shown first if a Fill is selected; otherwise it follows `PATTERN ERASED` | code; documented (the second) |
| S14 | `erase-pattern.layer` | `DRUMS`, `PERC` or `BASS` / `ERASE?` | PRESET/USER, hold ERASE, DRUMS | the layer whose notes to erase in this part | code; documented |
| S15 | `step-edit` | `###/##` (beat / sub-beat) and the pad / `VOL #`, or a note name for the bass, or `EMPTY` | STEP EDIT | add a note with a pad; volume 1–8 | code; documented |
| S16 | `erase-step` | `ERASE` / `STEP?` | STEP EDIT, hold ERASE | one note (pattern) or one step (Song) | code; documented |
| S17 | `pattern-play.stopped` | `PATTERN` / `PLAY` | PTN PLAY | | code; documented |
| S18 | `pattern-play.playing` | the beat, or the next pattern as in S2. The code lights the pad that plays and blinks the queued one's: the XR20's pad lights, which the SR18 doesn't have | PTN PLAY, PAD | pad, A, B, FILL, PRESET/USER: what plays next | code; documented |
| S19 | `pattern-play.recording` | as playing, with the REC LED lit | PTN PLAY, PAD, REC | what you play goes into the current Song, which the manual says must be empty | documented; code |
| S86 | `pattern-play.armed` | `PATTERN` / `PLAY`, with the REC LED lit; nothing plays yet | PTN PLAY, REC+PLAY | the first pad starts the recording | code; documented |
| S20 | `pattern-play-assign` | `PAD## TO` / `PATT##` | PTN PLAY, PAGE UP | the pad; its pattern, A or B, PRESET/USER | code; documented |
| S21 | `save-setup` | `SAVE` / `SETUP?` | SYSTEM SETUP, hold SAVE/COPY | saves System Setup, Record Setup (pages 1–6) and the Pattern Play pads together | code; documented (System Setup) |
| S22 | `song.stopped` | the Song's name, or `EMPTY SONG`, or `NO NAME`; its number | PATTERN/SONG | Song 00–99; tempo | code; documented |
| S23 | `song.playing` | `###: ###` (step: beat) / `PATT##`; `NEXT ###` / `PATT##` when the next step is near or chosen | PATTERN/SONG, PLAY | FILL; tempo | code; documented |
| S24 | `song.step` | `STEP ##` / `PATT##`; `END` after the last step. **REC LED lit, though nothing is being recorded** | PATTERN/SONG, STEP EDIT | the step's pattern, A, B, FILL, PRESET/USER | code; documented (the LED too) |
| S25 | `song.recording` | as playing, with the REC LED lit | PATTERN/SONG, REC, PLAY | patterns chosen after the last step are added as steps; FILLs are recorded anywhere | documented; code |
| S26 | `save-song.save` | `SAVE TO` / `SONG##` | PATTERN/SONG, hold SAVE/COPY | destination Song | code; documented |
| S27 | `save-song.append` | `APPND TO` / `SONG##` | PATTERN/SONG, hold SAVE/COPY, PAGE UP | destination Song; 254 steps at most; in working memory, as COPY TO | code; documented |
| S28 | `erase-song` | `SONG` / `ERASE?` | PATTERN/SONG, hold ERASE | | code; documented |
| S29 | `insert-step` | `INSERT` / `PATT##` | PATTERN/SONG, STEP EDIT, hold SAVE/COPY | the pattern to insert before this step | code; documented |
| S30 | `fill-start` | `START AT` / `###/##` | PATTERN/SONG, STEP EDIT, hold FILL | where in the step the Fill starts: beats with the numbers, sub-beats with INC/DEC or VALUE | code; documented |
| S31 | `step-tempo` | `BEAT ###` / `###BPM` | PATTERN/SONG, STEP EDIT, TAP TEMPO+PAGE UP | a tempo change at a beat of the step | code; documented |
| S32 | `song-setup` | `########` / `NAME` | PATTERN/SONG, RECORD SETUP | the Song's name | code; documented |
| S33 | `demo` | `PLAYING` / `DEMO` | PATTERN/SONG+PLAY | | code; documented |
| S34 | `record-setup.quantize` | `QUANTIZE` / `SELECT` | RECORD SETUP | recording grid; also the step size in step edit | code; documented |
| S35 | `record-setup.gate` | `GATE` / `##` | RECORD SETUP, PAGE UP to page | length of recorded notes | code; documented |
| S36 | `record-setup.swing` | `SWING` / `SELECT` | RECORD SETUP, PAGE UP to page | OFF, 54, 58, 62 % | code; documented |
| S37 | `record-setup.click` | `CLICK` / `SELECT` | RECORD SETUP, PAGE UP to page | metronome OFF or one of six rhythms | code; documented |
| S38 | `record-setup.click-volume` | `CLICK` / `VOL ##` | RECORD SETUP, PAGE UP to page | metronome volume | code; documented |
| S39 | `record-setup.velocity` | `VELOCITY` / `######` | RECORD SETUP, PAGE UP to page | pad response: `SOFT`, `MEDIUM`, `LOUD`, `FIXED1`–`FIXED8` | code; documented |
| S40 | `record-setup.beats` | `BEAT` / `##` | RECORD SETUP, PAGE UP to page | this pattern's beats in a bar; REC to accept. A user pattern only, stopped | code; documented |
| S41 | `record-setup.note-value` | `NOTE VAL` / `##` | RECORD SETUP, PAGE UP to page | this pattern's beat: 4, 8 or 16; REC to accept. A user pattern only, stopped | code; documented |
| S42 | `record-setup.length` | `PATT LENGTH` / `###` | RECORD SETUP, PAGE UP to page | this pattern's length in **bars** (at most 128 beats in all); REC to accept. A user pattern only, stopped | code; documented |
| S43 | `record-setup.offset` | `###/384` / `OFFSET` | RECORD SETUP, PAGE UP to page | shift the pattern, or one pad's notes after pressing that pad; REC to do it. A user pattern only, stopped | code; documented |
| S44 | `record-setup.name` | `########` / `NAME` | RECORD SETUP, PAGE UP to page | this pattern's name. A user pattern only, stopped | code; documented |
| S45 | `drum-set.kit` | the kit's name / `DRM###`, or `BAS###` with BASS | DRUM SET | kit; PRESET/USER; with BASS, the bass program | code; documented |
| S46 | `drum-set.layer-volume` | `VOLUME` / `##` | DRUM SET, PAGE UP to page | volume of the layer, 0–99 | code; documented |
| S47 | `drum-set.sound` | the sound's name / its number | DRUM SET, PAGE UP to page | the pad's sound (bass: the one sound for all pads). The quick start guide calls this page 2; it is page 3 | code; documented (reference manual) |
| S48 | `drum-set.pad-volume` | `PAD VOL` / `##`; `N/A` for BASS | DRUM SET, PAGE UP to page | pad volume, 0–99 | code; documented |
| S49 | `drum-set.pan` | `PANNING` / a `<` or `>` mark | DRUM SET, PAGE UP to page | seven positions; `<>` is the centre | code; documented |
| S50 | `drum-set.tuning` | `TUNING` / `###` | DRUM SET, PAGE UP to page | −12 to +12 semitones | code; documented |
| S51 | `drum-set.attack` | `ENV ATTK` / `##`; `N/A` unless BASS | DRUM SET, PAGE UP to page | bass attack | code; documented |
| S52 | `drum-set.decay` | `ENV DEC` / `##` | DRUM SET, PAGE UP to page | decay; 0 holds the sound while the pad is down | code; documented |
| S53 | `drum-set.release` | `ENV REL` / `##`; `N/A` unless BASS | DRUM SET, PAGE UP to page | bass release | code; documented |
| S54 | `drum-set.filter` | `FILTER` / `##` | DRUM SET, PAGE UP to page | low-pass; lower is duller | code; documented |
| S55 | `drum-set.assign-mode` | `ASN MODE` / `######` | DRUM SET, PAGE UP to page | `MULTI`, `SINGLE`, `GROUP1`–`GROUP8` | code; documented |
| S56 | `drum-set.output` | `OUTPUT` / `MAIN` or `AUX` (number buttons 1 and 2) | DRUM SET, PAGE UP to page | the pad's output pair; the bass goes as a whole | code; documented |
| S57 | `drum-set.name` | `########` / `NAME` | DRUM SET, PAGE UP to page | the name, user kits only | code; documented |
| S58 | `save-set` | `SAVE SET` / `##` | DRUM SET, hold SAVE/COPY | destination: a user kit | code; documented |
| S59 | `effects.reverb` | the type's name / `REVERB` | EFFECTS | reverb type. The manual allows Effects changes on user patterns only; the code has no such check here | code; documented |
| S60 | `effects.send` | `SEND AMT` / `##` | EFFECTS, PAGE UP to page | the pad's reverb amount | code; documented |
| S61 | `effects.eq-comp` | the type's name / `EQ&CMP` | EFFECTS, PAGE UP to page | EQ and compression type. The manual allows Effects changes on user patterns only; the code has no such check here | code; documented |
| S62 | `effects.eq-comp-on` | `EQ&COMP` / `ON` or `OFF` | EFFECTS, PAGE UP to page | whether the pad goes through it | code; documented |
| S63 | `system-setup.midi-channel` | `MIDI CH` / `##` | SYSTEM SETUP | the layer's MIDI channel | code; documented |
| S64 | `system-setup.notes-in` | `DRUM IN`, `PERC IN` or `BASS IN` / `#####` | SYSTEM SETUP, PAGE UP to page | the layer's notes from MIDI: `OFF`, `ON V1`, `ON V2` (velocity curve) | code; documented |
| S65 | `system-setup.notes-out` | `DRUM OUT` (or the other layers) / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | the layer's notes to MIDI | code; documented |
| S66 | `system-setup.pad-note` | `NOTE` and the note / its number | SYSTEM SETUP, PAGE UP to page | the pad's MIDI note | code; documented |
| S67 | `system-setup.clock-in` | `CLOCK IN` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | follow MIDI clock, and obey Start, Continue, Stop and SPP | code; documented (clock) |
| S68 | `system-setup.clock-out` | `CLOCKOUT` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | send MIDI clock | code; documented |
| S69 | `system-setup.thru` | `MIDITHRU` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | merge MIDI IN into MIDI OUT | code; documented |
| S70 | `system-setup.program-change` | `PRG CHNG` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | let Program Change select kits | code; documented |
| S71 | `system-setup.tempo-mode` | `TEMPO` / `PERPATT` or `GLOBAL` | SYSTEM SETUP, PAGE UP to page | each pattern's own tempo, or one for all | code; documented |
| S72 | `system-setup.note-map` | `NOTE MAP` / `NORMAL`, or `D##-##` (drums), `P##-##` (percussion); not for BASS | SYSTEM SETUP, PAGE UP to page | the layer's: normal, or ten kits at once across the MIDI notes, `00-09` to `90-99`. The manual counts five groups, the firmware has ten | code; documented (as noted) |
| S73 | `system-setup.set-mode` | `SET MODE` / `MANUAL` or `PATT` | SYSTEM SETUP, PAGE UP to page | keep the current kit, or take each pattern's own | code; documented |
| S74 | `system-setup.leds` | `LEDS` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | panel LEDs; with them off, modes told by an LED can't be told apart | code; documented |
| S75 | `system-setup.backlight` | `BACKLITE` / `####` | SYSTEM SETUP, PAGE UP to page | OFF, 1–9, FULL | code; documented |
| S76 | `system-setup.battery-level` | `BATT LVL` / volts, or `DC IN` on the adapter | SYSTEM SETUP, PAGE UP to page | read only | code; documented |
| S77 | `system-setup.battery-warning` | `LO BATT` / `@ #.#V` | SYSTEM SETUP, PAGE UP to page | level for the low-battery warning: the page text reads as volts, the manual says per cent | code; documented (as noted) |
| S78 | `system-setup.memory` | `MEM FREE` / `###%` | SYSTEM SETUP, PAGE UP to page | read only | code; documented |
| S79 | `system-setup.send-out` | `SEND OUT` / `MIDI?` | SYSTEM SETUP, PAGE UP to page | back up the user memory over MIDI | code; documented |
| S80 | `sending` | `SENDING` / `MIDI` | SYSTEM SETUP, PAGE UP to page, REC | every button is ignored until it ends | code; documented (the screen) |
| S81 | `version.application` | `VERSION` / `V#.##` | power-on: SYSTEM SETUP | read only; not in the manual | code; reported |
| S82 | `version.soundrom` | `SOUNDROM` / a version | power-on: SYSTEM SETUP, PAGE UP | read only; not in the manual | code; measured 21 Dec 2026 |
| S83 | `restore` | `RESTORE` / `MIDI`; then counts `RESTORE #` and `CLEANUP #` as data arrives | power-on: SAVE/COPY | waits for a backup; every button is ignored | code; documented; measured 15 Dec 2026 |
| S84 | `reinit` | `SYSTEM` / `REINIT` | power-on: SAVE/COPY+ERASE | wipes the user memory, then starts as usual | code; documented; measured 15 Dec 2026 (that it resets) |
| S85 | `download` | `Download Ready` | power-on: REC | the boot loader, waiting for a firmware file | reported |

Two things can appear over any state. **Error texts** (such as `MEMORY FULL`, `TOO MANY EVENTS`, `TIME SIG DIFFER`,
`SONG TOO LONG`, `CANNOT SAVE`) stay until shortly after the next button press [code]. A failed internal check scrolls
`Assert` and a file name for ever: only power-off helps ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)) [code].

Nineteen reverb, six compressor and eleven EQ edit pages are in the firmware but can't be reached from the panel
([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) [code].

## Moves

A question (`save-…`, `erase-…`, `insert-step`) or a held screen (`fill-start`, `step-tempo`, `transpose`) **shows
only while its button is held**. Letting go cancels a question; while REC is also down, either button keeps it up
[code]. No mode or menu can be changed while one is up [code].

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `pattern.stopped` | always Pattern mode, whatever was open before | none | code |
| M2 | `off` | power-on: SYSTEM SETUP | `version.application` | | none | code; reported |
| M3 | `off` | power-on: SAVE/COPY | `restore` | after a few seconds | none | documented; code |
| M4 | `off` | power-on: SAVE/COPY+ERASE | `reinit` | **no question is asked** | none | documented; code |
| M5 | `off` | power-on: REC | `download` | | none | reported |
| M6 | any | power-off | `off` | **loses every unsaved edit** (H6) | none | documented |
| M7 | `reinit` | (wait) | `pattern.stopped` | when the wipe is done | none | code |
| M8 | `version.*` | PATTERN/SONG | `pattern.stopped` | the menu buttons also work from here | none | code |
| M9 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `step-edit`, `drum-set.*`, `effects.*`, `system-setup.*` | RECORD SETUP | `record-setup.*` | opens the page last used; from a menu, unless that was opened in Song mode | none | code; documented (from Pattern mode) |
| M10 | `song.*` | RECORD SETUP | `song-setup` | | none | documented; code |
| M11 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `effects.*`, `system-setup.*` | DRUM SET | `drum-set.*` | opens the page last used; playing goes on | none | code; documented (from Pattern mode) |
| M12 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `drum-set.*`, `system-setup.*` | EFFECTS | `effects.*` | opens the page last used; the manual has it in Pattern Mode only | none | code; documented (from Pattern mode) |
| M13 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `drum-set.*`, `effects.*` | SYSTEM SETUP | `system-setup.*` | opens the page last used | none | code; documented (from Pattern mode) |
| M14 | `record-setup.*`, `song-setup` | RECORD SETUP | back | to the main screen of the mode it was opened from, or the step in pattern step edit | none | documented; code |
| M15 | `drum-set.*` | DRUM SET | back | as M14 | none | documented; code |
| M16 | `effects.*` | EFFECTS | back | as M14 | none | documented; code |
| M17 | `system-setup.*` | SYSTEM SETUP | back | as M14 | none | documented; code |
| M18 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*`, `version.*` | PAGE UP | next | stops at the last page; on a name page, moves the letter cursor on and round | none | documented; code |
| M19 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*`, `version.*` | PAGE DOWN | prev | stops at the first page; on a name page, only from the first letter | none | documented; code |
| M20 | `record-setup.*` | PAGE DOWN x17 | `record-setup.quantize` | from any page: 10 pages, and up to 7 letters on the name page | none | code |
| M21 | `drum-set.*` | PAGE DOWN x19 | `drum-set.kit` | from any page, as M20 | none | code |
| M22 | `effects.*` | PAGE DOWN x3 | `effects.reverb` | from any page | none | code |
| M23 | `system-setup.*` | PAGE DOWN x16 | `system-setup.midi-channel` | from any page | none | code |
| M24 | `record-setup.beats`, `record-setup.note-value`, `record-setup.length` | REC | same | accepts the new value. **Notes past a shorter end are deleted for good**, in every part and layer (a larger NOTE VAL shortens the pattern too). Until then the REC LED blinks, and changing page or leaving drops it | none | documented; code |
| M25 | `record-setup.offset` | REC | same | stopped only; shows `OFFSET DONE` and goes back to 0 | none | documented; code |
| M26 | `system-setup.send-out` | REC | `sending` | | none | documented; code |
| M27 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | PATTERN/SONG | `pattern.stopped` | menu opened in Pattern mode (a playing pattern plays on); opened from Pattern Play or pattern step edit, it leaves that mode as M29 does | none | code |
| M28 | `drum-set.*`, `effects.*`, `system-setup.*`, `song-setup` | PATTERN/SONG | `song.stopped` | menu opened in Song mode (a playing Song plays on) | none | code |
| M29 | `pattern-play.*`, `pattern-play-assign`, `step-edit` | PATTERN/SONG | `pattern.stopped` | **goes to whichever of Pattern or Song mode was used last**, and stops playing | none | code |
| M30 | `pattern.*` | PATTERN/SONG | `song.stopped` | stops a playing pattern | none | documented; code (the stop) |
| M31 | `song.stopped`, `song.playing` | PATTERN/SONG | `pattern.stopped` | stops a playing Song | none | documented; code (the stop) |
| M32 | `song.step`, `song.recording` | PATTERN/SONG | `song.stopped` | ends recording first; a second press goes to Pattern mode | none | code |
| M33 | `pattern.*`, `song.*` | PATTERN/SONG+PLAY | `demo` | PATTERN/SONG first, and kept down | none | documented; code |
| M34 | `demo` | STOP | `pattern.stopped` | the only button that leaves, apart from the layer buttons, which work; Pattern mode even if it began in Song mode | none | code |
| M35 | `demo` | (wait) | `pattern.stopped` | at the end of the demo | none | code |
| M36 | `pattern.stopped` | PRESET/USER | same | changes between preset and user patterns | none | documented |
| M37 | `pattern.stopped` | FILL | same | selects or leaves the part's Fill | none | documented; code |
| M38 | `pattern.stopped` | PLAY | `pattern.playing` | from where it was paused | none | documented |
| M39 | `pattern.playing` | PLAY | `pattern.stopped` | pause: stays where it is | none | documented |
| M40 | `pattern.playing`, `pattern.recording`, `pattern.practice` | STOP | `pattern.stopped` | and back to the first beat | none | documented |
| M41 | `pattern.stopped` | STOP | same | at the start already: MIDI panic | none | documented; code |
| M42 | `pattern.stopped` | REC+PLAY | `pattern.recording` | user pattern (PRESET/USER until `USER` shows) | none | documented |
| M43 | `pattern.playing` | REC+PLAY | `pattern.recording` | user pattern (PRESET/USER until `USER` shows); recording starts where it is, without a restart | none | code |
| M44 | `pattern.playing` | PAGE UP | same | jumps to the queued pattern at once, or restarts with nothing queued; PAGE DOWN restarts the pattern. Stopped, both do nothing | none | documented; code |
| M45 | `pattern.recording` | REC | `pattern.playing` | stops recording; the pattern plays on | none | code |
| M46 | `pattern.stopped` | REC | `pattern.practice` | user pattern (PRESET/USER until `USER` shows) | none | documented |
| M47 | `pattern.practice` | REC | `pattern.stopped` | | none | code |
| M48 | `pattern.practice` | PLAY | `pattern.recording` | **it does record**: from the metronome's next first beat | none | code |
| M49 | `pattern.stopped`, `pattern.playing` | REC | `refused.record` | preset pattern | none | code |
| M50 | `refused.record` | release REC | back | | none | code |
| M51 | `pattern.stopped`, `step-edit` | hold ERASE | `refused.erase` | preset pattern | none | code |
| M52 | `refused.erase` | release ERASE | back | | none | code |
| M53 | `pattern.recording` | ERASE+PAD | same | erases that pad's notes as they go by, while both are held | none | documented |
| M54 | `pattern.*`, `pattern-play.*`, `song.*`, `step-edit`, `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | hold BASS | `transpose.octave` | also selects the bass layer | none | code; documented |
| M55 | `transpose.octave` | PAGE UP | `transpose.pattern` | only in Pattern mode and pattern step edit | none | documented; code |
| M56 | `transpose.pattern` | PAGE DOWN | `transpose.octave` | | none | code |
| M57 | `transpose.*` | release BASS | back | keeps the value | none | code |
| M58 | `pattern.stopped` | hold SAVE/COPY | `save-pattern.save` | stopped only, and not while a menu is open | none | documented; code |
| M59 | `save-pattern.*` | PAGE UP | next, wraps | | none | documented; code (that it goes round) |
| M60 | `save-pattern.*` | PAGE DOWN | prev, wraps | | none | code |
| M61 | `save-pattern.*` | REC | same | **overwrites the destination at once**: `SAVE DONE`, `COPY DONE` or `APPEND DONE`, or an error text. Only SAVE TO writes to permanent memory | none | documented; code |
| M62 | `save-pattern.*` | release SAVE/COPY | `pattern.stopped` | | none | documented; code |
| M63 | `pattern.stopped` | hold ERASE | `erase-pattern.main` | stopped, user pattern, A or B selected | none | documented; code |
| M64 | `pattern.stopped` | hold ERASE | `erase-pattern.fill` | stopped, user pattern, a Fill selected | none | code |
| M65 | `erase-pattern.main` | REC | `erase-pattern.fill` | erases the part (`PATTERN ERASED`), then **goes straight on to ask about its Fill** | none | documented; code |
| M66 | `erase-pattern.fill` | REC | same | erases the Fill: `FILL ERASED` | none | documented; code |
| M67 | `erase-pattern.*` | DRUMS | `erase-pattern.layer` | or PERC, or BASS | none | documented; code |
| M68 | `erase-pattern.layer` | REC | same | erases the layer's notes in this part | none | documented; code |
| M69 | `erase-pattern.*` | PAD | same | **erases that pad's notes at once, without REC** | none | documented; code |
| M70 | `erase-pattern.*` | release ERASE | `pattern.stopped` | | none | documented; code |
| M71 | `song.stopped` | PLAY | `song.playing` | the manual says an empty Song doesn't play | none | documented |
| M72 | `song.playing` | STOP | `song.stopped` | and back to the first step; PLAY pauses instead | none | documented |
| M73 | `song.playing` | (wait) | `song.stopped` | at the end of the Song | none | inferred |
| M74 | `song.playing` | PAGE UP | same | on to the next step; PAGE DOWN restarts this one | none | documented; code |
| M75 | `song.stopped` | STEP EDIT | `song.step` | | none | documented; code |
| M76 | `song.stopped` | REC | `song.step` | the same screen as STEP EDIT | none | code; documented |
| M77 | `song.step` | STEP EDIT | `song.stopped` | | none | code |
| M78 | `song.step` | REC | `song.stopped` | | none | code |
| M79 | `song.step` | PLAY | `song.recording` | **starts from the step shown, with recording on**; REC then makes it plain playing | none | documented; code |
| M80 | `song.stopped` | REC+PLAY | `song.recording` | | none | documented |
| M81 | `song.playing` | REC | `song.recording` | Fills are recorded | none | documented; code |
| M82 | `song.playing` | STEP EDIT | `song.recording` | while playing it turns recording on; it doesn't open step edit | none | code |
| M83 | `song.recording` | REC | `song.playing` | | none | documented; code |
| M84 | `song.recording` | STOP | `song.step` | recording stays on, so you land in step edit | none | code |
| M85 | `song.step` | PAGE UP | same | next step; PAGE DOWN the one before | none | documented |
| M86 | `song.step` | hold FILL | `fill-start` | not at `END`. Puts a Fill on the step, or opens the one it has; to remove it, ERASE (M87) or the step's own A or B button | none | code; documented |
| M87 | `fill-start` | ERASE | same | removes the Fill | none | documented; code |
| M88 | `fill-start` | release FILL | `song.step` | | none | code |
| M89 | `song.step` | TAP TEMPO+PAGE UP | `step-tempo` | keep TAP TEMPO down | none | documented; code |
| M90 | `step-tempo` | PAGE UP | same | next beat; PAGE DOWN the one before; ERASE removes the tempo change | none | documented; code |
| M91 | `step-tempo` | release TAP TEMPO | `song.step` | | none | documented; code |
| M92 | `song.step` | hold SAVE/COPY | `insert-step` | | none | documented; code |
| M93 | `insert-step` | REC | same | inserts the step: `INSERT DONE`, or `SONG TOO LONG` | none | documented; code |
| M94 | `insert-step` | release SAVE/COPY | `song.step` | | none | documented; code |
| M95 | `song.step`, `step-edit` | hold ERASE | `erase-step` | a Song step, or a user pattern's note | none | documented; code |
| M96 | `erase-step` | REC | same | erases what was shown: `STEP ERASED` | none | documented; code |
| M97 | `erase-step` | release ERASE | back | | none | documented; code |
| M98 | `song.stopped` | hold SAVE/COPY | `save-song.save` | | none | documented; code |
| M99 | `save-song.*` | PAGE UP | next, wraps | PAGE DOWN does the same, there being two | none | documented; code |
| M100 | `save-song.*` | REC | same | **overwrites or lengthens the destination at once**: `SAVE DONE` or `APPEND DONE`. Only SAVE TO writes to permanent memory | none | documented; code |
| M101 | `save-song.*` | release SAVE/COPY | `song.stopped` | | none | documented; code |
| M102 | `song.stopped` | hold ERASE | `erase-song` | | none | documented; code |
| M103 | `erase-song` | REC | same | erases the Song: `SONG ERASED` | none | documented; code |
| M104 | `erase-song` | release ERASE | `song.stopped` | | none | documented; code |
| M105 | `pattern.*`, `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | STEP EDIT | `step-edit` | in Pattern mode or Pattern Play; stops a playing pattern. In Song mode it is M75 | none | documented; code |
| M106 | `pattern-play.*`, `pattern-play-assign` | STEP EDIT | `step-edit` | | none | code |
| M107 | `step-edit` | PAGE UP | same | on by one quantize step, or to the next note on the same one; PAGE DOWN back | none | documented; code |
| M108 | `step-edit` | STEP EDIT | `pattern.stopped` | STOP does the same | none | code; documented (STOP) |
| M109 | `step-edit` | STOP | `pattern.stopped` | | none | documented; code |
| M110 | `step-edit` | PLAY | `pattern.playing` | | none | documented; code |
| M111 | `pattern.*`, `song.*`, `step-edit` | PTN PLAY | `pattern-play.stopped` | stops what is playing | none | documented; code (the stop) |
| M112 | `drum-set.*`, `effects.*`, `system-setup.*`, `record-setup.*`, `song-setup` | PTN PLAY | `pattern-play.stopped` | or back to it, if the menu was opened there | none | code |
| M113 | `pattern-play.stopped` | PAD | `pattern-play.playing` | PLAY starts the pad used last | none | documented; code |
| M114 | `pattern-play.playing` | PAD | same | queues that pad's pattern | none | documented; code |
| M115 | `pattern-play.playing`, `pattern-play.recording` | STOP | `pattern-play.stopped` | | none | documented; code |
| M116 | `pattern-play.stopped` | REC+PLAY | `pattern-play.armed` | into the current Song, so choose an empty one in Song mode first | none | documented; code |
| M131 | `pattern.playing` | FILL | same | the Fill comes in **at once**, then the other main part follows; held past the first beat of the next bar, the same part comes back. While recording, the Fill is queued instead | none | documented; code |
| M132 | `pattern.recording` | PLAY | `pattern.stopped` | pauses **and ends the recording** | none | code |
| M133 | `pattern.recording` | remote: Stop | `pattern.stopped` | CLOCK IN `ON`; as M132 | `FC` | code |
| M134 | `pattern-play.armed` | PAD | `pattern-play.recording` | | none | documented; code |
| M135 | `pattern-play.playing` | REC | `pattern-play.recording` | from PLAY first, then REC | none | code |
| M117 | `pattern-play.*` | PAGE UP | `pattern-play-assign` | | none | documented; code |
| M118 | `pattern-play-assign` | PAGE DOWN | `pattern-play.stopped` | or the playing screen | none | code |
| M119 | `pattern-play-assign` | PTN PLAY | `pattern-play.stopped` | or the playing screen. On that screen PTN PLAY does nothing more: PATTERN/SONG leaves the mode (M29) | none | documented; code (the last part) |
| M120 | `pattern-play.stopped`, `pattern-play-assign`, `system-setup.*` | hold SAVE/COPY | `save-setup` | in Pattern Play, stopped only | none | documented (System Setup); code |
| M121 | `save-setup` | REC | same | saves: `SETUP SAVED` | none | documented; code |
| M122 | `save-setup` | release SAVE/COPY | back | | none | documented; code |
| M123 | `drum-set.*`, `effects.*` | hold SAVE/COPY | `save-set` | stopped only; while playing nothing happens | none | documented; code (stopped only) |
| M124 | `save-set` | REC | same | **writes at once**: `SET SAVED` | none | documented; code |
| M125 | `save-set` | release SAVE/COPY | back | | none | documented; code |
| M126 | `sending` | (wait) | `system-setup.send-out` | when the backup has gone out | none | code |
| M127 | `pattern.stopped` | remote: Start | `pattern.playing` | CLOCK IN `ON`; it then moves only as clock (`F8`) arrives | `FA` | code; measured 26 Nov 2026 (Start is received) |
| M128 | `pattern.playing` | remote: Stop | `pattern.stopped` | CLOCK IN `ON` | `FC` | code |
| M129 | `song.stopped` | remote: Start | `song.playing` | as M127 | `FA` | code |
| M130 | `song.playing` | remote: Stop | `song.stopped` | as M128 | `FC` | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Record a pattern | `pattern.stopped` | PRESET/USER until `USER` shows, choose a pattern, then REC+PLAY; pads; STOP | documented |
| T2 | Keep a pattern | `save-pattern.save` | choose the destination, REC, let go of both. An unsaved pattern is lost at power-off | documented |
| T3 | Edit a preset pattern | `save-pattern.save` | with the preset selected, save it to a user pattern and edit that | documented |
| T4 | Copy one part to another pattern or part | `save-pattern.copy` | destination number, then A, B or FILL, then REC. Then choose that pattern and save it (T2) | documented |
| T5 | Erase one sound from a pattern | `erase-pattern.main` | press its pad, **not REC** | documented |
| T6 | Change a pattern's time signature or length | `record-setup.beats` | a user pattern, stopped; set it, REC; the same on the two pages after it. Shortening deletes notes (M24) | documented |
| T7 | Hear every pattern with the same kit | `system-setup.set-mode` | `MANUAL`, then save (T10) | documented |
| T8 | Send a pad to the Aux outputs | `drum-set.output` | DRUMS or PERC, the pad, `AUX`; then `save-set` | documented; code |
| T9 | Keep an edited kit or its effects | `save-set` | choose a user kit, REC | documented |
| T10 | Keep the System Setup, Record Setup and pad assignments | `save-setup` | REC. Record Setup has no save of its own: do it from any System Setup page | documented (System Setup); code |
| T11 | Build a Song by hand | `song.step` | choose a pattern, PAGE UP, the next one; then `save-song.save` | documented |
| T12 | Add a step to a Song | `insert-step` | at the step it should come before: pattern number, REC | documented |
| T13 | Follow an external clock | `system-setup.clock-in` | `ON`; also set CLOCKOUT `OFF`. The manual's sync section calls these Record Setup pages; they are in System Setup | documented; code (which menu) |
| T14 | Back up the user memory | `system-setup.send-out` | start the receiving end, then REC | documented |
| T15 | Put a backup back | `restore` | send the file, wait for the count to stop, switch off and on | documented; measured 15 Dec 2026 |
| T16 | See the firmware version | `version.application` | PAGE UP for the sound ROM's | code; reported (the first) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `reinit` | **wipes all user patterns, Songs, kits and the setup**, with no question: the keys held at power-on are the only check | documented; code |
| H2 | `restore` | no button works, so the only way out is power-off. Data sent to it **replaces the whole user memory** | documented; code |
| H3 | `download` | the boot loader, waiting to rewrite the firmware; owners report units left dead after an update ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), U4) | reported |
| H4 | M24, M53, M65, M66, M68, M69, M87, M96, M103 | erase, with no undo; so does ERASE in M90. For patterns and Songs, switching off without saving should bring the saved version back. **REC twice on the pattern question erases the Fill as well, and a pad needs no REC at all** | documented; code; inferred (switching off) |
| H5 | M61, M100, M121, M124 | overwrite the destination, with no second question. SAVE TO offers the number you are on. **Copied and appended patterns and Songs aren't permanent** until the destination is chosen and saved | documented; code |
| H6 | M6 | patterns, Songs, kits and setup that weren't saved are lost. An unsaved pattern does survive choosing another | documented; code |
| H7 | Choosing another pattern with an edited kit | loses the kit's edits by the manual; by the code only a preset kit's, while an edited user kit waits until power-off. With SET MODE `MANUAL` the kit stays. The screen's DRUMSET EDITED sign is the only warning, and it shows only on the Drum Set and Effects pages, while the current layer's kit or bass has unsaved edits | documented; code; measured 25 Dec 2026 (the sign) |
| H8 | Practice (REC alone), then PLAY | it starts recording into the pattern | code |
| H9 | Song steps | on the STEP screen a turn of VALUE or a number replaces the step shown, without REC | documented; code |
| H10 | The demo | while it plays, CLOCK IN, CLOCKOUT and PRG CHNG are off, so MIDI transport can't stop it; it puts them back after | code |

## Remote navigation

**Not on stock firmware.** Nothing received over MIDI presses a button, and nothing sends the display or the LEDs
([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md), X9, N5, N6). A script can't move through these pages or learn which one
shows. **On the unofficial V2.07 it can**: keys are pressed by posting the main loop's own key message, with the
key codes measured, and the screen text is read from RAM, so a script can walk these pages and see where it is
([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#operating-a-unit-remotely)) [measured 19 Dec 2026]. On stock, what a script
can do without the panel:

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Run and stop** the pattern or Song that is selected, with `FA`, `FB` and `FC`, if CLOCK IN is `ON`. After a start you must send clock as well (`F8`, 24 a quarter), or it stands still. `FB` works only while stopped | code; measured 26 Nov 2026 (Start) |
| N2 | **Place it**, while stopped, with Song Position Pointer (`F2`), under the same setting | code |
| N3 | **A pattern or Song can't be selected**: Song Select is ignored, and no CC, note or SysEx does it (N7 in the undocumented page). Program Change doesn't either: it selects kits | code |
| N4 | **Select a kit**, the same as `drum-set.kit`: bank with CC 0 = 0 and CC 32 = 0 (preset) or 1 (user), then Program Change on the layer's channel, if PRG CHNG is `ON` | documented; code |
| N5 | **Set a page's value without opening the page**: `F0 00 00 0E 2D 07 02 <id> v0 v1 v2 F7` covers Record Setup pages 1–6, System Setup 5–9, 13 and 15, Drum Set 3–12 and the pad settings in Effects. Drum Set and Effects values go to the **current pad**: choose it first with ID `26` ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)). It isn't saved, and nothing answers | code; measured 15 Dec 2026 (MIDITHRU, OUTPUT) |
| N6 | The MIDI channels, NOTE MAP, SET MODE, names, saving, erasing and the pages in Record Setup after VELOCITY need the panel | code |
| N7 | **A known state needs a hand**: power-on always ends on `pattern.stopped`. From a running unit, STOP, then PATTERN/SONG until `PATTERN` shows with the tempo bottom right | code; documented (the signs) |
| N8 | A whole setup can be written by a restore, but `restore` has to be entered at power-on, by hand (V2.07 writes the user memory directly instead) | code; measured 15 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | The page order, dialogs and button rules come from the code and the manual. Seen on a unit: the restore screens, the factory reset, and the effect of the MIDITHRU and OUTPUT pages. The rest hasn't been walked through |
| Q2 | RECORD SETUP in pattern step edit: the manual says it leaves step edit; in the code it opens the Record Setup menu, and pressing it again returns to the step |
| Q3 | LO BATT in volts (code) or per cent (manual), and ten NOTE MAP groups (code) or five (manual): a look at the two pages would settle it |
| Q4 | Whether `FC` leaves the pattern where it stopped, as a pause, where the STOP button goes back to the start. The code suggests so |
| Q5 | The boot loader's download screen is known only from owners' reports, and whether it can be left without an update isn't known |
