# Oberheim Matrix-1000: file and filesystem formats

What user data the Matrix-1000 stores and how. The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md);
the SysEx messages that carry the data are in [midi-documented.md](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 32 KB (43256), CR2032 soldered | patches 000–199, the globals, the edit buffer, work RAM | SysEx, Data Dump, Patch Copy | documented (what it holds); reported, size and battery ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| M2 | Patch EPROM, 64 KB | factory patches 200–999, read only | Patch Copy into RAM; dumps | documented (read only); reported, size ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |

There is no cassette or card: SysEx is the only way off the unit (documented).

## Formats

### Single patch (134 bytes unpacked)

From the owner's manual (documented). Each field's panel parameter number is the NRPN and opcode 06 address.

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Bytes | Contents |
|---|---|---|
| P1 | 0–7 | name, each character the low 6 bits of its ASCII code |
| P2 | 8 | keyboard mode: reassign, rotate, unison, reassign with rob |
| P3 | 9–25 | DCO 1 and 2: frequency, waveshape, pulse width, fixed modulations, wave enables (DCO 2 adds noise), detune, mix, portamento and tracking bits, click, sync mode |
| P4 | 26–31 | VCF frequency (7 bits), resonance, fixed modulations, keyboard modulation, FM amount; VCA 1 amount |
| P5 | 32–34 | portamento rate, lag mode, legato |
| P6 | 35–48 | LFO 1 and 2: speed, trigger, lag, waveshape (table 1), retrigger point, sampled source, amplitude |
| P7 | 49–75 | envelopes 1–3: trigger mode, delay, attack, decay, sustain, release, amplitude, LFO trigger, mode |
| P8 | 76–81 | tracking generator source and five points |
| P9 | 82–85 | ramps 1 and 2: rate and mode |
| P10 | 86–103 | 18 signed 7-bit fixed modulation amounts |
| P11 | 104–133 | ten matrix buses, each a 5-bit source (table 2, 20 sources), a signed amount and a 5-bit destination (table 3, 32 destinations) |

### Global parameters (172 bytes)

Vibrato (speed, waveform, amplitude and their modulation), master tune, basic channel, omni, controller and program
enables, the four MIDI controller assignments, echo, transpose, mono, one group-enable bit for each patch (bytes
36–161), bend range, bank lock, units and unit number, group mode, unison, volume invert, memory protect (documented).

### Patch EPROM records

Eight 8 KB pages, one a bank, each 100 records of 80 bytes; the tail of each page is filler. A record is the patch
bit-packed; the program unpacks it into the 134-byte form by a two-pass table-driven routine at E12D, and RAM patches
000–199 are kept in the same 80-byte form (reported: [ugufru, packed format](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/patch-rom/format.md)).
Factory patch names are not stored
in the EPROM (reported: [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k),
[ugufru, patch ROM](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/patch-rom/format.md)); the names
people use come from [Don Solaris's patch book](https://donsolaris.com/m1000/) (reported).
