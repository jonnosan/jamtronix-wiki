# E-mu Planet Phatt and Carnaval: menu map

For the Planet Phatt as described in its [operation manual, FI542 Rev B](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf)
(1996). Complete at the level of pages: the main screen, the 27 Master pages, the Edit pages and the Beats screen, in
the manual's order. The Carnaval is reported to share the layout ([Sound On Sound](https://www.soundonsound.com/reviews/emu-carnaval-latin)).
Nothing was watched on a unit. The [Orbit 9090's map](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md), read from its code and walked on a
unit, has the same Master pages and adds cursor positions and screen text.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MASTER | opens the Master menu on its last page; again closes it; its LED shows it is open | none documented | documented |
| C2 | EDIT | opens the Edit menu; again closes it | none documented | documented |
| C3 | HOME/ENTER | does what a page offers while its LED flashes; starts and stops Beats | none documented | documented |
| C4 | CURSOR <, CURSOR > | the next or previous field; CURSOR > held while turning the wheel moves the cursor both ways | none documented | documented |
| C5 | Data entry wheel | on a page title it changes the page; on a field it changes the value; it accelerates | none documented | documented |
| C6 | MASTER+EDIT | Beats screen, in and out | none | documented |
| C7 | VOLUME | master volume | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    main --> master: MASTER
    master --> main: MASTER
    main --> edit: EDIT
    edit --> main: EDIT
    main --> beats: MASTER+EDIT
    beats --> main: MASTER+EDIT
    master --> demo: ENTER on DEMO SEQUENCE
    demo --> master: ENTER
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | channel, volume and pan on line 1; the preset number and name on line 2 | (home) | the channel's preset, volume, pan | documented |
| S2 | `master.master-tune` | the MASTER TUNE page (the manual's page name) | MASTER, WHEEL to page | master tuning | documented |
| S3 | `master.transpose` | the TRANSPOSE page (the manual's page name) | MASTER, WHEEL to page | transpose all presets | documented |
| S4 | `master.global-bend` | the GLOBAL BEND page (the manual's page name) | MASTER, WHEEL to page | bend range for presets set to global | documented |
| S5 | `master.global-vel-curve` | the GLOBAL VEL CURVE page (the manual's page name) | MASTER, WHEEL to page | velocity curve for presets set to global | documented |
| S6 | `master.mix-output` | the MIX OUTPUT page (the manual's page name) | MASTER, WHEEL to page | each channel's output: preset, Main, Sub 1, Sub 2 | documented |
| S7 | `master.midi-mode` | the MIDI MODE page (the manual's page name) | MASTER, WHEEL to page | Omni, Poly, Multi, Mono; device ID | documented |
| S8 | `master.midi-mode-change` | the MIDI MODE CHANGE page (the manual's page name) | MASTER, WHEEL to page | whether mode messages are obeyed | documented |
| S9 | `master.midi-overflow` | the MIDI OVERFLOW page (the manual's page name) | MASTER, WHEEL to page | notes past 32 voices sent on to MIDI OUT | documented |
| S10 | `master.midi-enable` | the MIDI ENABLE page (the manual's page name) | MASTER, WHEEL to page | receive on or off per channel | documented |
| S11 | `master.midi-bank` | the MIDI BANK SELECT page (the manual's page name) | MASTER, WHEEL to page | each channel's bank | documented |
| S12 | `master.midi-program-map` | the MIDI PROG→PRESET page (the manual's page name) | MASTER, WHEEL to page | program number to preset | documented |
| S13 | `master.preset-change` | the PRESET CHANGE page (the manual's page name) | MASTER, WHEEL to page | program changes obeyed per channel | documented |
| S14 | `master.controller-assign` | the CONTROLLER ASSIGN page (the manual's page name) | MASTER, WHEEL to page | CC numbers of controllers A–D | documented |
| S15 | `master.x-factor-control` | the X FACTOR CONTROL page (the manual's page name) | MASTER, WHEEL to page | controllers that raise and lower the X-Factor | documented |
| S16 | `master.tempo-control` | the TEMPO CONTROL page (the manual's page name) | MASTER, WHEEL to page | controllers that raise and lower the tempo | documented |
| S17 | `master.retrigger` | the RETRIGGER page (the manual's page name) | MASTER, WHEEL to page | retrigger channel and rate | documented |
| S18 | `master.pitch-wheel-scratch` | the PITCH WH→SCRATCH page (the manual's page name) | MASTER, WHEEL to page | scratch channel and amount | documented |
| S19 | `master.footswitch-assign` | the FOOTSWITCH ASSIGN page (the manual's page name) | MASTER, WHEEL to page | CC numbers of footswitches 1–3 | documented |
| S20 | `master.send-midi-data` | the SEND MIDI DATA page (the manual's page name) | MASTER, WHEEL to page | what to send; ENTER sends it | documented |
| S21 | `master.beats-midi-out` | the BEATS MIDI OUT page (the manual's page name) | MASTER, WHEEL to page | Beats played out of MIDI OUT | documented |
| S22 | `master.user-key-tuning` | the USER KEY TUNING page (the manual's page name) | MASTER, WHEEL to page | the user tuning table | documented |
| S23 | `master.song-start-stop` | the SONG START/STOP page (the manual's page name) | MASTER, WHEEL to page | whether MIDI Start and Stop run Beats | documented |
| S24 | `master.global-tempo` | the GLOBAL TEMPO page (the manual's page name) | MASTER, WHEEL to page | tempo, or external clock | documented |
| S25 | `master.beats-control` | the BEATS CONTROL page (the manual's page name) | MASTER, WHEEL to page | the Beats keys and their note | documented |
| S26 | `master.beats-mode` | the BEATS MODE page (the manual's page name) | MASTER, WHEEL to page | how tempo, X-Factor and preset follow a beat | documented |
| S27 | `master.demo-sequence` | the DEMO SEQUENCE page (the manual's page name) | MASTER, WHEEL to page | ENTER plays a demo | documented |
| S28 | `master.viewing-angle` | the VIEWING ANGLE page (the manual's page name) | MASTER, WHEEL to page | LCD angle | documented |
| S29 | `edit.preset-name` | the PRESET NAME page (the manual's page name) | EDIT, WHEEL to page | the name | documented |
| S30 | `edit.pri-instrument` | the PRIMARY INSTRUMENT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S31 | `edit.sec-instrument` | the SECONDARY INSTRUMENT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S32 | `edit.pri-key-range` | the PRIMARY KEY RANGE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S33 | `edit.sec-key-range` | the SECONDARY KEY RANGE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S34 | `edit.coarse-tune` | the COARSE TUNING page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S35 | `edit.fine-tune` | the FINE TUNING page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S36 | `edit.volume` | the VOLUME page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S37 | `edit.pan` | the PAN page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S38 | `edit.alt-env-onoff` | the ALTERNATE ENVELOPE ON/OFF page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S39 | `edit.pri-alt-env` | the PRIMARY ALTERNATE ENVELOPE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S40 | `edit.sec-alt-env` | the SECONDARY ALTERNATE ENVELOPE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S41 | `edit.delay` | the DELAY page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S42 | `edit.sound-start` | the SOUND START page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S43 | `edit.reverse` | the REVERSE SOUND page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S44 | `edit.solo` | the SOLO MODE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S45 | `edit.portamento` | the PORTAMENTO RATE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S46 | `edit.chorus` | the CHORUS page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S47 | `edit.xfade-mode` | the CROSSFADE MODE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S48 | `edit.xfade-direction` | the CROSSFADE DIRECTION page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S49 | `edit.xfade-balance` | the CROSSFADE BALANCE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S50 | `edit.xfade-amount` | the CROSSFADE AMOUNT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S51 | `edit.xswitch-point` | the CROSS-SWITCH POINT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S52 | `edit.pri-filter-type` | the PRIMARY FILTER TYPE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S53 | `edit.pri-filter` | the PRIMARY FILTER CUTOFF, Q page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S54 | `edit.sec-filter-type` | the SECONDARY FILTER TYPE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S55 | `edit.sec-filter` | the SECONDARY FILTER CUTOFF, Q page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S56 | `edit.aux-env` | the AUXILIARY ENVELOPE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S57 | `edit.lfo1-shape` | the LFO 1 SHAPE, AMOUNT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S58 | `edit.lfo1-rate` | the LFO 1 RATE, DELAY, VARIATION page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S59 | `edit.lfo2-shape` | the LFO 2 SHAPE, AMOUNT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S60 | `edit.lfo2-rate` | the LFO 2 RATE, DELAY, VARIATION page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S61 | `edit.key-vel-mod` | the KEYBOARD AND VELOCITY MODULATION page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S62 | `edit.realtime-mod` | the REALTIME MODULATION page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S63 | `edit.footswitch` | the FOOTSWITCH CONTROL page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S64 | `edit.bend-range` | the PITCH BEND RANGE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S65 | `edit.pressure` | the PRESSURE AMOUNT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S66 | `edit.controller-amount` | the MIDI CONTROLLER AMOUNT page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S67 | `edit.velocity-curve` | the VELOCITY CURVE page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S68 | `edit.keyboard-center` | the KEYBOARD CENTER page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S69 | `edit.keyboard-tuning` | the KEYBOARD TUNING page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S70 | `edit.mix-output` | the MIX OUTPUT ASSIGN page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S71 | `edit.links` | the PRESET LINKS page (the manual's page name) | EDIT, WHEEL to page |  | documented |
| S72 | `edit.save` | the SAVE PRESET page (the manual's page name) | EDIT, WHEEL to page | ENTER stores to the preset shown | documented |
| S73 | `beats` | the Beats screen: beat or Song, tempo, X-Factor, preset | MASTER+EDIT | beat 0–99 or Song, tempo, X-Factor, preset | documented |
| S74 | `demo` | the demo sequence playing | MASTER, WHEEL to page, ENTER | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `main` | | none | documented |
| M2 | `main`, `edit.*` | MASTER | `master.master-tune` | after power-on; later the last Master page used | none | documented; the first page after power-on inferred |
| M3 | `master.*` | MASTER | `main` | | none | documented |
| M4 | `main`, `master.*` | EDIT | `edit.preset-name` | after power-on; later the last Edit page used | none | documented (as Master); the first page inferred |
| M5 | `edit.*` | EDIT | `main` | | none | documented |
| M6 | `master.*`, `edit.*` | WHEEL up | next | cursor on the page title | none | documented |
| M7 | `master.*`, `edit.*` | WHEEL down | prev | cursor on the page title | none | documented |
| M8 | `master.demo-sequence` | ENTER | `demo` | | none | documented |
| M9 | `demo` | ENTER | `master.demo-sequence` | | none | documented |
| M10 | `master.send-midi-data` | ENTER | same | sends the chosen data | none | documented |
| M11 | `edit.save` | ENTER | `main` | stores the edited preset | none | documented; the return inferred |
| M12 | `main` | MASTER+EDIT | `beats` | | none | documented |
| M13 | `beats` | MASTER+EDIT | `main` | Beats keep playing if started | none | documented |
| M14 | `beats` | ENTER | same | starts or stops the beat or Song | MIDI Start and Stop, with Song Start/Stop on | documented |
| M15 | any | a preset, bank or settings dump at MIDI IN | same | loads it at once | the dump | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up user presets | `master.send-midi-data` | User Presets, ENTER, record MIDI OUT | documented |
| T2 | Back up beats and Songs | `master.send-midi-data` | User Beat Data, ENTER | documented |
| T3 | Set the device ID | `master.midi-mode` | the ID field | documented |
| T4 | Follow MIDI clock | `master.global-tempo` | below the lowest tempo, external | documented |
| T5 | Read the version | none on the panel | send `F0 18 0A dd 0A F7` | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M15 | a received dump replaces user presets, beats or settings with no question asked | documented |
| K2 | M11 | storing overwrites the preset shown | documented |

## Remote navigation

By the documents, no: no key-press or display message is documented for the Planet Phatt. But the Orbit 9090, the same
hardware with the same product ID, answers E-mu's Proteus SoundEngine panel commands in its stock OS:
`F0 18 0A dd 19 0s F7` presses MASTER (0), EDIT (1), ENTER (2), CURSOR > (4) or turns the wheel (3 down, 5 up),
and `F0 18 0A dd 17 F7` returns the screen, cursor and LEDs ([the Orbit's remote navigation](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md#remote-navigation)).
If they work here (inferred, untried), every page above but Beats can be reached and read by a script.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Orbit's panel commands work on the Planet Phatt and Carnaval |
| Q2 | The Edit page order on the unit and the exact screen text, which the manual gives only in part |
| Q3 | The Carnaval's differences, if any |
