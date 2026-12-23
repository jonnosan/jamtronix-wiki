# Roland TR-8: menu map

The TR-8 has no menu screen: a mode button picks what the sixteen pads do, the LEDs show the mode, and a four-character
display shows the tempo or the value being turned. Everything else (setup, reset, USB backup, test pages) is reached
only by holding buttons at power-on.

Firmware v1.61. From the owner's manual (2014), the update notes for v1.10–1.60 and a read of the v1.61 application.
Only the Program Change in M35 was tried on a unit; *reported* rows come from
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re).
Complete for the modes, the power-on entries and the test pages; knobs that only change a sound are left out. The
format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

Button names are as printed. `PAD 1`–`PAD 16` are the lit pads (Roland's update notes call them STEP 1–16).
`INST SELECT` is any of the eleven buttons BD–RC. `INST` is the DRUM SELECT button, not one of those eleven.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | TR-REC, PTN SELECT, INST PLAY, INST REC | the first four modes. They work the same stopped and playing, and don't stop playback | none | documented; code |
| C2 | KIT, INST (DRUM SELECT) | the other two modes: pick a kit, pick an instrument's tone | none | documented |
| C3 | PAD 1–16 | what they do depends on the mode, see States | none | documented |
| C4 | START/STOP | plays and stops. With TAP held while playing: jumps back to the start of the pattern | `FA` starts, `FC` stops (see M8, M9) | documented |
| C5 | INST SELECT (BD SD LT MT HT RS HC CH OH CC RC) | TR-REC: which instrument the pads write. Elsewhere: see States | none | documented |
| C6 | STEP in ACCENT, REVERB, DELAY, EXTERNAL IN | selects that row in place of an instrument: its steps in TR-REC, its effect type in INST (not ACCENT, which has none) | none | documented |
| C7 | A, B | the variation. Both together: A then B. TR-REC+A or TR-REC+B: edit that side while both play | none | documented |
| C8 | LAST STEP | held with a pad: the pattern's length, if only one pattern is selected. Held while stopped, with the SCATTER dial: local mode (T12) | none | documented |
| C9 | SCALE | steps through the four step lengths, one per press, in every mode | none | documented (in TR-REC); code (every mode) |
| C10 | CLEAR | erases. With another control in most modes (H1, H2); **on its own** it erases the selected row while a pattern plays in TR-REC or INST REC (H3) | none | documented; code (TR-REC) |
| C11 | SCATTER dial, DEPTH, ON | type, or depth while DEPTH is lit; on and off. DEPTH+ON: this cycle only | CC 68, 69, 70: receive only, see [midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md) | documented |
| C12 | TEMPO, FINE, SHUFFLE, TAP | tempo and shuffle. TEMPO also turns the value of a held button: see States | CC 9 for shuffle; clock `F8` for tempo | documented |
| C13 | Display | the tempo; a value for as long as it is being changed; `CLEA` while CLEAR is held; `----` while the tempo follows an outside clock | none | documented (tempo); code |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped: power on
    stopped --> running: START
    running --> stopped: STOP
    running --> running_step_loop: TR-REC + INST PLAY
    stopped --> pattern_job: PTN SELECT held + a button
    pattern_job --> stopped: done or cancelled
    stopped --> screen_saver: wait
    off --> power_on_setup: PTN SELECT held
    power_on_setup --> stopped: START saves
    off --> power_on_reset_ask: CLEAR held
    power_on_reset_ask --> power_on_reset_done: START erases
    off --> power_on_updater: PAD 1 held
    off --> power_on_usb_backup: PAD 2 held
    off --> power_on_version: PAD 15 held
    off --> power_on_all_pads: PAD 2 + 4 held
    off --> test_menu: PAD 14 + 16 held
    test_menu --> test: START
    test --> test_menu: TAP + TEMPO
```

`stopped` and `running` each hold the same six modes. Everything started at power-on ends only by switching off, except
setup, which restarts the unit.

## States

The mode's own button is lit in all six modes. A light runs along the pads while a pattern plays, in every mode [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.tr-rec` | TR-REC lit. With an instrument or STEP row selected: its steps. With none selected: the pads in four groups of four colours, and they do nothing | (home) | steps of the selected row (PAD); weak notes (INST SELECT+PAD); length; scale; variation | documented; code (the start mode, the colour groups) |
| S2 | `stopped.ptn-select` | PTN SELECT lit; the selected pattern's pad blinks | PTN SELECT | the pattern (PAD), or a run of patterns (two pads together); the edit lock (PTN SELECT+TEMPO, display `Lock` or `OFF`) | documented; code (display text) |
| S3 | `stopped.inst-play` | INST PLAY lit; pads 1–11 light as they are played, 12–15 show the chosen rolls, 16 shows mute | INST PLAY | nothing is stored. PAD 1–11 play; PAD 12–15 held: rolls; PAD 16: mute on or off, then pads 1–11 or INST SELECT mute and unmute; INST PLAY+PAD: hold | documented; code (LEDs) |
| S4 | `stopped.inst-rec` | INST REC lit; pads as in INST PLAY | INST REC | nothing until it is started | documented; inferred (from the code: playing the pads while stopped records nothing) |
| S5 | `stopped.kit` | KIT lit; the selected kit's pad blinks | KIT | the kit (PAD); gain 0–200 (INST SELECT+TEMPO); reverb or delay on and off per instrument (REVERB STEP or DELAY STEP held, INST SELECT) | documented |
| S6 | `stopped.inst` | INST lit; the pads that have a tone are lit, the selected one blinks. 808 tones pink, 909 yellow. Pad 16: white = internal sound, blinking yellow = internal and an SP-404, blinking blue = SP-404 only | INST | the tone (INST SELECT, PAD); pan (INST SELECT+TEMPO); effect type (REVERB, DELAY or EXT IN STEP, then PAD); the SP-404 switch (PAD 16) and its bank (TEMPO) | documented |
| S7 | `stopped.step-loop` | INST PLAY blinks | TR-REC, TR-REC+INST PLAY | nothing to hear until it is started | code; inferred (Roland documents it only while playing) |
| S8 | `running.tr-rec` | as stopped, START/STOP lit, the running light on the pads | START/STOP | as stopped; edits are heard at once | documented; code |
| S9 | `running.ptn-select` | the playing pattern's pad is lit, the one chosen to come next blinks | PTN SELECT, START/STOP | the next pattern; a run of patterns; the lock. Copying doesn't work while playing | documented; code (copy ignored) |
| S10 | `running.inst-play` | as stopped, START/STOP lit | INST PLAY, START/STOP | as stopped: play, roll and mute over the pattern | documented |
| S11 | `running.inst-rec` | as stopped, START/STOP lit | INST REC, START/STOP | **records**: pads 1–11 are written into the pattern; ACCENT STEP+PAD writes an accent; CLEAR held erases the selected instrument as it plays | documented |
| S12 | `running.kit` | as stopped, START/STOP lit | KIT, START/STOP | as stopped | documented |
| S13 | `running.inst` | as stopped, START/STOP lit | INST, START/STOP | as stopped | documented |
| S14 | `running.step-loop` | INST PLAY blinks | START/STOP, TR-REC+INST PLAY | nothing is stored. PAD held: that step repeats; INST SELECT+PAD: it goes on repeating after the pad is let go | documented |
| S15 | `pattern-job.copy-pattern` | display `COPY` | PTN SELECT, PTN SELECT+PAD | which pattern is written over (the next pad) | documented; code (display) |
| S16 | `pattern-job.copy-instrument` | display `COPY` | PTN SELECT, PTN SELECT+INST SELECT | more rows to copy (PTN SELECT+INST SELECT again); the STEP rows can be copied too | documented; code (display, STEP rows) |
| S17 | `pattern-job.random` | TR-REC blinks; a newly made pattern is loaded, not yet stored | PTN SELECT+SCATTER ON | PTN SELECT+SCATTER ON again makes another one; with DEPTH held too, it gets random accents | documented; code (another one, accents) |
| S18 | `screen-saver` | the panel LEDs run an animation | wait | nothing. It starts only while stopped, after the time set in setup (5 minutes from the factory) | documented; code (only while stopped); inferred (the animation) |
| S19 | `power-on.updater` | INST SELECT buttons flash; BD and pad 1 flash once a computer is connected | power-on: PAD 1 | the USB drive that takes a system update; see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md) | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| S20 | `power-on.usb-backup` | SCATTER LEDs fade up and down; INST SELECT buttons and pads are lit or moving | power-on: PAD 2 | nothing on the panel. A USB drive with the folders `BACKUP` and `RESTORE` | documented; code (LEDs) |
| S21 | `power-on.version` | pads 1–5 lit, pad 1 blinks; the display shows a version number (`161`) | power-on: PAD 15 | what is shown: PAD 1 application version, 2 its build number, 3 updater version, 4 its build number, 5 boot loader version. TAP only runs a light round the SCATTER LEDs | code |
| S22 | `power-on.all-pads` | all 16 pads lit in one colour | power-on: PAD 2+PAD 4 | nothing: no control does anything | code |
| S23 | `power-on.setup` | START/STOP blinks; the display shows the MIDI channel; pads 1–8 show the settings | power-on: PTN SELECT | see the next table | documented; code |
| S24 | `power-on.reset-ask` | display `rSt`, START/STOP blinks | power-on: CLEAR | nothing | documented |
| S25 | `power-on.reset-done` | display `CNP` (after `----` while it works); SCATTER LEDs blink | power-on: CLEAR, START/STOP | nothing | documented; code (`----`, LEDs) |
| S26 | `test-menu.m-1` | display `M-1` | power-on: PAD 14+PAD 16 | which test page opens | code |
| S27 | `test-menu.m-2` | display `M-2` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S28 | `test-menu.m-3` | display `M-3` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S29 | `test-menu.m-4` | display `M-4` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S30 | `test-menu.m-5` | display `M-5` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S31 | `test-menu.m-6` | display `M-6` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S32 | `test-menu.m-7` | display `M-7` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S33 | `test-menu.m-8` | display `M-8` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S34 | `test-menu.m-9` | display `M-9` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S35 | `test.m-1` | display `161` (the version), START/STOP blinks | power-on: PAD 14+PAD 16, START/STOP | nothing | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re): the version and the blinking) |
| S36 | `test.m-2` | self-test of memory, MIDI and USB: `o` marks as it goes, `Midi`, `USb`, then `OK` or `NG` and a number | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | nothing. The MIDI part needs a cable from MIDI OUT to MIDI IN | code |
| S37 | `test.m-3` | buttons and their LEDs: `SW1`, `SW2`, `SW3`, `SCAL`, then `OK` or `NG` | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | START/STOP **twice** to begin, then each button as it lights; START/STOP, LAST STEP and SCALE are part of the test. It ends with CLEAR four times. A wrong button gives `NG`, and then only TAP+TEMPO leaves | code |
| S38 | `test.m-4` | pads: `16PD` | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | START/STOP steps through the pad colours, then press each pad as it lights | code |
| S39 | `test.m-5` | the two dials: `SCAT`, then the TEMPO dial | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | turn the dial that is asked for | code |
| S40 | `test.m-6` | the 11 faders, each by a short name | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | have all faders down first (else `NG`), then push each one fully up | code |
| S41 | `test.m-7` | the knobs, each by a short name | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | have all knobs fully left first (else `NG`), then turn each of the 38 fully right; SHUFFLE and FINE go back to the centre afterwards | code |
| S42 | `test.m-8` | `AUDO`, the audio test | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | PAD 1–4 and 14–16 pick one of seven test settings | code |
| S43 | `test.m-9` | display `rSt`: **a second way to the factory reset** | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | nothing. START/STOP erases at once (H6); then `----`, then `End` | code |

### What setup holds

START/STOP stores all of it and restarts the unit; switching off instead drops it [documented].

| ID | Control in `power-on.setup` | Sets | Lit / unlit | Tag |
|---|---|---|---|---|
| P1 | TEMPO | MIDI channel: `OFF`, `C1`–`C16`, `ONn` (omni) | from the factory `C10` | documented |
| P2 | PAD 1 | clock source | AUTO (factory) / internal | documented |
| P3 | PAD 2 | MIDI IN passed on to MIDI OUT | on (factory) / off | documented |
| P4 | PAD 3 | output boost | on (factory) / off | documented; code (the factory setting) |
| P5 | PAD 4 | EXTERNAL IN | stereo (factory) / two mono inputs | documented |
| P6 | PAD 5 | SCATTER ON button | only while held / latching (factory) | documented |
| P7 | PAD 6 | MIDI Start and Stop received | ignored, clock only / obeyed (factory) | documented |
| P8 | PAD 7 | sequencer timing | exact / like a TR-808 (factory) | documented |
| P9 | PAD 8 | CH controls also move OH | on / off (factory) | documented |
| P10 | A+INST SELECT, B+INST SELECT (or EXT IN STEP) | what goes to ASSIGNABLE OUT A and B | lit = sent there, and no longer to MIX OUT | documented |
| P11 | TAP+TEMPO | screen saver time, `OFF` to 30 minutes | from the factory 5 | documented; code (the 30) |
| P12 | TR-REC | how TR-REC writes weak notes | a pad steps strong, weak, off / INST SELECT+PAD (factory) | documented |
| P13 | KIT | where the effect types are kept | in each kit / one for all (factory) | documented |
| P14 | SCALE | how SCALE works in normal use | hold SCALE and turn TEMPO / press to step (factory); only with the 7X7-TR8 expansion (Q2) | code |
| P15 | DEPTH, with the SCATTER dial | the kind of screen saver animation | shown on the SCATTER LEDs | code; inferred (that it is the animation) |
| P16 | CLEAR+PAD 16 | **shop-demo reset: see H7**. PAD 16 alone turns it off | on / off | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.tr-rec` | nothing held. The last kit, pattern and tempo come back | none | code |
| M2 | `stopped.*` | TR-REC | `stopped.tr-rec` | | none | documented |
| M3 | `stopped.*` | PTN SELECT | `stopped.ptn-select` | | none | documented |
| M4 | `stopped.*` | INST PLAY | `stopped.inst-play` | | none | documented |
| M5 | `stopped.*` | INST REC | `stopped.inst-rec` | | none | documented |
| M6 | `stopped.*` | KIT | `stopped.kit` | | none | documented |
| M7 | `stopped.*` | INST | `stopped.inst` | | none | documented |
| M8 | `stopped.*` | START/STOP | `running.=` | MIDI Start only with setup's pad 6 unlit; Continue (`FB`) does the same | `FA` | documented; code (the mode stays) |
| M9 | `running.*` | START/STOP | `stopped.=` | the button also stores the edited pattern; whether `FC` does wasn't read | `FC` | documented; code (the mode stays, the storing) |
| M10 | `running.*` | TR-REC | `running.tr-rec` | keeps playing | none | documented; code |
| M11 | `running.*` | PTN SELECT | `running.ptn-select` | keeps playing | none | documented; code |
| M12 | `running.*` | INST PLAY | `running.inst-play` | keeps playing | none | documented |
| M13 | `running.*` | INST REC | `running.inst-rec` | keeps playing and **starts recording** | none | documented; code |
| M14 | `running.*` | KIT | `running.kit` | keeps playing | none | documented; code |
| M15 | `running.*` | INST | `running.inst` | keeps playing | none | documented; code |
| M16 | `running.*` | TR-REC+INST PLAY | `running.step-loop` | hold TR-REC first; the other way round just selects TR-REC | none | documented; code (the order) |
| M17 | `stopped.*` | TR-REC+INST PLAY | `stopped.step-loop` | | none | code |
| M18 | `stopped.ptn-select` | INST SELECT | `stopped.tr-rec` | the same for the STEP buttons. PTN SELECT not held | none | code |
| M19 | `running.ptn-select` | INST SELECT | `running.tr-rec` | the same | none | code |
| M20 | `stopped.tr-rec`, `running.tr-rec` | INST SELECT | same | selects it (the STEP buttons too); pressing the selected one again deselects it, and the pads stop writing | none | documented; code (deselecting) |
| M21 | `stopped.ptn-select` | PTN SELECT+PAD | `pattern-job.copy-pattern` | the pad is the pattern to copy; it also becomes the selected one | none | documented; code (selected) |
| M22 | `stopped.ptn-select` | PTN SELECT+INST SELECT | `pattern-job.copy-instrument` | select the source pattern first | none | documented |
| M23 | `pattern-job.copy-pattern`, `pattern-job.copy-instrument` | PAD | `stopped.ptn-select` | **writes over** that pattern, or those rows of it, and selects it | none | documented; code (selects it) |
| M24 | `pattern-job.copy-pattern`, `pattern-job.copy-instrument` | any other button | `stopped.ptn-select` | cancels. PTN SELECT alone does not (Roland has you press it before the pad; the code only ignores it) | none | code; documented (the press) |
| M25 | `stopped.*` | PTN SELECT+SCATTER ON | `pattern-job.random` | DEPTH not held | none | documented; code (DEPTH) |
| M26 | `running.*` | PTN SELECT+SCATTER ON | `pattern-job.random` | keeps playing | none | code; inferred (the manual doesn't say whether it must be stopped) |
| M27 | `pattern-job.random` | TR-REC | `stopped.ptn-select` | or `running.ptn-select` if playing. **Writes over** the selected pattern | none | documented; code (where it goes) |
| M28 | `pattern-job.random` | PAD | `stopped.ptn-select` | or `running.ptn-select` if playing. Drops the random pattern; nearly any other button does the same | none | code |
| M29 | `pattern-job.random` | START/STOP | same | plays or stops it, to listen first | `FA` and `FC` | code |
| M30 | `stopped.ptn-select`, `running.ptn-select` | CLEAR+PAD | same | **erases** that pattern; the pad held first and then CLEAR does it too | none | documented; code (either order) |
| M31 | `stopped.tr-rec`, `stopped.inst-rec`, `running.tr-rec`, `running.inst-rec` | INST SELECT+CLEAR | same | **erases** all steps of that instrument, in both variations | none | documented (INST REC); code (TR-REC, both variations) |
| M32 | `stopped.tr-rec`, `stopped.ptn-select`, `stopped.inst-play`, `stopped.inst-rec`, `stopped.step-loop`, `running.tr-rec`, `running.ptn-select`, `running.inst-play`, `running.inst-rec`, `running.step-loop` | CLEAR+INST SELECT | same | **erases** that instrument or STEP row in both variations. From PTN SELECT it lands in TR-REC; with mute on it only mutes | none | code |
| M33 | `stopped.inst-play`, `stopped.inst-rec`, `running.inst-play`, `running.inst-rec` | CLEAR+PAD | same | pads 1–11: **erases** that instrument in both variations, with mute on as well | none | code |
| M34 | `running.tr-rec`, `running.inst-rec` | CLEAR | same | held: **erases** the selected instrument or STEP row in the part that plays meanwhile | none | documented (INST REC); code (TR-REC, the STEP rows) |
| M35 | `stopped.kit`, `running.kit` | PAD | same | loads that kit; the kit you leave is stored with its changes | `C9 00` (kit 1, channel 10; the second byte is the kit number less one, and it works in any mode) | documented; code; measured 12 Dec 2026 (one unit: 0–15 = kits 1–16) |
| M36 | `stopped.kit`, `running.kit` | KIT+TEMPO | same | shows a preset kit (`606`, `707`, `727`, `808`, `909`, or `1` to `16` between dashes). Pressing the **selected** kit's pad next writes the preset over that kit (H5); needs the 7X7-TR8 expansion (Q2) | none | code |
| M58 | `stopped.tr-rec`, `running.tr-rec` | TR-REC+TEMPO | same | the spacing of a flam's two hits, 0–8 (factory 1); 0 leaves out the second hit | none | code |
| M37 | `stopped.*` | wait | `screen-saver` | nothing touched for the time set in setup | none | documented |
| M38 | `screen-saver` | any control | back | the first press only ends it, **except START/STOP, which also acts at once** | none | code |
| M39 | `any` | POWER off | `off` | see H8 for what is lost | none | documented |
| M40 | `off` | power-on: PAD 1 | `power-on.updater` | pad 1 alone | none | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| M41 | `off` | power-on: PAD 2 | `power-on.usb-backup` | no other pad held | none | documented; code |
| M42 | `off` | power-on: PAD 15 | `power-on.version` | pad 15 alone | none | code |
| M43 | `off` | power-on: PAD 14+PAD 16 | `test-menu.m-1` | exactly these two pads | none | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), as the version check) |
| M44 | `off` | power-on: PAD 2+PAD 4 | `power-on.all-pads` | without pad 3, PTN SELECT or CLEAR. Pad 2 with other pads that fit no row here seems to leave the unit on its start screen: switch off and on | none | code; inferred (the start screen) |
| M45 | `off` | power-on: PTN SELECT | `power-on.setup` | | none | documented; code |
| M46 | `off` | power-on: CLEAR | `power-on.reset-ask` | | none | documented; code |
| M47 | `power-on.setup` | START/STOP | `stopped.tr-rec` | stores the settings and restarts | none | documented |
| M48 | `power-on.reset-ask` | START/STOP | `power-on.reset-done` | **erases** everything | none | documented |
| M49 | `power-on.version` | PAD | same | pads 1–5: another version number | none | code |
| M50 | `test-menu.*` | TEMPO | next | one step per click to the right; stops at `M-9` | none | code |
| M51 | `test-menu.*` | TEMPO left | prev | stops at `M-1` | none | code |
| M52 | `test-menu.*` | PAD | `test-menu.*` | pads 1–9 pick `M-1` to `M-9` directly; 10–16 pick `M-9` | none | code |
| M53 | `test-menu.*` | START/STOP | `test.=` | | none | code; reported (M-1) |
| M54 | `test.*` | TAP+TEMPO | `test-menu.m-1` | always back to the first entry | none | code |
| M55 | `test.m-1`, `test.m-8` | START/STOP | next | at any time; from M-8 that is the reset page | none | code |
| M56 | `test.m-2`, `test.m-3`, `test.m-4`, `test.m-5`, `test.m-6`, `test.m-7` | START/STOP once it says OK | `test.*` | the next page. Before that it does nothing or is part of the test | none | code |
| M57 | `test.m-9` | START/STOP | same | **erases** everything, the same routine as M48 | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.ptn-select` | press its pad, A or B, START/STOP | documented |
| T2 | Write a pattern in steps | `stopped.tr-rec` | A or B, SCALE, INST SELECT, pads; LAST STEP+PAD for the length | documented |
| T3 | Accent, reverb, delay or side chain on some steps | `stopped.tr-rec` | press STEP in that section, then pads; the section's knobs set the amount | documented |
| T4 | Record by playing | `stopped.inst-rec` | START/STOP, play pads 1–11 | documented |
| T5 | Chain patterns | `stopped.ptn-select` | press the first and last pad together; light A and B for both sides. LAST STEP can't be set while a run is selected | documented |
| T6 | Copy a pattern | `pattern-job.copy-pattern` | press the pad to write over | documented |
| T7 | Copy instruments to another pattern | `stopped.ptn-select` | press the source's pad, hold PTN SELECT and press the instruments, press PTN SELECT, press the destination's pad | documented |
| T8 | Try changes without keeping them | `stopped.ptn-select` | hold PTN SELECT and turn TEMPO right until `Lock`; left unlocks. The first click only shows the setting. See H8 for what the lock doesn't stop | documented; code (direction, first click) |
| T9 | Mute an instrument | `running.inst-play` | press PAD 16, then the instrument's pad or button | documented |
| T10 | Change a kit's sounds | `stopped.inst` | INST SELECT, a lit pad; INST SELECT+TEMPO for the pan | documented |
| T11 | Repeat one step | `running.step-loop` | hold its pad; TR-REC, PTN SELECT, INST PLAY or INST REC ends the mode | documented |
| T12 | Cut the panel off from the sound | `stopped.tr-rec` | hold LAST STEP and turn the SCATTER dial: local on, local off, or MIDI controller only (display `On`, `OFF`, `Ctrl`) | documented; code (display) |
| T13 | Back up or restore | `power-on.usb-backup` | connect USB; copy files out of `BACKUP`, or into `RESTORE`; eject, unplug, switch off | documented |
| T14 | Change the MIDI channel or clock source | `power-on.setup` | TEMPO, PAD 1; START/STOP to keep it | documented |
| T15 | Read the firmware version | `power-on.version` | pads 1–5; switch off. It has nothing that can erase patterns, kits or settings, unlike the test pages | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M30 | the pattern is erased at once, with no question | documented; code |
| H2 | M31, M32, M33 | the instrument's steps go at once, with no question, in variation A **and** B. M32 and M33 do it in INST PLAY too, where nothing is recorded. CLEAR pressed on its own in TR-REC or INST REC also drops the pattern's weak accents | documented (M31 in INST REC); code |
| H3 | M34 | erases for as long as CLEAR is held, in TR-REC as well as INST REC | documented (INST REC); code |
| H4 | M23, M27 | the old contents of the destination, or of the selected pattern, are gone | documented |
| H5 | Preset kits (after KIT+TEMPO) | the selected kit's pad, normally harmless, writes the preset over the kit. Any other pad just changes kit | code |
| H6 | M48, M57, `test-menu.m-9`, `test.m-9` | **factory reset: all patterns, kits and settings, with no question.** In the test menu any of pads 9–16 jumps to `M-9`, and pads 14 and 16 are the two you held to get in; START/STOP then opens it and the next START/STOP erases. From M-8 too it is two presses. The display `rSt` is the only warning | documented (M48); code |
| H7 | CLEAR+PAD 16 in setup, then START/STOP | a hidden switch, meant for shop demos by the look of it. Once stored, **each time the screen saver starts all patterns and kits are overwritten** with the factory's, and kit 1 and pattern 1 selected; settings stay. It can't happen with the screen saver time at `OFF`. Off: in setup press PAD 16 and store. Pad 16 should be unlit | code; inferred (the purpose) |
| H8 | Switching off, and the edit lock | an edited pattern is stored when you press START/STOP to stop, leave TR-REC, INST REC, PTN SELECT or the step loop, or change pattern, and while recording in INST REC at the end of every pass; an edited kit when you change kit or leave KIT or INST. Switched off before that, the change is lost. **Leaving INST PLAY stores nothing**, so an erase made there waits for the next of these. With the lock on nothing is stored: copying and writing a random pattern silently do nothing. But CLEAR+PAD still erases a pattern that isn't the selected one | documented (the lock); code |
| H9 | Changing kit, or a Program Change | the kit you leave is stored with every change made to it; there is no way back to the old one | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| H10 | A restore over USB | the files copied into `RESTORE` replace the kits and patterns of the same numbers | documented; inferred (the replacing) |
| H11 | The updater (PAD 1 at power-on) | harmless to open. Don't cut the power once it writes; see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md) | documented; reported |

## Remote navigation

**No.** No message presses a button, changes the mode or reads the display; none of the SysEx described in
[midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md) does either [code].

What a script can do, whatever mode the panel is in: start and stop (`FA`, `FC`), choose a kit (Program Change), switch
scatter (CC 68–70) and turn the sound knobs ([midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md)). It can't choose a pattern: no
message for it is documented. The unit sends its own `FA` and `FC`, so a script can follow playing and stopped, but
not the mode [documented].

When lost: press TR-REC. That leaves every normal mode without erasing anything, except the random pattern, where TR-REC
stores it (M27); press a pad there instead. From anything started at power-on, switch off and on.

## Open questions

| ID | Question |
|---|---|
| Q1 | None of this but the Program Change (M35) has been seen on a unit for this page. The rows tagged only *code* need it most: the version page, the test pages, the all-pads screen, P14–P16 and H7 |
| Q2 | Four things work only with the 7X7-TR8 expansion activated: preset kits (M36), P14, a flam (TR-REC+PAD) and a weak accent (ACCENT STEP+PAD) [code; inferred (that the flag is the expansion's)]. Not seen on a unit with and without it |
| Q4 | On the USB backup page, holding TAP sets a flag. What for wasn't read |
| Q5 | Whether `FA` alone starts playback when no MIDI clock follows, with the clock source at AUTO |
| Q6 | The exact look of some LEDs: START/STOP while stopped, and the animation of the screen saver |
| Q7 | What the seven settings of the audio test (M-8) play, and what is measured |
