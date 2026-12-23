# Yamaha SU200: menu map

The front panel's modes and pages. There is one firmware and it shows no version. The rows come from the owner's
manual; **nothing was watched on a unit and no firmware was read.** The map is complete at the level of pages. The
effect buttons, ribbon and knobs change sound, not pages, so they are listed under Panel only. Where the manual
doesn't show a screen's text, "You see" says so.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route su200 STATE` prints a
route.

## Panel

24 pads (8 pads × three BANK buttons), function buttons, two EFFECT CONTROL knobs, a ribbon, a 2-line display. The
eight pads double as the Job-mode functions printed under them. Pad settings act on the last pad played.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | STANDBY/ON (rear) | power | none | documented |
| C2 | BANK A, BANK B, BANK C | choose the bank the pads play; in the pad-choice pages, choose the bank first | none | documented |
| C3 | pads 1–8 | play the pad's sample; in the pad-choice pages, choose a pad; in Job mode, the function printed under it: 1 SCALE, 2 TIME STRETCH, 3 COPY, 4 PAD VOL, 5 SAVE, 6 LOAD, 7 DELETE (card), 8 MIDI | a note on the receive channel, 36–76 white keys (pad play only) | documented; inferred (that notes act only in pad play) |
| C4 | JOB | into Job mode (all pads off first); again, out | none | documented |
| C5 | EXIT | back; pressed repeatedly, always ends in Pad-Play mode | none | documented |
| C6 | -1/NO, +1/YES | change the value shown; answer a question; tapped 3–4 times in Pad-Play mode, set the loop-track tempo | none | documented |
| C7 | REC | Sampling mode; pressed again there, toggles AUTO and MANUAL start | none | documented |
| C8 | RESMPL | Resampling mode | none | documented |
| C9 | START/STOP | arm, start and stop a recording | none | documented |
| C10 | LOOP TR PLAY | start and stop Loop-Track Play | Start / Stop with MIDI Sync = EXT | documented |
| C11 | HOLD | hold an effect on a pad; HOLD + pad moves it | none | documented |
| C12 | GATE/TRIGGER, ONE SHOT/LOOP, NORMAL/REVERSE | per-pad play settings, on the last pad played | none | documented |
| C13 | START POINT, END POINT, POINT CLEAR | set or clear the pad's start and end points, with knob 1 or -1/NO, +1/YES | none | documented |
| C14 | DELETE/EXTRACT | Delete mode; pressed again, Extract mode | none | documented |
| C15 | TIME, TAP | change one pad's tempo live, by tapping or knob 1; TIME again cancels | none | documented |
| C16 | AUDIO IN | pass the line input through the effects; in Job mode, the memory-protect page | none | documented |
| C17 | LOOP REMIX, SLICE, TECH MOD, DIST/LO-FI, DELAY, FILTER, SCRATCH | effects, one at a time; the ribbon scrubs with SCRATCH on | none | documented |
| C18 | EFFECT CONTROL 1, 2; ribbon; VOLUME | effect amounts, data entry (knob 1), level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: STANDBY/ON
    off --> init: BANK A, B and C held
    init --> play
    play --> loop_track: LOOP TR PLAY
    loop_track --> play: LOOP TR PLAY
    play --> sampling: REC
    play --> resample: RESMPL
    play --> delete: DELETE/EXTRACT
    delete --> extract: DELETE/EXTRACT
    play --> job: JOB
    job --> play: JOB or EXIT
    sampling --> play: EXIT or when done
    resample --> play: EXIT or when done
    delete --> play: EXIT or when done
    extract --> play: EXIT or when done
```

## States

### Play and power-on

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the Pad-Play display (the manual doesn't show its text) | (home) | pad play, effects, per-pad settings (C12, C13), loop-track tempo; with protection on, setting changes are lost at power-off | documented |
| S2 | `loop-track` | as `play`, the loop pads running at one tempo | LOOP TR PLAY | loop pads now act as mutes; one-shot pads play normally | documented |
| S3 | `init` | `Init` | power-on: BANK A+BANK B+BANK C | nothing: the internal memory is initialised | documented (a diagram only) |

### Sampling and resampling

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S4 | `sampling.which-pad` | `Which Pad?` | REC | AUTO or MANUAL start (REC again); STEREO/MONO and GRADE | documented |
| S5 | `sampling.overwrite` | `Delete B-1?` (bank and pad) | REC, a pad | +1/YES overwrites, -1/NO keeps it | documented |
| S6 | `sampling.ready` | `Press Start` | REC, a pad | the trigger level (knob 2, AUTO) | documented |
| S7 | `sampling.waiting` | `Waiting` and the time left | REC, a pad, START/STOP | nothing: AUTO start waits for sound | documented |
| S8 | `sampling.recording` | `Recording` and the time left | REC, a pad, START/STOP, sound above the trigger level | nothing | documented |
| S9 | `resample.which-pad` | `Which Pad?` | RESMPL | nothing: resampling is always mono, STD grade | documented |
| S10 | `resample.ready` | not shown in the manual | RESMPL, a pad | nothing | documented; inferred (a separate page) |
| S11 | `resample.recording` | not shown in the manual | RESMPL, a pad, START/STOP | nothing: play the pads to record them | documented |

### Delete and extract

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `delete.which-pad` | not shown in the manual | DELETE/EXTRACT | the pad (bank first) | documented |
| S13 | `delete.confirm` | `Delete C-1?` (bank and pad) | DELETE/EXTRACT, a pad | +1/YES deletes | documented |
| S14 | `extract.which-pad` | not shown in the manual | DELETE/EXTRACT x2 | the pad | documented |
| S15 | `extract.confirm` | `Extrct B-1?` (bank and pad) | DELETE/EXTRACT x2, a pad | +1/YES trims the sample to its start and end points | documented |

### Job mode

Job mode is entered with all pads off. Most jobs leave Job mode by themselves when they finish; settings pages are
left with JOB or EXIT.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S16 | `job.menu` | not shown in the manual | JOB | nothing: the pads choose a job | documented |
| S17 | `job.scale` | not shown in the manual | JOB, SCALE | the sample to spread over the 8 pads at the steps of a major scale (not HI grade) | documented |
| S18 | `job.time-stretch` | not shown in the manual | JOB, TIME STRETCH | the master pad, then the slave pad rebuilt to the master's tempo | documented |
| S19 | `job.copy` | not shown in the manual | JOB, COPY | the source pad, then the destination (bank first) | documented |
| S20 | `job.pad-vol` | `Vol Pad?`, then `PadVol` and the value | JOB, PAD VOL | the pad, then its volume (-1/NO, +1/YES or knob 1) | documented |
| S21 | `job.save` | not shown in the manual | JOB, SAVE | volume save or wave export (SAVE again changes the type), the sample, the file number | documented |
| S22 | `job.load` | not shown in the manual | JOB, LOAD | volume load or sample load, the volume, the pad | documented |
| S23 | `job.card-delete` | not shown in the manual | JOB, DELETE | the file to delete from the card | documented |
| S24 | `job.card-format` | `Format Card` | JOB, DELETE, +1/YES x2 | nothing: formats the card | documented |
| S25 | `job.midi-sync` | `Sync` and `INT` or `EXT` | JOB, MIDI | INT or EXT | documented |
| S26 | `job.midi-channel` | `MIDICh` and the channel or `Off` | JOB, MIDI, MIDI | 1–16 or Off | documented; inferred (how it is reached from the Sync page) |
| S27 | `job.protect` | `Prtct` and `on` or `off` | JOB, AUDIO IN | memory protection | documented |

### Messages

| ID | Text | When | Tag |
|---|---|---|---|
| E1 | `Battry Low!` | batteries low; memory protection goes on and Job mode is refused until they are changed | documented |
| E2 | `Keep PwrOn` | writing to memory or the card; don't switch off | documented |
| E3 | `Memory Full!` | sample memory ran out while recording | documented |
| E4 | `Protct ed` | a write was refused because memory protection is on | documented |
| E5 | `Illgal Data!` | at power-on, stored data was found damaged | documented |
| E6 | `Buffer Full!`, `MIDI Err!` | MIDI receive problems | documented |
| E7 | `No Card!`, `No File!`, `Card Full!`, `Write Err!`, `Bad Card!`, `Format Err!`, `Bad File!` | card errors | documented |
| E8 | `Empty Pad!`, `Same Pad!`, `Illgal Grade` | an operation on the wrong pad or grade | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | STANDBY/ON | `play` | shows `YAMAHA SU200` first | none | documented |
| M2 | `off` | power-on: BANK A+BANK B+BANK C | `init` | | none | documented |
| M3 | `init` | wait | `play` | | none | documented |
| M4 | `play` | a pad | same | plays it | a Note On, notes 36–76 (white keys) on the receive channel | documented |
| M5 | `play` | LOOP TR PLAY | `loop-track` | | `FA` (Start) with MIDI Sync = EXT | documented |
| M6 | `loop-track` | LOOP TR PLAY | `play` | | `FC` (Stop) with MIDI Sync = EXT | documented |
| M7 | `play` | REC | `sampling.which-pad` | all pads off | none | documented |
| M8 | `sampling.which-pad` | REC | same | toggles AUTO and MANUAL start | none | documented |
| M9 | `sampling.which-pad` | a pad | `sampling.overwrite` | the pad holds a sample | none | documented |
| M10 | `sampling.which-pad` | a pad | `sampling.ready` | the pad is empty | none | documented |
| M11 | `sampling.overwrite` | +1/YES | `sampling.ready` | | none | documented |
| M12 | `sampling.overwrite` | -1/NO | `sampling.which-pad` | keeps the sample | none | documented; inferred (where it returns) |
| M13 | `sampling.ready` | START/STOP | `sampling.waiting` | AUTO start | none | documented |
| M14 | `sampling.ready` | START/STOP | `sampling.recording` | MANUAL start | none | documented |
| M15 | `sampling.waiting` | sound above the trigger level | `sampling.recording` | | none | documented |
| M16 | `sampling.recording` | START/STOP | `play` | the sample is kept on the pad | none | documented |
| M17 | `sampling.*` | EXIT | `play` | | none | documented |
| M18 | `play` | RESMPL | `resample.which-pad` | all pads off | none | documented |
| M19 | `resample.which-pad` | a pad | `resample.ready` | an empty pad, or a full one after +1/YES to `Delete C-1?` | none | documented |
| M20 | `resample.ready` | START/STOP | `resample.recording` | | none | documented |
| M21 | `resample.recording` | START/STOP | `play` | | none | documented |
| M22 | `resample.*` | EXIT | `play` | | none | documented |
| M23 | `play` | DELETE/EXTRACT | `delete.which-pad` | all pads off | none | documented |
| M24 | `delete.which-pad` | DELETE/EXTRACT | `extract.which-pad` | | none | documented |
| M25 | `extract.which-pad` | DELETE/EXTRACT | `delete.which-pad` | | none | documented |
| M26 | `delete.which-pad` | a pad | `delete.confirm` | | none | documented |
| M27 | `delete.confirm` | +1/YES | `play` | deletes the sample | none | documented |
| M28 | `extract.which-pad` | a pad | `extract.confirm` | | none | documented |
| M29 | `extract.confirm` | +1/YES | `play` | trims the sample | none | documented; inferred (where it ends) |
| M30 | `delete.*`, `extract.*` | EXIT | `play` | | none | documented |
| M31 | `play` | JOB | `job.menu` | all pads off; refused while `Battry Low!` | none | documented |
| M32 | `job.menu` | SCALE | `job.scale` | | none | documented |
| M33 | `job.menu` | TIME STRETCH | `job.time-stretch` | | none | documented |
| M34 | `job.menu` | COPY | `job.copy` | | none | documented |
| M35 | `job.menu` | PAD VOL | `job.pad-vol` | | none | documented |
| M36 | `job.menu` | SAVE | `job.save` | | none | documented |
| M37 | `job.menu` | LOAD | `job.load` | | none | documented |
| M38 | `job.menu` | DELETE | `job.card-delete` | | none | documented |
| M39 | `job.card-delete` | +1/YES x2 | `job.card-format` | | none | documented |
| M40 | `job.menu` | MIDI | `job.midi-sync` | | none | documented |
| M41 | `job.midi-sync` | MIDI | `job.midi-channel` | | none | inferred |
| M42 | `job.menu` | AUDIO IN | `job.protect` | | none | documented |
| M43 | `job.*` | JOB | `play` | | none | documented |
| M44 | `job.*` | EXIT | `play` | from a job's first page; deeper pages go back one step | none | documented; inferred (the levels) |
| M45 | `job.time-stretch`, `job.copy`, `job.save`, `job.load`, `job.card-delete`, `job.card-format` | finish the job | `play` | the job runs, then the unit leaves Job mode | none | documented |
| M46 | `job.scale` | choose the sample | `play` | the pads now play it as a scale | none | documented; inferred (where it ends) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Record a sample | `sampling.which-pad` | choose a pad, START/STOP, play the source, START/STOP | documented |
| T2 | Follow an external clock | `job.midi-sync` | set EXT; JOB; send clock and Start | documented |
| T3 | Set the MIDI channel | `job.midi-channel` | -1/NO, +1/YES; JOB | documented |
| T4 | Back up everything | `job.save` | volume save to a card | documented |
| T5 | Unlock writing | `job.protect` | set off | documented |
| T6 | Trim a loop to its points | `extract.which-pad` | choose the pad, +1/YES | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `init` | the internal memory is initialised; without a card backup the factory samples are gone | documented; inferred (what is lost) |
| K2 | `job.card-format` | formats the card | documented |
| K3 | `delete.confirm`, M27 | deletes a pad's sample from internal memory | documented |
| K4 | `extract.confirm`, M29 | cuts the sample permanently | documented |
| K5 | `sampling.overwrite`, M11 | the old sample is deleted | documented |
| K6 | `job.card-delete` | deletes a file from the card | documented |
| K7 | `job.time-stretch`, `job.copy`, `job.load` | overwrite a pad's sample | documented |

Whatever the page: never switch off while `Keep PwrOn` shows; it can damage the stored data (`Illgal Data!` at
the next start) (documented).

## Remote navigation

No. The only messages received are notes (pad presses in Pad-Play mode), clock, Start and Stop; nothing is sent back,
so a script can neither move between pages nor see where the unit is. EXIT pressed a few times always returns to
`play`, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | The text of the Pad-Play display and of the Job-mode pages the manual doesn't show |
| Q2 | Do MIDI notes choose a pad on the `Which Pad?` pages? |
| Q3 | How the MIDI Sync and MIDI channel pages are stepped between |
| Q4 | Whether any hidden page (version, test) exists: no firmware was read |
