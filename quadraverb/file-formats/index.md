# QuadraVerb Plus: file and filesystem formats

The QuadraVerb Plus has no filesystem and no removable media. User programs live in battery-backed RAM and travel
only as the documented SysEx program dump. The firmware and the factory programs are in the code EPROM
([boot-and-firmware.md](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md)).

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | battery-backed RAM | the 100 **user programs** (`0xCE00`–`0xFFFF`, 128 bytes each), the edit buffer (`0x8300`), the MIDI settings (`0x8500`) and the page last shown | code; inferred (battery) |
| M2 | code EPROM (27C512) | the firmware and **90 factory programs** (`0xD2FE`–`0xFFFD`), recalled from the STORE pages | documented; code |
| M3 | effects chip | the running effect only. The edit buffer is in the battery-backed RAM | code |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | a **program** | 128 bytes, sent as 147 by SysEx; the basic layout is in [Bob Page, 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy); see [midi-documented.md](https://wiki.jamtronix.com/quadraverb/midi-documented/index.md) | documented; code |

### Bytes the Plus adds to a program

Offsets are decimal, values as stored.

| ID | Offset | Holds | Tag |
|---|---|---|---|
| L1 | 68 | configuration, 0–7 | code |
| L2 | 24, 25 | sampler: start, length (each in 10 ms) | code |
| L3 | 31, 35, 36 | sampler: playback mode, audio-trigger recording, MIDI trigger | code |
| L4 | 38, 48, 49 | sampler: base note, low limit, high limit | code |
| L5 | 30, 37 | resonators: decay; gate (0 continuous, 1 MIDI gated) | code |
| L6 | 75–79 | resonators: tune (0–60, 24 = 0 semitones) | code |
| L7 | 66–67, 120, 121 | ring modulator: shift in Hz, output mix, effects mix | code |
| L8 | 72 | output level of ring modulator, resonators or sample | code |
| L9 | 69, 122, 123 | direct signal (2 panning, 3 tremolo), speed, depth | code |
| L10 | 39, 104, 105 | multi-tap: 39 = 3; master feedback; tap shown | code |
| L11 | 13, 24, 25, 31, 34, 35, 36, 38, 42–67, 74–79 | with 68 = 3 and 39 = 3 (multi-tap): the 8 taps, five bytes each (time high, time low, volume, panning, feedback), in that order, in place of the parameters usually there | code |

No filesystem and no removable media; the program dump is the only format that leaves the unit.
