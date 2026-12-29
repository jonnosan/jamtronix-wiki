# Orbit 9090: documented MIDI implementation

What E-mu document in the Orbit V2 manual's MIDI chapter, restated in our own words. The last section lists where
the unit behaves differently from, or more specifically than, the manual.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | E-mu, *Orbit V2 Operation Manual* (FI560 Rev. A, 1997), Chapter 7 "MIDI Specifications" (printed pp. 109–124) | the MIDI chart, channel messages, every SysEx command, the preset data format, the preset and global parameter lists |
| A2 | E-mu, *Orbit Operation Manual* (FI517 Rev. A, 1996) | the V1 firmware: banks 0–3, 55 beats, note 126/127 start/stop |
| A3 | MMA, MIDI Tuning Standard | the bulk tuning dump the Orbit accepts |

Full details and links in [sources.md](https://wiki.jamtronix.com/orbit-9090/sources/index.md).

## Conventions

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Header | `F0 18 0A dd cc … F7`: `18` = E-mu, `0A` = Orbit, `dd` = device ID 0–15 (Master menu, MIDI Mode page), `cc` = command |
| V2 | Proteus ID | the Orbit also answers product `04` (Proteus): it takes Proteus presets, filling the extra parameters with defaults and setting instruments to "None" |
| V3 | Numbers | parameter numbers and values are 14-bit two's complement, **low 7 bits first** |
| V4 | Edit buffer | one, for the current preset (the one on the main screen); changing preset discards edits |
| V5 | Running status | supported |

## Messages

### Channel messages (received; nothing is transmitted on channels except V2's Beats MIDI Out)

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | Message | Function |
|---|---|---|
| C1 | `8n` / `9n` | note off (release velocity ignored) / on (velocity 0 = off) |
| C2 | `An`, `Dn`, `En` | poly aftertouch, channel aftertouch, pitch bend |
| C3 | `Cn` | program change 0–127; through the per-channel Program → Preset map when the channel is on bank 0 |
| C4 | `Bn 00 00 20 bb` | bank select: V1 banks 0–3 (512 presets), V2 banks 0–4 (640: 0–1 user RAM, 2–4 ROM) |
| C5 | `Bn` 0–31 | four realtime controllers A–D, each assigned one CC number in the Master menu |
| C6 | `Bn` 64–79 | three footswitches, each assigned one CC number; ≥ 64 = on |
| C7 | `Bn 07`, `Bn 0A` | channel volume, pan (0 left, 64 centre, 127 right) |
| C8 | `Bn 78` / `79` / `7B` | All Sound Off / Reset All Controllers / All Notes Off (the last two ignored in Omni) |
| C9 | `Bn 7C`–`7F` | Omni/Mono/Poly mode messages, obeyed only if Mode Change is enabled; each forces all notes and controls off |
| C10 | V2: X-Factor and tempo up/down | each driven by a CC 0–31, channel pressure or the pitch wheel, on channel 16 only (any channel in Omni) |

### System messages

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | Message | Function |
|---|---|---|
| Y1 | F8 clock | received, for Beats (Global Tempo = Ext); see D5 |
| Y2 | FA / FC | start / stop Beats (and V2 Songs), only while the Beats screen is showing and Song Start/Stop is enabled |
| Y3 | F3 Song Select | while the Beats screen is showing: 0–99 = beat, 100–127 = Song (V2) |
| Y4 | Notes on channel 16 | V1: note 126 starts and 127 stops Beats. V2: assignable Start, Stop and Mute keys |
| Y5 | F2, F6, FE, FF; Local | not received |

### SysEx received (`F0 18 0A dd cc …`)

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | `cc` | Message | Function |
|---|---|---|---|
| S1 | `00` | `00 ll mm` | **preset data request**: one preset (0–639), or a rank of 64 (codes 1024–1033 = ranks 0–9), or a group (−1 bank 0 #64–127, −2 #0–63, −3 presets 0–255, −4 256–639) |
| S2 | `01` | `01 ll mm <136 words> cs` | **preset data**: 281 bytes; preset number, then each parameter from 0 upward as a 14-bit word; checksum = sum of the parameter bytes mod 128 |
| S3 | `02` | `02 pl pm` | parameter value request (reply T1) |
| S4 | `03` | `03 pl pm vl vm` | parameter value: sets a preset parameter of the current preset, or a global parameter |
| S5 | `04` / `05` | | user tuning table request / data (128 words in 1/64 semitones from key 0) |
| S6 | `06` / `07` | | program map request / data |
| S7 | `08` | | master settings request |
| S8 | `0A` | | **version request** (reply T2) |
| S9 | `0C` | | configuration request (reply T3) |
| S10 | `0E` / `12` | | instrument list / preset list request (replies T4, T5) |
| S11 | `30` / `31` | `30 ll mm` / `31 <beat, tempo, X, preset as 14-bit pairs>` | V2: user Beat data request / set |
| S12 | `32` / `33` | `32 ll mm` / `33 ll mm <80 bytes>` | V2: Song data request / set (Songs 0–27) |
| S13 | universal | `F0 7E dd 08 01 tt <name> <128 × 3 bytes> F7` | MIDI Tuning Standard bulk dump (program number and name ignored) |

### SysEx sent

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | Message | Form |
|---|---|---|
| T1 | parameter value | `F0 18 0A dd 03 pl pm vl vm F7` |
| T2 | version | `F0 18 0A dd 0B 02 r1 r2 r3 F7`: the revision as three ASCII digits (a decimal point after the first) |
| T3 | configuration | `F0 18 0A dd 0D pl pm s1 l1 m1 s2 l2 m2 F7`: number of presets, then each sound set's ID (`0B`, `0C`) and instrument count |
| T4 | instrument list | `F0 18 0A dd 0F` + 14 bytes per instrument (its number in lsb/msb, 11 ASCII characters, 0), in panel order |
| T5 | preset list | `F0 18 0A dd 13` + 13 bytes per preset (12 ASCII characters, 0), from preset 0 |
| T6 | preset data, tuning table, program map | as received. From the front panel: Master → Send MIDI Data |

### Parameter numbers

All rows: documented (Orbit V2 Operation Manual, chapter 7, A1), unless a row says otherwise.

| ID | Numbers | What |
|---|---|---|
| P1 | 0–135 | the preset: name (0–11), links 1–3 and their key ranges (12–22), primary and secondary layers (instrument, sound start, tuning, volume, pan, delay, key range, envelopes…), filters (130–135: type 0–17, Fc 0–255, Q 0–15 for each layer). The order of a preset dump (S2) |
| P2 | 256 / 257 / 258 / 259 | MIDI basic channel / volume / pan (−8 = "P") / current preset 0–639. Volume, pan and preset act on **the basic channel** |
| P3 | 260–274 | master tune, transpose, bend range, velocity curve, MIDI mode (0–3), overflow, controllers A–D numbers, footswitch numbers, mode change enable, device ID |
| P4 | 336–352 | V2 Beats: Global Tempo (0 = external clock), Song Start/Stop, Beat/Song number, X-Factor, Beats mode, X-Factor and tempo controls, Beats MIDI Out, mute/start/stop keys, retrigger channel and rate, pitch-wheel scratch channel and amount |
| P5 | 384–399 / 400–415 / 416–431 | per channel: MIDI enable / program change enable / mix output (0–3: Main, Sub 1, Sub 2, P) |
| P6 | 367–382 | per channel: MIDI bank 0–4 |
| P7 | 512–639 | the program map: MIDI program 0–127 → preset |

Instruments in presets are stored as sound-set codes (instrument number plus a per-set offset; the manual's note 9
gives the arithmetic).

## Where the unit differs from the documents

| ID | Topic | What OS 2.00 actually does | Tag |
|---|---|---|---|
| D1 | Version reply | `F0 18 0A 00 0B 02 "200" F7` from a V2 unit at device ID 0 | measured 5 Dec 2026 |
| D2 | Other channels' volume, pan and preset | there is no parameter for them: set the basic channel (256) to the channel, read or write 257–259, then set it back. Works; the basic channel moves while you do it | measured 13 Dec 2026 |
| D3 | Settings persistence | Master settings written over SysEx survive a power cycle | measured 5 Dec 2026 |
| D4 | Playback of dumps | leave about 100 ms between presets when sending dumps back in | documented |
| D5 | Clock | with Global Tempo at a BPM, **incoming F8 is dropped in the receive interrupt**, and a timer puts the Orbit's own F8s into the receive queue at the set tempo (plus the tempo-controller offset, kept within 1–255); so internal tempo and MIDI clock never mix. With Global Tempo at Ext, the interrupt measures the spacing and queues the F8. Beats and Retrigger count that clock. **Synced LFOs follow this clock whether Beats is on or off** (the chart says Beats only; nothing on the LFO path checks Beats). The code keeps a smoothed estimate of the clock period: between clocks a synced LFO's phase advances at that estimate, and each clock pulls it back into step. **When an external clock stops, nothing resets the estimate, so a synced LFO free-runs on at the last rate** — no timeout, no snap to zero | code; documented (chart); LFOs untested on a unit |
| D6 | Start/Stop and Song Select | ignored unless the Beats screen is showing, and that screen can only be opened from the panel (see [midi-undocumented.md](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md)) | documented; code |
| D7 | Song Position, Continue | both ignored: Beats always start from the top, on Start | documented (SPP); code (both) |
| D8 | SysEx command table | commands `00`–`33`; besides the documented ones, only `14`, `16`, `17` and `19` do anything ([midi-undocumented.md](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md)); the other 31 slots are ignored | code (table at 0x7A42) |
| D9 | SysEx framing | bytes are taken one at a time as they arrive, with no buffer, so a message has no length limit. Real-time bytes are handled in passing; any other status byte ends the message. The device ID must match exactly (`7F` is not accepted for E-mu messages; the Tuning Standard dump takes `7F`). Replies go out as soon as the request's bytes are read, without waiting for `F7`, and with the product byte the request used (`0A` or `04`) | code |
| D10 | `03` parameter value | **takes any number of `pl pm vl vm` groups in one message**, applied in order until the next status byte. The Orbit's own master-settings reply (D13) uses this | code |
| D11 | Value ranges | a value out of range is **clamped** to the parameter's range, never refused | code |
| D12 | `01` preset data | each parameter is written as it arrives, so a cut-off dump leaves a partly written preset (inferred). **The checksum byte is read but not checked.** Product `0A` carries 136 parameters, product `04` 128 (the rest are filled from defaults) | code; inferred (cut-off) |
| D13 | `08` master settings | the reply is five `03` messages, each carrying many parameters, with a pause between them: (1) for each channel 0–15, parameter 256 set to that channel then 257–259, and finally 256 set back to the real basic channel, so on receipt each channel's volume, pan and preset land by moving the basic channel (the method of D2); (2) 260–273; (3) 384–431; (4) 336–352; (5) 367–382. Device ID (274) and the program map are not included | code |
| D14 | `05` tuning table | a word of 0x2000 or more is skipped, so that key keeps its old value | code |
| D15 | `07` program map | a preset number past the last preset becomes the last preset | code |
| D16 | `0A` version | the byte the manual gives as `02` is a model byte set at boot by a RAM probe (hardware.md): 2 with the full RAM, 0 without. r1–r3 are copied from the image | code; inferred (meaning) |
| D17 | Parameter numbers | the numbers accepted are exactly the manual's, with three differences: global velocity curve (263) takes **0–8** (the manual says 0–4); the channel bank list ends at **382** (16 channels; 383 is refused); and **432–511 are accepted**, landing on one channel's enable, program-change enable or mix output (the decoder reads only bits 4 and 5). Unlisted numbers are refused: a write is ignored, a request is answered with 0 | code |
| D18 | Controllers | **no RPN or NRPN handling, and no CC other than those listed does anything**. CC 32 sets the bank to CC 0 × 128 + CC 32, capped at 4. CC 10 maps 0–127 to −7…+8 with 64 exactly centre | code |
| D19 | Pitch bend | MSB `3E`–`42` (any LSB) reads as centre: a dead band of about ±3 % | code |
| D20 | Program change | ignored on channels with Preset Change off, and **while the Edit menu is open** (the Edit LED alone lit in the screen reply) | code |
| D21 | Beats MIDI Out | **everything goes out on channel 16**: notes (the pattern's note plus the X-Factor), pitch bend, channel pressure, controller A–C (the three a beat can carry) and footswitch CCs, CC 7 for volume and **CC 16 for pan** (not CC 10). Bank and preset changes inside a beat are not sent. When Beats stops or the X-Factor changes, `BF 7B 00` (All Notes Off) follows | code |
| D22 | Everything transmitted | SysEx replies, Beats MIDI Out (D21), the MIDI Overflow echo (every received channel message, note-ons only when voices run out) and the diagnostics' loop test. **Never clock, Start, Stop, Continue, Song Position or Active Sensing** | code |
| D23 | `31` user beat data | beat 0–99, tempo (capped at 255), X-Factor (clamped ±36), preset (capped at the last). `30`, `31`, `33` are ignored while Beats is playing | code |
| D24 | `33` Song data | Song 0–27, then 10 events of four 14-bit values: **tempo, X-Factor, event, repeats**. Event: **0–99** play that beat; **100–127** go to Song (value − 100); **0x80** stop; **0x81 + k** go back to event k (an earlier one). Repeats 1–64, **65 = forever**; only play and go-back events repeat. The OS forces event 0 to be a beat and turns a go-back to a later event into Stop. The factory Songs (boot-and-firmware.md) follow this exactly | code |
| D25 | Beats keys and controls | Start/Stop keys are note-ons with velocity above 0; the Mute key mutes while held (its note-off unmutes). Tempo and X-Factor controllers: a CC's value ÷ 2 is the offset; for the pitch wheel, below centre counts for "down", above for "up" | code |
| D26 | LFO shape values (parameters 64 and 69) | **0 = random, 1 triangle, 2 sine, 3 saw, 4 square, 5–8 synced triangle, sine, saw, square**. The manual's order (triangle, sine, square, saw, random) is not what the unit does | measured 24 Dec 2026; code |
| D27 | Instrument names 67 and 68 | the unit lists 67 as "Farfisa Low" and 68 as "Farfisa", the other way round from the manual | measured 24 Dec 2026 |
| D28 | MIDI during a save or a preset dump from the panel | what arrives meanwhile is thrown away: the receive queue is emptied at the end | code |
