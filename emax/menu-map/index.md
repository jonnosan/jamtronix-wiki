# Emax: menu map

For the Emax operating system 2.0, from E-mu's [Emax owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)
(1986): every module and its numbered functions, as the panel prints them. The hidden diagnostics are from E-mu's
[Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics) (1987). The SE software's additions
(digital effects 3–6, stacked presets, MIDI Master) are from E-mu's [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c) (1988); spectrum synthesis's own options menu
is named but not mapped. Nothing was watched on a unit.

A module button activates its module (its LED lights); a number on the keypad picks a function; the same button, or
another module's, leaves it (documented: [owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)).
The Moves table lists only the way back to `play`, not every jump from one module to another.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons: MASTER, SAMPLE, DIGITAL PROCESSING, PRESET MANAGEMENT, PRESET DEFINITION, ANALOG PROCESSING (blue); SEQUENCER SELECT, SEQUENCER MANAGE, SEQUENCER SETUP (green) | open a module | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C2 | Keypad 0–9 | function number; preset number in `play` | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C3 | TRANSPOSE, DYNAMIC ALLOCATION, LOAD ALL, ENTER | function buttons | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C4 | Data slider, cursor buttons, YES, NO | values and choices | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C5 | Volume slider, wheels, keyboard with velocity and pressure | play | MIDI notes, controllers | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C6 | Sequencer transport buttons | play, stop, record | MIDI start and stop, when allowed | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| C7 | LCD, 2 × 16 characters | the page; the panel LEDs report self-test failures at power-on | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power, sound disk
    play --> load_all: LOAD ALL
    load_all --> play: ENTER
    play --> master: MASTER
    master --> diag: 8, 8, YES
    diag --> play: MASTER
    master --> play: MASTER
    play --> sample: SAMPLE
    sample --> play: SAMPLE
    play --> digital: DIGITAL PROCESSING
    digital --> play: DIGITAL PROCESSING
    play --> preset_management: PRESET MANAGEMENT
    preset_management --> play: PRESET MANAGEMENT
    play --> preset_definition: PRESET DEFINITION
    preset_definition --> play: PRESET DEFINITION
    play --> analog: ANALOG PROCESSING
    analog --> play: ANALOG PROCESSING
    play --> seq_manage: SEQUENCER MANAGE
    seq_manage --> play: SEQUENCER MANAGE
    play --> seq_setup: SEQUENCER SETUP
    seq_setup --> play: SEQUENCER SETUP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset number | (home) | choose a preset with the keypad; TRANSPOSE, DYNAMIC ALLOCATION | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S2 | `load-all` | asks for confirmation | LOAD ALL |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S3 | `master.menu` | the module name on the top line; functions printed on the panel | MASTER |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S4 | `master.tune` | Master tune | MASTER, 1 | tuning | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S5 | `master.memory` | Memory remaining | MASTER, 2 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S6 | `master.velocity` | Velocity curve | MASTER, 3 | the curve | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S7 | `master.erase-all` | Erase all memory | MASTER, 4 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S8 | `master.format` | Format disk | MASTER, 5 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S9 | `master.copy-disk` | Copy disk | MASTER, 6 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S10 | `master.bird-run` | Bird Run: an emu runs across the display; no other effect | MASTER, 7 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S11 | `sample.menu` | the module name on the top line; functions printed on the panel | SAMPLE |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S12 | `sample.vu` | VU mode and input gain | SAMPLE, 1 | gain | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S13 | `sample.place` | Place sample on the keyboard | SAMPLE, 2 | range | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S14 | `sample.rate` | Sample rate | SAMPLE, 3 | rate | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S15 | `sample.length` | Sample length | SAMPLE, 4 | seconds | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S16 | `sample.threshold` | Threshold | SAMPLE, 5 | level | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S17 | `sample.arm` | Arm sampling | SAMPLE, 6 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S18 | `sample.force` | Force sampling | SAMPLE, 7 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S19 | `sample.stop` | Stop sampling | SAMPLE, 8 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S20 | `sample.current` | Change current sample | SAMPLE, 9 | which sample | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S21 | `digital.menu` | the module name on the top line; functions printed on the panel | DIGITAL PROCESSING |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S22 | `digital.voice` | Change current voice | DIGITAL PROCESSING, 0 | which voice | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S23 | `digital.truncate` | Truncate: sample start and end | DIGITAL PROCESSING, 1 | start, end | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S24 | `digital.loop` | Loop start and length | DIGITAL PROCESSING, 2 | loop | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S25 | `digital.release-loop` | Release loop start and length | DIGITAL PROCESSING, 3 | loop | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S26 | `digital.loop-mode` | Loop on, loop in release, backwards | DIGITAL PROCESSING, 4 | modes | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S27 | `digital.taper` | Taper | DIGITAL PROCESSING, 5 | fade | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S28 | `digital.splice` | Splice | DIGITAL PROCESSING, 6 | crossfade time | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S29 | `digital.combine` | Combine voices | DIGITAL PROCESSING, 7 | mix | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S30 | `digital.xfade-loop` | Crossfade loop | DIGITAL PROCESSING, 8 | length | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S31 | `digital.effects` | Digital Effects, 1–6 or slider: 1 gain/attenuate, 2 reverse (OS 2.0); 3 change sample rate, 4 change pitch, 5 transform multiplication, 6 spectrum synthesis (SE) | DIGITAL PROCESSING, 9 | effect | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S95 | `digital.fx-rate` | old and new rate: from 7–50 kHz to an Emax rate (22,050 and 44,100 Hz added); warns how many minutes it takes | DIGITAL PROCESSING, 9, 3 | rates | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S96 | `digital.fx-pitch` | pitch change, ±35 semitones and 99 cents | DIGITAL PROCESSING, 9, 4 | semitones, cents | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S97 | `digital.fx-transform` | asks for a preset, then a key for the second voice; both voices together must fit in 32K | DIGITAL PROCESSING, 9, 5 | voices | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S98 | `digital.fx-spectrum` | spectrum synthesis: up to 24 spectra on time slices, from a palette of 100, with its own options menu (spectrum, time slice, amplitude and pitch contours, ratios, interpolate, load and save parameters, erase, synthesize) | DIGITAL PROCESSING, 9, 6 | sound | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S32 | `preset-management.menu` | the module name on the top line; functions printed on the panel | PRESET MANAGEMENT |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S33 | `preset-management.load` | Load preset | PRESET MANAGEMENT, 1 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S34 | `preset-management.save-all` | Save all to disk | PRESET MANAGEMENT, 2 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S35 | `preset-management.create` | Create preset | PRESET MANAGEMENT, 3 | name | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S36 | `preset-management.erase` | Erase preset | PRESET MANAGEMENT, 4 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S37 | `preset-management.copy` | Copy preset | PRESET MANAGEMENT, 5 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S38 | `preset-management.rename` | Rename preset | PRESET MANAGEMENT, 6 | name | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S39 | `preset-management.size` | Preset size | PRESET MANAGEMENT, 7 | nothing | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S40 | `preset-definition.menu` | the module name on the top line; functions printed on the panel | PRESET DEFINITION |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S99 | `preset-definition.stack` | Stack Presets: current preset thru the last of up to three above it (SE) | PRESET DEFINITION, 0 | how many | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S41 | `preset-definition.copy-voices` | Copy voices | PRESET DEFINITION, 1 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S42 | `preset-definition.assign` | Edit assignment | PRESET DEFINITION, 2 | key ranges | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S43 | `preset-definition.erase-voice` | Erase voice | PRESET DEFINITION, 3 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S44 | `preset-definition.dual` | Dual voice | PRESET DEFINITION, 4 | on or off | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S45 | `preset-definition.xfade` | Velocity crossfade or switch, positional crossfade | PRESET DEFINITION, 5 | type | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S46 | `preset-definition.arp` | Arpeggiator set-up | PRESET DEFINITION, 6 | pattern | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S47 | `preset-definition.midi` | MIDI set-up | PRESET DEFINITION, 7 | channel, out or thru, omni or poly, program change, start and stop, local | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S48 | `preset-definition.bend` | Pitch bend range | PRESET DEFINITION, 8 | semitones | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S49 | `preset-definition.realtime` | Real-time controls | PRESET DEFINITION, 9 | source to destination, controller numbers | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S50 | `analog.menu` | the module name on the top line; functions printed on the panel | ANALOG PROCESSING |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S51 | `analog.voice` | Change current voice(s) | ANALOG PROCESSING, 00 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S52 | `analog.level` | Attenuation, tuning, delay | ANALOG PROCESSING, 11 | values | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S53 | `analog.vca` | VCA envelope | ANALOG PROCESSING, 12 | envelope | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S54 | `analog.filter` | Cutoff, Q, envelope amount, tracking | ANALOG PROCESSING, 13 | values | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S55 | `analog.vcf-env` | Filter envelope | ANALOG PROCESSING, 14 | envelope | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S56 | `analog.lfo` | LFO rate, delay, variation | ANALOG PROCESSING, 15 | values | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S57 | `analog.lfo-to` | LFO to vibrato, tremolo, cutoff, pan | ANALOG PROCESSING, 16 | depths | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S58 | `analog.vel-to` | Velocity to level, cutoff, Q, pitch | ANALOG PROCESSING, 17 | amounts | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S59 | `analog.vel-attack` | Velocity to VCA and filter attack, pan | ANALOG PROCESSING, 18 | amounts | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S60 | `analog.pan` | Panning | ANALOG PROCESSING, 19 | position | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S61 | `analog.chorus` | Chorus | ANALOG PROCESSING, 20 | on or off | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S62 | `analog.kbd-mode` | Keyboard mode: solo, non-transpose | ANALOG PROCESSING, 21 | mode | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S63 | `analog.control-enable` | Control enable | ANALOG PROCESSING, 22 | key ranges | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S64 | `seq-manage.menu` | the module name on the top line; functions printed on the panel | SEQUENCER MANAGE |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S65 | `seq-manage.tempo` | Tempo | SEQUENCER MANAGE, 1 | BPM | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S66 | `seq-manage.clock` | Clock source: internal, MIDI, click 24, 48, 96 | SEQUENCER MANAGE, 2 | source | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S67 | `seq-manage.load` | Load sequence | SEQUENCER MANAGE, 3 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S68 | `seq-manage.erase` | Erase sequence | SEQUENCER MANAGE, 4 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S69 | `seq-manage.copy` | Copy sequence | SEQUENCER MANAGE, 5 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S70 | `seq-manage.rename` | Rename sequence | SEQUENCER MANAGE, 6 | name | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S71 | `seq-setup.menu` | the module name on the top line; functions printed on the panel | SEQUENCER SETUP |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S72 | `seq-setup.status` | Track status | SEQUENCER SETUP, 1 | per track | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S73 | `seq-setup.preset` | Track preset | SEQUENCER SETUP, 2 | per track | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S74 | `seq-setup.extend` | Auto extend | SEQUENCER SETUP, 3 | on or off | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S75 | `seq-setup.erase-track` | Erase track | SEQUENCER SETUP, 4 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S76 | `seq-setup.bounce` | Bounce track | SEQUENCER SETUP, 5 | which | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S77 | `seq-setup.super` | Super Mode | SEQUENCER SETUP, 6 | on or off | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S78 | `master.special` | Special, a number or the slider; the slider's top shows the OS version | MASTER, 8 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S79 | `master.special-copy-software` | Copy Software: new OS onto other disks | MASTER, 8, 1 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S80 | `master.special-overflow` | MIDI Overflow; on the SE renamed MIDI Master, with a global channel, overflow and (HD units) the HD bank key preset | MASTER, 8, 2 | SE: channel, overflow, HD bank | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); SE: [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| S81 | `master.special-disable` | Disable Channel | MASTER, 8, 3 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S82 | `master.special-recalibrate` | Recalibrate wheels, pressure, pedal, sliders, footswitch type | MASTER, 8, 4 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S83 | `master.special-audition` | Audition Note: play from the keypad | MASTER, 8, 5 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S84 | `master.special-analyzer` | MIDI Analyzer, in or out | MASTER, 8, 6 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S85 | `master.special-revision` | Software Revision: the OS version | MASTER, 8, 7 |  | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| S86 | `master.diag-confirm` | Emax Diagnostics, asking Y/N | MASTER, 8, 8 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S87 | `diag.menu` | Emax Diagnostics, 1–7 or slider | MASTER, 8, 8, YES |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S88 | `diag.bank-ram` | Bank RAM Test | MASTER, 8, 8, YES, 1 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S89 | `diag.eram` | ERAM Test, sound RAM | MASTER, 8, 8, YES, 2 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S90 | `diag.rs422` | RS-422 Test, needs a loop-back plug | MASTER, 8, 8, YES, 3 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S91 | `diag.floppy-write` | Wr/Ver Fl Test, until the disk is ejected | MASTER, 8, 8, YES, 4 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S92 | `diag.floppy-verify` | Ver Fl Test | MASTER, 8, 8, YES, 5 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S93 | `diag.panel` | Panel Test; ENTER twice leaves | MASTER, 8, 8, YES, 6 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| S94 | `diag.filter-trims` | Filter Trims, stored in EEPROM | MASTER, 8, 8, YES, 7 |  | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power, insert a sound disk | `play` | self-tests, then the OS and bank load from the disk | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M2 | `play` | LOAD ALL | `load-all` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M3 | `load-all` | ENTER | `play` | the whole disk is loaded into memory | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M4 | `play` | program change | same | another preset, when the preset allows it | MIDI program change | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M5 | `play` | MASTER | `master.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M6 | `master.menu` | 1 | `master.tune` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M7 | `master.menu` | 2 | `master.memory` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M8 | `master.menu` | 3 | `master.velocity` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M9 | `master.menu` | 4 | `master.erase-all` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M10 | `master.menu` | 5 | `master.format` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M11 | `master.menu` | 6 | `master.copy-disk` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M12 | `master.menu` | 7 | `master.bird-run` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M13 | `master.*` | MASTER | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M14 | `play` | SAMPLE | `sample.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M15 | `sample.menu` | 1 | `sample.vu` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M16 | `sample.menu` | 2 | `sample.place` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M17 | `sample.menu` | 3 | `sample.rate` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M18 | `sample.menu` | 4 | `sample.length` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M19 | `sample.menu` | 5 | `sample.threshold` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M20 | `sample.menu` | 6 | `sample.arm` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M21 | `sample.menu` | 7 | `sample.force` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M22 | `sample.menu` | 8 | `sample.stop` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M23 | `sample.menu` | 9 | `sample.current` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M24 | `sample.*` | SAMPLE | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M25 | `play` | DIGITAL PROCESSING | `digital.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M26 | `digital.menu` | 0 | `digital.voice` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M27 | `digital.menu` | 1 | `digital.truncate` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M28 | `digital.menu` | 2 | `digital.loop` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M29 | `digital.menu` | 3 | `digital.release-loop` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M30 | `digital.menu` | 4 | `digital.loop-mode` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M31 | `digital.menu` | 5 | `digital.taper` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M32 | `digital.menu` | 6 | `digital.splice` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M33 | `digital.menu` | 7 | `digital.combine` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M34 | `digital.menu` | 8 | `digital.xfade-loop` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M35 | `digital.menu` | 9 | `digital.effects` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M109 | `digital.effects` | 3 | `digital.fx-rate` | SE | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| M110 | `digital.effects` | 4 | `digital.fx-pitch` | SE | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| M111 | `digital.effects` | 5 | `digital.fx-transform` | SE | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| M112 | `digital.effects` | 6 | `digital.fx-spectrum` | SE | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| M113 | `digital.fx-rate`, `digital.fx-pitch`, `digital.fx-transform` | ENTER, YES | `play` | rewrites the sample; NO returns without change | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)); inferred (where it returns) |
| M36 | `digital.*` | DIGITAL PROCESSING | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M37 | `play` | PRESET MANAGEMENT | `preset-management.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M38 | `preset-management.menu` | 1 | `preset-management.load` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M39 | `preset-management.menu` | 2 | `preset-management.save-all` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M40 | `preset-management.menu` | 3 | `preset-management.create` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M41 | `preset-management.menu` | 4 | `preset-management.erase` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M42 | `preset-management.menu` | 5 | `preset-management.copy` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M43 | `preset-management.menu` | 6 | `preset-management.rename` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M44 | `preset-management.menu` | 7 | `preset-management.size` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M45 | `preset-management.*` | PRESET MANAGEMENT | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M46 | `play` | PRESET DEFINITION | `preset-definition.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M114 | `preset-definition.menu` | 0 | `preset-definition.stack` | SE | none | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| M47 | `preset-definition.menu` | 1 | `preset-definition.copy-voices` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M48 | `preset-definition.menu` | 2 | `preset-definition.assign` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M49 | `preset-definition.menu` | 3 | `preset-definition.erase-voice` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M50 | `preset-definition.menu` | 4 | `preset-definition.dual` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M51 | `preset-definition.menu` | 5 | `preset-definition.xfade` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M52 | `preset-definition.menu` | 6 | `preset-definition.arp` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M53 | `preset-definition.menu` | 7 | `preset-definition.midi` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M54 | `preset-definition.menu` | 8 | `preset-definition.bend` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M55 | `preset-definition.menu` | 9 | `preset-definition.realtime` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M56 | `preset-definition.*` | PRESET DEFINITION | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M57 | `play` | ANALOG PROCESSING | `analog.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M58 | `analog.menu` | 00 | `analog.voice` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M59 | `analog.menu` | 11 | `analog.level` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M60 | `analog.menu` | 12 | `analog.vca` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M61 | `analog.menu` | 13 | `analog.filter` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M62 | `analog.menu` | 14 | `analog.vcf-env` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M63 | `analog.menu` | 15 | `analog.lfo` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M64 | `analog.menu` | 16 | `analog.lfo-to` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M65 | `analog.menu` | 17 | `analog.vel-to` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M66 | `analog.menu` | 18 | `analog.vel-attack` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M67 | `analog.menu` | 19 | `analog.pan` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M68 | `analog.menu` | 20 | `analog.chorus` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M69 | `analog.menu` | 21 | `analog.kbd-mode` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M70 | `analog.menu` | 22 | `analog.control-enable` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M71 | `analog.*` | ANALOG PROCESSING | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M72 | `play` | SEQUENCER MANAGE | `seq-manage.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M73 | `seq-manage.menu` | 1 | `seq-manage.tempo` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M74 | `seq-manage.menu` | 2 | `seq-manage.clock` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M75 | `seq-manage.menu` | 3 | `seq-manage.load` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M76 | `seq-manage.menu` | 4 | `seq-manage.erase` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M77 | `seq-manage.menu` | 5 | `seq-manage.copy` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M78 | `seq-manage.menu` | 6 | `seq-manage.rename` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M79 | `seq-manage.*` | SEQUENCER MANAGE | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M80 | `play` | SEQUENCER SETUP | `seq-setup.menu` | a disk must be in the drive | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M81 | `seq-setup.menu` | 1 | `seq-setup.status` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M82 | `seq-setup.menu` | 2 | `seq-setup.preset` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M83 | `seq-setup.menu` | 3 | `seq-setup.extend` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M84 | `seq-setup.menu` | 4 | `seq-setup.erase-track` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M85 | `seq-setup.menu` | 5 | `seq-setup.bounce` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M86 | `seq-setup.menu` | 6 | `seq-setup.super` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M87 | `seq-setup.*` | SEQUENCER SETUP | `play` | de-activates the module; pressing another module's button opens that one instead | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M88 | `master.menu` | 8 | `master.special` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M89 | `master.special` | 1 | `master.special-copy-software` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M90 | `master.special` | 2 | `master.special-overflow` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M91 | `master.special` | 3 | `master.special-disable` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M92 | `master.special` | 4 | `master.special-recalibrate` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M93 | `master.special` | 5 | `master.special-audition` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M94 | `master.special` | 6 | `master.special-analyzer` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M95 | `master.special` | 7 | `master.special-revision` |  | none | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| M96 | `master.special` | 8 | `master.diag-confirm` | not on the menu | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M97 | `master.diag-confirm` | NO | `master.special` |  | none | inferred |
| M98 | `master.diag-confirm` | YES | `diag.menu` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M99 | `diag.menu` | 1 | `diag.bank-ram` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M100 | `diag.menu` | 2 | `diag.eram` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M101 | `diag.menu` | 3 | `diag.rs422` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M102 | `diag.menu` | 4 | `diag.floppy-write` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M103 | `diag.menu` | 5 | `diag.floppy-verify` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M104 | `diag.menu` | 6 | `diag.panel` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M105 | `diag.menu` | 7 | `diag.filter-trims` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M106 | `diag.panel` | ENTER x2 | `diag.menu` |  | none | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)); inferred (where it returns) |
| M107 | `diag.*` | MASTER | `play` |  | none | inferred |
| M108 | `seq-setup.menu` | PLAY | same | starts the sequencer | MIDI start, when the preset allows | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS version | `master.special-revision` | read the display | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| T2 | Watch incoming MIDI | `master.special-analyzer` | slider to MIDI in, ENTER | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| T3 | Chain two Emaxes for 16 voices | `master.special-overflow` | on in the first, off in the second | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| T4 | Follow MIDI clock | `seq-manage.clock` | slider to MIDI | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |
| T5 | Test every button and LED | `diag.panel` | press each; ENTER twice to leave | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| T7 | Load a hard-disk bank from a sequencer (SE HD) | `master.special-overflow` | set HDbank to a key preset, then send it and the bank number as two program changes | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| T6 | Play a rack Emax without a keyboard | `master.special-audition` | slider picks the note, 0–9 play it | documented ([owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `master.erase-all` | erases the whole bank in memory | documented |
| K2 | `master.format` | erases the disk being formatted | documented |
| K3 | `master.copy-disk` | erases memory, and the destination disk's contents | documented |
| K4 | `master.special-copy-software` | erases memory; writes the OS onto the destination disk (its sounds are kept) | documented |
| K5 | `load-all` | replaces everything in memory with the disk's bank | documented |
| K6 | `preset-management.save-all` | overwrites the bank on the disk | inferred |
| K7 | `preset-management.erase`, `preset-definition.erase-voice`, `seq-manage.erase`, `seq-setup.erase-track` | erase what they name | documented |
| K8 | `sample.arm`, `sample.force` | record a new sample, which takes memory | documented |
| K9 | `diag.floppy-write` | **destroys the disk's data**; runs until the disk is ejected | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| K10 | `diag.filter-trims` | changes the trims stored in the EEPROM | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| K12 | `digital.fx-rate`, `digital.fx-pitch`, `digital.fx-transform`, `digital.fx-spectrum` | rewrite or create samples, taking minutes and memory | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| K11 | `master.special-recalibrate` | a wrong calibration saved makes a wheel or slider misbehave until redone | documented |

Rows tagged documented without a link: [owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf).

## Remote navigation

No key-press or display-read message exists in E-mu's SysEx set ([E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf), restated in
[midi-documented.md](https://wiki.jamtronix.com/emax/midi-documented/index.md#sysex)): a script can set parameters, choose presets, load banks and request
machine status, but not press keys or read the screen (inferred, from the command list). MIDI also plays, and starts
and stops the sequencer.

## Open questions

| ID | Question |
|---|---|
| Q1 | Spectrum synthesis's options menu numbers, and whether the SE moved other functions |
| Q2 | The SEQUENCER SELECT module's pages |
| Q3 | Whether the SE added a key-press or display command to E-mu's set (its update manual lists none) |
