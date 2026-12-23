# Korg volca bass and volca beats: file and filesystem formats

Neither model has removable media. The stored user data is the **pattern** (eight memories and a working copy)
and one **global-settings record**. Patterns travel over MIDI as described in
[midi-undocumented.md](https://wiki.jamtronix.com/volca/midi-undocumented/index.md); the same bytes are what sits in RAM and in flash.

All of it is read from the firmware. The bass layout was checked against the eight factory patterns in the bass
image: all 146 sounding steps decode to notes between A0 and C6 and the patterns read as music, where shifted
layouts do not. The beats image holds no factory patterns, so its layout rests on the code and on running the
firmware's own init, write, select and dump routines in a CPU emulator. Neither has been tried on a unit.

## Storage

| ID | Item | volca bass | volca beats | Tag |
|---|---|---|---|---|
| F1 | Pattern size | 256 bytes | 512 bytes | code |
| F2 | Memories in RAM | 8, at `0x200012b4` | 8, at `0x200005f8` | code |
| F3 | Working pattern (played and edited in place) | `0x20001ab4` | `0x20000000` | code |
| F4 | Flash | append journal from `0x10000`, one 256-byte page per pattern; the newest page for a memory wins | append journal `0x8000`–`0xFFFF`, two pages per pattern | code |
| F5 | When flash is written | only in the power-off sequence | the same | code |
| F6 | Factory patterns | eight, in the application image at `0xAF48` | in a second flash bank, in no update file | code |

At power-on each memory is filled from its newest valid journal record, else its factory pattern, else a blank
pattern. A journal record is valid only with the magic, the product word, the tail and a slot byte below 8.

## Formats

Multi-byte values are little-endian. In every step bitmap **bit 0 is step 1**.

### volca bass pattern (256 bytes)

`B` = `0x10 + 0x40 × q` for sequence q = 0, 1, 2 (VCO 1, 2, 3). `s` = step 0–15.

| ID | Offset | Size | Field | Encoding | Tag |
|---|---|---|---|---|---|
| F7 | `0x00` | 4 | magic | `53 45 01 00` | code |
| F8 | `0x04` | 2 | product word | `B2 2F` | code |
| F9 | `0x06` | 1 | slot byte | written by the unit: `FF` in the working pattern, the memory number in a flash page | code |
| F10 | `0x07` | 1 | VCO group | 0 = three separate sequences; 1 = VCO 1 and 2 play sequence 1, VCO 3 its own; 2 = all three play sequence 1 | code |
| F11 | `0x08` | 8 | unused | `FF` | code |
| F12 | `B+0x00` | 2 | step-on bitmap | bit set = the step sounds | code |
| F13 | `B+0x02` | 2 | active-step bitmap | bit set = the step is in the loop; 0 plays all sixteen | code |
| F14 | `B+0x04` | 2 | slide bitmap | bit set = the step is held for its full length and the next sounding step is not re-triggered | code |
| F15 | `B+0x06` | 10 | unused | `FF` in a blank pattern (factory patterns hold `FF 24` pairs here in unplayed sequences) | code |
| F16 | `B+0x10+3s` | 1 | note | MIDI note number; `FF` = nothing recorded, a rest whatever F12 says | code |
| F17 | `B+0x11+3s` | 1 | slide time | 0–72 (36 until a CC 5 has been received). Only zero / non-zero acts, and on the step being slid into | code |
| F18 | `B+0x12+3s` | 1 | key-LED index | 0–15: which keyboard key lights, 0 = leftmost. Display only | code |
| F19 | `0xD0+s` | 1 | velocity, one row shared by the three sequences | 1–127; `FF` plays as 127. Panel keys record 127 | code |
| F20 | `0xE0` | 28 | unused | `FF` | code |
| F21 | `0xFC` | 4 | magic again | `53 45 01 00` | code |

4 + 2 + 1 + 1 + 8 + 3 × 64 + 16 + 28 + 4 = 256.

- A step sounds only if its note is not `FF` and its step-on bit is set.
- In group 1 or 2 the grouped VCOs play the leader's block; their own blocks are kept but not played.
- A slide bit on a step that does not sound does nothing.
- Not in the pattern: tempo, octave, knob positions, VCO mutes, gate time, and the FUNC settings (LFO target and
  wave, VCO waveforms, sustain, amp EG), which are a RAM word set to the same value at every power-on.
- A writer should send F7, F8 and F21 exactly, F9 = `FF`, F10 in 0–2, unused bytes `FF`, non-zero active
  bitmaps, and for each sounding step a note, slide time `24` (36) and key index `(note − 21) mod 12`; velocity `7F`.

[REWORKD](https://github.com/labestiaroot/vbassreworkd), a custom-firmware project for the bass, publishes a
partial struct for this pattern. Against the code its magic, product word, slot byte and velocity row are right;
it marks `0x07` reserved, starts the parts at `0x08` and takes the step-on word for the active-step mask.

### volca beats pattern (512 bytes)

Parts 0–9 = kick, snare, lo tom, hi tom, closed hat, open hat, clap, claves, agogo, crash.

| ID | Offset | Size | Field | Encoding | Tag |
|---|---|---|---|---|---|
| F22 | `0x000` | 4 | magic | `53 45 01 00` | code |
| F23 | `0x004` | 2 | product word | `A8 2F` | code |
| F24 | `0x006` | 1 | slot byte | as F9 | code |
| F25 | `0x007` | 1 | flags | bit 0 = stutter motion on; bit 1 = PCM-speed motion on; bit 2 = global stutter (the stutter knobs act on all parts) | code |
| F26 | `0x008` | 4 | stored PCM speed: clap, claves, agogo, crash | `00`–`FE`; `FF` = none stored | code |
| F27 | `0x00C` | 160 | step bytes, `0x0C + part × 16 + step` | bit 7 = step on; bits 0–6 = stutter time recorded on the step, `7F` = none | code |
| F28 | `0x0AC` | 80 | stutter depth nibbles, `0xAC + part × 8 + step ÷ 2` | even step index in the low nibble, odd in the high; 0–14, with `F` the filler the firmware writes. Read only when the step's stutter time is not `7F` | code |
| F29 | `0x0FC` | 256 | PCM-speed motion, `0xFC + lane × 64 + step × 4 + point`; lanes = clap, claves, agogo, crash | four points per step, at ticks 0, 24, 48 and 72 of a 72-tick step, `00`–`FE`, linear between. Point 0 = `FF` means no motion on the step | code |
| F30 | `0x1FC` | 2 | active-step bitmap | bit set = the step is in the loop; 0 plays all sixteen | code |
| F31 | `0x1FE` | 2 | end marker | `AA 55` | code |

4 + 2 + 1 + 1 + 4 + 160 + 80 + 256 + 2 + 2 = 512.

- A block whose last two bytes are `01 00` is treated as an older layout: on select the unit overwrites the last
  four bytes with all-steps-active and the end marker. `01 00` is how the bass's closing magic ends, so the older
  layout most likely closed with the magic. (code; the identification is inferred) Beats 1.02 and 1.03 behave the
  same way.
- Stutter time t is a repeat period in ticks: t + 3 up to 106, steeper above. Stutter depth indexes a 16-entry
  table of per-repeat level multipliers. PCM speed is a three-segment curve; `80` is taken as normal speed
  (inferred).
- Not in the pattern: tempo, part levels, mutes, step jump, the analogue voice knobs.
- A writer should send F22, F23 and F31 exactly, F24 = `FF`, stutter time `7F` and motion `FF FF FF FF` where
  there is none, and F30 = `FF FF`.
- The blank pattern the firmware builds has kick on steps 1, 5, 9 and 13 and nothing else.

### Global-settings record (flash only)

One 256-byte journal page, the same on both models (bass: code; beats: inferred from the same default and scan).

| ID | Offset | Field | Tag |
|---|---|---|---|
| F32 | `0x00`, `0xFC` | `47 4C 4F 42` ("GLOB") | code |
| F33 | `0x08` | u16 flags, bit n−1 = the LED of step n in the power-on global editor: auto power-off, battery type, sync-out polarity, sync-in polarity, tempo range, MIDI clock source, MIDI short-message receive, sync unit. Default `0x61` | code |
| F34 | `0x0A` | MIDI channel − 1 | code |

This record is in no MIDI message.

### What is not yet decoded

- The purpose of the bytes the bass firmware never accesses (F11, F15, F20), and of the `01 00` after `53 45` in
  the magic.
- The volca beats factory patterns: not in any update file, so they need a dump from a unit.
