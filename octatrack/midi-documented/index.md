# Elektron Octatrack: documented MIDI implementation

What Elektron's manual documents, restated in our own words. Nothing here was tried on a unit.

## Sources

The Octatrack DPS-1 user manual for OS 1.40A, chiefly the MIDI menus, the note mapping and the controller appendix
(details in [sources.md](https://wiki.jamtronix.com/octatrack/sources/index.md)). The manual has no MKII-specific content.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU. USB is for disk mode only: no USB MIDI, and no OS upgrade over USB | documented |
| C2 | Audio-track channels | a trig channel per audio track (or OFF), plus an **auto channel** that always addresses the active track | documented |
| C3 | MIDI-track channels | each of the 8 MIDI tracks sends on its own channel (NOTE SETUP > CHAN); where an audio and a MIDI track share a channel, each blocks the other | documented |
| C4 | Turbo | Elektron's TurboMIDI, up to 10× speed, only with other Turbo-capable Elektron gear | documented |

## Messages

### Notes in (audio tracks; AUDIO NOTE IN map)

| ID | Map | Notes | Function | Tag |
|---|---|---|---|---|
| N1 | STANDARD | 24–31 | play audio tracks 1–8 | documented |
| N2 | STANDARD | 33, 34, 35 | sequencer stop, start, restart | documented |
| N3 | STANDARD | 36–43 | trigger the samples of tracks 1–8 | documented |
| N4 | STANDARD | 48–55 | play MIDI tracks 1–8 | documented |
| N5 | STANDARD | 60–71 | recorder controls: combo, input and source recording, pickup play/stop, multiply, mute/cue the active track, active track up/down, sequencer sync | documented |
| N6 | STANDARD | 72–96 | active track pitch −12…+12 | documented |
| N7 | CHROMATIC | 72–96 | pitch −12…+12 | documented |
| N8 | SLOTS / SLICES | 0–127 / 12–75 | sample slots 1–128 / slices 1–64 | documented |
| N9 | QUICK MUTE | 12–19 / 20–27 | mute audio / MIDI tracks 1–8 | documented |
| N10 | DELAY CONTROL | 12–27 or 36–51 | echo-freeze delay time and track | documented |

### Controllers (audio tracks)

| ID | CC | Function | Tag |
|---|---|---|---|
| K1 | 7, 8 | track level, balance (received) | documented |
| K2 | 16–21 | playback parameters 1–6 | documented |
| K3 | 22–26 | amp attack, hold, release, volume, balance | documented |
| K4 | 28–33 | LFO speeds 1–3, depths 1–3 | documented |
| K5 | 34–39, 40–45 | FX1 and FX2 parameters 1–6 | documented |
| K6 | 46, 47, 48 | track level, cue level, crossfader | documented |
| K7 | 49, 50, 51 | track mute, solo, cue (0 off, 1–127 on) | documented |
| K8 | 52, 53, 54 | track arm, recorder arm, all arm | documented |
| K9 | 55, 56 | scene A, scene B select | documented |
| K10 | 57, 58 | pickup source AB / CD level (received) | documented |
| K11 | 59, 60 | note on / off, value = note (received) | documented |
| K12 | 61 | send request: 0 = dump every audio CC (received) | documented |
| K13 | 112–119, 120–127 | MIDI tracks 1–8 mute, solo | documented |

In MIDI mode the auto channel uses a separate receive map (note, velocity, length, arpeggiator, MIDI LFO, pitch bend,
aftertouch, the track's CC slots), unless CC DIRECT CONNECT passes CCs straight to MIDI OUT (documented).

### Program change

| ID | Message | Function | Tag |
|---|---|---|---|
| P1 | Program change out | sent when the active pattern changes; channel AUTO or 1–16 | documented |
| P2 | Program change in | selects the pattern; channel AUTO or 1–16 | documented |
| P3 | Bank MSB, program, sub-bank LSB per MIDI track | sent when a pattern linked to another part becomes active | documented |

### Sync

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Clock | send and receive, each switchable | documented |
| R2 | Start, Stop, Continue, Song Position Pointer | send and receive, each switchable; the arranger sends and receives SPP | documented |
| R3 | Clock follow | with clock and transport receive on, waits up to 16 s for clock after a start (a pre-roll) | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | OS transfer | received in the startup menu's MIDI UPGRADE; sent by SEND UPGRADE ([boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md)) | documented |

No other SysEx, and no pattern, project or sample dump over MIDI, is documented.

## Where the unit differs from the documents

Nothing measured by us.
