# Behringer V-AMP PRO and BASS V-AMP PRO: documented MIDI implementation

What Behringer documents, restated in our own words. Rows say where the code was found to differ.

## Sources

| ID | Document | Model | Used for |
|---|---|---|---|
| A1 | User's manual, version 1.1, March 2003, shared with the V-AMPIRE and V-AMP 2 ([manualsdir copy](https://www.manualsdir.com/manuals/52249/behringer-v-amp-pro-v-amp-2-v-ampire.html)), §2, §8.3 and the chart in §9 | V-AMP PRO | every V-AMP PRO row |
| A2 | User's manual, a later edition without a date, shared with the BASS V-AMP ([manualsdir copy](https://www.manualsdir.com/manuals/53706/behringer-lx1b-pro-lx1b.html)), §2, §8.4 and the chart in §10 | BASS V-AMP PRO | every BASS row |

Both charts mark System Exclusive as sent and received and refer to a separate "SysEx Documentation". That document
was not found; what the code accepts is in [midi-undocumented.md](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one channel, 1–16, for sending and receiving, set on the panel (EDIT, A, arrows) | documented |
| N2 | MIDI OUT/THRU | one socket: MIDI OUT, or THRU when TAP is pressed on the MIDI page; as THRU the unit sends nothing of its own | documented |
| N3 | Running status | sent, with a 2 s timeout; received | documented |
| N4 | Real time, system common | neither sent nor received | documented |
| N5 | Notes, velocity, aftertouch, bend | V-AMP PRO: none. BASS (A2): received, for the "MIDI Bass Synth" effect only | documented |

## Messages

### Program change

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `Cn 00`–`7C` | presets 1–125 (bank and key), sent and received | A1, A2 | documented |
| P2 | `Cn 7F` | toggles the tuner (received only) | A1, A2 | documented |

### Control change

The charts list each controller as sent (Y), received (Y) or "request only": sent when the unit answers CC 80. Most
controllers are sent when the panel changes them. The tables group them; ranges are the charts'.

| ID | CC | V-AMP PRO (A1) | BASS V-AMP PRO (A2) | Tag |
|---|---|---|---|---|
| C1 | 1, 7 | wah pedal, volume pedal (received; sent on request) | the same | documented |
| C2 | 12–17 | amp gain, treble, mid, bass, volume, presence | the same | documented |
| C3 | 18 | reverb mix | compressor density | documented |
| C4 | 19, 61 | amp type 0–32, with or without its default cabinet | the same | documented |
| C5 | 20, 21 | effect type 0–15 with defaults; effect off/on | the same | documented |
| C6 | 22–27 | reverb send on/off, cabinet 0–15, reverb type 0–8, noise gate 0–15, drive on/off, wah off/position | deep, cabinet 0–23, mid shift/shape, expander 0–15, compressor speed, wah off/position | documented |
| C7 | 28–39 | not listed | X-over frequency and balance, denoiser sensitivity and range, pedal simulation type, drive, tone, boost, split, compressor on/off, post-effect mode | documented |
| C8 | 40–60 | pre-effect type and parameters (44–48), delay type, time, spread, feedback and mix (49–54), post-effect mode, parameters and mix (55–59), effects control assignment (60) | post-effect parameters (40–46), pre-effect mode and parameters (48–51), loop sampler record, play, stop, speed, reverse, play once (55–60, with the delay/loop effect) | documented |
| C9 | 64 | tap (value over 63) | the same | documented |
| C10 | 80 | **request controls** (value 80): the unit answers with its controllers | the same | documented |
| C11 | 81 | set position 0–15, set character 32–127 (received; sent on request) | the same | documented |
| C12 | 82–89 | tuner bypass volume, tuner centre frequency, configuration (0–4 = S1, S2, L1, L2, L3), live EQ treble, mid, bass, digital out format, input gain | the same, configuration 0–5 = S1, S2, S3, L1, L2, L3 | documented |
| C13 | 90 | wah character | not listed | documented |

### SysEx and the panel dump functions

| ID | Function | How | Source | Tag |
|---|---|---|---|---|
| S1 | Send all presets | EDIT, select the MIDI function (A), hold A until the display shows `d` | A1 §8.3.1, A2 §8.4.1 | documented |
| S2 | Receive a dump | with the MIDI function selected in EDIT, the unit takes SysEx data; **a received dump overwrites every preset** | A1, A2 | documented |
| S3 | Send one preset | EDIT, select MIDI, tap A briefly; the preset lands in the receiver's edit buffer, to be stored there | A1, A2 | documented |
| S4 | Header, bytes, request message | not given: the charts refer to a separate SysEx document | A1, A2 | documented |

## Where the unit differs from the documents

| ID | Item | What the code shows | Tag |
|---|---|---|---|
| W1 | SysEx format | `F0 00 20 32 <channel or 7F> <cmd> <type> … F7`, with a dump request the documents don't describe ([X1](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X1)) | code |
| W2 | Configuration labels | the V-AMP PRO's table in the code reads `S1 S2 S3 L1 L2` ([IS7](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#IS7)), not the chart's S1, S2, L1, L2, L3 | code |
| W3 | The BASS edition | A2 is a later print; whether build 1.09 already has the bass synth, the loop sampler, CC 80 and CC 81 was not checked in the code | inferred |
