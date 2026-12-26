# Roland TR-8: documented MIDI implementation

What Roland documents for the TR-8, restated in our own words. The device's real behaviour that the documents get
wrong or omit is in the last section and in [midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md).

## Sources

Roland's TR-8 MIDI Implementation Chart (v1.11, 2014), the owner's manual (2014), and the firmware update notes
covering v1.10–1.60 (details in [sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md)). Facts are paraphrased, not quoted.

## Conventions

- One MIDI channel for transmit and receive, set in the power-on setup (OFF, 1–16, or OMNI; OMNI transmits on 10).
- Ports: 5-pin DIN IN and OUT, and USB (MIDI + audio; a Roland driver is required for USB audio). If clock arrives
  on both DIN and USB, USB wins.
- Note names follow the loaded kit; the Note column below is for a unit with the 7X7-TR8 expansion.

## Messages

### Notes

| ID | Instrument | Note | Tag |
|---|---|---|---|
| N1 | Bass drum | 36 (BD2 = 35) | documented |
| N2 | Snare | 38 (SD2 = 40) | documented |
| N3 | Low / mid / high tom | 43 / 47 / 50 | documented |
| N4 | Rim shot (cowbell 56) | 37 | documented |
| N5 | Hand clap (tambourine 54) | 39 | documented |
| N6 | Closed / open hat | 42 / 46 | documented |
| N7 | Crash / ride | 49 / 51 | documented |

Without the 7X7-TR8 expansion several instruments answer two notes [documented]: bass drum 35 and 36, snare 38 and
40, low tom 41 and 43, mid tom 45 and 47, high tom 48 and 50, closed hat 42 and 44. Rim shot 37, hand clap 39,
open hat 46, crash 49 and ride 51 are the same either way.

Note On is `9n`; Note Off is sent as `9n` with velocity 0. From v1.10 the firmware also maps the four effect
switches and their mutes to low notes: C0, D0, E0, F0 switch the accent, reverb, delay and ext-in steps on and off, and G0,
A0, B0, C1 mute them. The update notes give note names only, not numbers [documented].

### Control Change (sent and received unless noted)

| ID | CC | Function | Tag |
|---|---|---|---|
| CC1 | 9 | shuffle | documented |
| CC2 | 12 / 13 | ext-in level / ext-in side-chain | documented |
| CC3 | 16 / 17 / 18 | delay level / time / feedback | documented |
| CC4 | 89 / 90 / 91 | reverb time / gate / level | documented |
| CC5 | 20–24 | BD tune / attack / comp / decay / level | documented |
| CC6 | 25–29 | SD tune / snappy / comp / decay / level | documented |
| CC7 | 46–57 | LT, MT, HT, RS tune/decay/level (three each) | documented |
| CC8 | 58–63 | HC, CH tune/decay/level | documented |
| CC9 | 80–88 | OH, CC, RC tune/decay/level | documented |
| CC10 | 71 | accent | documented |
| CC11 | 68 / 69 / 70 | scatter type / depth / on-off (**received only**) | documented |

### Program Change, clock and transport

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| P1 | Program Change | received (not sent); values 0–15 select kits 1–16. The kit being left is stored first | documented; code; measured 12 Dec 2026 (one unit) |
| P2 | Clock `F8` | sent; received for tempo (clock source AUTO follows DIN or USB) | documented |
| P3 | Start `FA` / Stop `FC` | sent and received; from v1.10 a setup option can ignore received Start/Stop | documented |
| P4 | Continue `FB` | received, handled like Start (playback restarts, not resumes) | documented |
| P5 | Song Position Pointer | **not** sent or received | documented |
| P6 | Active Sensing | sent and received | documented |
| P7 | All Sound Off, Reset All Controllers, All Notes Off | sent when MIDI goes offline, and received. Omni, Mono and Poly mode messages are treated as All Notes Off | documented |
| P8 | Triggering an SP-404A / SX (from v1.50) | the TR-8's pads can play the sampler from MIDI OUT, on channels 1 and 2, so the TR-8's own channel must be another one | documented |

## Where the unit differs from the documents

| ID | Item | Reality | Tag |
|---|---|---|---|
| X1 | SysEx | the chart marks SysEx **not sent, not received**. The firmware has a full SysEx receive path, answers an Identity Request, and accepts undocumented control SysEx — see [midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md) | code |
| X2 | MIDI echo | Roland documents MIDI IN being passed on to MIDI OUT (a setup option, on from the factory). Not stated: it passes every channel, and SysEx | documented; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| X3 | Program Change → kit | the chart prints the range as 1–15; 0–15 works, and 0 is kit 1 | measured 12 Dec 2026 (one unit) |
