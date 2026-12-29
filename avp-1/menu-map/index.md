# Antares AVP-1 Vocal Producer: menu map

For the AVP-1 software described in Antares's owner's manual (Rev 1.2, January 2002); the version number is not
printed. Every page the manual names is here; nothing was seen on a unit. Each module key opens its own page, and PAGE
then steps through that module's pages in one direction; the order used here is the manual's, and that PAGE wraps is
inferred from "cycle". The cursor keys move between the fields of a page and the data knob changes the field under the
cursor; that is not a move. The Setup pages follow the order the manual describes them in (inferred). The keys are
laid out like the [ATR-1a's](https://wiki.jamtronix.com/atr-1a/menu-map/index.md) (data knob, cursor keys, PAGE, a SYSTEM or SETUP key), with a key
per module added.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Data knob | changes the field under the cursor: preset, values, names | none | documented |
| C2 | < and > | move between fields; on the controller and footswitch pages, between the function and its setting | none | documented |
| C3 | SETUP (LED) | enters Setup, or leaves it to the screen before; Setup values save themselves | none | documented |
| C4 | PAGE | the next page of Setup or of the current module | none | documented |
| C5 | PRESET | the Select Preset page, from anywhere | none | documented |
| C6 | SAVE | starts a save, steps through it, and confirms overwrites, dumps and restores | none | documented |
| C7 | SOURCE, MODEL, TUBE, LOW CUT | the mic modeler's pages | Tube Warmth and the two proximities by controller | documented |
| C8 | SCALE, SPEED | Auto-Tune's pages | Speed by controller | documented |
| C9 | COMP., ATTACK, RELEASE, KNEE, GATE | the compressor and gate pages; COMP. or GATE again shows the gain-reduction meter | every value but the knee by controller | documented |
| C10 | DE-ESS, ATTACK, RELEASE, HP | the de-esser's pages; DE-ESS again shows its meter | every value by controller | documented |
| C11 | BAND 1, BAND 2, DOUBLE TRACK, OUTPUT GAIN | the EQ, double-track and output pages | frequency, Q, slope, gain, mix, output gain by controller | documented |
| C12 | ON keys (six, LED) | each toggles its module: mic modeler, Auto-Tune, comp/gate, de-esser, EQ, double track | a controller each, if assigned | documented |
| C13 | Footswitch | main bypass, next preset, or any of the six ON switches | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    preset --> micmod: SOURCE etc
    preset --> autotune: SCALE, SPEED
    preset --> dyn: COMP etc
    dyn --> grmeter: COMP or GATE again
    preset --> deess: DE-ESS etc
    deess --> dsmeter: DE-ESS again
    preset --> eq: BAND, DOUBLE, OUTPUT
    eq --> bypass: Main Bypass ON
    bypass --> eq: Main Bypass OFF
    preset --> setup: SETUP
    setup --> preset: SETUP
    setup --> sending: SAVE on the dump page
    setup --> confirm: SAVE on the restore page
    confirm --> restoring: SAVE
    preset --> save: SAVE
    save --> preset: SAVE twice
    preset --> receiving: a dump arrives
    receiving --> badsysex: bad data
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | `Select Preset:` and the number and name | (home) | the preset (knob); program changes and the footswitch act here | documented |
| S2 | `micmod.source` | `Source Mic:` and a mic | SOURCE | 14 named mics, five generic kinds, Bypass | documented |
| S3 | `micmod.model` | `Model Mic:` and a type | MODEL | 11 model types, Bypass | documented |
| S4 | `micmod.lowcut` | `Src LC`, `Mdl LC`, each with Prox | LOW CUT | low cut on, off or `---`; proximity distance or OFF, for source and model | documented |
| S5 | `micmod.tube` | `Tube Warmth Amount:` | TUBE | drive in dB | documented |
| S6 | `autotune.scale` | the twelve note names, `*` under bypassed notes | SCALE | the stock scale; each note tune, bypass or blank | documented |
| S7 | `autotune.speed` | `Correction Speed (0 is fast)` | SPEED | speed 0–25 | documented |
| S8 | `dyn.comp` | `Th:`, `Ratio:`, `Gn:` with a level graph | COMP. | threshold, ratio, make-up gain | documented |
| S9 | `dyn.attack` | `Compressor Attack` | ATTACK (comp) | 0–200 ms | documented |
| S10 | `dyn.release` | `Compressor Release` | RELEASE (comp) | 0–3000 ms | documented |
| S11 | `dyn.knee` | `Compressor Knee: (0 is hard)` | KNEE | 0–100 | documented |
| S12 | `dyn.gate` | `Th:`, `Gate Ratio:` with a level graph | GATE | threshold, ratio | documented |
| S13 | `grmeter` | `C/G:` and a gain-reduction scale | COMP., COMP. |  | documented |
| S14 | `deess.deess` | `Th:`, `De-esser Ratio:` with the high-passed level | DE-ESS | threshold, ratio | documented |
| S15 | `deess.attack` | `De-esser Attack` | ATTACK (de-ess) | 0–200 ms | documented |
| S16 | `deess.release` | `De-esser Release` | RELEASE (de-ess) | 0–3000 ms | documented |
| S17 | `deess.hp` | `De-esser Highpass Frequency:` | HP | 2971 Hz to 20 kHz | documented |
| S18 | `dsmeter` | `DeS:` and a gain-reduction scale | DE-ESS, DE-ESS |  | documented |
| S19 | `eq.band1` | `EQ1` and its type, `f:`, `Q:` or `S:`, `Gn:` | BAND 1 | type, frequency, Q or slope, gain | documented |
| S20 | `eq.band2` | `EQ2`, as band 1 | BAND 2 | the same | documented |
| S21 | `eq.double` | `Double Track` and `Mono mix amount:` or `Stereo` | DOUBLE TRACK | mix 1–50 %, or stereo (knob fully down) | documented |
| S22 | `eq.output` | `Main Bypass:` and `Output Gain:` | OUTPUT GAIN | output gain −30 to +24 dB; main bypass | documented |
| S23 | `bypass` | the output page with `Main Bypass: ON` | OUTPUT GAIN, data knob to Main Bypass ON | main bypass off (knob) | documented |
| S24 | `setup.meter` | `In:` and a level scale | SETUP |  | documented |
| S25 | `setup.trim` | `Input Trim (digital)` | SETUP, PAGE | digital input trim | documented |
| S26 | `setup.audiotype` | `Audio Type` | SETUP, PAGE x2 | soprano, alto/tenor, low male, instrument | documented |
| S27 | `setup.detune` | `Auto-Tune Detune` | SETUP, PAGE x3 | −100 to +100 cents | documented |
| S28 | `setup.sensitivity` | `Auto-Tune Sensitivity:` | SETUP, PAGE x4 | 0–25 | documented |
| S29 | `setup.midi` | `MIDI Channel:`, `MIDI Prog Change:` | SETUP, PAGE x5 | channel 1–16 or OMNI; program change on or off | documented |
| S30 | `setup.controllers` | `MIDI Controllers` and a parameter with its number | SETUP, PAGE x6 | a controller 0–127 or OFF for each of 32 parameters | documented |
| S31 | `setup.footswitch` | `Footswitch Assign` and a function with ON or OFF | SETUP, PAGE x7 | eight functions, each on or off | documented |
| S32 | `setup.dump` | `<Save> For MIDI Dump` and the selection | SETUP, PAGE x8 | what to send: all and Setup, all, Setup, one preset | documented |
| S33 | `setup.sysex` | `Enable MIDI SysEx Reception:` | SETUP, PAGE x9 | YES or NO | documented |
| S34 | `setup.factory` | `<Save> to restore` and a preset or `Restore all Presets` | SETUP, PAGE x10 | which factory preset, or all | documented |
| S35 | `setup.contrast` | `LCD contrast` | SETUP, PAGE x11 | contrast | documented |
| S36 | `sending` | `Transmitting MIDI Data` | SETUP, PAGE x8, SAVE |  | documented |
| S37 | `confirm` | `Are you sure?` `<Save> to confirm` | SETUP, PAGE x10, SAVE |  | documented |
| S38 | `restoring` | `Factory Presets restore in progress.` | SETUP, PAGE x10, SAVE, SAVE |  | documented |
| S39 | `save.name` | `Edit name & <Save>`, `Name:` | SAVE | the name (cursor and knob) | documented |
| S40 | `save.dest` | `<Save> to overwrite:` and a number and name | SAVE, SAVE | the destination location (knob) | documented |
| S41 | `receiving` | `Receiving and storing MIDI Data` | SysEx dump arrives |  | documented |
| S42 | `badsysex` | `Bad SysEx Data Received` | SysEx dump arrives, (bad data) |  | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `preset` | plug in the supply; the version shows first | none | documented |
| M2 | any | PRESET | `preset` | from Setup too | none | documented |
| M3 | `preset` | program change | same | program change ON, on the receive channel | program change | documented |
| M4 | `preset` | footswitch | same | footswitch assigned to Increment Preset: the next preset | none | documented |
| M5 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | SOURCE | `micmod.source` |  | none | documented |
| M6 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | MODEL | `micmod.model` |  | none | documented |
| M7 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | LOW CUT | `micmod.lowcut` |  | none | documented |
| M8 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | TUBE | `micmod.tube` |  | none | documented |
| M9 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | SCALE | `autotune.scale` |  | none | documented |
| M10 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | SPEED | `autotune.speed` |  | none | documented |
| M11 | `preset`, `micmod.*`, `autotune.*`, `dyn.attack`, `dyn.release`, `dyn.knee`, `dyn.gate`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | COMP. | `dyn.comp` |  | none | documented |
| M12 | `dyn.comp` | COMP. | `grmeter` |  | none | documented |
| M13 | `grmeter` | COMP. | `dyn.comp` |  | none | documented |
| M14 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | ATTACK (comp) | `dyn.attack` |  | none | documented |
| M15 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | RELEASE (comp) | `dyn.release` |  | none | documented |
| M16 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | KNEE | `dyn.knee` |  | none | documented |
| M17 | `preset`, `micmod.*`, `autotune.*`, `dyn.comp`, `dyn.attack`, `dyn.release`, `dyn.knee`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | GATE | `dyn.gate` |  | none | documented |
| M18 | `dyn.gate` | GATE | `grmeter` |  | none | documented |
| M19 | `grmeter` | GATE | `dyn.gate` |  | none | documented |
| M20 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.attack`, `deess.release`, `deess.hp`, `eq.*`, `grmeter`, `dsmeter` | DE-ESS | `deess.deess` |  | none | documented |
| M21 | `deess.deess` | DE-ESS | `dsmeter` |  | none | documented |
| M22 | `dsmeter` | DE-ESS | `deess.deess` |  | none | documented |
| M23 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | ATTACK (de-ess) | `deess.attack` |  | none | documented |
| M24 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | RELEASE (de-ess) | `deess.release` |  | none | documented |
| M25 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | HP | `deess.hp` |  | none | documented |
| M26 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | BAND 1 | `eq.band1` |  | none | documented |
| M27 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | BAND 2 | `eq.band2` |  | none | documented |
| M28 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | DOUBLE TRACK | `eq.double` |  | none | documented |
| M29 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | OUTPUT GAIN | `eq.output` |  | none | documented |
| M30 | `micmod.*` | PAGE | next, wraps | every page of the module, one way | none | documented; the order and the wrap inferred |
| M31 | `autotune.*` | PAGE | next, wraps | every page of the module, one way | none | documented; the order and the wrap inferred |
| M32 | `dyn.*` | PAGE | next, wraps | every page of the module, one way | none | documented; the order and the wrap inferred |
| M33 | `deess.*` | PAGE | next, wraps | every page of the module, one way | none | documented; the order and the wrap inferred |
| M34 | `eq.*` | PAGE | next, wraps | every page of the module, one way | none | documented; the order and the wrap inferred |
| M35 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | an ON key | same | toggles that module (six keys) | a controller, if assigned | documented |
| M36 | `eq.output` | data knob to Main Bypass ON | `bypass` |  | a controller cannot: main bypass is not assignable | documented |
| M37 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | footswitch | `bypass` | footswitch assigned to Main Bypass; shows the output page | none | documented |
| M38 | `bypass` | data knob to Main Bypass OFF | `eq.output` |  | none | documented |
| M39 | `bypass` | footswitch | `eq.output` | footswitch assigned to Main Bypass | none | documented; where it lands inferred |
| M40 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | SETUP | `setup.meter` | the SETUP key lights | none | documented; the first page inferred |
| M41 | `setup.*` | PAGE | next, wraps | one way only | none | documented; the order and the wrap inferred |
| M42 | `setup.*` | SETUP | back | to the screen before Setup | none | documented |
| M43 | `setup.dump` | SAVE | `sending` | sends the selection chosen on the page | none | documented |
| M44 | `sending` | (done) | `setup.dump` | Transmission Complete for about 2 s | none | documented; where it lands inferred |
| M45 | `setup.factory` | SAVE | `confirm` |  | none | documented |
| M46 | `confirm` | SAVE | `restoring` |  | none | documented |
| M47 | `restoring` | (done) | `setup.factory` | about 9 s for all presets; a single one at once; Restore completed for a few seconds | none | documented |
| M48 | `preset`, `micmod.*`, `autotune.*`, `dyn.*`, `deess.*`, `eq.*`, `grmeter`, `dsmeter` | SAVE | `save.name` |  | none | documented |
| M49 | `save.name` | SAVE | `save.dest` |  | none | documented |
| M50 | `save.dest` | SAVE | back | stores to the location shown; a short confirmation first | none | documented |
| M51 | any | SysEx dump arrives | `receiving` | SysEx reception YES | an AVP dump | documented |
| M52 | `receiving` | (done) | back | MIDI Load Complete for about 2 s | none | documented; where it lands not stated |
| M53 | `receiving` | (bad data) | `badsysex` |  | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `setup.dump` | choose All Presets + Setup, start the recorder, SAVE | documented |
| T2 | Restore a backup | `setup.sysex` | set YES, play the dump into MIDI In | documented |
| T3 | Copy a preset | `save.name` | from the source preset: SAVE, name, SAVE, choose the new location, SAVE | documented |
| T4 | Automate a parameter | `setup.controllers` | choose the parameter, >, choose the controller number | documented |
| T5 | Bring back one factory preset | `setup.factory` | choose it, SAVE, SAVE | documented |
| T6 | Tune to a band not at A = 440 Hz | `setup.detune` | 4 cents per hertz | documented |
| T7 | Correct a voice | `setup.audiotype` | choose the voice type, then set the scale and speed, and turn Auto-Tune ON | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `restoring` | overwrites the chosen location, or all 35, with the factory presets | documented |
| TC2 | `receiving` | a dump replaces the presets, the Setup values or both, with no prompt | documented |
| TC3 | M50 | overwrites the preset at the location shown; factory and user presets share the 35 locations | documented |
| TC4 | `bypass` | every other key is ignored until bypass is turned off | documented |
| TC5 | M2 | leaving a preset without saving loses its edits, scale edits too | documented |
| TC6 | `setup.sysex` | left at YES, any valid AVP dump on the cable is stored | documented |

## Remote navigation

No. No message presses a key or reads the display. What a script can do is select presets by program change, move
the 32 assignable parameters and the six module switches by controllers once they are assigned on the unit, and load
dumps while reception is on ([midi-documented.md](https://wiki.jamtronix.com/avp-1/midi-documented/index.md#messages)). The unit cannot be asked what page it
shows; the panel's dumps are the only read-back, and they are started by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | The order of the pages under PAGE in each module and in Setup, and whether they wrap |
| Q2 | Which Setup page SETUP opens first |
| Q3 | Where the unit returns after a dump is received, and how the bad-data screen is left |
| Q4 | Whether a power-on key exists (see [boot-and-firmware.md](https://wiki.jamtronix.com/avp-1/boot-and-firmware/index.md#power-on-keys)) |
| Q5 | Every page here comes from the manual; none has been seen on a unit |
