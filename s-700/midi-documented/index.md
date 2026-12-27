# Roland S-770, S-750 and S-760: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Date | Where |
|---|---|---|---|
| R1 | S-760 MIDI Implementation, version 1.00 | 18 Nov 1993 | [Roland](https://cdn.roland.com/assets/media/pdf/S-760_MI.pdf) |
| R2 | S-770 owner's manual: MIDI implementation and chart, version 1.00 | 19 Jan 1990 | [Roland](https://cdn.roland.com/assets/media/pdf/S-770_OM.pdf) |

Both are scans; the values below were read from them. The S-750 runs the S-770's system and has no separate
implementation here. Details in [sources.md](https://wiki.jamtronix.com/s-700/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `41` (Roland) | documented |
| N2 | Model ID | `34`, on the S-770 and on the S-760 | documented (R1, R2) |
| N3 | Device ID | `00`–`1F`; the units have several basic channels, each of which can take a device ID | documented |
| N4 | Control channel | one channel (1–16) controls the whole unit: master tune, master level, the performance or volume chosen by program change | documented |
| N5 | Address and size | 4 bytes each, 7 bits a byte | documented |
| N6 | Data | each value split over two bytes, high nibble then low nibble (`0000aaaa 0000bbbb`); four nibbles for a 16-bit value | documented |
| N7 | Checksum | address, data and checksum sum to a multiple of 128 | documented |
| N8 | Transfers | one-way RQ1/DT1 and handshake WSD/RQD/DAT/ACK/EOD/ERR/RJC, as on Roland's other samplers ([S-550](https://wiki.jamtronix.com/s-550/midi-documented/index.md)) | documented |

## Messages

### Channel messages

| ID | Message | Direction | Meaning | Tag |
|---|---|---|---|---|
| C1 | Note on, off | in | notes 21–108, on each part's channel; velocity 0 counts as note-off | documented |
| C2 | Polyphonic and channel aftertouch | in | which one is set per part | documented |
| C3 | CC 1, 7, 10, 64 | in | modulation, volume (master level on the control channel), pan (S-760), hold; each with a receive switch | documented |
| C4 | CC 2 | in | breath (S-770) | documented |
| C5 | CC 0–95 | in | any one chosen as a patch's controller; on the S-760 the control channel's CCs also set the eight equalisers (defaults CC 16–31 and 70–85) | documented |
| C6 | RPN 0, RPN 1 | in | bend range up to 48 semitones; master fine tune ±50 cents, rounded to a cent | documented |
| C7 | Program change, part channel | in | patch change, if switched on | documented |
| C8 | Program change, control channel | in | 0–63 choose a performance; 64–127 a volume (S-770), or on the S-760 a volume file loaded from the current drive in its Perf/Vol mode | documented |
| C9 | Mode messages | in | all act as All notes off | documented |
| C10 | Active sensing | in | notes stop if nothing arrives for 300 ms (S-760) | documented |
| C11 | Clock, song position, start, stop | — | not used | documented (the charts) |
| C12 | Notes, controllers | out | not sent; only SysEx and sample dumps go out | documented (the charts) |

### SysEx: Roland format

| ID | Message | Meaning | Tag |
|---|---|---|---|
| X1 | `F0 41 dd 34 11 aa aa aa aa ss ss ss ss cs F7` | RQ1: answered with DT1 if the address is a parameter base address and the size at least 1 | documented |
| X2 | `F0 41 dd 34 12 aa aa aa aa <data> cs F7` | DT1: stored at the address; also sent by a volume dump from the panel | documented |
| X3 | `F0 41 dd 34 40`, `41`, `42` … | WSD, RQD, DAT: the handshake versions | documented |
| X4 | `F0 41 dd 34 43`, `45`, `4E`, `4F F7` | ACK, EOD, ERR, RJC | documented |

### Address map (S-760)

| ID | Address | Size | Block | Tag |
|---|---|---|---|---|
| A1 | `00 00 00 00` | `00 00 00 20` | volume parameters: the volume name | documented |
| A2 | `00 01 00 00` | 64 × 512 | performance parameters: name, the 32 parts' patch, channel, level, key zone and fades, receive switches, velocity curves | documented |
| A3 | `00 03 00 00` | 64 × 256 | extended performance parameters: eight equalisers, each part's output and pan | documented |
| A4 | `00 04 00 00` | 128 × 512 | patch parameters | documented |
| A5 | `00 08 00 00` | 256 × 256 | partial parameters (filter, amplifier, LFO, four sample slots); a DT1 must not write the 256th | documented |
| A6 | `00 0C 00 00` | 512 × 96 | sample parameters: name, start, loop and release points | documented |
| A7 | `01 02 00 00` | 256 × 256 | extended partial parameters | documented |
| A8 | `02 00 00 00` | 4 | **request for sample load**: the unit loads from its current drive the samples the volume in memory names; MIDI may not be answered while it loads | documented |

The S-770's map has the same first blocks: volume at `00 00 00 00`, performance at `00 01 00 00`, patch at
`00 04 00 00`, partial at `00 08 00 00`, sample at `00 0C 00 00` (documented: R2). The S-760's extended
blocks and the sample-load request are not in it.

### Sample dump standard

| ID | Message | Meaning | Tag |
|---|---|---|---|
| U1 | `F0 7E cc 03 ss ss F7` | dump request for a sample number | documented |
| U2 | `F0 7E cc 01 …` | dump header: 16-bit format, loop points | documented |
| U3 | `F0 7E cc 02 pp …` | data packets, 40 words in three bytes each | documented |
| U4 | `F0 7E cc 7F`, `7E`, `7D`, `7C pp F7` | ACK, NAK, Cancel, Wait | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The S-760's manual leaves out reading Akai S1000 media, which the unit does
([Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)) (reported).
