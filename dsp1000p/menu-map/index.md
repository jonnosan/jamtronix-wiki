# Behringer DSP1000P: menu map

The whole front panel of the DSP1000P, for software **REV 1.0a**. The states, the key handling and the power-on
modes are read from the code and checked against the user manual; **nothing was tried on a unit**, so every row
is tagged `code`, `documented` or `inferred`, never `measured`. The panel is a 2½-digit LED number with two L/R
level ladders and per-button LEDs; there is no text screen.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route dsp1000p STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | WHEEL | in `preset`, scrolls the preset 1–100; in a menu page, sets that page's value | program change | documented; code |
| P2 | EFFECT | selects the effect algorithm; also "any other key" that leaves the MIDI or Mix menu | CC 20 | documented; code |
| P3 | EDIT A | sets the first editable parameter of the preset (the delay time on the delay presets) | CC 23 | documented; code |
| P4 | EDIT B | sets the second editable parameter (feedback on the delay presets) | CC 24 | documented; code |
| P5 | EQ LO / EQ HI | set the low / high EQ of the preset; **pressed together, enter Mix mode** (the mix itself is CC 27) | CC 25 / CC 26 | documented; code |
| P6 | ENGINE L / ENGINE R | pick which channel EDIT A/B change; both together = COUPLE | CC 22 | documented; code |
| P7 | IN/OUT | bypass or mute; steps the pages inside the MIDI menu | CC 29 | documented; code |
| P8 | STORE | save to a preset (press, pick a location with the wheel, press again); starts a dump send or receive on the MIDI `d` page | CC 28 (store-enable on) | documented; code |
| P10 | VARIATION | picks a variation of the effect (1–32; on the delays, the range the delay time sits in) | CC 21 | documented; code |
| P9 | POWER | on/off; held key combinations at power-on select the modes below | none | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> preset
    off --> version
    off --> factory_reset
    preset --> store
    preset --> mix
    preset --> midi
    store --> preset
    mix --> preset
    midi --> preset
    midi --> receive
    receive --> off
    midi --> sending
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number 1–100 (a dot while a new one loads) | (home) | the preset (wheel); the algorithm (EFFECT); EDIT A/B, EQ LO/HI values; the engine side (ENGINE L/R/both); IN/OUT bypass | documented; code |
| S2 | `store` | the memory location to store to | `STORE` | the destination slot (wheel) | documented; code |
| S3 | `mix` | two dashes (External Mix) or a number 0–100 (Internal Mix) | `EQ LO+EQ HI` | the effect intensity (wheel, Internal Mix); hold both EQ keys ~2 s to toggle External/Internal | documented; code |
| S4 | `midi.channel` | a small `c` and the channel 1–16 (`-` = MIDI off) | `IN/OUT+STORE` | the MIDI channel (wheel) | documented; code |
| S5 | `midi.omni` | `O` and 0/1 | `IN/OUT+STORE, IN/OUT` | Omni on/off (wheel) | documented; code |
| S6 | `midi.controller` | `C` and 0–3 | `IN/OUT+STORE, IN/OUT x2` | controller mode (wheel) | documented; code |
| S7 | `midi.program` | `P` and 0–3 | `IN/OUT+STORE, IN/OUT x3` | program-change mode (wheel) | documented; code |
| S8 | `midi.store-enable` | `S` and 0/1 | `IN/OUT+STORE, IN/OUT x4` | whether CC 28 may overwrite a preset (wheel) | documented; code |
| S9 | `midi.dump` | `d` and 0/1/2 | `IN/OUT+STORE, IN/OUT x5` | the SysEx mode: 0 off, 1 receive, 2 send (wheel) | documented; code |
| S10 | `receive` | flashing dots, both level ladders lit | `IN/OUT+STORE, IN/OUT x5, STORE` | — (waits for a whole-unit dump; on its end the unit writes it and restarts) | documented; code |
| S11 | `sending` | audio muted while it transmits | `IN/OUT+STORE, IN/OUT x5, STORE` | — (sends the whole-unit dump) | documented; code |
| S12 | `version` | `1.0` | `power-on: EFFECT` | — (held until the key is released) | code |
| S13 | `factory-reset` | the preset numbers counting up | `power-on: EFFECT+STORE` | — (rewrites all 100 presets to defaults) | documented; code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| MV1 | `preset` | STORE | `store` | | none | documented; code |
| MV2 | `store` | STORE | `preset` | a location is shown | CC 28 (store-enable on) stores without the panel | documented; code |
| MV3 | `preset` | EQ LO+EQ HI | `mix` | | none | documented; code |
| MV4 | `mix` | EFFECT | `preset` | any other key leaves Mix mode | none | documented; inferred (the exact leave key) |
| MV5 | `preset` | IN/OUT+STORE | `midi.channel` | held ~2 s | none | documented; code |
| MV6 | `midi.*` | IN/OUT | next | steps to the next page | none | documented; code |
| MV7 | `midi.*` | EFFECT | `preset` | any other key leaves the MIDI menu | none | documented; code |
| MV8 | `midi.dump` | STORE | `receive` | the page shows 1 | none | documented; code |
| MV12 | `receive` | any key | off | while waiting: the unit restarts, nothing written | none | code |
| MV13 | `receive` | (a complete dump arrives) | off | the unit writes the dump and restarts | the dump itself | code |
| MV9 | `midi.dump` | STORE | `sending` | the page shows 2 | SysEx `4F` sends the same dump without the panel | documented; code |
| MV10 | off | power-on: EFFECT | `version` | held at switch-on | none | code |
| MV11 | off | power-on: EFFECT+STORE | `factory-reset` | held ~2 s at switch-on | none | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | back up the whole unit over MIDI | `midi.dump` | set the value to 2 and press STORE, or just send `4F` by SysEx | documented; code |
| T2 | reset all presets to factory defaults | `factory-reset` | hold EFFECT + STORE while switching on, ~2 s | documented; code |
| T3 | see the firmware version | `version` | hold EFFECT while switching on | code |
| T6 | restore a whole-unit dump | `receive` | set `midi.dump` to 1, press STORE, then play the dump in; a dump made on another MIDI channel is ignored unless Omni is on or its device byte is changed to `7F` | code |
| T4 | let a sequencer overwrite presets by CC 28 | `midi.store-enable` | set it to 1 (it turns itself off at power-off) | documented; code |
| T5 | back up or restore presets as CCs | `midi.program`, `midi.controller`, `midi.store-enable` | back up: `P` = 1, `C` = 2 or 3, then send program changes; restore: `C` = 1 or 3, `S` = 1, then play the CCs back ([midi-documented.md](https://wiki.jamtronix.com/dsp1000p/midi-documented/index.md#backing-up-and-restoring-presets-as-ccs)) | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `factory-reset` | rewrites all 100 user presets with the factory defaults — every stored preset is lost | documented; code |
| TC2 | `receive` | a completed dump overwrites **all** presets and the MIDI settings, with no checksum. Only the device byte is checked (the MIDI channel, unless Omni is on or the byte is `7F`), so another unit's dump on the same channel, or a damaged one that still ends in `F7`, is written as it stands | code |
| TC3 | `sending` | audio is muted for the whole transmission | documented |

Setting the `midi.store-enable` page to 1 is a further hazard that is not a navigation state: with it on, any CC 28
on the MIDI channel overwrites the preset at that controller value, so a stray controller can destroy presets
[documented]. It turns itself off at power-off. Visiting the page is harmless; only the value 1 is the risk.

## Remote navigation

**No.** Stock REV 1.0a firmware exposes no way for a script to drive the panel: there is no SysEx (or CC) that
presses a key, turns the wheel or opens a menu page, and none that reads the display. The only remote actions are
program change and CC 20–30 (which set values, not navigation) and the four query SysEx commands
([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)), none of which moves between the states above. A script therefore
cannot tell which state the unit is in, and cannot recover one that is lost at the panel. The ingredients for a
remote panel (a readable segment buffer, a writable key latch) exist in RAM but are reachable only from custom
firmware ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)).

## Open questions

- How Mix mode is left (MV4 assumes "any other key", as the MIDI menu documents for itself).
- The manual calls the MIDI menu five pages in one place and then describes the sixth (`d`); the code has all
  six.
