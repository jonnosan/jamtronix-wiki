# Korg electribe 2: documented MIDI implementation

What Korg documents, restated in our own words. Nothing here was tried on a unit.

## Sources

Korg's **electribe MIDI Implementation, revision 1.00** (9 Jan 2015), the owner's manual and the Parameter Guide
(details in [sources.md](https://wiki.jamtronix.com/electribe-2/sources/index.md)). The electribe sampler has its own MIDI Implementation; this page follows the
synth's.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | MIDI IN and OUT on 3.5 mm TRS jacks with adapter cables to 5-pin DIN; USB-MIDI (Korg offers a USB-MIDI driver) | documented |
| C2 | Channel | one global channel, 1–16 (GLOBAL MIDI CH.) | documented |
| C3 | SysEx header | `F0 42 3g 00 01 23` (g = global channel); `23` is the electribe's product byte. The sampler's own document gives its header | documented |
| C4 | Data packing | 8-bit data sent 7 bytes per 8: a leading byte carries the seven top bits | documented |
| C5 | Filters | RECEIVE and SEND FILTER: Off (everything), Short (no notes or CCs), Short+Program (no program change either) | documented |

## Messages

### Channel messages (sent and received)

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | Note on / off | play the selected part; note off is sent with velocity 64 | documented |
| N2 | CC 7, 10 | amp level, pan | documented |
| N3 | CC 71, 72, 73, 74 | filter resonance, EG decay/release, EG attack, filter cutoff | documented |
| N4 | CC 80, 81, 82, 83 | osc pitch, glide, osc edit, filter EG intensity | documented |
| N5 | CC 85, 86, 87 | modulation depth, speed, insert FX edit | documented |
| N6 | CC 102, 103 | master FX X, Y | documented |
| N7 | CC 104, 105, 106 | insert FX on/off, MFX send on/off, master FX on/off | documented |
| N8 | Bank select (CC 0 / CC 32) + program change | pattern select: patterns 1–127 = MSB 0, LSB 0, PC 1–127; 128–250 = MSB 0, LSB 1, PC 1–121 | documented |
| N9 | CC 120, 121, 123 | all sound off, reset controllers, all notes off (received) | documented |

### System real-time

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Clock `F8` | sent only with CLOCK MODE = Internal; followed in Auto or External | documented |
| R2 | Start, Continue, Stop | sent and received | documented |
| R3 | Active Sensing | sent | documented |
| R4 | Song Position Pointer | not listed either way | documented |

### SysEx

| ID | Function ID | Message | Direction | Tag |
|---|---|---|---|---|
| X1 | `7E … 06 01` / `06 02` | identity request / reply (family `23 01`, member `00 00`, version bytes) | received / sent | documented |
| X2 | `F0 42 50 00` / `50 01` | Korg search-device request / reply (echoes an ID byte, returns family and version) | received / sent | documented |
| X3 | `10` | current pattern dump request → `40` | received | documented |
| X4 | `1C` | one pattern dump request (by number) → `4C` | received | documented |
| X5 | `0E` | global data dump request → `51` | received | documented |
| X6 | `11` | write the current pattern to memory | received | documented |
| X7 | `40`, `4C`, `51` | current pattern / one pattern / global dumps | both | documented |
| X8 | `21`, `22`, `23`, `24`, `26` | write completed, write error, load completed, load error, data format error | sent | documented |

A pattern is 16,384 bytes (18,725 on the wire); the globals 256 bytes (293 on the wire) (documented).

## Where the unit differs from the documents

Nothing measured by us. Stock firmware takes no NRPN or pitch bend (documented); others report that extended MIDI
and NRPN come only with patched firmware ([Hacktribe](https://github.com/bangcorrupt/hacktribe)); see [midi-undocumented.md](https://wiki.jamtronix.com/electribe-2/midi-undocumented/index.md).
