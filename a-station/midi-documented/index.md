# A-Station: documented MIDI implementation

What Novation document in the A-Station User Guide (v1.1, for OS 1.1) and the OS 2.1.02 upgrade notes, restated in
our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Novation, *A-Station User Guide* v1.1 (MAN-AST-UK, 2001) | CC list (pp. A-5–A-7), NRPN list (A-8), packed parameters (A-9), SysEx (A-10–A-15), MIDI chart (A-16), global menu, banks |
| A2 | Novation, *A-Station OS 2.1.02 upgrade notes* (2005) | reading the version, the update, clock source A/I/E/IS/ES, arp destination |

Details and links in [sources.md](https://wiki.jamtronix.com/a-station/sources/index.md).

## Conventions

All rows: documented (A1, A2), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN, OUT, THRU (DIN); no USB |
| V2 | Channels | separate Rx and Tx channels 1–16, stored |
| V3 | SysEx header | `F0 00 20 29 01 40`: Novation `00 20 29`, `01`, product `40`; then SysEx channel (sent as `7F`; received on `7F` or the Rx channel), message type, control byte, OS version bytes (`11 02` for 2.1.02), bank, program, data, `F7` |
| V4 | Banks | 400 programs: 100–199, 200–299 factory; 300–399, 400–499 user. Bank select is **CC 32 = 1–4**; CC 0 is ignored. Program change 0–99 within the bank |
| V5 | NRPN | CC 98 = number, CC 6 = value; CC 99 ignored |

## Messages

### Channel messages

All rows: documented (A1, A2), unless a row says otherwise.

| ID | Message | Detail |
|---|---|---|
| N1 | Notes | 0–127; note-on velocity received (soft/hard curve); release velocity unused. Notes are sent only by the arpeggiator (D17) |
| N2 | Pitch bend | sent and received (the chart); range per oscillator ±12. Never sent in practice (D16) |
| N3 | Channel aftertouch, CC 2 breath, CC 1 mod wheel | received only; routed per program |
| N4 | Poly aftertouch | unused |
| N5 | CCs | about 90 program parameters have a CC, sent by the panel knobs and received: oscillators (40–63), mixer (72–77), filter (102–107, cutoff 105, resonance 106), envelopes (108–118), LFOs (78–85), arp (3, 9, 87–89), effects (10–37, 91–95). Several are **packed**: one value sets several bit-fields (65, 67, 70, 71, 78, 79, 89) |
| N6 | NRPNs 0–47 | FM envelope (0–4), wheel / aftertouch / breath depths (5–20), effect types and positions, vocoder sibilance, input routing (21–23), globals 32–47 (Rx/Tx channel, clock source, tuning, velocity curve, input range/trim/trigger, sync type) |
| N7 | Modes | CC 120, 123–127 all notes off; CC 121 reset controllers; CC 122 local; CC 64 sustain (also momentary arp latch) |

### SysEx

All rows: documented (A1, A2), unless a row says otherwise.

| ID | Type | Function |
|---|---|---|
| S1 | `00` | current sound (edit buffer, not stored) |
| S2 | `01` | one program (128 bytes) |
| S3 | `02` | a program pair (bank dumps are 50 pairs) |
| S4 | `03` | globals (256 bytes) |
| S5 | `40`–`43` | requests for each of the above |
| S6 | OS update | type `7F` start, `7E` data blocks, `7D` end, received by the loader (hold MODE at power-up) |

From the panel (UTILITY mode): keys send a bank, all banks, the current sound or the globals; KEY 9 restores
factory sounds. A received bank needs memory protect off.

### Sync

All rows: documented (A1, A2), unless a row says otherwise.

| ID | Message | Detail |
|---|---|---|
| Y1 | Clock | Clock Source `i` / `e` (OS 1.1); OS 2.1.02 adds `A` (auto), `IS` and `ES` (clock also sent from MIDI OUT; `ES` cleans up jittery clock) |
| Y2 | Real-time | chart: received ("Start Song, Clock"), not sent. Start restarts chorus, pan and EQ LFOs when Clock Sync Type is `SS` |
| Y3 | SPP | not sent or received |

## Where the unit differs from the documents

| ID | Topic | What the unit or its firmware does | Tag |
|---|---|---|---|
| D1 | **Dump requests** | on OS 2.1.02 a request must carry the bank and program bytes too, even for globals: `F0 00 20 29 01 40 7F 43 00 11 02 00 00 F7` returns the 270-byte global dump, type `40` with the same tail the 142-byte current sound. Without the trailing `00 00` there is no reply | measured 5 Dec 2026 |
| D2 | OS 1.0.06 | **ignores every dump request** (`40`–`43`, any channel, with or without version bytes); panel-initiated dumps and receiving work | measured 5 Dec 2026 |
| D3 | **Storing a program** | the control byte after the type must be **1**; with 0 a program or pair dump is accepted and silently not stored | measured 6 Dec 2026 |
| D4 | Bank select | CC 32 = 1/2/3 then a program change loads from that bank; a program change alone stays in the last bank | measured 7 Dec 2026 |
| D6 | CC 119 (voice level) | on the init sound 0 and 64 play at the same level, 32 is 30 dB down, 96 and up are silent | measured 6 Dec 2026 |
| D7 | NRPN 32 / 33 | set the Rx / Tx channel and are stored | measured 5 and 13 Dec 2026 |
| D8 | NRPN 40 (tuning) | a globals dump taken after it still showed the old tuning (sent on two channels). The dump sends the stored globals, which are written only on leaving the mode ([midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md), X7), so whether the live tuning changed is not settled | measured 14 Dec 2026 (the dump); code (why) |
| D9 | Clock source coding (OS 2.1.02) | global byte 10: **0 = A, 1 = I, 2 = E, 3 = IS, 4 = ES**; for 1–4, value − 1 holds two switches (bit 0 external, bit 1 send clock). OS 1.1 coded `i` = 0, `e` = 1, so a reading of 1 means different things on the two OS versions | measured 10 Dec 2026 (A = 0); code (all) |
| D10 | CC map | every documented CC sets the program byte the manual's table says, and nothing else (68 CCs checked) | measured 10 Dec 2026 |
| D11 | **CC 121** | does nothing, though listed as received | code |
| D12 | **Transport** | only Start (FA) is used; Stop, Continue, SPP, Song Select, MTC, Active Sensing and Reset are ignored | code (0x7618) |
| D13 | Clock in | handled inside the receive interrupt, so sync doesn't wait behind other MIDI data | code (0x1D9A) |
| D14 | All Notes Off | CC 123–125 and 127 act only with value 0; CC 126 with any value | code |
| D15 | Panel dump keys | UTILITY KEY 1–4 send a bank, **KEY 6 all banks, KEY 7 the current sound**, KEY 8 the globals: the manual is right and the OS notes' "KEY 7 = all banks" is not | documented (both); code (0x2C72) |
| D16 | Pitch bend, pressure | **never transmitted**: the OS has no sender for either (the unit has no wheel), though the chart has pitch bend as sent | code |
| D17 | Notes sent | only arpeggiator notes, on the Tx channel, when the arp's note destination is External, Internal + External or External + Played; note-offs go out as `8n kk 40`. Notes received are never passed on (no soft-thru) | code |
| D18 | Clock out (`IS`, `ES`) | F8 is generated by the unit's own clock and sent ahead of anything queued; with `ES` that clock follows the incoming one, so the clock sent is regenerated, not echoed. Start, Stop, Continue, SPP and Active Sensing are never sent | code; inferred (the `ES` lock) |
| D19 | Panel CCs | sent on the Tx channel when a knob or menu value changes (details in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md), "What it transmits"); a panel program change sends CC 32 (bank) then the program change | code |
| D20 | **LFO speed** (free) | the specifications give 0 Hz to 1 kHz; the OS's arithmetic gives **0 to 126.6 Hz**: 12 steps an octave above value 32, a straight fade to 0 below. CC 80 at 50, 70 and 90 measured 1.4, 4.8 and 15.1 Hz (computed 1.42, 4.70, 14.83) | code; measured 26 Dec 2026 |
