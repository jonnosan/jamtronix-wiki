# Roland SH-101: menu map

For the stock TMP80C49P-6-7301 program: keyboard play, the three arpeggio modes, sequencer load and play, and the test
mode. The SH-101 has no screen: the state shows on the lights above the seven function buttons. From the owner's manual
and the service notes (documented); nothing was watched on a unit. Hold, key transpose and every slider and switch
change values, not states, so they are rows of `play`'s "Set here".

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | LOAD (SEQUENCER) | enter or leave sequencer load; in test mode, all test levels 0 V | none | documented |
| C2 | PLAY (SEQUENCER) | start or stop the sequence | none | documented |
| C3 | DOWN (ARPEGGIO) | arpeggio downwards; again to stop | none | documented |
| C4 | U&D (ARPEGGIO) | arpeggio up and down | none | documented |
| C5 | UP (ARPEGGIO) | arpeggio upwards | none | documented |
| C6 | HOLD (LEGATO) | hold the sound or the arpeggio; in load, a tie; in test mode, leave it | the HOLD pedal jack | documented |
| C7 | KEY TRANSPOSE (REST) | held with a key: transpose the keyboard; in load, a rest | none | documented |
| C8 | POWER | on or off | none | documented |
| C9 | Keyboard, 32 keys F to C | play; load steps; choose the transpose key | CV IN, GATE IN | documented |
| C10 | LFO/CLK RATE (MODULATOR) | LFO rate, and the arpeggio and sequencer tempo; its light flashes at the rate | EXT CLK IN | documented |
| C11 | WAVEFORM (MODULATOR) | triangle, square, random or noise | none | documented |
| C12 | TUNE | ±50 cents | none | documented |
| C13 | VCO: MOD, RANGE, PULSE WIDTH, PWM mode (LFO, MAN, ENV) | the oscillator | none | documented |
| C14 | SOURCE MIXER: pulse, saw, SUB OSC levels, SUB OSC waveform switch, NOISE | the mix into the filter | none | documented |
| C15 | VCF: FREQ, RES, ENV, MOD, KYBD | the filter | none | documented |
| C16 | VCA switch (ENV, GATE) | what opens the amplifier | none | documented |
| C17 | ENV: GATE/TRIG switch (GATE+TRIG, GATE, LFO), A, D, S, R | the envelope | none | documented |
| C18 | VOLUME | output level | none | documented |
| C19 | PORTAMENTO time knob and mode switch (AUTO, OFF, ON) | glide | none | documented |
| C20 | TRANSPOSE switch (L, M, H) | keyboard an octave down, normal, up; no effect on a playing sequence | none | documented |
| C21 | BENDER lever, VCO and VCF bend sliders, LFO MOD slider | bend, and LFO vibrato or growl when the lever is pushed | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> test: power-on LOAD+KEY TRANSPOSE
    test --> play: HOLD
    play --> arp: UP, U&D or DOWN
    arp --> play: the same button
    play --> seq_load: LOAD
    seq_load --> play: LOAD
    play --> seq_play: PLAY
    seq_play --> play: PLAY
    seq_play --> seq_load: LOAD
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | no sequencer or arpeggio light | (home) | hold, key transpose, every slider and switch | documented |
| S2 | `arp.up` | UP lit | UP | | documented |
| S3 | `arp.ud` | U&D lit | U&D | | documented |
| S4 | `arp.down` | DOWN lit | DOWN | | documented |
| S5 | `seq.load` | LOAD lit | LOAD | steps from the keys, ties (HOLD), rests (KEY TRANSPOSE) | documented |
| S6 | `seq.play` | PLAY lit | PLAY | tempo (LFO/CLK RATE), key transpose | documented |
| S7 | `test` | gate off, key CV and range at 0 V until a function button is pressed | power-on: LOAD+KEY TRANSPOSE | the test levels, by function button ([K2](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#K2)) | documented (service notes) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | initial set; sequence kept | none | documented |
| M2 | `off` | power-on: LOAD+KEY TRANSPOSE | `test` | | none | documented (service notes) |
| M3 | `test` | HOLD | `play` | initial set | none | documented (service notes) |
| M4 | `test` | PLAY | `same` | key CV 2.75 V, gate off | none | documented (service notes) |
| M5 | `test` | DOWN | `same` | key CV 2.5 V, gate off | none | documented (service notes) |
| M6 | `test` | U&D | `same` | key CV 4.75 V, gate on | none | documented (service notes) |
| M7 | `test` | UP | `same` | range 4.75 V, gate on | none | documented (service notes) |
| M8 | `test` | LOAD | `same` | all 0 V, gate off | none | documented (service notes) |
| M9 | `any` | POWER | `off` | | none | documented |
| M10 | `play` | UP | `arp.up` | arpeggio plays while keys are held, or after them with HOLD | none | documented |
| M11 | `play` | U&D | `arp.ud` | | none | documented |
| M12 | `play` | DOWN | `arp.down` | | none | documented |
| M13 | `arp.up` | UP | `play` | | none | documented |
| M14 | `arp.ud` | U&D | `play` | | none | documented |
| M15 | `arp.down` | DOWN | `play` | | none | documented |
| M16 | `play` | LOAD | `seq.load` | loading from the start clears the old sequence | none | documented |
| M17 | `seq.load` | LOAD | `play` | | none | documented |
| M18 | `seq.load` | keyboard | `play` | when the 100th step is stored | none | documented |
| M19 | `play` | PLAY | `seq.play` | repeats from the start after the last step | EXT CLK IN steps it | documented |
| M20 | `seq.play` | PLAY | `play` | | none | documented |
| M21 | `seq.play` | LOAD | `seq.load` | during the last note: load carries on from there | none | documented |
| M22 | `play` | HOLD | `same` | hold on or off | HOLD pedal | documented |
| M23 | `play` | KEY TRANSPOSE+keyboard | `same` | transpose by the interval from the lowest C; a C returns to normal | none | documented |
| M24 | `seq.play` | KEY TRANSPOSE+keyboard | `same` | transposes the sequence | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store a sequence | `seq.load` | play the notes; HOLD for a tie, KEY TRANSPOSE for a rest; LOAD to finish | documented |
| T2 | Play it to an outside clock | `seq.play` | a pulse into EXT CLK IN steps it | documented |
| T3 | Calibrate the D/A, VCO and VCF | `test` | the function buttons as in the service notes' adjustments | documented (service notes) |
| T4 | Drive another synth | `play` | CV OUT and GATE OUT, 1 V/oct | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M16 | loading from the start clears the stored sequence | documented |
| K2 | M1, M3 | initial set clears the keyboard and switch-mode data in RAM (not the sequence) | documented (service notes) |

## Remote navigation

No. The SH-101 has no MIDI or other data port: nothing outside can press a button or read the lights. CV and gate play
notes, EXT CLK IN steps the arpeggio and sequencer, and the HOLD jack works as the HOLD button. With a replacement CPU
such as [Tubbutec's SH-1oh1](https://tubbutec.de/sh-1oh1/) MIDI controls much of it (reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether pressing another arpeggio button moves between arpeggio modes directly |
| Q2 | Whether the arpeggio buttons act while the sequence plays |
| Q3 | Which light, if any, shows the test mode |
