# Behringer BCR32: documented MIDI implementation

What the maker documents, restated in our own words. Nothing here has been tried on a unit.

## Sources

The user manual, Rev1 (6 Apr 2026), and the firmware 1.0.5 release notes (27 Nov 2026)
([sources.md](https://wiki.jamtronix.com/bcr32/sources/index.md) D1, D2); the SysEx frame, the boot loader hand-over commands and the USB identity from the maker's
[MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) (D3: its firmware-update protocol
document, and the demo application's `App/sysex.c` for what the code does). Behringer publishes no MIDI
implementation chart for the BCR32 in these documents.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | DIN MIDI IN, OUT A, OUT B/THRU; USB-MIDI with two ports, `BCR-32 CTRL` and `BCR-32 ZAQ` | documented (D1 p.24; D3) |
| N2 | Operation mode | a global setting decides what is live: **USB** (USB and analog sync on; DIN MIDI and the internal clock off), **STDL** (DIN MIDI, MIDI sync and the internal clock on; USB and analog sync off) or **MIXED** (everything; the default from 1.0.5). Several menus offer all their choices only in MIXED | documented (D1 p.17; D2) |
| N3 | Device ID | 1–255, a global setting, so several BCR32s can share a chain | documented (D1 p.17) |
| N4 | SysEx header | `F0 00 20 32` (Behringer), then a device byte and model `64`. Requests use device `7F` (all); the demo also accepts its own address `00`, which its source pairs with device ID 1, and model `7F`. Replies carry `00` from the application and `7F` from the boot loader | documented (D3, for the demo firmware); code (demo `App/sysex.c`); inferred (that the official firmware uses the same header, and that the address is the device ID less one) |
| N5 | Routing, ZAQ | each track has an output (USB, DIN A, DIN B or combinations, or "Input channel") and a channel 1–16 | documented (D1 p.21) |
| N6 | Routing, CTRL | one output setting for the whole controller: USB, A, B or any combination | documented (D1 p.17) |
| N7 | MIDI thru | a source (off, DIN MIDI IN or USB) to any combination of A, B and USB, plain or **filtered**: filtered drops incoming messages of kinds the unit makes itself, such as clock | documented (D1 p.17, p.20) |

## Messages

### Sequencer (ZAQ): sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Z1 | Note On/Off | each step's note on its track's channel; velocity per step (0–127, default 100); length per step from a 96th to four beats. Chord mode can turn a step into a chord (triads, sevenths, intervals) on MIDI only | D1 p.17–18 | documented |
| Z2 | Note On (drum tracks) | 16 voices per drum track, one note each (default notes 35–50 from 1.0.5, 0–15 before); setting a voice's note sends it, to audition it. From 1.0.5 each hit has a level (ghost, soft, normal, accent) that scales the step velocity by a set percentage | D1 p.19; D2 | documented |
| Z3 | per-step α and β values | each track's α and β send a per-step value (off or 1–127) to a destination chosen per track: a CC number, program change, aftertouch or pitch bend. The other two destinations, delay and ratchet, act on the notes rather than sending a message | D1 p.18, p.21–22 | documented; inferred (delay and ratchet send nothing of their own) |
| Z4 | `F8` Timing Clock | sent to the chosen outputs only while the internal clock is the source; off by default | D1 p.20–21 | documented |
| Z5 | SysEx dump | all memory, the twelve pages, the current page or the current pattern; layout not documented | D1 p.22 | documented |

### Sequencer (ZAQ): received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | `F8` Timing Clock | clock source Internal, MIDI, USB or Sync (analog), chosen in ZAQ GLOBAL | D1 p.20 | documented |
| Y2 | Note On | recorded onto the nearest step while recording; from 1.0.5 only notes on the selected track's output channel | D1 p.19; D2 | documented |
| Y3 | Note On | external transpose: off, one channel for all tracks, each track on its own output channel, or channel groups (track 1–4 follow channels 1–4, up to 13–16) | D1 p.21 | documented |
| Y4 | Control Change | a chosen CC number on a chosen channel switches patterns | D1 p.21 | documented |
| Y5 | SysEx dump | after import mode is chosen on the panel, dumps are stored back to their own slots | D1 p.22 | documented |

### Controller (CTRL): sent

Each key, encoder turn, encoder push and footswitch is assigned one of these (D1 p.22, p.25–34) (documented):

All rows: documented (D1 p.22, p.25–34), unless a row says otherwise.

| ID | Type | On | Range |
|---|---|---|---|
| C1 | Program Change | keys, encoders | channel 1–16, program 0–127, minimum and maximum |
| C2 | Control Change | keys, encoders | CC 0–127 (encoders also off), minimum and maximum 0–127; key increment −127…+127 |
| C3 | NRPN | keys, encoders | encoders: parameter 0–16383, minimum and maximum 0–16383 |
| C4 | Pitch Bend | encoders | absolute only |
| C5 | Note | keys | note and velocity 0–127 |
| C6 | Aftertouch | keys, encoders | parameter "All" or 0–127 |
| C7 | GS | keys, encoders | Roland GS-style named targets: cutoff, resonance, rate, depth, delay, attack, decay, release, modulation, portamento, volume, pan, reverb and two more |
| C8 | MMC | keys | device ID 0–126 or all; play, pause, stop, forward, rewind, locate (hours, minutes, seconds, frames at 24, 25, 30 or 30 drop), in, out |
| C9 | SysEx dump | — | all 64 presets or the current one |

Key behaviour: latching, momentary or stepping up on each press. Encoder behaviour: absolute 7-bit or 14-bit, three
relative codings (minimum/maximum, 63/65, 1/65), their three 14-bit forms, or NRPN increment/decrement. Each
encoder's ring has one of 12 display styles (D1 p.25–26) (documented).

### Controller (CTRL): received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| L1 | any channel message | LEARN: hold LEARN, touch a control, and the next incoming message on DIN or USB assigns it | D1 p.22 | documented |
| L2 | SysEx dump | as Y5 | D1 p.22 | documented |

### Host protocol and boot loader (named only)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| H1 | `0x44` / `0x45`, parameters `20`–`2F` | the "ZAQ host protocol": read and write a step's values; `20`–`2F` are the drum hit levels | D2 | documented (the numbers only) |
| H2 | `0x47`, parameters `20`–`23` | the four drum level percentages | D2 | documented (the numbers only) |
| H3 | `0x7B` | read the installed boot loader's version | D2 | documented (the number only) |
| H4 | `F0 00 20 32 7F 64 74 F7`, `… 00 F7`, `… 77 F7` | mode query, version query, start the boot loader: the only three commands of the hand-over protocol, USB only | D3 | documented (for the demo firmware); code (demo `App/sysex.c`); see [boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#U6) |

The release notes give no frame, direction or reply for H1–H3. They belong to the application's own host protocol,
which is not part of the hand-over protocol in H4: H3 reads the boot loader's version through the application, and is
not one of the boot loader commands (inferred). That H1–H3 sit in the same frame as H4 is inferred.

## Where the unit differs from the documents

Nothing tried on a unit. What the documents leave open:

| ID | Point | Tag |
|---|---|---|
| G1 | MIDI Start, Stop and Continue are not mentioned in either direction; the manual says only that clock travels on MIDI IN and OUT A | documented (not stated) |
| G2 | Song Position Pointer is not mentioned in either direction | documented (not stated) |
| G3 | Whether clock is sent while the unit follows an external clock: the manual offers clock out only with the internal clock | documented; inferred (no) |
| G4 | Receiving MMC is not mentioned | documented (not stated) |
| G5 | Whether incoming CCs move the LED rings or the display in CTRL mode is not stated | documented (not stated) |
| G6 | The α destination's CC range is printed as 0–27 and β's as 0–127; the first is probably a misprint | inferred |
| G7 | What the per-track output "Input channel" does is not stated | documented (not stated) |
