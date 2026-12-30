# Yamaha DX7: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | DX7 owner's manual (English), [Yamaha's own copy](https://usa.yamaha.com/files/download/other_assets/9/333979/DX7E1.pdf): a scan whose MIDI pages were partly retyped | the MIDI chapter (pp. 21–22) and the MIDI data format (pp. 30–32) | documented |
| R2 | DX7/DX9 service manual, at the [Internet Archive](https://archive.org/details/yamaha_dx7_9_service_manual) | the MIDI circuit (opto-coupler to P23, out from P24) | documented |

Details in [sources.md](https://wiki.jamtronix.com/dx7/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Maker ID | `43` (Yamaha) | documented |
| V2 | Sub-status and channel | one byte after `43`: `0n` bulk data, `1n` parameter change, where `n` is the channel 0–15 | documented |
| V3 | Channels | receive on one channel set in function key 8 (1–16); transmit always on channel 1 | documented |
| V4 | SYS INFO | function key 8, pressed a second time: SYS INFO AVAIL lets SysEx be sent and received, UNAVAIL blocks it | documented |
| V5 | Memory protect | bulk voice data and parameter changes are taken only with SYS INFO AVAIL, the channel matching and internal memory protect off | documented |
| V6 | Bulk data | `F0 43 0n ff hh ll` data `cs F7`: `ff` the format, `hh ll` the byte count in two 7-bit bytes | documented |
| V7 | Checksum | two's complement of the sum of the data bytes, low 7 bits | documented |
| V8 | Parameter change | `F0 43 1n gg pp dd F7`: `gg` = `0gggggpp`, group in five bits (0 voice, 2 function) and the parameter number's top two bits; `pp` its low seven bits | documented |
| V9 | Velocity | key velocity 1–127 (0 is key off) | documented |

## Messages

### Channel messages sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | `9n kk vv` | key on and off (velocity 0); keys 36–96 | R1 | documented |
| C2 | `Bn 01`, `02`, `04` | modulation wheel, breath controller, foot controller (modulation) | R1 | documented |
| C3 | `Bn 06` | the DATA ENTRY slider | R1 | documented |
| C4 | `Bn 40`, `41` | sustain and portamento foot switches, `00` off, `7F` on | R1 | documented |
| C5 | `Bn 60 7F`, `Bn 61 7F` | DATA ENTRY +1 (CC 96) and −1 (CC 97), on only | R1 | documented |
| C6 | `Cn pp` | program change, 0–31 internal, 32–63 cartridge; sent when SYS INFO is UNAVAIL | R1 | documented |
| C7 | `Dn vv` | channel aftertouch | R1 | documented |
| C8 | `En ll mm` | pitch bend: LS byte 0, or 2 × (MS − 64) above the centre | R1 | documented |
| C9 | `FE` | active sensing, about every 80 ms except during a bulk dump | R1 | documented |

### Channel messages received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `8n kk vv`, `9n kk vv` | key off and on, any key number 0–127; note-off velocity ignored | R1 | documented |
| D2 | `Bn 01`, `02`, `04` | modulation wheel, breath, foot controller | R1 | documented |
| D3 | `Bn 05` | portamento time | R1 | documented |
| D4 | `Bn 06` | data entry: master tune only | R1 | documented |
| D5 | `Bn 07` | volume, low 4 bits ignored | R1 | documented |
| D6 | `Bn 40`, `41` | sustain, portamento switches | R1 | documented |
| D7 | `Bn 60 7F`, `Bn 61 7F` | data entry +1 (CC 96), −1 (CC 97) | R1 | documented |
| D8 | `Bn 7D`, `Bn 7E 01`, `Bn 7F` | omni all keys off (ignored), mono all keys off (value 1), poly all keys off | R1 | documented |
| D9 | `Cn pp` | program change, 0–31 internal, 32–63 cartridge | R1 | documented |
| D10 | `En ll mm` | pitch bend, LS byte ignored | R1 | documented |
| D11 | `FE` | active sensing: if it stops for more than 666 ms (outside a bulk dump), sounding notes are turned off | R1 | documented |

### System exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 43 0n 00 01 1B` 155 bytes `cs F7` | bulk data, one voice (the edit buffer); sent from play or edit with SYS INFO AVAIL by pressing a voice key | R1 | documented |
| X2 | `F0 43 0n 09 20 00` 4096 bytes `cs F7` | bulk data, 32 voices: function key 8 until MIDI TRANSMIT ?, then YES; received into internal memory | R1 | documented |
| X3 | `F0 43 1n 00 pp dd F7`, `F0 43 1n 01 pp dd F7` | voice parameter change, parameters 0–155 ([P1](#P1)); sent when a parameter key is pressed or a value changed in edit with SYS INFO AVAIL | R1 | documented |
| X4 | `F0 43 1n 08 pp dd F7` | function parameter change, parameters 64–77 ([P2](#P2)) | R1 | documented |
| X5 | `F0 43 0n 02 00 5E` 94 bytes `cs F7` | DX1 performance data (its A side), received only | R1 | documented |

### Voice parameters (group 0)

| ID | Numbers | Parameter | Tag |
|---|---|---|---|
| P1 | 0–20 | operator 6: EG rates 1–4 and levels 1–4, level scaling break point, left and right depth, left and right curve, rate scaling, amplitude modulation sensitivity, key velocity sensitivity, output level, oscillator mode, frequency coarse and fine, detune | documented |
| P1a | 21–125 | the same 21 for operators 5, 4, 3, 2 and 1 in turn | documented |
| P1b | 126–133 | pitch EG rates 1–4 and levels 1–4 | documented |
| P1c | 134–144 | algorithm (0–31), feedback (0–7), oscillator sync, LFO speed, delay, pitch and amplitude modulation depth, LFO sync, LFO wave, pitch modulation sensitivity, transpose | documented |
| P1d | 145–154 | voice name, ten characters | documented |
| P1e | 155 | operator on/off, one bit per operator (sent in edit, not stored with the voice) | documented |

### Function parameters (group 2)

| ID | Number | Parameter | Range | Tag |
|---|---|---|---|---|
| P2 | 64 | mono or poly | 0–1 | documented |
| P2a | 65, 66 | pitch bend range, step | 0–12 | documented |
| P2b | 67, 68, 69 | portamento mode, glissando, time | 0–1, 0–1, 0–99 | documented |
| P2c | 70, 71 | modulation wheel range, assign | 0–99, 0–7 | documented |
| P2d | 72, 73 | foot controller range, assign | 0–99, 0–7 | documented |
| P2e | 74, 75 | breath controller range, assign | 0–99, 0–7 | documented |
| P2f | 76, 77 | aftertouch range, assign | 0–99, 0–7 | documented |

The assign value's bits are pitch, amplitude and EG bias (reported:
[the DX7 data format note on Dave Benson's site](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/sysex-format.txt)).

## Where the unit differs from the documents

Nothing was measured on a unit. Others' reading of V1.8
([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly),
[VDX7](https://github.com/chiaccona/VDX7)) differs from the manual on the points in
[midi-undocumented.md](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md): CC 96 and 97 swapped ([N2](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#N2)), CC 0 and CC 123
([N3](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#N3), [N4](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#N4)), and the performance format's number
([Q2](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#Q2)).
