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

All rows: documented (Orbit V2 Operation Manual, chapter 7), unless a row says otherwise.

| ID | Record | Layout | Where (midi-documented.md) |
|---|---|---|---|
| C1 | a **preset** | 281 bytes: the preset number, then 136 parameters as 14-bit words, then a checksum (the parameter bytes summed mod 128) | S2 message, parameter list P1 |
| C2 | a **Song** (0–27) | 80 bytes: 10 events of four 14-bit values — tempo, X-Factor, event, repeats | D24 (command `33`) |
| C3 | a **user beat** (0–99) | tempo, X-Factor and preset as 14-bit pairs | S11 (command `31`) |
| C4 | the **master settings** | returned as five `03` parameter messages | D13 |

The contents of the 28 factory Songs are summarised in [boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md) (factory
values). The checksum byte in a preset dump is read but not checked [code].

## Stored preset record (132 bytes)

How a preset is held in RAM (user presets) and in ROM (from `0x26AA0`), against the 136 SysEx parameters (numbers in
brackets). Read from the OS's own parameter descriptors, then checked against one unit's 256 user-preset dumps:
decoding the ROM's factory user bank gives 248 of them exactly; the rest had been overwritten or differed in one
value [code; measured 5 Dec 2026].

All rows: code (the OS's parameter descriptors); measured 5 Dec 2026 (one unit's 256 user-preset dumps), unless a row says otherwise.

| ID | Offset | Contents |
|---|---|---|
| R1 | +0x00–0x0B | name (0–11), one character a byte |
| R2 | +0x0C–0x11 | links 1–3 (12–14), signed words, −1 = off |
| R3 | +0x12–0x19 | low key, links 1–3 low keys, high key, links 1–3 high keys (15–22) |
| R4 | +0x1A | bits 7–5 submix (126), bits 4–3 crossfade mode (59), bit 2 crossfade direction (60) |
| R5 | +0x1B | keyboard tuning (127) |
| R6 | +0x1C, +0x32 | primary and secondary instrument (23, 41): sound set in the high byte, instrument in the low byte, as in SysEx |
| R7 | +0x1E–0x20, +0x34–0x36 | each layer's filter type, **then Q, then Fc** (130, 132, 131 and 133, 135, 134) |
| R8 | +0x22–0x2E, +0x38–0x44 | each layer's sound start, coarse and fine tuning, volume, pan, delay, low and high key, A, H, D, S, R (24–36 and 42–54) |
| R9 | +0x2F, +0x45 | bit 7 alternate envelope (37, 55), bit 5 reverse (40, 58), bits 3–0 chorus (39, 57); **bit 6 set means chorus 7** whatever bits 3–0 hold, and writing chorus clears it |
| R10 | +0x30–0x31, +0x46–0x47 | each layer's solo mode (38, 56) and portamento (128, 129) |
| R11 | +0x48–0x4A | crossfade balance, amount, cross-switch point (61–63) |
| R12 | +0x4B–0x5B | LFO 1 shape, rate, delay, variation, amount (64–68); LFO 2 (69–73); auxiliary envelope delay, A, H, D, S, R, amount (74–80) |
| R13 | +0x5C–0x60 | controller A–D amounts and pressure amount (118–122) |
| R14 | +0x61 | bits 7–4 bend range (123), bits 3–0 velocity curve (124) |
| R15 | +0x62 | keyboard centre (125) |
| R16 | +0x63–0x6E | key/velocity patches 1–6: one byte each, bit 7 = source (81–86), bits 6–0 = destination (87–92); then six amounts (93–98) |
| R17 | +0x6F–0x7E | realtime patches 1–8: eight sources (99–106), eight destinations (107–114) |
| R18 | +0x7F–0x81 | footswitches 1–3 (115–117) |
| R19 | +0x21, +0x37, +0x82, +0x83 | no parameter; zero in every ROM preset |

Destinations 25–42 are numbered differently in the record and in SysEx: the record (and the panel) go portamento,
Fc, Q, sound start, pan, tone (each all, primary, secondary), SysEx goes sound start, pan, tone, Fc, Q, portamento,
and the OS translates both ways [code].

The ROM holds 688 records from `0x26AA0`: presets 256–639, the 48 unreachable records below, then the factory user
bank of 256 (from `0x34960`) [code].

## ROM beat patterns

The patterns are ROM only; no SysEx command writes one. 100 records in a linked list from `0x3E100` [code].

All rows: code (V2.00), unless a row says otherwise.

| ID | Item | Layout |
|---|---|---|
| T1 | Record | next record's address, the beat's preset (word), a 12-character working name, the tempo in BPM, then the event stream from offset `0x14` |
| T2 | Timing | one tick per MIDI clock, 96 ticks to a bar of 4/4; every beat is 1, 2, 4 or 8 bars |
| T3 | Tick | (type, data) pairs ended by type 0 |
| T4 | Types | 1 end of the beat (it loops); 2–4 controllers A–C; 5 controller message (two more bytes, only CC 32 acted on); 6 channel pressure; 7 pitch bend (two more bytes); 8–10 footswitches (on when data bit 6 is set); 11 preset, 12 volume, 13 pan (one more byte each); 14 nothing; 15 and up a note (type = note, data = velocity, 0 = note off) |
| T5 | What the stock beats use | only notes, and volume (127) in B54, B55 and B58 |

## Preset records the firmware never reaches

The ROM holds its preset records at image `0x26AA0`, 132 bytes each: the numbered ROM presets, then **48 records
no code path addresses**, then a 256-record factory bank the firmware copies over the user presets when Initialize
runs. Of the 48 unreachable records, **19 are byte-for-byte copies** of records in that factory bank; the other
**29 are unique, named presets the firmware never plays** — among them `org:QpidsOrg`, `syn:Vapor`, `led:OrbiTar`,
`LFOrgy`, `lfo:Rondo`, `LFOrever 2`, `pad:Birds`, `Liquid Dream` and `syn:Dagger` — evidently orphans left in the
ROM from development [code, 23 Dec 2026].
