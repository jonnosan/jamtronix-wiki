# Bass Station II: documented MIDI implementation

What Novation documents, restated in our own words. The byte-level SysEx below is from Novation's own
"New Features" guides (v2.5 and v4.14); the base synth CC/NRPN list is from the user guide. Where a documented
message behaves differently in the code or on a unit, that is under "Where the unit differs".

## Sources

User Guide v5.0; the v2.5 and v4.14 "New Features" guides (byte-level SysEx and the added NRPNs). Details and
links in [sources.md](https://wiki.jamtronix.com/bass-station-2/sources/index.md).

## Conventions

All rows: documented (the user guide and Novation's New Features guides), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Manufacturer ID | `00 20 29` (Novation / Focusrite) |
| V2 | Product SysEx frame | `F0 00 20 29 00 33 00 <cmd> … F7` — `00 33` = BS2 product id, the `00` after it = message-protocol version |
| V3 | Channel | one channel 1–16 for both transmit and receive, stored |
| V4 | 14-bit controllers | MSB:LSB CC pairs for the finer parameters |
| V5 | Patch value encoding (in a patch dump) | an 8-bit value splits across two 7-bit bytes: byte1 = value÷2, byte2 = 0 (even) or 0x40 (odd); decode value = byte1×2 + byte2÷64 |
| V6 | Program change | patches 0–127 (0–63 factory, 64–127 user); bank select not documented |
| V7 | Clock | the arpeggiator and sequencer follow incoming MIDI clock and the Tempo knob is then disabled; if the clock stops they carry on at the last tempo until the knob is touched. LFOs can sync to it. Internal tempo 40–240 BPM |

## Messages

### CC and NRPN (base synth)

Nearly every panel control has a CC or NRPN (full list: user guide pp. 71–74). The most useful:

All rows: documented (user guide pp. 71–74), unless a row says otherwise.

| ID | CC | parameter | ID | CC | parameter |
|---|---|---|---|---|---|
| M1 | 5 | portamento time | M2 | 7 | patch volume |
| M3 | 16:48 | filter frequency | M4 | 82 | filter resonance |
| M5 | 83 / 84 / 106 | filter type / shape / slope | M6 | 85 | filter mod-env depth |
| M7 | 20:52 / 21:53 / 22:54 | osc1 / osc2 / sub level | M8 | 23:55 / 24:56 / 25:57 | noise / ring / ext level |
| M9 | 70 / 75 | osc1 / osc2 range | M10 | 27:59 / 30:62 | osc1 / osc2 coarse |
| M11 | 90–93 | amp env A/D/S/R | M12 | 102–105 | mod env A/D/S/R |
| M13 | 18:50 / 19:51 | LFO1 / LFO2 speed | M14 | 88 / 89 | LFO1 / LFO2 wave |
| M15 | 108 / 109 | arp on / latch | M16 | 119 / 118 / 111 | arp rhythm / note mode / octaves |
| M17 | 64 | sustain | M18 | 94 / 114 | distortion / filter overdrive |

Aftertouch (channel pressure) and pitch bend are both received and sent. Many further parameters are NRPNs
(MSB 0): oscillator waveforms, LFO sync values, envelope triggering, mod-wheel/aftertouch routing, sequencer
retrigger.

### SysEx command set (class `0x33`)

Frame `F0 00 20 29 00 33 00 <cmd> … F7`. "Since" is the firmware the command was first documented/present in
(see [midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md) for how the version was dated).

All rows: documented (Novation's New Features guides v2.5 and v4.14), unless a row says otherwise.

| ID | cmd | message | since |
|---|---|---|---|
| S1 | `40` | request current patch → device replies with the patch dump (`00`) | v1.x |
| S2 | `41 nn` | request patch nn → device replies with a patch dump (`01`) | v1.x |
| S3 | `47` | set greeting/splash text (`01` + ASCII) or disable (`00`) | v2.5 |
| S4 | `48` | save the tuning tables | v2.5 |
| S5 | `49` | AFX: clear current overlay bank | v4.14 |
| S6 | `4A` | AFX: save current overlay bank | v4.14 |
| S7 | `4B nn mm` | AFX: copy overlay (dest nn, src mm) | v4.14 |
| S8 | `4C nn` | AFX: clear single overlay | v4.14 |
| S9 | `4D nn mm` | AFX: move overlay (dest nn, src mm; source cleared) | v4.14 |
| S10 | `4E nn <data>` | AFX: import overlay nn (106-byte frame) | v4.14 |
| S11 | `4F nn` | AFX: export/dump overlay nn → 106-byte reply (import format) | v4.14 |

The patch dump itself (`00` current, `01 nn` for patch nn) is emitted by the On-Key Global Dump too. Novation does
not publish the patch dump's byte layout; it is in [file-formats.md](https://wiki.jamtronix.com/bass-station-2/file-formats/index.md) (from [francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx) + the code).

### Tuning (MIDI Tuning Standard)

All rows: documented (the v2.5 New Features guide), unless a row says otherwise.

| ID | message | function | since |
|---|---|---|---|
| T1 | `F0 7F <id> 08 02 tt ll [kk xx yy zz] …` | real-time single-note retuning into table tt (0–8), ll notes | v2.5 |
| T2 | `B0 64 03 65 00 06 tt …` | select the current tuning table by RPN (tt 0–8; 9 is taken as 8, though Novation's note says 0–9) | v2.5 |

9 tuning tables, the last 8 saveable. Scala-style retuning is possible.

### NRPN additions by version

All rows: documented (the v2.5 and v4.14 New Features guides), unless a row says otherwise.

| ID | NRPN (MSB 0) | parameter | since |
|---|---|---|---|
| N1 | 0:107 / 0:108 / 0:109 / 0:110 / 0:111 | paraphonic / filter tracking / amp-env retrigger / mod-env retrigger / osc tuning error | v2.5 |
| N2 | 0:112 / 0:116 | AFX overlay bank select / overlay write-protect | v4.14 |
| N3 | 0:113 / 0:114 / 0:115 / 0:117 / 0:118 | glide divergence / fixed-duration amp env / fixed-duration mod env / amp-env retrigger count / mod-env retrigger count | v4.14 |
| N4 | 0:77 / 0:84 | sub-oscillator fine / coarse tune (extended sub) | v4.14 |

## Where the unit differs from the documents

| ID | Point | Detail | Tag |
|---|---|---|---|
| W1 | SysEx `48` | stores tuning tables 1–8, as documented; the panel's SAVE on the tuning page runs the same code | code |
| W2 | The documented AFX overlay set stops at `0x4F` | The firmware has a further command `0x50` (SysEx bank-select) and, in v4.15, `0x51`–`0x58` — none documented ([midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md)) | code |
| W3 | Transport | The guide does not mention Start/Stop/Continue or Song Position; the arp/sequencer is started by notes, and neither transport nor SPP is acted on. The unit can send it: FUNCTION + ARP ON sends Start or Stop, and clock while started | documented; code |
| W4 | Panel transmit | Every panel edit is transmitted as the CC or NRPN that sets it (CC via `B0`, NRPN via CC 98 then 6), plus pitch bend and channel pressure | code |
| W5 | Overlay move and clear (`4D`, `4C`) | The guide says a move empties its source and `4C` empties its slot. On a unit, after `4D 07 05` the target was used **and the source still read as used**, and after `4C` the slot still read as used (read back with `4F`). Copy (`4B 05 02`) did what the guide says. Why is not known | documented; measured 17 Dec 2026 (build 696) |
| W6 | Overlay bank 0 | With bank 0 (no bank) selected, `4F` returns every overlay as zeros and the undocumented `54` does not answer: select a bank 1–8 first, with NRPN 0:112 or `50` | measured 17 Dec 2026 (build 696) |
| W7 | Unsaved overlay edits | Edits made by SysEx survive a change to bank 0 and back, but are lost on a change to another bank 1–8 and back. `4A` keeps them; `49` then `4A` leaves the bank blank | measured 17 Dec 2026 (build 696) |
| W8 | CC and NRPN coverage | Sending every CC 0–119 (except 6, 38 and 96–101) and every NRPN 0:0–127, at values 0, 1, 64 and 127, and reading the patch dump after each: **78 CCs and 41 NRPNs change the patch**. Ten of those NRPNs are not in the guide ([midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md), T8); no NRPN with MSB 1–7 changes it | measured 17 Dec 2026 (build 696) |
