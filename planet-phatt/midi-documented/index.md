# E-mu Planet Phatt and Carnaval: documented MIDI implementation

What E-mu documents for the Planet Phatt, restated in our own words. No Carnaval manual was found; the Carnaval is
reported to work the same way ([Sound On Sound](https://www.soundonsound.com/reviews/emu-carnaval-latin)). Nothing was
tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | E-mu, Planet Phatt Operation Manual, FI542 Rev B (1996), chapter 7, MIDI specifications ([polynominal.com copy](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf)) | every message here |

Details in [sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 18 0A dd cc … F7`: E-mu, product `0A`, device ID 00–0F, command | documented |
| N2 | Proteus ID | the unit also answers product `04`; Proteus presets load, with the extra parameters at defaults and instruments set to None | documented |
| N3 | Words | 14-bit two's complement, low 7 bits first, sign-extended to bit 13 | documented |
| N4 | Edit buffer | one, for the preset shown; changing preset discards it | documented |
| N5 | Timing | about 100 ms between presets when sending banks | documented |
| N6 | Running status | supported | documented |

## Messages

### Channel messages received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, off, key and channel aftertouch, pitch bend | as usual; release velocity ignored | R1 | documented |
| D2 | CC 0–31 | realtime controllers; four are assigned to A–D in the Master menu | R1 | documented |
| D3 | CC 64–79 | footswitches, on at 64 and above | R1 | documented |
| D4 | CC 7, 10 | volume, pan (0 left, 127 right) | R1 | documented |
| D5 | CC 0, 32 | bank select (CC 32 carries the bank) | R1 | documented |
| D6 | CC 120, 121, 123–127 | all sound off; reset controllers and all notes off (not in omni); mode changes, which stop all notes | R1 | documented |
| D7 | Program change | presets, through the program map | R1 | documented |
| D8 | Song select | 0–99 a beat, 100–127 a Song; only while the Beats screen is showing | R1 | documented |
| D9 | Clock, Start, Stop | received, for Beats only (Global Tempo set to external; Song Start/Stop on); nothing real-time is sent | R1 | documented |

### SysEx received

| ID | Command | Message | Function | Tag |
|---|---|---|---|---|
| S1 | `00` | `F0 18 0A dd 00 ll mm F7` | preset data request; codes 1024–1033 ask for a rank of 64 presets, −1 to −4 for groups of ranks | documented |
| S2 | `01` | `F0 18 0A dd 01 ll mm … cs F7` | preset data, 281 bytes (272 data, 9 header) | documented |
| S3 | `02` | `F0 18 0A dd 02 pl pm F7` | parameter value request | documented |
| S4 | `03` | `F0 18 0A dd 03 pl pm vl vm F7` | parameter value | documented |
| S5 | `04`, `05` | | tuning table request; tuning table (262 bytes) | documented |
| S6 | `06`, `07` | | program map request; program map (262 bytes) | documented |
| S7 | `08` | `F0 18 0A dd 08 F7` | master settings request | documented |
| S8 | `0A` | `F0 18 0A dd 0A F7` | version request | documented |
| S9 | `0C` | `F0 18 0A dd 0C F7` | configuration request | documented |
| S10 | `0E` | `F0 18 0A dd 0E F7` | instrument list request | documented |
| S11 | `12` | `F0 18 0A dd 12 F7` | preset list request | documented |
| S12 | `30` | `F0 18 0A dd 30 ll mm F7` | user beat data request | documented |
| S13 | `32` | `F0 18 0A dd 32 ll mm F7` | Song beat data request | documented |
| S14 | Universal | `F0 7E dd 08 01 tt …name… F7` | MIDI Tuning Standard bulk dump, 128 × 3 bytes; program number and name ignored | documented |

### SysEx sent

| ID | Command | Function | Tag |
|---|---|---|---|
| T1 | `01`, `03`, `05`, `07` | preset, parameter value, tuning table, program map, as above | documented |
| T2 | `0B` | version: `F0 18 0A dd 0B ss r1 r2 r3 F7`, ss the module type (`02` Orbit, `03` Planet Phatt), r1–r3 the version in ASCII with the point after r1 | documented |
| T3 | `0D` | configuration: preset count, then two sound-set IDs with their instrument counts; the Planet Phatt's sets are `0D` and `0E`; a missing second set is `7F` with zero | documented |
| T4 | `0F` | instrument list, 14 bytes each: number, 11-character name, zero | documented |
| T5 | `13` | preset list, 13 bytes each: 12-character name, zero | documented |
| T6 | `31` | user beat data: beat 0–99, tempo 0–240, X-Factor −36 to +36, preset 0–639 | documented |
| T7 | `33` | user Song data, 80 bytes, Songs 0–27 | documented |

`31` and `33` are listed among the sent messages and are named "Set"; both builds' code receives them too, with these limits:
`31` takes beat 0–99, tempo up to 254 (the manual says 0–240), X-Factor −36 to +36 and a preset up to the preset count;
`33` takes a Song 0–27 as 10 events of four 14-bit values: tempo up to 254, X-Factor ±36, and two more clamped to 0–138
and 1–64, very probably the repeats and the jump (code; the last two names inferred).

### From the panel

Master menu, Send MIDI Data: user beat data, master settings (with each channel's preset, volume and pan), the program
map, the tuning table, factory presets, user presets or one preset; received data loads at once, and sender and
receiver must have the same device ID (R1, documented).

## Where the unit differs from the documents

Nothing was tried on a unit. On the Orbit, whose code was read, the preset checksum is not checked and out-of-range
values are clamped ([orbit-9090](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md)); the same is likely here (inferred). The code takes a tempo up to 254 where the manual gives 0–240 (code).
