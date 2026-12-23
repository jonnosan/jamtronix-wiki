# Behringer DSP2024P: menu map

The front panel of the DSP2024P, for firmware version 1.01. The **display and the SETUP page labels are read from
the ROM** (`code`): the unit has a 4-character alphanumeric display driven from XDATA `0x3f0`, and the menu labels
`CHAN`, `OMNI`, `PRGM`, `CONT`, `STOR`, `DUMP`, `DREN`, `STER`/`MONO`, `EXTN`/`INTN`, `SER1`/`SER2`/`PARA` are
stored as plain 4-byte strings. The **moves between the states were not traced key-by-key in this image**; they
follow the Virtualizer family's SETUP convention as documented for the sibling FX2000, and are tagged `documented`
or `inferred` accordingly. Nothing was tried on a unit. The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Tag |
|---|---|---|---|
| P1 | WHEEL | in `preset`, scrolls the preset 1–100; in a SETUP page, sets that page's value | documented |
| P2 | SETUP | enters and leaves the SETUP menu | documented |
| P3 | EDIT 1 | in SETUP, selects and steps the **MIDI** pages; in `preset`, edits a parameter | documented |
| P4 | EDIT 2 | in SETUP, selects the **INPUT** page (`STER`/`MONO`) | documented |
| P5 | EDIT 3 | in SETUP, selects the **OUTPUT** page (`EXTN`/`INTN`) | documented |
| P6 | EDIT 4 | in SETUP, selects the **CONFIG** page (`SER1`/`SER2`/`PARA`) | documented |
| P7 | STORE | saves the current settings to a preset (press, pick a slot, press again) | documented |
| P8 | POWER | on/off | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> preset
    preset --> store
    store --> preset
    preset --> setup
    setup --> preset
    setup --> midi
    setup --> input
    setup --> output
    setup --> config
    midi --> dump_send
    midi --> dump_receive
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number / name | (home) | the preset (wheel); parameters (EDIT 1–4) | documented |
| S2 | `store` | the destination slot | `STORE` | the slot to store to (wheel) | documented |
| S3 | `setup` | the first SETUP page | `SETUP` | — (the EDIT controls choose a group) | documented |
| S4 | `midi.channel` | `CHAN` and 1–16 or `OFF` | `SETUP, EDIT1` | the MIDI channel (wheel) | code (label); documented (nav) |
| S5 | `midi.omni` | `OMNI` and `ON`/`OFF` | `SETUP, EDIT1 x2` | Omni (wheel) | code (label); documented (nav) |
| S6 | `midi.prgm` | `PRGM` and `BOTH`/`RECV`/`SEND`/`OFF` | `SETUP, EDIT1 x3` | program-change mode (wheel) | code (label); documented (nav) |
| S7 | `midi.cont` | `CONT` and `BOTH`/`RECV`/`SEND` | `SETUP, EDIT1 x4` | controller mode (wheel) | code (label); documented (nav) |
| S8 | `midi.store-enable` | `STOR` and `ON`/`OFF` | `SETUP, EDIT1 x5` | whether MIDI may overwrite a preset (wheel) | code (label); documented (nav) |
| S9 | `midi.dump` | `DUMP` | `SETUP, EDIT1 x6` | the dump sub-mode (wheel picks `GO` send or `DREN` receive) | code (label); documented (nav) |
| S10 | `input` | `STER` or `MONO` | `SETUP, EDIT2` | input mode (wheel) | code (label); documented (nav) |
| S11 | `output` | `EXTN` or `INTN` | `SETUP, EDIT3` | output mix: external (100% wet) or internal (wheel) | code (label); documented (nav) |
| S12 | `config` | `SER1`, `SER2` or `PARA` | `SETUP, EDIT4` | the two engines in series or parallel (wheel) | code (label); documented (nav) |
| S13 | `dump-send` | `GO`, then `DONE` | `SETUP, EDIT1 x6, GO` | — (transmits the whole unit) | documented; code (labels) |
| S14 | `dump-receive` | `DREN` | `SETUP, EDIT1 x6, DREN` | — (waits for an incoming dump; audio muted) | documented; code (label) |

## Moves

| ID | From | Do | To | When | Tag |
|---|---|---|---|---|---|
| MV1 | `preset` | STORE | `store` | | documented |
| MV2 | `store` | STORE | `preset` | a slot is shown | documented |
| MV3 | `preset` | SETUP | `setup` | | documented |
| MV4 | `setup` | SETUP | `preset` | leaves the menu | documented |
| MV5 | `setup` | EDIT1 | `midi.channel` | the first MIDI page | code (label); documented (nav) |
| MV6 | `midi.*` | EDIT1 | next | steps to the next MIDI page | documented; inferred |
| MV7 | `setup` | EDIT2 | `input` | | code (label); documented (nav) |
| MV8 | `setup` | EDIT3 | `output` | | code (label); documented (nav) |
| MV9 | `setup` | EDIT4 | `config` | | code (label); documented (nav) |
| MV10 | `midi.dump` | GO | `dump-send` | wheel set to `GO` | documented; code (label) |
| MV11 | `midi.dump` | DREN | `dump-receive` | wheel set to `DREN` | documented; code (label) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | back up the whole unit over MIDI | `midi.dump` | set the wheel to `GO` (or send `4F` by SysEx) | documented; code |
| T2 | run the two engines in parallel | `config` | set `PARA` | code (label); documented |
| T3 | feed it from a mono source | `input` | set `MONO` | code (label); documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `dump-receive` | loading a dump overwrites all presets and settings; audio is muted during the transfer | documented |

## Remote navigation

**No.** As on the DSP1000P, stock firmware exposes no SysEx (or CC) that presses a key, turns the wheel or reads
the display, so a script cannot drive or read the panel. The only remote actions are program change, controllers
and the undocumented SysEx read/dump commands ([midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md)); none of them moves
between the states above. The display buffer (XDATA `0x3f0`) and the key matrix exist in the hardware, so a remote
panel is a custom-firmware possibility only.

## Open questions

- The key-by-key navigation was not traced in this image; it is taken from the FX2000 sibling's SETUP convention.
  The control that enters SETUP, and whether EDIT 1 both selects and steps the MIDI pages, want confirming on a
  unit or in a deeper read.
- Power-on key combinations (factory restore; any version display).
- The `CONFIG` page's full set of routings (`SER1`/`SER2`/`PARA` are read from the ROM; there may be more).
