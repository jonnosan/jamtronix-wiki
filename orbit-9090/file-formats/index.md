# Orbit 9090: file and filesystem formats

The Orbit 9090 has no filesystem and no removable file storage. User data lives in battery-backed NV RAM and
travels only as the SysEx dumps in [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md); the firmware and the ROM content are
in two EPROMs ([boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md)). Below is where each kind of data is kept and the
layout of each stored record.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | battery-backed NV RAM | the **user presets** (256 with the full RAM, else 64), the **100 user beats**, the **28 Songs**, the program map, master and Beats settings, per-channel state | code |
| M2 | two 256 KB EPROMs | the 68000 firmware, the ROM presets, the ROM beats and the factory Songs (not user-writable) | code |
| M3 | 8 MB sample ROM card | the factory PCM samples (not user-writable) | documented |

A boot checksum resets the master and Beats settings, the program map and all 28 Songs to the factory values if
NV RAM is corrupt; user presets survive it ([boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md), B3a).

## Formats

Each stored record is only ever seen as a SysEx dump payload; the full byte tables are in
[midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md).

| ID | Record | Layout | Where (midi-documented.md) |
|---|---|---|---|
| C1 | a **preset** | 281 bytes: the preset number, then 136 parameters as 14-bit words, then a checksum (the parameter bytes summed mod 128) | S2 message, parameter list P1 |
| C2 | a **Song** (0–27) | 80 bytes: 10 events of four 14-bit values — tempo, X-Factor, event, repeats | D24 (command `33`) |
| C3 | a **user beat** (0–99) | tempo, X-Factor and preset as 14-bit pairs | S11 (command `31`) |
| C4 | the **master settings** | returned as five `03` parameter messages | D13 |

The contents of the 28 factory Songs are summarised in [boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md) (factory
values). The checksum byte in a preset dump is read but not checked [code].

## Preset records the firmware never reaches

The ROM holds its preset records at image `0x26AA0`, 132 bytes each: the numbered ROM presets, then **48 records
no code path addresses**, then a 256-record factory bank the firmware copies over the user presets when Initialize
runs. Of the 48 unreachable records, **19 are byte-for-byte copies** of records in that factory bank; the other
**29 are unique, named presets the firmware never plays** — among them `org:QpidsOrg`, `syn:Vapor`, `led:OrbiTar`,
`LFOrgy`, `lfo:Rondo`, `LFOrever 2`, `pad:Birds`, `Liquid Dream` and `syn:Dagger` — evidently orphans left in the
ROM from development [code, 23 Dec 2026].
