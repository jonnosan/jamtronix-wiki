# Yamaha TX81Z: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | TX81Z owner's manual (English), [Yamaha's own copy](https://usa.yamaha.com/files/download/other_assets/9/316769/TX81ZE.pdf); also at the [Internet Archive](https://archive.org/details/TX-81Z_owners_manual) | the SysEx format, the reception and transmission tables, the chart | documented |
| R2 | TX81Z service manual, 1987, at the [Internet Archive](https://archive.org/details/TX-81Z_service_notes) | the same SysEx format, a MIDI chart dated 21 November 1986 | documented |
| R3 | Yamaha service bulletins E-399 to E-537 (1987–1989), [copy at mgregory22.me](https://mgregory22.me/tx81z/files/TX81Z_Service_News.pdf) | MIDI faults of early ROMs | documented |

Details in [sources.md](https://wiki.jamtronix.com/tx81z/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Maker ID | `43` (Yamaha) | documented |
| V2 | Sub-status and channel | one byte after `43`: `0n` bulk data, `1n` parameter change, `2n` dump request, where `n` is the basic receive channel 0–15 (bulk data goes out on the transmit channel) | documented |
| V3 | Parameter change | `F0 43 1n gg pp dd F7`: `gg` is five bits of group and two of subgroup, `pp` the parameter, `dd` the value | documented |
| V4 | Bulk data | `F0 43 0n ff hh ll` data `cs F7`: `ff` the format, `hh ll` the size in two 7-bit bytes, then the data | documented |
| V5 | ASCII headers | most formats are format `7E` and begin their data with a 10-character name such as `LM  8976AE`; the name counts as data in the size and checksum | documented |
| V6 | Checksum | the two's complement of the low seven bits of the sum of the data bytes | documented |
| V7 | Gates | the Exclusive switch (Utility, MIDI Control) must be on for any SysEx to be taken or sent; memory protect must be off for 32-voice and performance banks to be stored | documented |

## Messages

### Parameter changes

| ID | `gg` | `pp` | Function | Source | Tag |
|---|---|---|---|---|---|
| P1 | `12` (group 4, sub 2) | 0–93 | VCED: the voice parameters shared with the DX21, DX27 and DX100 | R1 | documented |
| P2 | `13` (group 4, sub 3) | 0–22 | ACED: the TX81Z's own voice parameters (fixed frequency, waveform, EG shift, reverb, foot controller) | R1 | documented |
| P3 | `13` | 0–109 | PCED: the performance parameters, as Yamaha prints it (but see [U1](https://wiki.jamtronix.com/tx81z/midi-undocumented/index.md#U1)) | R1 | documented |
| P4 | `13` | 64–75 | **remote switch**: one panel key, `dd` = `7F` pressed, `00` released ([K1](#K1)) | R1 | documented |
| P5 | `10` (group 4, sub 0) | `7B` | system parameter: `F0 43 1n 10 7B kk dd F7` | R1 | documented |
| P6 | `10` | `7C` | effect parameter (delay, pan, chord): `F0 43 1n 10 7C kk dd F7` | R1 | documented |
| P7 | `10` | `7D`, `7E` | micro tuning, octave or full keyboard: key number, note (13–108) and a fine tune of ±31 | R1 | documented |
| P8 | `10` | `7F` | program change table: incoming program number, then a two-byte memory number 0–184 (I01–I32, A to D, PF01–PF24) | R1 | documented |

### Remote switch numbers

| ID | `pp` | Key | Tag |
|---|---|---|---|
| K1 | 64 | POWER ON (a reset) | documented |
| K2 | 65 | STORE/EG COPY | documented |
| K3 | 66 | UTILITY | documented |
| K4 | 67 | EDIT/COMPARE | documented |
| K5 | 68 | PLAY/PERFORM | documented |
| K6 | 69, 70 | PARAMETER −1, +1 | documented |
| K7 | 71, 72 | DATA ENTRY −1 (DEC/NO), +1 (INC/YES) | documented |
| K8 | 73, 74 | MASTER VOLUME −1, +1 | documented |
| K9 | 75 | CURSOR | documented |

### Bulk data

| ID | Data | Format and size | Header name | Tag |
|---|---|---|---|---|
| B1 | one voice, VCED | `03`, 93 bytes | none | documented |
| B2 | one voice, ACED | `7E`, 33 bytes with the name | `LM  8976AE` | documented |
| B3 | 32 voices, VMEM (ACED and VCED packed, 128 bytes a voice) | `04`, 4,096 bytes | none | documented |
| B4 | one performance, PCED | `7E`, 120 bytes with the name | `LM  8976PE` | documented |
| B5 | 24 performances and 8 initial ones, PMEM, 76 bytes each | `7E`, 2,442 bytes with the name | `LM  8976PM` | documented |
| B6 | system setup | `7E`, 37 bytes | `LM  8976S0` | documented |
| B7 | program change table | `7E`, 266 bytes | `LM  8976S1` | documented |
| B8 | effects | `7E`, 65 bytes | `LM  8976S2` | documented |
| B9 | micro tuning, octave; full keyboard | `7E`, 34 bytes; 266 bytes | `LM  MCRTE0`; `LM  MCRTE1` | documented |

When a voice is chosen in single play, the TX81Z sends B2 then B1. ACED received alone leaves VCED as it is; VCED alone
resets ACED (documented).

### Dump requests

| ID | Asks for | Message | Tag |
|---|---|---|---|
| Q1 | VCED | `F0 43 2n 03 F7` | documented |
| Q2 | VMEM | `F0 43 2n 04 F7` | documented |
| Q3 | ACED and VCED | `F0 43 2n 7E` `LM  8976AE` `F7` | documented |
| Q4 | PCED; PMEM | the same, with `LM  8976PE`; `LM  8976PM` | documented |
| Q5 | setup data | `LM  8976S0`, `S1`, `S2` | documented |
| Q6 | micro tuning | `LM  MCRTE0`, `MCRTE1` | documented |

A request is answered only when its channel matches the basic receive channel (documented).

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | note on, note off | play; Note on/off can be set to all, even or odd notes, for two units in tandem | R1 | documented |
| C2 | program change | through the program change table: off, common (one table for the unit) or individual (per instrument) | R1 | documented |
| C3 | controllers 1, 2, 4, 5, 7, 10, 64, 65 | mod wheel, breath, foot, portamento time, volume, pan, sustain, portamento | R1 | documented |
| C4 | aftertouch | taken as breath control when "A Touch BC" is on | R1 | documented |
| C5 | pitch bend | normal, off or on one global channel | R1 | documented |
| C6 | 123, 126, 127 | all notes off, mono, poly | R1 | documented |
| C7 | active sensing | received | R1 | documented |
| C8 | program change sent | choosing a memory on the panel sends 0–127 for I01–C32, 0–31 for D01–D32, 32–55 for PF01–PF24 | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Yamaha's own bulletins list where early ROMs broke the format:

| ID | ROMs | Fault | Tag |
|---|---|---|---|
| X1 | 1.0 | sent the setup data with size bytes `00 24` instead of `00 25`, so 1.0 and 1.1 refused 1.0's own setup dumps | documented (bulletin E-399) |
| X2 | 1.0 | wrong checksums on bulk out of ACED, PCED, setup, PMEM and micro-tune data; later ROMs still accept 1.0's checksums | documented (E-399) |
| X3 | 1.0 | notes sent with running status were mishandled in performance mode | documented (E-399) |
| X4 | 1.0–1.2 | parameter changes for the fixed-frequency range of operators 2 to 4 were taken as another operator's on/off switch | documented (E-400) |
| X5 | 1.0–1.3 | a parameter change outside the TX81Z's own (chorus, number 70) could change the parameter under the cursor | documented (E-405) |
| X6 | 1.0–1.5 | a voice-number change in performance edit stepped from C32 to I01 instead of D01; mono/poly mode messages ignored in single mode; portamento time answered on any channel; out-of-range parameter changes showed a wrong message | documented (E-537) |
| X7 | 1.6 | the group byte for PCED and the parameter order of the operators differ from the printed tables, by a reading of the 1.6 code ([U1](https://wiki.jamtronix.com/tx81z/midi-undocumented/index.md#U1), [U2](https://wiki.jamtronix.com/tx81z/midi-undocumented/index.md#U2)) | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md)) |
