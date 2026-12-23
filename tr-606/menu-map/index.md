# Roland TR-606: menu map

The TR-606 has no screen and no menus. The **MODE knob** picks one of four modes, RUN/STOP runs or stops it, and what
every other button does depends on both. Holding FUNCTION opens a short-lived view; letting go ends it.

Turning MODE while the unit runs changes the mode at once, and the turn itself writes nothing if no button was pressed just
before (H11), unlike on the [TR-808](https://wiki.jamtronix.com/tr-808/menu-map/index.md). What you press afterwards can write, though, and not always where the knobs point (H8).

Covers the original Drumatix of 1981, not the Cyclone [TT-606](https://wiki.jamtronix.com/tt606/menu-map/index.md), from the
[owner's manual](https://static.roland.com/assets/media/pdf/TR-606_OM.pdf), the
[service notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) and the CPU's program. **No unit
was examined.** `code` means read in the program and seen again when running the program in a model of the board. All
modes are covered. The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

In this page `hold X` is pressing X and keeping it down, `release X` is letting go, and `X+Y` is holding X and pressing
Y: the order matters. SELECTOR 1–16 are the sixteen keys along the bottom. The **D.C. bar** is the last bar of a track;
the **D.S. bar** (marked with the sign 𝄋) is the bar TAP jumps back to.

There is no MIDI. Three signals on the DIN SYNC socket and one pedal jack stand in for controls; see Remote navigation.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | four positions, in this order: TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE | none | documented |
| C2 | TRACK/INSTRUMENT | eight positions: AC, BD, SD, LT, HT, CY, OH, CH in PATTERN WRITE; track 1–8 in the two track modes | none | documented |
| C3 | RUN/STOP | starts and stops. With the SYNC switch at INPUT it does nothing to the sequencer, though by the schematic it still flips the run latch, so the unit may start when the switch goes back to OUTPUT | pedal jack (SYNC at OUTPUT); or DIN SYNC pin 1, a level, high = run (SYNC at INPUT) | documented; inferred (the latch) |
| C4 | SELECTOR 1–16 | choose a pattern, write a step or type a bar number (C13–C15) | none | documented |
| C5 | PATTERN GROUP | group I or II of 16 patterns; in TRACK WRITE, running, sets the D.S. bar (C16) | none | documented |
| C6 | CLEAR/RESET | erases, goes back to bar 1, or sets the D.C. bar (C17) | none | documented |
| C7 | TAP | writes a step, restarts the pattern, moves on a bar, stores a bar or jumps to the D.S. bar (C18) | DIN SYNC pin 4, in either position of the SYNC switch | documented |
| C8 | FUNCTION | held: shows the bar number or the beats; changes what other buttons do (C19–C23) | none | documented |
| C9 | SCALE | steps to a beat: 1 = 4, 2 = 8, 3 = 3, 4 = 6. **Read only while FUNCTION is held** in PATTERN WRITE, running | none | documented; code |
| C10 | TEMPO | 40–300 beats a minute; no effect on the state, not stored | DIN SYNC pin 3, the clock, replaces it (SYNC at INPUT) | documented |
| C11 | SYNC switch (rear) | OUTPUT: runs by itself. INPUT: start, stop and tempo come from the socket | none | documented |
| C12 | POWER/VOLUME, six mix knobs | no effect on the state | none | documented |

### What each button does in each mode

"—" = nothing. PP = PATTERN PLAY, PW = PATTERN WRITE, TP = TRACK PLAY, TW = TRACK WRITE. **Bold** = changes the memory.

| ID | Button | PP, stopped | PW, stopped | TP, stopped | TW, stopped | PP, running | PW, running | TP, running | TW, running | Tag |
|---|---|---|---|---|---|---|---|---|---|---|
| C13 | SELECTOR | choose the pattern | choose the pattern | — | — | choose the next pattern | **step on or off** | — | choose a pattern to try | documented; code (—) |
| C14 | two SELECTOR keys in one block (1–4, 5–8, 9–12, 13–16) | chain | chain | — | — | chain | **only the lower step** | — | chain | documented; code (—, the lower step) |
| C15 | two SELECTOR keys in different blocks | the lower pattern | the lower pattern | — | — | the lower pattern | **only the lower step** | — | the lower pattern | code |
| C16 | PATTERN GROUP | change group | change group | — | **change the whole track's group** | — | — | — | **this bar = D.S. bar** | documented; code (— in PW and TP, running) |
| C17 | CLEAR/RESET | — | with SELECTOR held: **erases the pattern** | to bar 1 | to bar 1 | — | **erases the instrument as it passes** | — | **this bar = D.C. bar** | documented; code (— in PP, stopped) |
| C18 | TAP | — | — | next bar | next bar | restart from step 1 | **write a step** | jump to the D.S. bar | **store the bar**, next bar | documented; code (—) |
| C19 | FUNCTION | — | — | bar number | bar number | — | beats; **stores SCALE** | bar playing | bar playing | documented; code (— in PP) |
| C20 | FUNCTION+SELECTOR | as without | as without | type a bar number | type a bar number; **15 deletes, 16 inserts** | as without | **last step** | — | as without: no number, DEL or INS | documented; code (as without, —) |
| C21 | FUNCTION+CLEAR/RESET | — | — | shows the D.C. bar | shows the D.C. bar | — | **erases and stores SCALE** | — | **sets the D.C. bar**, not shows it | documented (stopped); code |
| C22 | FUNCTION+PATTERN GROUP | changes group | changes group | shows the D.S. bar | shows the D.S. bar | — | **stores SCALE** | — | **sets the D.S. bar**, not shows it | documented (TP and TW, stopped); code |
| C23 | FUNCTION+TAP | — | — | next bar | next bar | restart | **write a step** | jump to the D.S. bar | **store the bar** | code |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_pattern_play: power on
    stopped_pattern_play --> stopped_pattern_write: turn MODE
    stopped_pattern_play --> stopped_track_play: turn MODE
    stopped_track_play --> stopped_track_write: turn MODE
    stopped_pattern_play --> running_pattern_play: RUN
    stopped_pattern_write --> running_pattern_write: RUN
    stopped_track_play --> running_track_play: RUN
    stopped_track_write --> running_track_write: RUN
    running_pattern_play --> running_pattern_write: turn MODE
    running_pattern_play --> running_track_play: turn MODE
    running_track_play --> running_track_write: turn MODE
    stopped_track_play --> hold_bar_number: hold FUNCTION
    stopped_track_write --> hold_bar_number: hold FUNCTION
    hold_bar_number --> hold_dc_bar: hold CLEAR
    hold_bar_number --> hold_ds_bar: hold GROUP
    running_pattern_write --> hold_beats: hold FUNCTION (stores SCALE)
    running_track_play --> hold_bar_playing: hold FUNCTION
    running_track_write --> hold_bar_playing: hold FUNCTION
```

All of these go both ways: MODE turns back, RUN/STOP stops, a button is let go. Power-on leads to whichever stopped
state the MODE knob is at.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | knob at PATTERN PLAY, RUN LED out. The chosen pattern flashes; the rest of a chain is lit. After power-on: pattern 1 of group I | (home) | the pattern, a chain, the group; none of it is stored | documented; code (power-on choice) |
| S2 | `stopped.pattern-write` | knob at PATTERN WRITE, RUN LED out. The chosen pattern flashes, the rest of a chain is lit. (The manual says twice that it flashes, and once that it stops flashing here) | MODE=PATTERN WRITE | the pattern or chain to write, the group; erasing a pattern | documented; code (documented and code disagree in one place) |
| S3 | `stopped.track-play` | knob at TRACK PLAY. The pattern **stored in the current bar** flashes; the group LED is the track's | MODE=TRACK PLAY | the track, the bar to start from | documented; code |
| S4 | `stopped.track-write` | knob at TRACK WRITE. Looks like `stopped.track-play` | MODE=TRACK WRITE | the track, the bar, the track's group; deleting and inserting bars | documented; code |
| S5 | `running.pattern-play` | RUN LED on, a light runs along the steps. Patterns of a chain stay lit and the one playing flashes; after a new choice the new pattern lights at once, before it plays | RUN/STOP | the next pattern or chain | documented; code (LEDs) |
| S6 | `running.pattern-write` | the written steps of the chosen instrument, and a running light that turns a written step briefly **dark** | MODE=PATTERN WRITE, RUN/STOP | steps, last step, scale, of the pattern **now playing** (in a chain each has its own) | documented; code (LEDs) |
| S7 | `running.track-play` | the running light, and the pattern of the bar playing | MODE=TRACK PLAY, RUN/STOP | nothing is stored. Another TRACK position takes over after the D.C. bar | documented; code (the track change) |
| S8 | `running.track-write` | the running light and one pattern lit: **one bar repeats**, and nothing moves on until TAP | MODE=TRACK WRITE, RUN/STOP | the patterns of the track, the D.C. bar, the D.S. bar | documented; code |
| S9 | `hold.bar-number` | the number of the current bar (see below) | MODE=TRACK PLAY, hold FUNCTION | the bar to go to; in TRACK WRITE, DEL and INS | documented |
| S10 | `hold.dc-bar` | the number of the D.C. bar | MODE=TRACK PLAY, hold FUNCTION, hold CLEAR/RESET | | documented |
| S11 | `hold.ds-bar` | the number of the D.S. bar | MODE=TRACK PLAY, hold FUNCTION, hold PATTERN GROUP | | documented |
| S12 | `hold.bar-playing` | the number of the bar playing | MODE=TRACK PLAY, RUN/STOP, hold FUNCTION | | documented |
| S13 | `hold.beats` | the first step of each beat lit, with the running light. A new SCALE setting shows from the next bar | MODE=PATTERN WRITE, RUN/STOP, hold FUNCTION | the last step; the scale is stored just by being here | documented; code |

### How to read the LEDs

- **Bar numbers** are lit on the keys by their lower labels: 1–9, `0` (key 10), `100` (11), `200` (12). Hundreds and
  tens are steady, the ones flash [documented; code]. If tens and ones are the same digit, that one LED stays on most of
  the time: bar 11 is key 1, mostly lit [code].
- **The group LED** blinks to the other lamp for a moment when the unit accepts CLEAR/RESET, TAP, DEL or INS, and, while
  TRACK WRITE runs, CLEAR/RESET and PATTERN GROUP [documented (clearing a pattern); code].
- **Stopped, the flashing follows the tempo**, once a beat. With the SYNC switch at INPUT and no clock coming in, the
  LED freezes lit or dark, so the panel can look dead while the buttons still work [code].
- **RUN LED** flashing, or dark while the unit runs: change the batteries [documented].

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.*` | whatever the MODE knob is at. Nothing is written, and no key held at power-on has a special function | none | documented; code |
| M2 | `off` | power-on | `running.*` | only with SYNC at INPUT and pin 1 already high: it starts as soon as clocks come | none | code |
| M3 | `stopped.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | from a track mode, the pattern of the bar you were at is chosen, and the track's group | none | documented; code (what is chosen) |
| M4 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | from a track mode, as in M3 | none | documented; code (what is chosen) |
| M5 | `stopped.*` | MODE=TRACK PLAY | `stopped.track-play` | the bar is kept from the last time in a track mode; a pattern or chain chosen before is forgotten | none | documented; code (what is kept) |
| M6 | `stopped.*` | MODE=TRACK WRITE | `stopped.track-write` | from a pattern mode, as in M5 | none | documented; code (what is kept) |
| M7 | `running.*` | MODE=PATTERN PLAY | `running.pattern-play` | at once; the pattern plays on | none | code |
| M8 | `running.*` | MODE=PATTERN WRITE | `running.pattern-write` | at once; the pattern playing is now the one the keys change. With FUNCTION held during the turn, SCALE is stored at once | none | code |
| M9 | `running.*` | MODE=TRACK PLAY | `running.track-play` | at once; the pattern or whole chain finishes, then a track goes on from the bar **after** the current one, in the group in use until the D.C. bar. **Which track: H8**; the one at the knob takes over after that D.C. bar | none | code |
| M10 | `running.*` | MODE=TRACK WRITE | `running.track-write` | at once; the pattern, or chain, repeats. **Which track it writes: H8** | none | code |
| M11 | `stopped.*` | RUN/STOP | `running.=` | pattern modes: from the start of the pattern or chain. Track modes: from step 1 of the current bar, not of the track | pedal; DIN pin 1 | documented; code (where it starts) |
| M12 | `running.*` | RUN/STOP | `stopped.=` | track modes stay at the bar they stopped in | pedal; DIN pin 1 | documented; code (the bar) |
| M13 | `stopped.pattern-play`, `stopped.pattern-write` | SELECTOR | same | chooses the pattern; two keys of one block together choose a chain | none | documented |
| M14 | `stopped.pattern-play`, `stopped.pattern-write` | PATTERN GROUP | same | changes group; not possible while running | none | documented |
| M15 | `stopped.pattern-write` | SELECTOR+CLEAR/RESET | same | **erases** the pattern or the whole chain at once; scale and last step stay. SELECTOR must go down first: the other way round only chooses | none | documented; code (the order) |
| M16 | `stopped.track-play`, `stopped.track-write` | CLEAR/RESET | same | goes to bar 1 | none | documented |
| M17 | `stopped.track-play`, `stopped.track-write` | TAP | same | goes to the next bar, past the D.C. bar too | DIN pin 4 | documented; code (past the D.C. bar) |
| M18 | `stopped.track-play`, `stopped.track-write` | TRACK/INSTRUMENT | same | the other track, **at the same bar number**: press CLEAR/RESET | none | documented; code (the bar) |
| M19 | `stopped.track-play`, `stopped.track-write` | hold FUNCTION | `hold.bar-number` | | none | documented |
| M20 | `hold.bar-number` | SELECTOR 1–12 | same | types a bar number, hundreds first; each key moves the bar at once (T7) | none | documented; code (at once) |
| M21 | `hold.bar-number` | hold CLEAR/RESET | `hold.dc-bar` | FUNCTION goes down first: CLEAR/RESET first also goes to bar 1 | none | documented; code (the order) |
| M22 | `hold.dc-bar` | release CLEAR/RESET | `hold.bar-number` | the current bar is unchanged | none | code |
| M23 | `hold.bar-number` | hold PATTERN GROUP | `hold.ds-bar` | FUNCTION goes down first: see H4 | none | documented; code (the order) |
| M24 | `hold.ds-bar` | release PATTERN GROUP | `hold.bar-number` | the current bar is unchanged | none | code |
| M25 | `hold.bar-number` | RUN/STOP | `hold.bar-playing` | | pedal; DIN pin 1 | code |
| M26 | `hold.bar-playing` | RUN/STOP | `hold.bar-number` | | pedal; DIN pin 1 | code |
| M27 | `hold.bar-number`, `hold.bar-playing`, `hold.beats` | release FUNCTION | back | | none | documented; code |
| M28 | `stopped.track-write` | FUNCTION+SELECTOR 15 | same | DEL: **deletes** the current bar; later bars up to the D.C. bar move down, and the D.C. bar with them. Not for a track of one bar (H5) | none | documented; code (how far) |
| M29 | `stopped.track-write` | FUNCTION+SELECTOR 16 | same | INS: later bars up to the D.C. bar move up, and the D.C. bar with them; the current bar is then there twice | none | documented; code (how far) |
| M30 | `stopped.track-write` | PATTERN GROUP | same | **stores** the other group for the whole track at once | none | documented; code (at once) |
| M31 | `running.pattern-play` | SELECTOR | same | the new pattern or chain starts at the end of the bar; if a chain is playing, when the whole chain has finished | none | documented; code (the chain) |
| M32 | `running.pattern-play` | TAP | same | starts again at once from step 1; a chain from its first pattern. A pattern waiting to start, starts now | DIN pin 4 | documented; code (the waiting one) |
| M33 | `running.pattern-write` | SELECTOR | same | **writes** the step, or takes it out. Steps past the last step can be written, but stay dark and silent | none | documented; code (past the last step) |
| M34 | `running.pattern-write` | TAP | same | **writes** the chosen instrument at the nearest step | DIN pin 4 | documented; code (nearest) |
| M35 | `running.pattern-write` | CLEAR/RESET | same | **erases** the chosen instrument on each step that passes while it is down | none | documented; code |
| M36 | `running.pattern-write` | hold FUNCTION | `hold.beats` | **stores** the SCALE setting in the pattern playing, on every step while it is down; it acts from the next bar | none | documented; code (every step, the next bar) |
| M37 | `hold.beats` | SELECTOR | same | **sets** the last step, which acts from the next bar. Steps past it are kept, and come back if the pattern is made longer | none | documented; code (the next bar, kept) |
| M38 | `running.track-play` | TAP | same | at the end of the bar, jumps to the D.S. bar and goes on from there. The manual also says "immediately" in one place | DIN pin 4 | documented; code |
| M39 | `running.track-play`, `running.track-write` | hold FUNCTION | `hold.bar-playing` | | none | documented |
| M40 | `running.track-write` | SELECTOR | same | plays the pattern or chain from the next bar on, to try it; after a chain, when the whole chain has finished. **Not stored**: STOP without TAP loses it | none | documented; code (STOP) |
| M41 | `running.track-write` | TAP | same | **stores** the pattern chosen last in the current bar, even if it isn't playing yet, and goes to the next bar. A chain fills as many bars as it has patterns | DIN pin 4 | documented; code (not playing yet) |
| M42 | `running.track-write` | CLEAR/RESET | same | **sets** the D.C. bar to the current bar. Press it before TAP: after TAP it marks the next bar | none | documented |
| M43 | `running.track-write` | PATTERN GROUP | same | **sets** the D.S. bar to the current bar, before TAP too | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.pattern-play` | PATTERN GROUP, SELECTOR, RUN/STOP | documented |
| T2 | Play up to four patterns in a row | `stopped.pattern-play` | press the first and last key of the run together, both in one block of four | documented |
| T3 | Write a pattern step by step | `stopped.pattern-write` | SELECTOR, hold it and press CLEAR/RESET, RUN/STOP, set SCALE, hold FUNCTION and press the last step, choose an instrument, press steps. The same key takes a step out | documented |
| T4 | Write a pattern by hand | `running.pattern-write` | choose an instrument, TAP in time; hold CLEAR/RESET to take it out again | documented |
| T5 | Change only the scale or the length | `running.pattern-write` | set SCALE, hold FUNCTION, press the last step if it changes. **Keep FUNCTION down for a whole step more** (H6) | documented; code (how long) |
| T6 | Play a track from the top | `stopped.track-play` | choose the track, CLEAR/RESET, RUN/STOP | documented |
| T7 | Go to a bar by number | `hold.bar-number` | 100 or 200 first, then tens, then ones: bar 115 is keys 11, 1, 5; bar 20 is 2, 10. Let FUNCTION go before typing another number. Over 256 it starts again at 1, though the typed number is shown | documented; code (over 256) |
| T8 | Compose a track | `stopped.track-write` | choose the track, PATTERN GROUP, CLEAR/RESET, RUN/STOP; SELECTOR and TAP for each bar; at the last one SELECTOR, **CLEAR/RESET, then TAP**; RUN/STOP. Then CLEAR/RESET, or it starts past the end (H7) | documented; code (the last reset) |
| T9 | End a track with a chain | `running.track-write` | store the chain without its last pattern (SELECTOR keys, TAP), then that pattern alone with SELECTOR, CLEAR/RESET, TAP. With a chain chosen, CLEAR/RESET puts the D.C. bar on the **first** bar of the chain | code |
| T10 | Change one bar | `stopped.track-write` | FUNCTION and the number, RUN/STOP, SELECTOR, TAP, RUN/STOP | documented |
| T11 | Make a track shorter by its last bar | `stopped.track-write` | go to the bar before the last, RUN/STOP, CLEAR/RESET, RUN/STOP. Don't use DEL for this (H5) | code |
| T12 | Insert or delete a bar | `stopped.track-write` | go to the bar, **let FUNCTION go**, hold it again, press 16 (INS) or 15 (DEL). After an insert, write the new pattern in the bar (T10) | documented |
| T13 | Use more than 64 bars | `stopped.track-write` | write on past bar 64: the next tracks' memory is used, 256 bars at most. Track 8 alone holds 256. The group is that of the track you started in | documented; code (the group) |
| T14 | Follow another unit's clock | `stopped.pattern-play` | SYNC switch to INPUT; the other unit starts, stops and sets the tempo | documented |

## Take care

Patterns and tracks are changed in battery-backed memory **as you press the button**: there is no save step and no undo
[code; documented (the backup)]. PATTERN PLAY is the safe position: no button there writes anything, stopped or running
[code].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M15 | erases all instruments of the pattern, or of every pattern in the chain | documented; code |
| H2 | M33, M34, M35 | change the pattern playing. With a chain, that may not be the one you were looking at a moment ago | documented; code |
| H3 | M41, M42, M43 | overwrite the bar, or move the end or the return point of the track. With FUNCTION held while running, CLEAR/RESET and PATTERN GROUP **set** the D.C. and D.S. bars; they show them only when stopped | documented; code (with FUNCTION) |
| H4 | M30 | every bar of the track now plays the other group. It also happens when PATTERN GROUP goes down **before** FUNCTION to show the D.S. bar, the order one page of the manual gives | documented; code (the order) |
| H5 | M28, M29 | DEL on the D.C. bar or past it, and INS past it, don't stop at the end of the track: 256 bars are moved by one, **through up to three of the tracks that follow**. Neither moves the D.S. bar. The bars before the current one shift too. DEL on bar 1 of a one-bar track makes bar 256 its D.C. bar. INS in a track that fills its 64 bars pushes its last bar into the next track | code |
| H6 | M36, M37 | the SCALE switch is stored even if you only wanted to see the beats: set it first. Turning MODE to PATTERN WRITE with FUNCTION held stores it too. If FUNCTION is let go too soon after the last-step key, the key **writes a step** instead of the length | documented (the storing); code |
| H7 | Starting a track past its D.C. bar | it doesn't go back to bar 1 but plays on through what is in memory, up to bar 256. You are past the end after composing, or after TAP or a bar number too far; CLEAR/RESET cures it | code |
| H8 | Turning MODE to TRACK WRITE while running | TAP, CLEAR/RESET and PATTERN GROUP then write, but **not into the track the knob shows**: into the one the TRACK/INSTRUMENT knob was at when the unit last stopped, in any mode (track 1 if it hasn't stopped since power-on), at the bar last used. TAP stores a whole chain if one is playing, and only pattern numbers: the track keeps its own group. Stop first | code |
| H11 | Pressing CLEAR/RESET, PATTERN GROUP or TAP just before turning MODE to TRACK WRITE while running | a press already let go is still waiting, and then sets the D.C. or D.S. bar or stores the bar. Leave a whole step between the press and the turn | code |
| H9 | Tracks longer than 64 bars | use the memory of the tracks after them: bar 65 of track 1 is bar 1 of track 2 | documented; code |
| H10 | Changing batteries | the memory lasts about a minute without them | documented |

## Remote navigation

**No.** There is no MIDI, the MODE knob and the other buttons can't be worked from outside, and nothing sends the LEDs,
the mode, the pattern or the bar out: **a script can't read the panel** [code]. With the SYNC switch at OUTPUT it can follow
run/stop (DIN pin 1), the clock (pin 3), the TAP button (pin 4) and the low and high tom trigger jacks [documented]. A
controller can only work whatever the MODE knob was left on:

| ID | Signal | What it can do | Tag |
|---|---|---|---|
| N1 | DIN SYNC pin 1, run/stop, SYNC at INPUT | a level: high runs, low stops. Starting and stopping never write anything, in any mode | documented; code |
| N2 | DIN SYNC pin 3, clock, SYNC at INPUT | 24 pulses to a quarter note. Without it a started unit stands still | code; documented (the steps to a beat, the clock period) |
| N3 | DIN SYNC pin 4, TAP, in either position of the switch | the same as the button: moves on a bar or restarts. **It writes** while PATTERN WRITE or TRACK WRITE runs (M34, M41) | documented; code |
| N4 | Pedal jack | the same as RUN/STOP; each press changes over. DIN pin 1 shows which way, with SYNC at OUTPUT | documented |

- **Before connecting a controller**, set MODE by hand to PATTERN PLAY or TRACK PLAY: in those two no signal can change
  the memory [code].
- **Never hold DIN pin 2 high while switching on.** It is the ground pin, and by the schematic and the code a high level there
  starts a factory loader that overwrites all patterns and tracks ([midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md), L1–L7).
- **When lost at the panel:** let go of everything, set the SYNC switch to OUTPUT, press RUN/STOP if the RUN LED is on,
  and set MODE to PATTERN PLAY.

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. H5, H7 and H8 most need it: they come only from the program and a model of the board |
| Q2 | How safe turning MODE while running (M7–M10) is on a worn switch. By the schematic, between two positions the program can read only one of the two or PATTERN PLAY, and random turns in the model wrote nothing |
| Q3 | Which group lamp is I: the program starts with the one the board layout puts on the left, next to the label I [inferred] |
| Q4 | Whether switching off while a write position runs can damage the memory. Roland changed the power-on reset circuit during production, from serial 091500 |
