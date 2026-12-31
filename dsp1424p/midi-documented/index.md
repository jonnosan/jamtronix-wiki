# Behringer Ultramizer Pro DSP1424P: documented MIDI implementation

What Behringer documents, restated in our own words. Nothing was tried on a unit.

## Sources

The [user's manual](https://www.manualsdir.com/manuals/55236/behringer-dsp1424p.html), section 2.5 (MIDI control)
and the appendix (chart and controller table). Details in [sources.md](https://wiki.jamtronix.com/dsp1424p/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | 1–16, or off (shown `-`); omni on or off | documented |
| N2 | Controller mode | 0 none, 1 receive only, 2 send only, 3 both | documented |
| N3 | Program-change mode | the same four choices | documented |
| N4 | SysEx header | not documented; the code uses Behringer's ID `00 20 32` ([midi.org](https://midi.org/sysexidtable)) with the model byte `05`, the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)'s frame ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#messages)) | code |

## Messages

### Controllers

| ID | CC | Parameter | Values | Tag |
|---|---|---|---|---|
| M1 | 70 | Max. Out Level | 0–48 for −48 to 0 dB | documented |
| M2 | 71 | RMS mode | 0 peak, 1 RMS | documented |
| M3 | 72 | Stereo width (3D surround) | 0–100 | documented |
| M4 | 73–75 | Ultramizer density, speed, range | 0–100, 0–99, 0–24 | documented |
| M5 | 76–77 | Denoiser threshold (0 = off, then −90 to 0 dB), sensitivity | 0–91, 0–100 | documented |
| M6 | 78 | which channel is edited | 0 coupled, 1 left, 2 right | documented |
| M7 | 79–82 | Exciter process and tune; super bass process and tune | 0–100 each | documented |
| M8 | 83 | Crossover, 31 ISO steps from 20 Hz to 20 kHz | 0–30 | documented |
| M9 | 84–85 | Low band mute, high band mute | 0 on, 1 muted | documented |
| M10 | 86 | Store: the current settings to preset 1–50 | 0–49; only with store enable on | documented |
| M11 | 87 | In / out | 0 out, 1 in | documented |

### Other messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change 0–49 | presets 1–50, sent and received | chart | documented |
| P2 | Bulk dump out | `d` page set to 2, PRESET | 2.5 | documented |
| P3 | Bulk dump in | `d` page set to 1, PRESET: the unit waits, the MIDI LED flashes while data arrives | 2.5 | documented |
| P4 | Thru | MIDI Thru copies MIDI In | 2.5 | documented |
| P5 | Notes, pitch bend, aftertouch, clock | not used | chart | documented |

Editing or recalling sends the matching controllers and program changes (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. The manual disagrees with itself: its chart marks System Exclusive as neither sent nor
received, while section 2.5 describes sending and receiving a bulk dump (documented). The code sends and answers
SysEx: a dump and four requests ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md)) (code).

The code matches the documented messages: controllers 70–87 go to one handler each, controller 86 stores only while
store enable is on and only to presets 0–49, and program changes 0–49 select presets (code, version 1.3).
