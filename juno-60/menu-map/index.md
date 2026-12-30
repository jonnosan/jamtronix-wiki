# Roland Juno-60: menu map

For Roland's stock programs (assigner `-238` or `-380`, panel `-028`). The Juno-60 has no menus: a two-digit LED
display, lit buttons and the knobs are the whole interface, so this map is the memory, tape and test states. From
the [owner's manual](https://cdn.roland.com/assets/media/pdf/JUNO-60_OM.pdf) (read by OCR) and the
[service notes](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES); nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | power switch | none | documented |
| C2 | KEY TRANSPOSE | held while a key is pressed: plays in that key (lit); any C but the top one returns to C; held at power-on: assigner test mode | none | documented |
| C3 | HOLD | holds the notes played, up to six; with the arpeggio on, it keeps arpeggiating | none | documented |
| C4 | ARPEGGIO ON/OFF | arpeggio on or off (lit) | none | documented |
| C5 | ARPEGGIO MODE | UP, UP & DOWN, DOWN; in the assigner test mode it picks the key-assign mode | none | documented |
| C6 | ARPEGGIO RANGE | 1, 2 or 3 octaves | none | documented |
| C7 | ARPEGGIO RATE | arpeggio speed, 1.5–50 Hz; ignored when a clock is in ARPEGGIO CLOCK IN | none | documented |
| C8 | LFO RATE | LFO speed, 0.3–20 Hz | none | documented |
| C9 | LFO DELAY TIME | time for the LFO to reach full depth, 0–2 s | none | documented |
| C10 | LFO TRIG MODE | AUTO or MAN (the LFO TRIG button) | none | documented |
| C11 | DCO LFO | vibrato depth | none | documented |
| C12 | DCO PWM | pulse width, or its modulation depth | none | documented |
| C13 | DCO PWM mode switch | PWM from LFO, MAN or ENV | none | documented |
| C14 | DCO waveform buttons (pulse, ramp, sub) | each waveform on or off (lit) | none | documented |
| C15 | DCO SUB OSC | sub-oscillator level | none | documented |
| C16 | DCO NOISE | noise level | none | documented |
| C17 | HPF FREQ | high-pass cutoff | none | documented |
| C18 | VCF FREQ | low-pass cutoff | none | documented |
| C19 | VCF RES | resonance, to self-oscillation | none | documented |
| C20 | VCF envelope polarity switch | normal or inverted envelope | none | documented |
| C21 | VCF ENV | envelope depth | none | documented |
| C22 | VCF LFO | LFO depth | none | documented |
| C23 | VCF KYBD | key follow, 0–100 % | none | documented |
| C24 | VCA mode switch | ENV or GATE | none | documented |
| C25 | VCA LEVEL | voice level | none | documented |
| C26 | ENV A, D, S, R | attack 1 ms–3 s, decay and release 2 ms–12 s, sustain level | none | documented |
| C27 | CHORUS OFF, I, II | chorus mode (I and II lit); OFF with II held at power-on starts the RAM test | none | documented |
| C28 | BANK 1–5 | the bank; banks 6 and 7 are BANK 5 held with 1 or 2 (in the panel test, 8 and 9 with 3 and 4) | none | documented |
| C29 | PATCH NUMBER 1–8 | the patch in the bank | none | documented |
| C30 | MANUAL | the panel as set, `--`; stops a tape run | none | documented |
| C31 | WRITE | held with BANK and PATCH NUMBER: stores the panel there | none | documented |
| C32 | SAVE | sends all patches to tape | none | documented |
| C33 | VERIFY | compares a tape with memory | none | documented |
| C34 | LOAD | loads all patches from tape | none | documented |
| C35 | VOLUME | master volume | none | documented |
| C36 | Bend sens DCO | how far the bender moves the pitch | none | documented |
| C37 | Bend sens VCF | how far the bender moves the cutoff | none | documented |
| C38 | LFO TRIG | starts the LFO while held, in MAN trigger mode | none | documented |
| C39 | OCTAVE TRANSPOSE | down, normal, up an octave; stored with the patch | none | documented |
| C40 | BENDER | pitch and cutoff bend lever | none | documented |
| C41 | Keyboard | 61 keys | DCB key code `FE` ([K2](https://wiki.jamtronix.com/juno-60/midi-documented/index.md#K2)) | documented |
| C42 | MEMORY PROTECT (rear) | ON blocks writes and loads | none | documented |
| C43 | TUNE (rear) | master tune, ±50 cents | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> test_assign: power-on, KEY TRANSPOSE
    off --> test_ram: power-on, CHORUS OFF+II
    play --> edit: move a knob
    play --> manual: MANUAL
    edit --> play: BANK, PATCH NUMBER
    manual --> play: BANK, PATCH NUMBER
    play --> tape: SAVE, VERIFY or LOAD
    tape --> manual: done or MANUAL
    play --> test_panel: plug in PATCH SHIFT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank and patch number, e.g. `23` | (home) | sound from the stored patch, play controls | documented |
| S2 | `edit` | the number with its two dots lit | a stored control moved | the moved control sounds as set; the stored patch is unchanged | documented |
| S3 | `manual` | `--` | MANUAL | every control sounds as set | documented |
| S4 | `tape.save` | SAVE lit, display dark | SAVE | | documented |
| S5 | `tape.verify` | VERIFY lit, display dark | VERIFY | | documented |
| S6 | `tape.load` | LOAD lit, display dark | LOAD | | documented |
| S7 | `tape.error` | `Er` | VERIFY, wait | | documented |
| S8 | `test.assign` | the normal display; the ARPEGGIO MODE switch sets the key assignment | power-on: KEY TRANSPOSE | unison, rotary or non-rotary assignment | documented |
| S9 | `test.panel` | `11` | PATCH SHIFT=bare plug | test banks 8 and 9 | documented |
| S10 | `test.ram` | the address under test; a failing address in hex | power-on: CHORUS OFF+CHORUS II | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | documented |
| M2 | `off` | power-on: KEY TRANSPOSE | `test.assign` | KEY TRANSPOSE held 2 s after switch-on | none | documented |
| M3 | `off` | power-on: CHORUS OFF+CHORUS II | `test.ram` | a bare plug in PATCH SHIFT | none | documented |
| M4 | `test.ram` | wait | `manual` | no fault found; every patch now holds the test sound | none | documented |
| M5 | `play` | PATCH SHIFT=bare plug | `test.panel` | | none | documented |
| M6 | `test.panel` | PATCH SHIFT=empty | `play` | | none | inferred |
| M7 | `play` | a stored control moved | `edit` | | none | documented |
| M8 | `play`, `edit` | MANUAL | `manual` | | none | documented |
| M9 | `edit`, `manual`, `tape.error` | BANK, PATCH NUMBER | `play` | | none | documented |
| M10 | `play` | BANK, PATCH NUMBER | `same` | another patch; BANK 5 held with 1 or 2 for banks 6 and 7 | none | documented |
| M11 | `play`, `edit`, `manual` | WRITE+BANK, PATCH NUMBER | `play` | MEMORY PROTECT off; the destination is overwritten | none | documented |
| M12 | `play`, `edit`, `manual` | SAVE | `tape.save` | the recorder recording | none | documented |
| M13 | `play`, `edit`, `manual` | VERIFY | `tape.verify` | during the pilot tone | none | documented |
| M14 | `play`, `edit`, `manual` | LOAD | `tape.load` | MEMORY PROTECT off, during the pilot tone | none | documented |
| M15 | `tape.save`, `tape.verify`, `tape.load` | wait | `manual` | done (about 50 s) | none | documented |
| M16 | `tape.verify` | wait | `tape.error` | the tape does not match | none | documented |
| M17 | `tape.save`, `tape.verify`, `tape.load` | MANUAL | `manual` | stops the run | none | documented |
| M18 | `test.assign` | POWER | `off` | wait 3 s before switching on again | none | documented |
| M19 | `play` | KEY TRANSPOSE+a key | `same` | transposes; not while the arpeggio runs | none | documented |
| M20 | `play` | PATCH SHIFT pedal | `same` | the next patch of the bank, 8 back to 1 | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store a sound | `manual` or `edit` | MEMORY PROTECT off, hold WRITE, press BANK and PATCH NUMBER, protect on | documented |
| T2 | Copy a patch | `play` (the source) | hold WRITE, press the destination's BANK and PATCH NUMBER | documented |
| T3 | Back up all patches | `tape.save` | record, set the level on the pilot tone, then `tape.verify` | documented |
| T4 | Restore from tape | `tape.load` | MEMORY PROTECT off first, on afterwards | documented |
| T5 | Tune the voices one at a time | `test.assign` | ARPEGGIO MODE to DOWN (non-rotary) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M11 | overwrites the destination patch | documented |
| K2 | `tape.load` | replaces all 56 patches | documented |
| K3 | `test.ram` | erases all 56 patches and fills them with a test sound; save to tape first | documented |

## Remote navigation

No. The only digital port is the DCB, and the Juno-60 takes only key codes from it ([K2](https://wiki.jamtronix.com/juno-60/midi-documented/index.md#K2)):
nothing presses a panel button, selects a patch or reads the display. With the
[Tubbutec Juno-66](https://tubbutec.de/juno-66/) fitted, MIDI reaches the play functions, not the memory (reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a LOAD error is shown as `Er` too, as for VERIFY |
| Q2 | Whether taking the plug out of PATCH SHIFT ends the panel test mode, or only a power cycle does |
| Q3 | What the display shows in the assigner test mode |
