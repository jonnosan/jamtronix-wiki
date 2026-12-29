# Behringer TD-3: file and filesystem formats

What the TD-3 stores for the user, read from firmware 1.3.7. It has no removable media: patterns, settings and
the pitch-CV calibration live in an on-board serial EEPROM. The firmware image and its update format are in
[boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md); how patterns travel over SysEx is in
[midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md). Below is the stored data.

## Storage

All rows: code (firmware 1.3.7), unless a row says otherwise.

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | 64 KB on-chip program flash | the firmware (not user data) | the update file (boot-and-firmware.md) |
| M2 | I2C serial EEPROM (bus address 0xA0) | the 64 patterns, the seven tracks, the Poly Chain set-up, the settings block and two copies of the pitch-CV calibration | the running firmware; patterns also over SysEx (midi-undocumented.md) |

## Formats

The EEPROM map (addresses are byte offsets within the EEPROM):

| ID | EEPROM address | Contents | Tag |
|---|---|---|---|
| E1 | 0x0000–0x0FFF | 64 patterns, 64 bytes apart: address = (group × 16 + A/B × 8 + pattern) × 0x40; 56 bytes used | code |
| E2 | 0x3080 | settings block (12 bytes), first byte 0xA5 | code |
| E3 | 0x3081 / 0x3082 | in-channel / out-channel | code; measured 15 Dec 2026 |
| E4 | 0x3083–0x308B | transpose, bend, priority, (unused), multi-trigger, trigger polarity, accent threshold, trigger rate, clock source | code |
| E5 | 0x3100 | calibration: a marker byte 0x6A and five 16-bit PWM values for 1–5 V | code |
| E6 | 0x3180 | a second copy of the calibration in the same form, loaded by `0D 20` (probably the factory's, inferred) | code |
| E7 | 0x1000–0x16FF | the seven tracks, 0x100 bytes each | code |
| E8 | 0x3000 | Poly Chain set-up, 0x24 bytes | code |

### A pattern

56 bytes of the 64 are used. Read from the code; all 64 patterns of the unit examined decode with it, every field in range
[code]. Over SysEx (`78`) a byte at offset n is the nibble pair at 0x0A + 2 × n.

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L1 | 0x00 | flag, 1 after the pattern has been cleared on the panel | code |
| L2 | 0x01–0x10 | 16 pitches, one per **note**, 0x0C–0x30; 0x18 = the lower C of the middle octave; bit 7 = the top C key; an invalid value loads as 0x18; MIDI note = pitch + 12 | code; measured 15 Dec 2026 |
| L3 | 0x11–0x20 | 16 accents, 0 or 1, per note | code; measured 15 Dec 2026 |
| L4 | 0x21–0x30 | 16 slides, 0 or 1, per note | code; measured 15 Dec 2026 |
| L5 | 0x31 | triplet, 0 or 1 | code |
| L6 | 0x32 | number of steps, 1–16 (anything else loads as 16) | code |
| L7 | 0x33 | unused | code |
| L8 | 0x34–0x35 | 16-bit mask, low byte first, bit 0 = step 1: **1 = a new note starts, 0 = the note before is tied** | code |
| L9 | 0x36–0x37 | the same form: **1 = rest**, which wins over L8 | code |

So the note list and the timing are separate, as on the panel: each step whose L8 bit is set, and that isn't a rest, takes the
next entry of L2 to L4. A cleared pattern has the flag set, every pitch 0x18, 16 steps and all rests.

### A track

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L10 | 0x00–0xF9 | 250 steps, one byte each: bits 0–2 the pattern, bit 3 section B, bits 4–7 the transpose, 0–12 (1.2.6 doesn't keep 12). The group isn't stored; it follows from the track: 1–2 I, 3–4 II, 5–6 III, 7 IV | code |
| L11 | 0xFA | the last step, counted from 0 | code |
| L12 | 0xFB | the D.S. repeat step, counted from 0 | code |
| L13 | 0xFC | loaded; use not seen | code |
