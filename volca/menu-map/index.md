# Korg volca bass and volca beats: menu map

Neither unit has menus. The panel has **modes**, chosen by a button or by FUNC + a button, and the four-character
display names the mode. A second set of modes is reached only by **holding keys at power-on**. States starting `bass.`
are the volca bass, states starting `beats.` the volca beats.

For bass 1.02 and beats 1.04, from the owner's manuals, the bass service manual and the firmware. No unit was examined.
Every mode the key handlers know is here; the beats' factory test is one closed box, because its program is in no
update file. "Code" for the display text means the text the firmware writes, not a photograph of it. Sound knobs don't
change the state and are left out. The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## What the two share

- **FUNC and MEMORY are held, not toggled**, and so is MUTE on the beats. The mode lasts while the button is down.
  Below, `hold FUNC` and `release FUNC` are steps of their own; `FUNC` alone is a press. [code; the manuals describe
  holding FUNC, but MEMORY and MUTE as presses]
- **The transport is separate from the mode.** PLAY and REC work in every mode except step recording, and the mode
  stays on. So `bass.transport.*` and `beats.transport.*` are listed as seen from the start mode. [code]
- **Three modes stay on until FUNC is pressed**: active step, step recording, and slide edit (bass) or step jump
  (beats). The button used to enter blinks together with FUNC. Pressing FUNC ends the mode at once, so pressing the
  same chord again enters it afresh instead of switching it off. [documented (FUNC leaves); code (the rest)]
- **STEP MODE is remembered** under FUNC, MEMORY, active step and step recording: leaving them puts you back in step
  mode if it was on. Slide edit and step jump switch it off. [code]
- **Memories, MIDI channel and global settings are kept in RAM** and reach flash only when the unit is switched off
  with its switch, or by auto power-off. Pulling the power loses them. [code]
- Neither unit has the mode other volcas call flux. [documented; code]
- **Each step key has two lights**: the key itself, and an LED below it. Modes light the keys. The running light, the
  FUNC settings, the selected part (beats) and the battery use the LEDs below. [documented; code]
- **Two modes look like transport states**: PLAY blinking means active step, not a pause, and REC blinking
  **with** FUNC means step recording, not record-ready. The display settles it. [code]

Keys held at power-on are the same on both. The match is exact: with any other key down as well, or a step key touched,
the unit starts normally.

| ID | Held at power-on | What it does | Tag |
|---|---|---|---|
| K1 | REC | shows the versions | documented (update guide); code |
| K2 | FUNC | global settings | documented; code |
| K3 | MEMORY | MIDI channel | documented; code |
| K4 | FUNC+MEMORY | offers to restore the factory sequences | documented; code |
| K5 | FUNC+PLAY | firmware update, only to a **newer** version; erases the memories while it runs (H8) | documented (the keys); code (an equal version is refused) |
| K6 | MEMORY+PLAY | firmware update **without the version check**; erases the memories while it runs (H8) | code |
| K7 | FUNC+REC | reprograms the touch-panel controller if the stored image is newer than what it runs | code |
| K8 | MEMORY+REC | reprograms the touch-panel controller **always**. The unit also does this by itself if the panel doesn't answer at power-on | code |
| K9 | PLAY+REC and one of five other keys | factory test: VCO1, VCO2, VCO3, FUNC or MEMORY on the bass; PART <, PART >, MUTE, FUNC or MEMORY on the beats | documented (PLAY+REC+VCO2 on the bass); code (all ten) |

## Panel

Notes and the sound knobs can be worked over MIDI; see [midi-documented.md](https://wiki.jamtronix.com/volca/midi-documented/index.md). No button can in normal running.

### Both

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power switch | hold about 1 s until `OFF` shows (the code waits about 0.4 s). In normal running **this writes the memories and settings to flash**, with REC lit meanwhile | none | documented; code (the write, the time) |
| C2 | PLAY, REC, FUNC, MEMORY, STEP MODE | the modes: see Moves | none | documented |

### volca bass

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C3 | STEP 1–16 | keyboard, or the 16 steps, or a setting while FUNC or MEMORY is down | as a keyboard: notes | documented |
| C4 | OCTAVE | a knob: the keyboard's octave | CC 40 | documented |
| C5 | VCO1, VCO2, VCO3 | choose the oscillator to play and edit; a grouped one brings its whole group | none | documented; code (the group) |
| C6 | FUNC+VCO1, FUNC+VCO2, FUNC+VCO3 | mute or unmute it; with FUNC down the lit buttons are the unmuted ones | none | documented; code |
| C7 | FUNC+STEP 1–3 | group: three separate, 1+2 and 3, all three. Kept in the sequence | none | documented; code (kept) |
| C8 | FUNC+STEP 4–6 | LFO to amp, pitch, cutoff | none | documented |
| C9 | FUNC+STEP 7 | LFO wave: lit square, unlit triangle | none | documented |
| C10 | FUNC+STEP 8–10 | wave of VCO1, 2, 3: lit square, unlit saw | none | documented |
| C11 | FUNC+STEP 11, 12 | sustain; EG to amp | none | documented |
| C12 | FUNC+STEP 13 | clears the slides of the selected VCO; `S.LId` shows for about 1 s | none | documented; code |
| C13 | FUNC+STEP 14 | resets the active steps; `A.StP`. The manual says it turns them **off**, for the selected VCO; the code turns every step **on**, for all three | none | documented and code disagree |
| C14 | FUNC+STEP 15 | erases the selected VCO's sequence and its slides; `PArt` | none | documented; code |
| C15 | FUNC+STEP 16 | erases all three and their slides, and sets all active steps on; `ALL` | none | documented; code |
| C26 | FUNC + LFO RATE | a rate locked to the tempo, in nine doublings; `r` and the value show for about 1 s. Not in the manual | none | code |

C8–C11 are **not stored** anywhere: each power-on starts with settings 6 and 10 lit, and 1 for the group unless
the sequence says otherwise [code].

### volca beats

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C16 | STEP 1–10 | the parts: kick, snare, lo tom, hi tom, closed hat, open hat, clap, claves, agogo, crash. Playing one also **selects** it | notes | documented (the parts); code (it selects) |
| C17 | STEP 1–16 | in step mode, the steps of the selected part | none | documented |
| C18 | PART <, PART > | select the part, going round from 1 to 10. In step recording: back and forward | none | documented; code (round) |
| C19 | FUNC+STEP 1–10 | select a part without playing it | none | documented |
| C20 | FUNC+STEP 11, 12 | arm motion recording of STUTTER TIME and DEPTH; of PCM SPEED. Each switches itself off after one pass | none | documented |
| C21 | FUNC+STEP 13 | stutter on all parts instead of the selected one. Kept in the sequence | none | documented; code (kept) |
| C22 | FUNC+STEP 14 | all active steps on; `A.StP` shows for about 1 s | none | documented; code |
| C23 | FUNC+STEP 15 | erases the selected part; `PArt` | none | documented; code |
| C24 | FUNC+STEP 16 | erases all parts, sets all active steps on, switches stutter on all parts (C21) on and motion recording off; `ALL` | none | documented; code |
| C25 | PART LEVEL, PCM SPEED | act on the selected part; after a part change the level waits until the knob is turned. PCM SPEED does nothing unless the part is clap, claves, agogo or crash | CC 40–49, 50–53 | documented |
| C27 | FUNC + STUTTER TIME | one of eleven times locked to the tempo; `St.` and the value show for about 1 s. Not in the manual | none | code |

On both units, repeating a clear (C12–C15, C22–C24) straight away brings the old contents back [documented (bass);
code].

## Overview

```mermaid
stateDiagram-v2
    off --> bass_mode_keyboard: power on
    off --> bass_boot: power on, keys held
    off --> bass_test: PLAY, REC and a third key held
    bass_mode_keyboard --> bass_transport: PLAY or REC
    bass_mode_keyboard --> bass_mode_func: hold FUNC
    bass_mode_keyboard --> bass_mode_step: STEP MODE
    bass_mode_keyboard --> bass_mode_slide: FUNC+STEP MODE
    bass_mode_keyboard --> bass_mode_active_step: FUNC+PLAY
    bass_mode_keyboard --> bass_mode_step_rec: FUNC+REC
    bass_mode_keyboard --> bass_mode_load: hold MEMORY
    bass_mode_keyboard --> bass_mode_save: FUNC+MEMORY
    off --> beats_mode_live: power on
    off --> beats_boot: power on, keys held
    off --> beats_test: PLAY, REC and a third key held
    beats_mode_live --> beats_transport: PLAY or REC
    beats_mode_live --> beats_mode_func: hold FUNC
    beats_mode_live --> beats_mode_mute: hold MUTE
    beats_mode_func --> beats_mode_solo: hold MUTE
    beats_mode_live --> beats_mode_step: STEP MODE
    beats_mode_live --> beats_mode_step_jump: FUNC+STEP MODE
    beats_mode_live --> beats_mode_active_step: FUNC+PLAY
    beats_mode_live --> beats_mode_step_rec: FUNC+REC
    beats_mode_live --> beats_mode_load: hold MEMORY
    beats_mode_live --> beats_mode_save: FUNC+MEMORY
```

## States

### volca bass

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `bass.mode.keyboard` | `notE`; STEP MODE and FUNC dark; the VCO LEDs show what is selected | (home) | nothing; the steps play notes | documented; code (text) |
| S2 | `bass.mode.step` | `StEP`; STEP MODE lit; a key is lit where the selected VCO plays | STEP MODE | steps on and off. An empty step can't be switched on | documented; code (text) |
| S3 | `bass.mode.func` | `Func`; FUNC lit; the LEDs below steps 1–12 show the settings, the VCO buttons the **unmuted** VCOs | hold FUNC | C6–C15 | documented; code (text) |
| S4 | `bass.mode.slide` | `SLId`; STEP MODE and FUNC blink; a lit key slides into the next step | FUNC+STEP MODE | slide per step | documented; code (text) |
| S5 | `bass.mode.active-step` | `A.StP`; PLAY and FUNC blink, **even when stopped**; a lit key is played, a dark one skipped | FUNC+PLAY | active steps | documented; code (text) |
| S6 | `bass.mode.step-rec` | `S.rEc`; REC and FUNC blink; the LED below the current step, starting at 1 | FUNC+REC | the note of each step | documented; code (text) |
| S7 | `bass.mode.load` | `LoAd`; MEMORY lit; keys 1–8 lit, the last memory used **blinks**. After a load only the loaded one is lit | hold MEMORY | nothing | documented; code (text, keys, and that it is a hold) |
| S8 | `bass.mode.save` | `SAVE`; keys 1–8 lit, the last memory used blinks; once MEMORY is let go, MEMORY and FUNC blink too | FUNC+MEMORY | nothing | documented; code (text, LEDs) |
| S9 | `bass.transport.playing` | PLAY lit; a light runs along the LEDs below the steps | PLAY | as the mode | documented; code |
| S10 | `bass.transport.rec-ready` | REC blinks **and FUNC does not**; stopped | REC | nothing | documented; code |
| S11 | `bass.transport.recording` | PLAY and REC lit; the light runs | REC, PLAY | what you play is written | documented; code |
| S12 | `bass.boot.version` | PLAY blinks; the display alternates every 3 s: system version, then `P` and the panel's version | power-on: REC | nothing | documented (update guide); code |
| S13 | `bass.boot.global` | `GLob.`; PLAY and REC blink; keys 1–8 show the settings | power-on: FUNC | the eight global settings (below) | documented; code (text) |
| S14 | `bass.boot.midi-channel` | `Ch` and the number; its key lit; PLAY and REC blink | power-on: MEMORY | the MIDI channel, steps 1–16 | documented; code (text) |
| S15 | `bass.boot.factory-reset` | `Ld.Pr`; PLAY and REC blink | power-on: FUNC+MEMORY | nothing | documented; code |
| S16 | `bass.boot.update` | `UPdt`; waits for the update audio at SYNC IN; the steps then show progress. `End` when done: switch off. An error blinks the knobs and alternates `Err` with a reason | power-on: FUNC+PLAY | nothing | documented; code |
| S17 | `bass.boot.update-any` | `UPdt.`, with a last dot: the only sign that the version check is off | power-on: MEMORY+PLAY | nothing | code |
| S18 | `bass.boot.panel-update` | `P.LSt` and PLAY blinking if the panel is up to date, else as `bass.boot.panel-force` | power-on: FUNC+REC | nothing | code |
| S19 | `bass.boot.panel-force` | ends with `P.End`, or `P.Er.` and a digit, and stays there | power-on: MEMORY+REC | nothing | code |
| S20 | `bass.test.main.internal` | `tESt`, then `0.n` (inspection, step). Moves on by itself if it passes | power-on: PLAY+REC+VCO2 | nothing | documented; code |
| S21 | `bass.test.main.leds` | the versions, all LEDs together, the buttons, a slide along the touch strip, the key LEDs one by one, then the display's segments | power-on: PLAY+REC+VCO2, VCO1+FUNC | nothing | documented; code |
| S22 | `bass.test.main.knobs` | `3.n` | power-on: PLAY+REC+VCO2, VCO1+FUNC x2 | nothing | documented; code |
| S23 | `bass.test.main.sync` | `4.n`; SYNC OUT to SYNC IN: the cable must be **out** at 4.1 and **in** from 4.2 | power-on: PLAY+REC+VCO2, VCO1+FUNC x3 | nothing | documented; code |
| S24 | `bass.test.main.audio` | `5.n` | power-on: PLAY+REC+VCO2, VCO1+FUNC x4 | nothing | documented; code |
| S25 | `bass.test.main.power-off` | `15.n`; the last one | power-on: PLAY+REC+VCO2, VCO1+FUNC x5 | nothing | documented; code |
| S26 | `bass.test.standby` | **all LEDs blink**; the inspection number. Entered by hand, or by itself after an error | power-on: PLAY+REC+VCO2, VCO1+VCO2 | nothing | documented; code |
| S27 | `bass.test.choose` | `tESt`; VCO1–VCO3 and FUNC blink: waits for one of them | power-on: PLAY+REC+MEMORY | which inspections to run | code |
| S28 | `bass.test.other` | as `bass.test.main.internal`, with another list of inspections (below) | power-on: PLAY+REC+VCO3 | nothing | code |

### volca beats

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S29 | `beats.mode.live` | `LIVE`; STEP MODE, FUNC and MUTE dark | (home) | nothing; steps 1–10 play the parts | documented; code (text) |
| S30 | `beats.mode.step` | `StEP`; STEP MODE lit; a key is lit where the selected part plays | STEP MODE | steps on and off | documented; code (text) |
| S31 | `beats.mode.func` | `Func`; FUNC lit (the manual also says it blinks); the LEDs below the steps show the selected part and settings 11–13 | hold FUNC | C19–C24 | documented; code (text) |
| S32 | `beats.mode.mute` | `MutE`; MUTE lit; a lit key is a part that **sounds** | hold MUTE | mutes, steps 1–10 | documented; code (text, and that it is a hold) |
| S33 | `beats.mode.solo` | `SoLo`; MUTE lit; the keys as in mute | hold FUNC, hold MUTE | the one part that sounds, steps 1–10 | code |
| S34 | `beats.mode.step-jump` | `StP.J`; STEP MODE and FUNC blink | FUNC+STEP MODE | which step plays next | documented; code (text) |
| S35 | `beats.mode.active-step` | `A.StP`; PLAY and FUNC blink, **even when stopped**; a lit key is played, a dark one skipped | FUNC+PLAY | active steps | documented; code (text) |
| S36 | `beats.mode.step-rec` | `S.rEc`; REC and FUNC blink; the LED below the current step, starting at 1; lit keys are the parts on it | FUNC+REC | the parts on each step | documented; code (text) |
| S37 | `beats.mode.load` | `LoAd`; MEMORY lit; keys 1–8 lit, the last memory used **blinks**. After a load only the loaded one is lit | hold MEMORY | nothing | documented; code (text, keys, and that it is a hold) |
| S38 | `beats.mode.save` | `SAvE`; keys 1–8 lit, the last memory used blinks; once MEMORY is let go, MEMORY and FUNC blink too | FUNC+MEMORY | nothing | documented; code (text, LEDs) |
| S39 | `beats.transport.playing` | PLAY lit; a light runs along the LEDs below the steps | PLAY | as the mode | documented; code |
| S40 | `beats.transport.rec-ready` | REC blinks **and FUNC does not**; stopped | REC | nothing | documented; code |
| S41 | `beats.transport.recording` | PLAY and REC lit; the light runs | REC, PLAY | what you play is written | documented; code |
| S42 | `beats.boot.version` | as the bass, with a third number, `E` and the version of the second flash bank (`----` if it has none) | power-on: REC | nothing | documented (update guide); code (the third number) |
| S43 | `beats.boot.global` | `GLob`; PLAY and REC blink; keys 1–8 show the settings | power-on: FUNC | the eight global settings (below) | documented; code (text) |
| S44 | `beats.boot.midi-channel` | `Ch` and the number; its key lit; PLAY and REC blink | power-on: MEMORY | the MIDI channel, steps 1–16 | documented; code (text) |
| S45 | `beats.boot.factory-reset` | `Ld.Pr`; PLAY and REC blink | power-on: FUNC+MEMORY | nothing | documented; code |
| S46 | `beats.boot.update` | `UPdt`; as the bass | power-on: FUNC+PLAY | nothing | documented; code |
| S47 | `beats.boot.update-any` | `UPdt.`, with a last dot | power-on: MEMORY+PLAY | nothing | code |
| S48 | `beats.boot.panel-update` | `P.LSt` if the panel is up to date, else as `beats.boot.panel-force` | power-on: FUNC+REC | nothing | code |
| S49 | `beats.boot.panel-force` | as the bass | power-on: MEMORY+REC | nothing | code |
| S50 | `beats.test` | unknown: the program is in the second flash bank, which no update file carries | power-on: PLAY+REC+PART > | unknown | code (that it is entered) |

### Global settings

Steps 1–8 in `bass.boot.global` and `beats.boot.global`. The display shows the new value for a moment. (documented;
code for the display text, which differs from the manual's only in dots and capitals)

All rows: documented (the manual); code for the display text, unless a row says otherwise.

| ID | Step | Setting | Key lit | Key unlit | From the factory |
|---|---|---|---|---|---|
| G1 | 1 | auto power-off after 4 hours | on, `AP.on` | off, `AP.oF` | on |
| G2 | 2 | battery type | NiMH, `bt.nH` | alkaline, `bt.AL` | alkaline |
| G3 | 3 | SYNC OUT polarity | fall, `So.Lo` | rise, `So.HI` | rise |
| G4 | 4 | SYNC IN polarity | fall, `SI.Lo` | rise, `SI.HI` | rise |
| G5 | 5 | tempo range | full, 10–600, `tP.FL` | narrow, 56–240, `tP.nr` | narrow |
| G6 | 6 | MIDI Clock Src | Auto, `CL.At` | Internal, `CL.In` | Auto |
| G7 | 7 | MIDI RX ShortMessage (notes, CCs) | on, `St.on` | off, `St.oF` | on |
| G8 | 8 | steps per sync pulse | 1, `StP.1` | 2, `StP.2` | 2 |

### Which inspections the bass test runs

The third key picks the list (code; the second row is also the service manual's order). In `bass.test.choose` the key
is pressed after `tESt` appears. What each number tests is in [boot-and-firmware.md](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md).

All rows: code, unless a row says otherwise.

| ID | Held with PLAY and REC | Pressed in `bass.test.choose` | Inspections |
|---|---|---|---|
| L1 | VCO1 | | 0, 7, 15 |
| L2 | VCO2, or FUNC | VCO3 | 0, 1, 3, 4, 5, 15 |
| L3 | VCO3 | | 0, 1, 3, 4, 15 |
| L4 | | VCO1 | 0, 1, 3, 4, 6, 7, 15 |
| L5 | | VCO2 | 0, 1, 15 |
| L6 | | FUNC | 0, 13, 15 (13 reads out the VCO self-tuning table: VCO, reference point, value in per cent; FUNC steps through all twelve) |
| L7 | | no key; only the message in N5 | 0, 14, 15 |

Inspections 2 and 8 of the service manual are empty in 1.02 and in no list. 13 isn't in the manual.

## Moves

### volca bass

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `bass.mode.keyboard` | the name scrolls past and the LEDs below the steps show the battery while the VCOs tune themselves; wait for `notE` | none | documented; code |
| M2 | `bass.mode.keyboard`, `bass.transport.*`, `bass.mode.slide`, `bass.mode.active-step` | STEP MODE | `bass.mode.step` | from slide or active step it ends that mode first; if step mode was on before active step, you land in the keyboard instead | none | documented; code |
| M3 | `bass.mode.step` | STEP MODE | `bass.mode.keyboard` | | none | documented |
| M4 | `bass.mode.*`, `bass.transport.*` | hold FUNC | `bass.mode.func` | ends slide, active step, step recording and a waiting save. If MEMORY was down first, its mode ends | none | documented; code |
| M5 | `bass.mode.func` | release FUNC | `bass.mode.keyboard` | or step mode if it was on | none | documented; code |
| M6 | `bass.mode.slide`, `bass.mode.active-step`, `bass.mode.step-rec` | FUNC | `bass.mode.keyboard` | or step mode, if it was on before active step or step recording | none | documented; code |
| M7 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.active-step`, `bass.mode.step-rec`, `bass.transport.*` | FUNC+STEP MODE | `bass.mode.slide` | step mode is switched off for good | none | documented; code |
| M8 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.step-rec`, `bass.transport.*` | FUNC+PLAY | `bass.mode.active-step` | doesn't start or stop playback | none | documented; code |
| M9 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | FUNC+REC | `bass.mode.step-rec` | stops playback and recording | none | documented; code |
| M10 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | hold MEMORY | `bass.mode.load` | ignored in step recording. From a waiting save it goes to load | none | documented; code |
| M11 | `bass.mode.load` | release MEMORY | `bass.mode.keyboard` | or the mode it was pressed in | none | code |
| M12 | `bass.mode.load` | STEP 1–8 | same | loads that memory; `Mry n` shows for about 4 s. Keep MEMORY down. Playing: from the next step, without losing its place, and recording ends. Steps 9–16 do nothing | none; see N3 | documented; code |
| M13 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | FUNC+MEMORY | `bass.mode.save` | **FUNC first.** Both may then be let go: it waits for a step. From step recording too, since FUNC ends that first | none | documented; code |
| M14 | `bass.mode.save` | STEP 1–8 | `bass.mode.keyboard` | saves there; `SAVE` shows for about 1 s. Leaves once MEMORY and FUNC are up. Playing: saved at the next step | none | documented; code |
| M15 | `bass.mode.save` | FUNC | `bass.mode.keyboard` | without saving, while it waits with both buttons up | none | code |
| M16 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step` | PLAY | `bass.transport.playing` | always from the first step; the mode stays on | Start FA and a running clock, see N2 | documented; code |
| M17 | `bass.transport.playing`, `bass.transport.recording` | PLAY | `bass.mode.keyboard` | stops, and ends recording too | Stop FC, see N2 | documented; code |
| M18 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step` | REC | `bass.transport.rec-ready` | | none | documented |
| M19 | `bass.transport.rec-ready` | REC | `bass.mode.keyboard` | | none | code |
| M20 | `bass.transport.rec-ready` | PLAY | `bass.transport.recording` | | none | documented |
| M21 | `bass.transport.rec-ready` | STEP 1–16 | `bass.transport.recording` | **the first note played starts it too** (from the keyboard, not step mode) | any note on the unit's channel, in any mode | code |
| M22 | `bass.transport.playing` | REC | `bass.transport.recording` | from the current step | none | documented |
| M23 | `bass.transport.recording` | REC | `bass.transport.playing` | plays on | none | documented |
| M24 | `bass.mode.step-rec` | STEP 1–16 | same | writes the note; letting go moves to the next step | a note on the unit's channel; note off moves on | documented; code |
| M25 | `bass.mode.step-rec` | PLAY | same | plays the step, moves on | none | documented; code |
| M26 | `bass.mode.step-rec` | REC | same | **clears** the step, moves on | none | documented; code |
| M27 | `bass.mode.func` | STEP 13–16 | same | clears (C12–C15) | none | documented; code |
| M28 | `off` | power-on: REC | `bass.boot.version` | | none | documented (update guide); code |
| M29 | `off` | power-on: FUNC | `bass.boot.global` | | none | documented; code |
| M30 | `off` | power-on: MEMORY | `bass.boot.midi-channel` | | none | documented; code |
| M31 | `off` | power-on: FUNC+MEMORY | `bass.boot.factory-reset` | | none | documented; code |
| M32 | `off` | power-on: FUNC+PLAY | `bass.boot.update` | | none | documented; code |
| M33 | `off` | power-on: MEMORY+PLAY | `bass.boot.update-any` | | none | code |
| M34 | `off` | power-on: FUNC+REC | `bass.boot.panel-update` | | none | code |
| M35 | `off` | power-on: MEMORY+REC | `bass.boot.panel-force` | | none | code |
| M36 | `bass.boot.global`, `bass.boot.midi-channel` | REC | `bass.mode.keyboard` | keeps the changes and starts. The manual calls it a restart | none | documented; code (the MIDI channel) |
| M37 | `bass.boot.global`, `bass.boot.midi-channel`, `bass.boot.factory-reset` | PLAY | `bass.mode.keyboard` | drops the changes and starts | none | documented; code (the MIDI channel) |
| M38 | `bass.boot.factory-reset` | REC | `bass.mode.keyboard` | **replaces all 8 memories** | none | documented; code |
| M39 | `bass.boot.version` | PLAY | `bass.mode.keyboard` | | none | code |
| M40 | `bass.boot.panel-update` | PLAY | `bass.mode.keyboard` | only if it shows `P.LSt` | none | code |
| M41 | `off` | power-on: PLAY+REC+VCO2 | `bass.test.main.internal` | let go when `tESt` shows. FUNC instead of VCO2 does the same | none | documented; code |
| M42 | `off` | power-on: PLAY+REC+VCO1 | `bass.test.other` | list L1 | none | code |
| M43 | `off` | power-on: PLAY+REC+VCO3 | `bass.test.other` | list L3 | none | code |
| M44 | `off` | power-on: PLAY+REC+MEMORY | `bass.test.choose` | | none | code |
| M45 | `bass.test.choose` | VCO3 | `bass.test.main.internal` | list L2 | none | code |
| M46 | `bass.test.choose` | VCO1 | `bass.test.other` | list L4 | none | code |
| M47 | `bass.test.choose` | VCO2 | `bass.test.other` | list L5 | none | code |
| M48 | `bass.test.choose` | FUNC | `bass.test.other` | list L6 | none | code |
| M49 | `bass.test.choose` | remote: step key | `bass.test.other` | list L7, the touch-sensor readout: no key gives it. 01 to 03 give list L4 | `F0 42 22 22 03 00 F7` | code |
| M50 | `bass.test.main.*` | VCO1+FUNC | next | leaves the inspection unfinished | `F0 42 22 22 03 02 F7` | documented; code |
| M51 | `bass.test.main.*` | VCO1+VCO3 | prev | | `F0 42 22 22 03 03 F7` | documented; code |
| M52 | `bass.test.main.*`, `bass.test.other` | FUNC | same | the next step; after the last one, the next inspection. In inspection 3, and at 4.2, straight to the next inspection; at 4.3 and 4.5 only VCO2 goes on (or this message) | `F0 42 22 22 03 00 F7` | documented; code |
| M53 | `bass.test.main.*`, `bass.test.other` | VCO3 | same | the step before; in inspection 3, and at 4.2, the inspection before; ignored at 4.3 and 4.5 | `F0 42 22 22 03 01 F7` | documented; code |
| M54 | `bass.test.main.*`, `bass.test.other` | VCO1+VCO2 | `bass.test.standby` | | none | documented; code |
| M55 | `bass.test.standby` | VCO2 | `bass.test.main.*` | runs the inspection shown, in whichever list was chosen | `F0 42 22 22 03 00 F7` | documented; code |
| M56 | `bass.test.standby` | VCO1+FUNC | same | shows the next inspection, VCO1+VCO3 the one before. The manual gives FUNC and VCO3 **alone**; the code ignores those here | `F0 42 22 22 03 02 F7` | documented and code disagree |
| M57 | `bass.test.standby` | VCO1+VCO2 | same | after an error: the inspection, then the two error values. One line of the manual gives MEMORY+STEP MODE instead, which the code doesn't have | `F0 42 22 22 03 01 F7` | documented; code |

### volca beats

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M58 | `off` | power-on | `beats.mode.live` | the name scrolls past and the LEDs below the steps show the battery; wait for `LIVE` | none | documented; code |
| M59 | `beats.mode.live`, `beats.transport.*`, `beats.mode.step-jump`, `beats.mode.active-step` | STEP MODE | `beats.mode.step` | from step jump or active step it ends that mode first; if step mode was on before active step, you land in live instead. While MUTE or MEMORY is held it ends that hold too | none | documented; code |
| M60 | `beats.mode.step` | STEP MODE | `beats.mode.live` | | none | documented |
| M61 | `beats.mode.*`, `beats.transport.*` | hold FUNC | `beats.mode.func` | ends step jump, active step, step recording and a waiting save. If MEMORY or MUTE was down first, its mode ends | none | documented; code |
| M62 | `beats.mode.func` | release FUNC | `beats.mode.live` | or step mode if it was on | none | documented; code |
| M63 | `beats.mode.step-jump`, `beats.mode.active-step`, `beats.mode.step-rec` | FUNC | `beats.mode.live` | or step mode, if it was on before active step or step recording | none | documented; code |
| M64 | `beats.mode.live`, `beats.mode.step`, `beats.mode.active-step`, `beats.mode.step-rec`, `beats.transport.*` | FUNC+STEP MODE | `beats.mode.step-jump` | step mode is switched off for good | none | documented; code |
| M65 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.step-rec`, `beats.transport.*` | FUNC+PLAY | `beats.mode.active-step` | doesn't start or stop playback | none | documented; code |
| M66 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | FUNC+REC | `beats.mode.step-rec` | stops playback and recording | none | documented; code |
| M67 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | hold MUTE | `beats.mode.mute` | ignored in step recording | none | documented; code |
| M68 | `beats.mode.mute`, `beats.mode.solo` | release MUTE | `beats.mode.live` | or the mode it was pressed in. The mutes stay | none | code |
| M69 | `beats.mode.func` | hold MUTE | `beats.mode.solo` | **FUNC first**, the other way round gives FUNC. FUNC may then be let go | none | code |
| M70 | `beats.mode.mute` | STEP 1–10 | same | mutes or unmutes that part | none | documented |
| M71 | `beats.mode.solo` | STEP 1–10 | same | only that part sounds; the same step again unmutes all | none | code |
| M72 | `beats.mode.mute`, `beats.mode.solo` | STEP 16 | same | unmutes all; again: the earlier mutes return | none | documented (unmutes); code |
| M73 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | hold MEMORY | `beats.mode.load` | ignored in step recording. From a waiting save it goes to load | none | documented; code |
| M74 | `beats.mode.load` | release MEMORY | `beats.mode.live` | or the mode it was pressed in | none | code |
| M75 | `beats.mode.load` | STEP 1–8 | same | loads that memory; `Mry n` shows for about 4 s. Keep MEMORY down. Playing: at the next step, and recording ends | none; see N3 | documented; code |
| M76 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | FUNC+MEMORY | `beats.mode.save` | **FUNC first.** Both may then be let go: it waits for a step. From step recording too, since FUNC ends that first | none | documented; code |
| M77 | `beats.mode.save` | STEP 1–8 | `beats.mode.live` | saves there; `SAvE` shows for about 1 s. Leaves once MEMORY and FUNC are up. Playing: at the next step, and recording ends | none | documented; code |
| M78 | `beats.mode.save` | FUNC | `beats.mode.live` | without saving, while it waits with both buttons up | none | code |
| M79 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step` | PLAY | `beats.transport.playing` | the mode stays on | Start FA and a running clock, see N2 | documented; code |
| M80 | `beats.transport.playing`, `beats.transport.recording` | PLAY | `beats.mode.live` | stops, and ends recording too | Stop FC, see N2 | documented; code |
| M81 | `beats.mode.step-jump` | STEP 1–16 | same | playing: jumps to that step; **held**, it repeats, and several held steps are played in turn. Stopped: the manual says playback starts there; in the code it only chooses the step, and PLAY starts it | none | documented and code disagree (stopped); code (held) |
| M82 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step` | REC | `beats.transport.rec-ready` | | none | documented |
| M83 | `beats.transport.rec-ready` | REC | `beats.mode.live` | | none | code |
| M84 | `beats.transport.rec-ready` | PLAY | `beats.transport.recording` | | none | documented |
| M85 | `beats.transport.rec-ready` | STEP 1–10 | `beats.transport.recording` | **the first part played starts it too** (from live, not from step mode) | a part's note on the unit's channel, in any mode; it doesn't select the part | code |
| M86 | `beats.transport.playing` | REC | `beats.transport.recording` | from the current step | none | documented |
| M87 | `beats.transport.recording` | REC | `beats.transport.playing` | plays on | none | code |
| M88 | `beats.mode.step-rec` | STEP 1–10 | same | writes the parts pressed together; moves on when all are up | none | documented; code |
| M89 | `beats.mode.step-rec` | PART > | same | plays the step, moves on; PLAY does the same, PART < moves back | none | documented; code |
| M90 | `beats.mode.step-rec` | REC | same | **clears** the step, moves on | none | documented; code |
| M91 | `beats.mode.func` | STEP 14–16 | same | clears (C22–C24) | none | documented; code |
| M92 | `off` | power-on: REC | `beats.boot.version` | | none | documented (update guide); code |
| M93 | `off` | power-on: FUNC | `beats.boot.global` | | none | documented; code |
| M94 | `off` | power-on: MEMORY | `beats.boot.midi-channel` | | none | documented; code |
| M95 | `off` | power-on: FUNC+MEMORY | `beats.boot.factory-reset` | | none | documented; code |
| M96 | `off` | power-on: FUNC+PLAY | `beats.boot.update` | | none | documented; code |
| M97 | `off` | power-on: MEMORY+PLAY | `beats.boot.update-any` | | none | code |
| M98 | `off` | power-on: FUNC+REC | `beats.boot.panel-update` | | none | code |
| M99 | `off` | power-on: MEMORY+REC | `beats.boot.panel-force` | | none | code |
| M100 | `beats.boot.global`, `beats.boot.midi-channel` | REC | `beats.mode.live` | keeps the changes and starts. The manual calls it a restart | none | documented; code (the MIDI channel) |
| M101 | `beats.boot.global`, `beats.boot.midi-channel`, `beats.boot.factory-reset` | PLAY | `beats.mode.live` | drops the changes and starts | none | documented; code (the MIDI channel) |
| M102 | `beats.boot.factory-reset` | REC | `beats.mode.live` | **replaces all 8 memories** | none | documented; code |
| M103 | `beats.boot.version` | PLAY | `beats.mode.live` | | none | code |
| M104 | `beats.boot.panel-update` | PLAY | `beats.mode.live` | only if it shows `P.LSt` | none | code |
| M105 | `off` | power-on: PLAY+REC+PART > | `beats.test` | also with PART <, MUTE, FUNC or MEMORY as the third key | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a sequence | `bass.mode.load`, `beats.mode.load` | **keep MEMORY down**, press STEP 1–8 | documented; code |
| T2 | Save a sequence | `bass.mode.save`, `beats.mode.save` | press STEP 1–8, then at the end switch off with the switch, not at the plug | documented; code |
| T3 | Record while playing along | `bass.transport.rec-ready`, `beats.transport.rec-ready` | press PLAY, or just play | documented; code |
| T4 | Enter notes step by step | `bass.mode.step-rec`, `beats.mode.step-rec` | a key per step; FUNC when done | documented |
| T5 | Shorten or thin the loop | `bass.mode.active-step`, `beats.mode.active-step` | switch steps off; FUNC when done | documented |
| T6 | Solo a drum | `beats.mode.solo` | press the part; STEP 16 for all | code |
| T7 | Set the MIDI channel | `bass.boot.midi-channel`, `beats.boot.midi-channel` | a step 1–16, REC, later switch off with the switch | documented; code |
| T8 | Follow MIDI clock, or ignore it | `bass.boot.global`, `beats.boot.global` | STEP 6: lit follows, unlit doesn't; REC, later switch off with the switch | documented; code |
| T9 | See the firmware version | `bass.boot.version`, `beats.boot.version` | read; PLAY to start | documented (update guide); code |
| T10 | Get the factory sequences back | `bass.boot.factory-reset`, `beats.boot.factory-reset` | REC; see H2 | documented; code |
| T11 | Run the factory test (bass) | `bass.test.main.internal` | FUNC for each next step, VCO2 at 4.3 and 4.5. SYNC wants a cable (S23), and the manual sets VOLUME and CUTOFF to maximum and PEAK to minimum first | documented; code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M14, M77 | overwrites that memory, with no question | documented; code |
| H2 | M38, M102 | replaces all eight memories. Flash still holds the old ones until the unit is switched off with its switch, so pulling the power before that should bring them back | documented; code (flash); inferred (pulling the power) |
| H3 | M12, M75 | the sequence being edited is replaced; it is gone unless saved | code |
| H4 | M27, M91 | clears at one press. The same press again undoes it, but only before anything else is written | documented (bass); code |
| H5 | M26, M90 | in step recording REC means "clear this step" | documented; code |
| H6 | `bass.boot.panel-force`, `beats.boot.panel-force` | rewrites the touch-panel controller at once, with no question. If it is cut off, the step keys may be dead until it has been run again | code; inferred (the last part) |
| H7 | `bass.boot.panel-update`, `beats.boot.panel-update` | the same, when the stored image is newer | code |
| H8 | The two update modes | harmless until audio is fed to SYNC IN. **As soon as a valid file starts, the flash that holds the eight memories and the settings is erased** and used for the new image; they are written back at the end, or after an error. Cut the power in between and they are lost. Cutting it during the last copy, over the running firmware, leaves no working copy. Every 1 KB block is checked before the new one is taken. The one without the version check also takes older or equal versions | documented (don't switch off); code; inferred (the last part) |
| H9 | Pulling the power | everything saved, set or reset since the last proper switch-off is lost. Switching off **inside** a power-on editor doesn't store it either: leave with REC first. In the bass factory test the switch works and stores nothing; in the updater it works only while waiting or after an error | code |
| H10 | MEMORY first, then FUNC | in this order FUNC wins and a step key then changes a setting or, at 13–16, clears. For saving, FUNC goes down first | code |
| H11 | Battery reading at power-on | all LEDs lit means full, but with a mains adaptor the number means nothing | documented |
| H12 | Low battery | `bt.Lo` blinks, then the unit switches itself off; in normal running that stores the memories as the switch does. Auto power-off counts down for its last 30 s | documented; code |

## Remote navigation

**Not in normal running, on either unit.** No message presses a button, and nothing reports the display or the LEDs
[code]. MIDI can play, set the sound knobs and run the transport; the mode has to be set by hand.

**The bass factory test is the exception.** Once it has been entered by hand, it can be stepped through by SysEx on
MIDI IN. Nothing comes back, so a person has to read the display. [code; untried]

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | The modes can't be read back. Start from a power-on, or have someone press FUNC once: that ends every mode that stays on except step mode, which needs STEP MODE if that button is lit | code |
| N2 | Start `FA`, Stop `FC`, Continue `FB` and Song Position work the transport if MIDI Clock Src is Auto (G6). The steps then follow the incoming clock, so send `F8` too. On the beats Start and Continue also end step recording | documented; inferred (the last part) |
| N3 | A memory can't be *selected* by MIDI, but a sequence can be sent: one SysEx writes the sequence being edited (and stops the unit), another writes a memory. See [midi-undocumented.md](https://wiki.jamtronix.com/volca/midi-undocumented/index.md) | code |
| N4 | In the bass test: `F0 42 22 22 03 nn F7`, nn 00 next step, 01 previous step, 02 next inspection, 03 previous inspection. In standby 00 starts the inspection. There is no message for going to standby | code |
| N5 | `F0 42 22 22 03 00 F7` at `bass.test.choose` picks the touch-sensor list (L7), which no key does | code |
| N6 | `F0 42 22 22 03 11 05 xx F7` goes to step xx of inspection 5, and only works while that one is running | code |
| N7 | The test can't be entered by MIDI, and outside it these messages are ignored | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most worth a look: that MEMORY and MUTE only work while held, SOLO on the beats, the first note starting a recording, and FUNC+STEP 14 on the bass |
| Q2 | What the beats shows and runs in its factory test, and what its five entries do differently: each passes the program its own code. The program can't be read from an update |
| Q3 | Whether PLAY+REC alone, which the service manual gives at one point, opened the test on older bass firmware. In 1.02 it doesn't |
| Q4 | Which unit the tempo-locked values of C26 and C27 count in |
| Q5 | How long each knob's value stays on the display before the mode name returns |
