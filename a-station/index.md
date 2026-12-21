# Novation A-Station

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation (2001) |
| I2 | Model(s) covered | the A-Station rack synth. The firmware also accepts a second product ID, very probably the K-Station's (the keyboard version), so some of this may apply there [code; inferred] |
| I3 | Firmware studied | **OS 2.1.02** (2005, the last), decoded from Novation's own update file. All firmware addresses are for that build |
| I4 | Units examined | one A-Station, updated from OS 1.0.06 to 2.1.02 on 5 Dec 2026; its documented SysEx, CCs and NRPNs used over MIDI since. **The undocumented findings below are from the code and untried** |
| I5 | Findings as of | 15 Dec 2026 (boot and update path: evening; transmit side: late) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the user guide and the OS 2.1.02 notes, with several measured corrections | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | both directions read from the code: every CC and NRPN received through one map, the SysEx types, the transport; **everything the unit transmits** and when; a hidden factory-OS send; live versus stored globals | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU confirmed from the code (H8/300H); chips reported from [polynominal.com's photos](https://www.polynominal.com/novation-a-station/index.html); image layout, the running memory map (flash, RAM, banks) and the MIDI input and output paths mapped | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the boot, the power-on keys, the loader (inside the OS image) and the update file, with its checksums, read from the code | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the flash banks, programs and globals | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: all 99 menu pages, the modes and the power-on functions, from the code and the manual; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **NRPN 104–107 edit one bit-field of a packed parameter** without resending the others: the value carries the
   field number and its new setting [code].
2. **CC 90 sets Distortion Level**, which the manual says has no CC; CC 113 and NRPN 24–26 reach program bytes the
   manual calls reserved [code].
3. **CC 121 (Reset All Controllers) does nothing**, though the manual lists it as received [code].
4. **Start is the only transport message used**: Stop, Continue, Song Position and Song Select are ignored [code].
5. **Dump requests need the bank and program bytes**, even for the globals, or there is no reply; and a program
   is stored only with control byte 1 [measured 5–6 Dec 2026].
6. **OS 1.0.06 ignores every dump request**; OS 2.1.02 answers them [measured 5 Dec 2026].
7. **The OS runs from RAM**: flash holds the **factory OS**, which nothing in the OS can overwrite, and the
   updated OS; the boot copies the newest valid one to RAM, checking a 32-bit word sum [code].
8. **Hold DEMO at power-on** (then MODE SELECT with it, release, MODE SELECT): an undocumented **factory-OS restore**
   [code].
9. **MIDI Tx channel mode, buttons 4 and 6 held**: the unit **sends its factory OS out of MIDI OUT** as an update
   file [code].
10. **The globals dump sends the stored globals, not the live ones**, and globals are stored only on leaving the
    mode: an NRPN to a global takes effect but doesn't show in a dump until then [code].
11. The OS update file is fully decoded: every block carries its word sum, and the end message the whole image's
    [code: checked against the file].
12. **Every panel edit is sent as the same CC or NRPN the unit receives** (the transmit table is the exact inverse of
    the receive map), only when the value changes; packed parameters go out as the whole byte. So the panel can be
    recorded into a sequencer and played back [code].
13. **With MIDI Local Control off, panel edits and program selections are sent but not applied** to the unit's own
    sound [code].
14. **Clock goes out only on Clock Source `IS` or `ES`**, regenerated from the unit's own clock; **pitch bend,
    pressure, Start/Stop and played notes are never sent** (no soft-thru) [code].
15. **Clock Source values**: 0 Auto, 1 Internal, 2 External, 3 `IS`, 4 `ES` [code].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# A-Station: documented MIDI implementation

What Novation document in the A-Station User Guide (v1.1, for OS 1.1) and the OS 2.1.02 upgrade notes, restated in
our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Novation, *A-Station User Guide* v1.1 (MAN-AST-UK, 2001) | CC list (pp. A-5–A-7), NRPN list (A-8), packed parameters (A-9), SysEx (A-10–A-15), MIDI chart (A-16), global menu, banks |
| A2 | Novation, *A-Station OS 2.1.02 upgrade notes* (2005) | reading the version, the update, clock source A/I/E/IS/ES, arp destination |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN, OUT, THRU (DIN); no USB |
| V2 | Channels | separate Rx and Tx channels 1–16, stored |
| V3 | SysEx header | `F0 00 20 29 01 40`: Novation `00 20 29`, `01`, product `40`; then SysEx channel (sent as `7F`; received on `7F` or the Rx channel), message type, control byte, OS version bytes (`11 02` for 2.1.02), bank, program, data, `F7` |
| V4 | Banks | 400 programs: 100–199, 200–299 factory; 300–399, 400–499 user. Bank select is **CC 32 = 1–4**; CC 0 is ignored. Program change 0–99 within the bank |
| V5 | NRPN | CC 98 = number, CC 6 = value; CC 99 ignored |

## Messages

### Channel messages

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
| D8 | NRPN 40 (tuning) | a globals dump taken after it still showed the old tuning (sent on two channels). The dump sends the stored globals, which are written only on leaving the mode ([midi-undocumented.md](midi-undocumented.md), X7), so whether the live tuning changed is not settled | measured 14 Dec 2026 (the dump); code (why) |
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
| D19 | Panel CCs | sent on the Tx channel when a knob or menu value changes (details in [midi-undocumented.md](midi-undocumented.md), "What it transmits"); a panel program change sends CC 32 (bank) then the program change | code |


# A-Station: undocumented MIDI

What OS 2.1.02 does on MIDI beyond the user guide. **All read from the code; none of it has been tried on a
unit.** Addresses are for OS 2.1.02.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | **NRPN 104–107**: edit one field of a packed parameter | code |
| X2 | **CC 90 = Distortion Level** (the manual: no CC); CC 113 and NRPN 24–26 reach "reserved" program bytes | code |
| X3 | NRPN 34–37 and 39 store global bytes the manual marks "future" | code |
| X4 | SysEx product **`41`** accepted as well as `40` | code |
| X5 | No hidden SysEx: only types `00`–`03` and `40`–`43`; no identity reply | code |
| X6 | **A panel combination sends the factory OS out of MIDI OUT** as an update file | code |
| X7 | **The globals dump sends the stored globals, not the live ones**, and the globals are stored only on leaving the mode: an NRPN to a global works at once but doesn't show in a dump | code |
| X8 | **The panel transmits exactly what the unit receives**: each edit goes out as its CC or NRPN (including CC 90, CC 113, NRPN 24–26), only when the value changes; packed parameters as the whole byte | code |
| X9 | **Local Control off: edits and program selections are sent but not applied** | code |
| X10 | Globals edited on the panel go out as CC 122 (Local Control) and NRPN 32–47, even with Local Control off; power-up bank, power-up program and memory protect never go out | code |

## Messages

### One map for every CC and NRPN

Every CC that isn't special-cased, and NRPN 0–47, goes through one 176-byte table at 0xA4AE: CC *n* → entry *n*,
NRPN *n* → entry 128 + *n*; each entry is a byte offset into the sound (program bytes 0–127, at 0xA280) or the
globals (global byte = offset − 0xA6). It agrees with the manual except [code]:

| ID | Message | Sets | Manual (v1.1) |
|---|---|---|---|
| M1 | **CC 90** | program byte 97, **Distortion Level** | not listed: the manual says distortion level has no CC |
| M2 | CC 113 | program byte 71 | "future" (byte 71 reserved) |
| M3 | NRPN 24, 25 | program bytes 124, 126 | reserved |
| M4 | NRPN 26 | program byte 127: packed parameter 11 (oscillator, source, PW and LFO selectors) | reserved; packed 11 has no listed CC or NRPN |
| M5 | NRPN 34–37, 39 | global bytes 6–9, 11 | "future"; nothing reads them directly, so probably stored and unused |

Special-cased CCs, outside the map: 1 mod, 2 breath, 7 volume, 32 bank (1–4), 64 sustain/arp latch, 98 + 6 NRPN,
120 all sound off, 123–125 and 127 all notes off (value 0 only), 126 all notes off (any value). CC 0, CC 99, CC 38 and
CC 121 do nothing [code].

### NRPN 104–107: packed-field edits

The packed CCs (65, 67, 70, 71, 78, 79, 89) set several bit-fields at once. NRPN 104–107 set **one field** and leave
the rest of the byte alone; the value carries the field number and the setting [code]:

| ID | NRPN | Field width | Value | Fields |
|---|---|---|---|---|
| P1 | 104 | 1 bit | field × 2 + bit | 22 |
| P2 | 105 | 2 bits | field × 4 + value | 17 |
| P3 | 106 | 3 bits | field × 8 + value | 3 |
| P4 | 107 | 4 bits | field × 16 + value | 2 |

The fields are the manual's packed parameters 1–11 (program bytes 0, 5, 6, 78, 79, 80, 88, 121–123, 127) plus a
3-bit field (bits 0–2) and a 4-bit field (bits 3–6) in **program byte 126**, which the manual calls reserved. What
bytes 126, 124 and 71 do in the sound engine is not traced: the engine gets program bytes through bulk copies.

### SysEx

| ID | Item | Detail | Tag |
|---|---|---|---|
| S1 | Products | `40` (A-Station) or **`41`**, very probably the K-Station's ID | code; inferred |
| S2 | Channel | `7F` or the Rx channel | code |
| S3 | Types | `00`–`03` (sound, program, pair, global; 128 or 256 bytes) and `40`–`43` (their requests). `41`/`42` need bank 1–4 and program < 100; `42` an even program | code |
| S4 | OS update types | `7D`/`7E`/`7F` are not handled by the running OS's parser: the same image's boot code takes them, at power-on with MODE SELECT held ([boot-and-firmware.md](boot-and-firmware.md), K1) | code |

### Sending the factory OS (X6)

**In MIDI TX CH mode (MODE SELECT until the Tx channel LED is lit), hold number buttons 4 and 6 together, without 5**:
the OS sends the factory image (flash 0x200000) out of MIDI OUT as a complete update file in the format of
[boot-and-firmware.md](boot-and-firmware.md), U1–U3 [code: 0x3432 tracks buttons 4–6 in that mode only and calls
the sender at 0x10DC]. It only sends; nothing is written. A recording of it is that unit's factory OS, and its
version bytes say which OS it is.

The mode numbers in the code: 0 Program, 1 MIDI Rx channel, 2 MIDI Tx channel, 3 Utility, 4 Save; MODE SELECT
steps down and wraps from 0 to 4 [code]. Panel keys reach the OS as ASCII codes: `0`–`9` the number buttons, `S`
MODE SELECT, `P` +, `N` −, `D` DEMO [code].

### Live and stored globals (X7)

| ID | Item | Detail | Tag |
|---|---|---|---|
| G1 | NRPN 0–47 | CC 98 (number) then CC 6 (value) writes the live value at once; the only gate is the channel | code |
| G2 | Storing | the globals are written to flash (0x21FF00) **only when MODE SELECT leaves the Rx, Tx or Utility mode**, or when a global dump (type `03`) is received with memory protect off | code |
| G3 | The globals dump | type `03` (and request `43`) sends the 256-byte **page in flash**, not the live values | code |
| G4 | So | an NRPN to a global (e.g. 40, master tuning) takes effect but a dump shows the old value until the mode is left with MODE SELECT. This fits the measured D8 in [midi-documented.md](midi-documented.md) | code; inferred (that D8 is this) |

## What it transmits (X8–X10)

Every writer of the MIDI-out queue (a 256-byte ring at 0xAB50, filled by 0xF28, emptied by the SCI0 transmit
interrupt at 0xF6C, which sends a waiting clock byte first) was listed. All channel messages use the **Tx
channel** (global byte 5) [code].

| ID | Sent | When | Tag |
|---|---|---|---|
| T1 | **A CC or NRPN per panel edit** (knob, or a value changed in a keypad menu); an NRPN as CC 98 = number then CC 6 = value (CC 99 never sent) | only when the value differs from the last one sent for that parameter; that memory is cleared whenever a program is loaded, so the first touch of each control after a program change always sends (0x4A54) | code |
| T2 | **CC 32 = bank (1–4), then the program change** | a program selected on the panel (keypad or ±) | code |
| T3 | Arpeggiator notes | per the arp's note destination ([midi-documented.md](midi-documented.md), D17) | code |
| T4 | Clock (F8) | Clock Source `IS` or `ES` only (D18) | code |
| T5 | SysEx dumps | on a request (`40`–`43`) or from the UTILITY keys (D15). Each data byte is sent as it is, masked to 7 bits (no 8-to-7 packing); the header is a template in the image, so the SysEx channel is always `7F` and the version bytes are the image's | code |
| T6 | The factory OS | the Tx-mode combination (X6) | code |

Nothing else is ever sent: no pitch bend or pressure, no Start/Stop/Continue/SPP, no Active Sensing, and nothing
received is passed on [code].

**How an edit becomes a message.** Two tables in the image, 186 entries each, one per edit-buffer offset (program
bytes 0–127, then 38 bytes of packed-parameter fields kept unpacked for the menus, then the 20 globals) [code]:

| ID | Table | Detail |
|---|---|---|
| E1 | 0xA33A, the message | below 0x80 = CC *n*; 0x80 and up = NRPN (*n* − 0x80). For program bytes it is **exactly the inverse of the receive map** at 0xA4AE (checked entry by entry), so every edit goes out on the message that sets it |
| E2 | 0xA3F4, the kind | 0 = a plain program byte: applied only if Local Control is on, then sent. 1–11 = a field of packed parameter *n*: the field is packed back into its byte and **the whole byte** goes out on that byte's message. 0x7F = a global: always applied and sent. 0xFE / 0xFF = never sent (power-up bank and program, memory protect, and four menu-only fields) |

Recording the panel into a sequencer therefore captures every move as a message the unit takes back; a packed
parameter replays as its whole byte, so a recorded change to one field also re-sends the others in that byte
[code; inferred (replay)].

## How it was found

Novation's OS 2.1.02 update file was decoded into its 43,008-byte program image (see
[boot-and-firmware.md](boot-and-firmware.md)), then disassembled with GNU binutils built for `h8300-elf` and decompiled in Ghidra with an H8/300H processor
module. The receive path was followed from the serial interrupt to the parser's tables (one 6-byte entry per status: handler,
data bytes, flags), and the CC/NRPN map read off its table. The documented CC column was then checked on the unit
(68 CCs each set exactly the program byte the manual says), which is good evidence the map was read right.

The transmit side was found from the other end: every write to the serial transmit register, then every caller of
the queue's put routine. Much of the panel code is reached only through jump tables and handler records, which
Ghidra's auto-analysis doesn't follow; seeding it with every call target from the binutils listing and every code
pointer in the table area recovered about 5 KB of it, including the edit-to-MIDI path.

## Open questions

| ID | Question |
|---|---|
| Q1 | The transmit side on a unit: a capture of knob turns, a panel program change and `IS` clock |
| Q2 | Whether program bytes 71, 124 and 126, which no code was seen to read, change the sound on a unit |
| Q3 | Whether product `41` is the K-Station |
| Q4 | Everything above on a unit (NRPN 104–107, CC 90, X6 and X7 first) |
| Q5 | Whether one tick of the internal clock is one F8 (24 per beat) |


# A-Station: hardware

No service manual or schematic for the A-Station or K-Station was found (searched 10 Dec 2026). The chips come from
chip photos published by [polynominal.com](https://www.polynominal.com/novation-a-station/index.html); the addresses from the OS code.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **Hitachi H8/300H**: the reset routine sets a 32-bit stack pointer (a 300H-only instruction). Reported as the **HD6413003F (H8/3003, ROM-less)** | code (family); reported (part) |
| H2 | Sound | a **Motorola DSP56362** | reported |
| H3 | OS storage | flash (Novation's FAQ). Written in **256-byte pages** after the JEDEC unlock `AA→5555, 55→2AAA, A0→5555`, each page loaded in one burst with interrupts off and polled on its last byte: the Atmel AT29C0x0 page-write scheme. The part isn't identified | reported; code (the scheme); inferred (the family) |
| H4 | Voices | 8; 3 oscillators + noise; 12/24 dB low-pass filter; effects; 12-band vocoder; arpeggiator | documented |
| H5 | Audio | stereo line outputs, a mono input (Lo/Hi sensitivity, trim −10 to +20 dB), headphones | documented |
| H6 | Power | 9 V DC, 600 mA | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | H8/3003 | host CPU | on-chip RAM 0xFFFD10–0xFFFF0F | reported (part); code (RAM) |
| C2 | H8 SCI0 | MIDI in and out | receive interrupt at 0xE7E, transmit interrupt at 0xF6C (transmit data register 0xFFFFB3) | code |
| C3 | DSP56362 | sound engine | on the CPU's bus at `0x800000`, through the DSP56300 host interface. At power-on the CPU sends it its whole program from the OS image (0x7952–0x9655, 2,474 words to P:0), then a 512-word exponential table (0x9656) to DSP address 0x8200 | reported (the part); code |

## Memory map

### The image

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | 0x0000 | vector table: reset → 0x142, every other vector → 0x140 (a bare interrupt return) | code |
| A2 | 0x0100 | image descriptor (holds the length 0xA800) | code |
| A3 | 0x0110 | the name "NOVATION A STATION" | code |
| A4 | 0x0130 | the SysEx header template `00 20 29 01 40 7F 00 00 11 02 00 00` | code |
| A5 | 0x0142– | code, then tables to 0xA800 (CC/NRPN map at 0xA4AE; parser tables at 0x9C9A and 0x9CC4) | code |
| A6 | 0xA800 up | RAM variables | code |
| A7 | 0xFFFD10–0xFFFF0F | on-chip RAM; the boot clears it from 0xFFFD10 and puts the stack top at 0xFFFF10; the MIDI ring at 0xFFFD3E | code |

Each entry of the CC/NRPN map at 0xA4AE is a byte offset: 0–127 is a program byte of the current sound (which
the code reaches at 0xA280), 0xA6 and up a global byte (offset − 0xA6) [code].

### Running

The addresses the code uses once booted. Which chip-select drives which device is inferred: there is no schematic.

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | 0x000000–0x00A7FF | the running OS, **in RAM** (copied from flash at boot: [boot-and-firmware.md](boot-and-firmware.md), B4–B5) | code; inferred (the remapping) |
| M2 | 0xA280 | the current sound (128 program bytes) | code |
| M3 | 0xA326 | the **globals** (20 bytes; 0xA280 + 0xA6, as the CC/NRPN map has it) | code |
| M4 | 0x200000–0x20FFFF | flash: the **factory OS image**, never written by the OS | code |
| M5 | 0x210000–0x21FCFF | flash: the **updated OS image** | code |
| M6 | 0x21FF00 | flash, one 256-byte page: the **stored globals** | code |
| M7 | 0x21FE00 | flash, one page: a globals page written at every start from RAM before the stored globals are loaded (so very probably the defaults); "reset globals" (0x4440) copies it over 0x21FF00 | code; inferred (defaults) |
| M8 | 0x21FC00 | flash, one page, used by the MIDI code (0x1F40); not traced | code |
| M9 | 0x220000 | flash: **factory sound banks**, 100 programs × 128 bytes (0x3200) per bank; 0x43E4 copies a factory bank into a user bank | code |
| M10 | 0x226400 | flash: the **four user banks** (programs 100–499), 128 bytes per program | code |
| M11 | 0x239000 | flash: demo data (read when the demo starts) | code |
| M12 | 0x400000– | RAM: the boot's copy of the OS; an incoming OS is received at 0x410000 | code |
| M13 | 0x800000– | a few accesses, not traced | code |
| M14 | 0xFFFFD3 | port: front-panel keys at power-on (bit 3 MODE SELECT, bit 4 DEMO) | code; inferred (which keys) |

### MIDI input path

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Interrupt | SCI0 receive (0xE7E) puts bytes into a 256-byte ring at 0xFFFD3E; **clock (F8) is handled in the interrupt itself** (0x1D9A) | code |
| R2 | Parser | the main loop (0x1FAE) feeds a table-driven parser (0x225E): one 6-byte entry per status (handler, data bytes, flags) at 0x9C9A (8x–Ex) and 0x9CC4 (F0–FF) | code |

### MIDI output path

| ID | Step | Detail | Tag |
|---|---|---|---|
| O1 | Queue | a 256-byte ring at 0xAB50 (write index 0xAB4C, read index 0xAB4E); the put routine (0xF28) waits while the ring is full | code |
| O2 | Interrupt | the SCI0 transmit interrupt (0xF6C) sends the next byte, or a waiting clock byte (F8, flagged at 0xFFFE73 by 0xF10) ahead of the queue; it switches itself off when the ring is empty | code |
| O3 | Senders | panel edits 0x4A54 (through 0x204A), program change 0x2076, arp notes 0x1FF2 / 0x1FDC, clock 0x1CD6, SysEx dumps 0x2B1A–0x2C3E, the factory-OS sender 0x10DC–0x125A. No other code writes the queue | code |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | OS 2.1.02, decoded, disassembled and decompiled | every address |
| Z2 | [polynominal.com's A-Station chip photos](https://www.polynominal.com/novation-a-station/index.html) | CPU and DSP parts |
| Z3 | Novation, A-Station User Guide, specifications | H4–H6 |

Details in [sources.md](sources.md).


# A-Station: boot and firmware

Read from OS 2.1.02's code unless tagged otherwise. **None of the undocumented behaviour here has been tried on a
unit.** Addresses are for OS 2.1.02.

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | the manual covers OS 1.1; **2.1.02** (2005) is the last. The unit examined was on 1.0.06 | documented; measured |
| F2 | Distribution | Novation's legacy download `a-station-os2.zip`: the OS as `astat2102.syx`, upgrade notes, an updater app | documented |
| F3 | Where the OS lives | **two images in flash**: the **factory OS** at `0x200000` and the **updated OS** at `0x210000` (see [hardware.md](hardware.md), memory map). The OS **runs from RAM**: the boot copies one of the two there | code |
| F4 | Image | 96 × 448 = **43,008 bytes (0xA800)** of H8/300H code, linked to run at address 0, big-endian. An image may be at most 0xFD00 bytes (the loader refuses more) | code |
| F5 | Descriptor at 0x100 | `jmp 0x1AE` (the image's entry), the length (`0xA800`), the block count (96); the name `NOVATION A STATION` at 0x110; the SysEx header template at 0x130; a 16-bit version word at 0x138 (`11 02`) | code |
| F6 | Sum | an image is checked by the **32-bit total of its big-endian 16-bit words**; the boot keeps that total in the long after the image | code |

### The update file

Every message is `F0 00 20 29 01 40 7F <type> 00 <version hi> <version lo> <14-bit 0> ... F7`. 14-bit values are
two 7-bit bytes, low first; 32-bit values are five bytes (14 + 14 + 4 bits). The OS's own receiver and sender agree
on this layout, and every block of `astat2102.syx` passes every check below [code; checked against the file].

| ID | Type | Body after the common header | Tag |
|---|---|---|---|
| U1 | `7F` start | block count (96), image length (`0xA800`), 10 zeros | code |
| U2 | `7E` data | block number, 32 (groups), **32 groups of eight 14-bit pieces**, the **block's sum**, 5 zeros | code |
| U3 | `7D` end | the **sum of the whole image** (`0x1A6F0AAB` for 2.1.02), 10 zeros | code |

A group carries 7 image words as a 112-bit stream of 14-bit pieces, least significant first. Read byte by byte, that
is the same as a continuous LSB-first stream of 7-bit groups with each decoded 16-bit word stored low byte first
[code]. The receiver checks the version bytes and the block number on every message, each block's sum, and the
total at the end [code].

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Reset | vector 0 → 0x142: clear on-chip RAM, stack at 0xFFFF10, set up ports and display; every other vector points at a bare interrupt return (0x140) | code |
| B2 | Power-on keys | read 1 ms after start (0x12F8): see the next table | code |
| B3 | Choose an image | the update at `0x210000` is used if its name matches, its **version word is no lower** than the factory image's, and its **sum matches**; otherwise the factory image, and the display shows **`FA` `OS`** for about half a second | code |
| B4 | Copy to RAM | the chosen image is copied to `0x400000` with its sum | code |
| B5 | Switch to RAM | a 12-byte stub copied into on-chip RAM clears a port bit (0xFFFFCF) and writes 0xFA to 0xFFFFED, then jumps to 0x100. After it, the RAM copy runs at address 0 and flash is reached at `0x200000` | code (the stub); inferred (the remapping) |
| B6 | Run | 0x100 → 0x1AE: a normal start returns into the copy's initialisation (0x230) and main loop (0x3332); an update or a restore runs the flash writer instead | code |

### Power-on keys

Read from port 0xFFFFD3 bits 0–4; bit 3 low is MODE SELECT and bit 4 low is DEMO (the two keys the documented
update uses) [code; inferred from the documented procedure]. Key 3 for the OS version is read later, from the key
matrix (code 0x17D2; see [menu-map.md](menu-map.md)).

| ID | Hold at power-on | Then | Display | Result | Tag |
|---|---|---|---|---|---|
| K1 | MODE SELECT | release, press DEMO | `nu` `OS`, then `SE` `nd` | receive an OS over MIDI (U1–U3) into RAM, check it, write it to `0x210000`; `tn` `oF` when done | documented; code |
| K2 | **DEMO** | add MODE SELECT (both held), release both, press MODE SELECT | `FA` `OS`, then `SU` `RE` | **restore the factory OS**: the image at `0x200000` is copied over `0x210000`; `tn` `oF` when done | **code (undocumented)** |

Any other key at either step of K1 or K2 just starts normally [code].

**K2 replaces whatever OS is installed with the one the unit was made with**, which may be older than 2.1.02 and
may read stored sounds and settings differently. It matters mainly as a recovery path: the factory image can't be
overwritten (F7 below), and B3 falls back to it by itself when an update fails its sum [code].

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U4 | Procedure | K1, then send the `.syx` over MIDI IN | documented |
| U5 | In practice | 1.0.06 → 2.1.02 worked sent as 98 messages with **250 ms gaps** from a computer through a MIDI interface; the display ended on "Tn oF"; the stored settings (channels, clock source) survived | measured 5 Dec 2026 |
| U6 | What changes | 2.1.02 answers dump requests (1.0.06 didn't), adds clock sources `A`, `IS`, `ES` and changes how the clock source is coded | measured; documented |
| U7 | Where the loader is | **in the OS image itself**: the boot code (0x142–0x3DE), the receiver (0x12F8–0x143E) and the flash writer (0xFDC, 0x1440) | code |
| U8 | What it writes | the received image, page by page, to `0x210000`; pages that already hold the same bytes are skipped. A bad block or sum stops on an error screen without writing | code |
| F7 | **Factory image protected** | the flash writer skips every page in `0x200000`–`0x20FFFF`, so neither an update nor anything else in the OS can overwrite the factory image | code |
| U9 | Sending an OS out | the OS can send the factory image as an update file in the U1–U3 format, from a panel combination: [midi-undocumented.md](midi-undocumented.md), X6 | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which OS the factory image of a given unit holds (U9 would say, on the unit) |


# A-Station: file and filesystem formats

What the A-Station keeps in its flash, read from OS 2.1.02. It has no filesystem and no removable media:
everything lives at fixed flash addresses. The firmware image format and the update file are in
[boot-and-firmware.md](boot-and-firmware.md); the full flash and RAM map is in [hardware.md](hardware.md); how a
sound or the globals travel over MIDI is in [midi-documented.md](midi-documented.md) and
[midi-undocumented.md](midi-undocumented.md). Below is the stored data.

## Storage

| ID | Flash region | Holds | Tag |
|---|---|---|---|
| M1 | 0x200000 / 0x210000 | the factory and the updated OS images (firmware, not user data) | code |
| M2 | 0x21FF00 (one 256-byte page) | the **stored globals**; a defaults page sits at 0x21FE00 | code |
| M3 | 0x220000 | the **factory sound banks**: 100 programs × 128 bytes (0x3200) per bank | code |
| M4 | 0x226400 | the **four user banks** (programs 100–499), 128 bytes per program | code |

The addresses are the memory-map rows M6–M10 in [hardware.md](hardware.md).

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| C1 | a **program** (one sound) | 128 bytes; each byte is one parameter. The map from CC/NRPN to byte offset is at 0xA4AE: offsets 0–127 are the program's bytes (see [hardware.md](hardware.md) and the NRPN edits in [midi-undocumented.md](midi-undocumented.md)) | code |
| C2 | a **bank** | 100 consecutive programs, 128 bytes each (0x3200) | code |
| C3 | the **globals** | one 256-byte flash page; the globals dump reads the stored values, not the live ones ([midi-undocumented.md](midi-undocumented.md)) | code |

There is no on-media file format and no filesystem: a sound travels only as the parameter bytes its CC/NRPN
messages set, and a bank or the globals as the SysEx dump.


# Novation A-Station: menu map

How to get to every page and mode of an A-Station running **OS 2.1.02**. Page names, page order, the values shown
and what every key does in every mode were read from the firmware, and compared with the user guide (written for
OS 1.1) and the OS 2.1.02 notes. The map is complete for the running OS and the two power-on procedures. Almost
nothing of it has been tried on a unit; the few rows that have are tagged measured.

**The FUNCTION switch decides what the keypad is**: at NORMAL it selects programs, at SHIFT it opens ten menus, 84
pages in all. MODE SELECT steps through the five modes. The format is explained in
[the template](../TEMPLATE/menu-map.md); `python3 menumap.py route a-station STATE` prints a route.

## Panel

The display has two seven-segment characters, each with a dot. Beside it, from the top, are five mode LEDs: PROGRAM,
MIDI RX CH, MIDI TX CH, UTILITY, SAVE. Nothing on the panel can be pressed over MIDI; "Remote" is what does the same
job.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | FUNCTION | a slide switch, NORMAL or SHIFT. Its LED shows SHIFT, **but in Save and Utility it shows that memory protect is off** | none; it is not sent either | documented; code (0x38BC, 0x392E) |
| C2 | MODE SELECT | (marked MODE and SELECT) next mode: Program, Save, Utility, MIDI TX CH, MIDI RX CH, Program. There is no step back | none | documented; code |
| C3 | KEY 0 to KEY 9 | digits; with SHIFT the menus printed under the keys; in Utility the dumps and two menus | none | documented |
| C4 | `+`, `-` | next or previous program. Save: write, compare. Utility: memory protect off, on; confirm a restore | none | documented |
| C5 | DEMO | (marked AUDITION and DEMO) plays a note. In a menu: **previous page**. In Utility: the demo | a note | documented |
| C6 | PORTA/DATA | portamento; on a menu page or a channel mode, the value | CC 5; or the page's message | documented; code |
| C7 | VOLUME | output volume; with SHIFT the program's level | CC 7; CC 119 | documented; code |
| C8 | FREQUENCY, RESONANCE | with SHIFT: filter overdrive, resonance normalise | CC 105, 106; CC 104, 103 | documented; code |
| C9 | PULSE WIDTH | width, or LFO 2 or (with SHIFT) mod envelope depth when PWM SOURCE is at LFO 2 | CC 45; CC 46, 47 for osc 1 | documented; code |
| C10 | WAVEFORM | with SHIFT: sine and triangle instead of saw and square | in CC 70 | documented; code |
| C11 | OSC SELECT, LFO SELECT, mixer SOURCE, PWM SOURCE | which oscillator, LFO, source and PWM depth the shared knobs edit. They don't change the sound or the display | sent as NRPN 26, all four in one value; receiving it doesn't move them | documented; code (0x4906, 0x4484) |
| C12 | The other knobs and switches | edit the sound directly; they have no second function | their CC, see [midi-documented.md](midi-documented.md), N5 | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> menu: FUNCTION to SHIFT
    menu --> program: FUNCTION to NORMAL
    program --> save: MODE SELECT
    menu --> save: MODE SELECT
    save --> program: + writes
    save --> utility: MODE SELECT
    utility --> tx_channel: MODE SELECT
    tx_channel --> rx_channel: MODE SELECT
    rx_channel --> program: MODE SELECT
    utility --> global: KEY 0
    utility --> restore: KEY 9
    utility --> demo: DEMO
    demo --> utility: DEMO
    global --> utility: KEY 5
    restore --> confirm: +
    confirm --> confirm_2: + (banks)
    confirm --> program: + overwrites
    confirm_2 --> program: + overwrites
    off --> os_update: hold MODE SELECT
    off --> os_restore: hold DEMO
```

`menu` stands for ten groups, one per key; a key of one opens another directly. MODE SELECT also leaves `global`,
`restore` and `confirm` for `tx-channel`.

## States

"You see": on a menu page the **name and the value take turns**, about half a second each (`↔`); the name comes first,
and the value stays while you turn PORTA/DATA. Letters are given in the shape the segments make: an `i` is a single
short bar, `S` looks like `5` and `g` like `9`. **A dot after a number means add 100, or a minus sign if the page can
go negative**: `27.` is 127 on a 0–127 page and −27 on a ± page; −1 to −9 have a real minus. Two dots mean add 200
[documented; code].

"Set by MIDI" is the message the page sends and obeys. "in CC 65" means it shares that message with other settings;
see N6 for how to set one alone.

| ID | State | You see | Path | Set here | Set by MIDI | Tag |
|---|---|---|---|---|---|---|
| S1 | `program` | the last two digits of the program number; only the PROGRAM LED is lit, and it goes dark once, twice, three or four times a cycle for bank 1–4; FUNCTION LED off; left dot = edited | (home) | the program (three digits, 100–499, or `+`/`-`) | CC 32 (1–4), then program change | documented; code |
| S2 | `menu.vel-trig-sync.vel-amp` | `uA` ↔ `64.` to `63` | FUNCTION=SHIFT | velocity to amp envelope level | CC 112 | documented; code |
| S3 | `menu.vel-trig-sync.vel-mod` | `uE` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 0 to page | velocity to mod envelope level | CC 118 | documented; code |
| S4 | `menu.vel-trig-sync.vel-fm` | `uF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 0 to page | velocity to FM envelope level | NRPN 2 | documented; code |
| S5 | `menu.vel-trig-sync.voice-mode` | `nn` ↔ `nA` `Ag` `P1` `P2` | FUNCTION=SHIFT, KEY 0 to page | voice mode: mono, mono with autoglide, poly 1, poly 2 | in CC 67 | documented; code |
| S6 | `menu.vel-trig-sync.porta-type` | `Pt` ↔ `E` `L` | FUNCTION=SHIFT, KEY 0 to page | portamento curve: exponential or linear | in CC 70 | documented; code |
| S7 | `menu.vel-trig-sync.env-trig` | `Et` ↔ `nE` `AE` `FE` `bE` | FUNCTION=SHIFT, KEY 0 to page | which envelopes restart on legato notes (mono modes): none, amp, mod + FM, all | in CC 65 | documented; code |
| S8 | `menu.vel-trig-sync.ext-trig` | `EE` ↔ `oF` `tr` `Fd` `td` | FUNCTION=SHIFT, KEY 0 to page | what the audio input does: nothing, triggers the envelopes, goes straight to the effects; `td` = both (the menu pages of the manual leave `td` out; its packed-parameter table has the two as separate bits) | in NRPN 23 | documented; code |
| S9 | `menu.vel-trig-sync.lfo-delay-trig` | `Ld` ↔ `nL` `1L` `2L` `bL` | FUNCTION=SHIFT, KEY 0 to page | which LFO delays restart on legato notes: none, 1, 2, both | in CC 78 | documented; code |
| S10 | `menu.vel-trig-sync.lfo1-lock` | `L1` ↔ `--` `k-` `ko` `-L` `kL` `k0` | FUNCTION=SHIFT, KEY 0 to page | LFO 1 key sync (`k-`), with offset (`ko`), lock of all voices (`-L`, `kL`, `k0`) | in CC 79 | documented; code |
| S11 | `menu.vel-trig-sync.lfo2-lock` | `L2` ↔ the same six | FUNCTION=SHIFT, KEY 0 to page | the same for LFO 2 | in CC 79 | documented; code |
| S12 | `menu.vel-trig-sync.lfo1-sync` | `y1` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 0 to page | LFO 1 clock sync | CC 81 | documented; code |
| S13 | `menu.vel-trig-sync.lfo2-sync` | `y2` ↔ the same | FUNCTION=SHIFT, KEY 0 to page | LFO 2 clock sync | CC 84 | documented; code |
| S14 | `menu.delay.level` | `dL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1 | delay level | CC 92 | documented; code |
| S15 | `menu.delay.time` | `dt` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay time | CC 19 | documented; code |
| S16 | `menu.delay.feedback` | `dF` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay feedback (the manual's table: 64.–63) | CC 21 | documented; code |
| S17 | `menu.delay.sync` | `dy` ↔ `oF`, then `3t` to `2b` (2 bars) | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay clock sync | CC 20 | documented; code |
| S18 | `menu.delay.width` | `dS` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | stereo width | CC 22 | documented; code |
| S19 | `menu.delay.ratio` | `dr` ↔ `11` (1:1) to `01` (0:1) | FUNCTION=SHIFT, KEY 1, KEY 1 to page | left to right time ratio, 13 choices | CC 23 | documented; code |
| S20 | `menu.delay.wheel` | `du` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | mod wheel to delay level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 18 | documented; code |
| S21 | `menu.reverb.level` | `rL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 2 | reverb level | CC 91 | documented; code |
| S22 | `menu.reverb.type` | `rt` ↔ `Ec` `Sr` `Sh` `Lr` `Lh` `gh` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | echo chamber, small room, small hall, large room, large hall, grand hall | in NRPN 21 | documented; code |
| S23 | `menu.reverb.decay` | `rd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | decay time | CC 25 | documented; code |
| S24 | `menu.reverb.wheel` | `ru` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | mod wheel to reverb level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 24 | documented; code |
| S25 | `menu.chorus.level` | `cL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3 | chorus or phaser level | CC 93 | documented; code |
| S26 | `menu.chorus.type` | `ct` ↔ `ch` `Ph` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | chorus or phaser | in NRPN 21 | documented; code |
| S27 | `menu.chorus.rate` | `cr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | LFO rate | CC 27 | documented; code |
| S28 | `menu.chorus.sync` | `cy` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 3, KEY 3 to page | LFO clock sync | CC 28 | documented; code |
| S29 | `menu.chorus.depth` | `cd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod depth | CC 30 | documented; code |
| S30 | `menu.chorus.centre` | `cc` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod centre | CC 31 | documented; code |
| S31 | `menu.chorus.feedback` | `cF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | feedback | CC 29 | documented; code |
| S32 | `menu.chorus.lfo-start` | `ck` ↔ `oF` `Lt` `ct` `rt` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | where the LFO starts after a sync event: off, left, centre, right | in NRPN 22 | documented; code |
| S33 | `menu.chorus.wheel` | `cu` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod wheel to chorus level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 26 | documented; code |
| S34 | `menu.distort-pan-eq.dist-level` | `dd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4 | distortion drive | CC 90 | documented; code |
| S35 | `menu.distort-pan-eq.dist-comp` | `dc` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | distortion compensation | CC 17 | documented; code |
| S36 | `menu.distort-pan-eq.dist-wheel` | `du` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | mod wheel to distortion (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 16 | documented; code |
| S37 | `menu.distort-pan-eq.pan-position` | `PP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | pan position | CC 10 | documented; code |
| S38 | `menu.distort-pan-eq.pan-depth` | `Pd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan depth | CC 94 | documented; code |
| S39 | `menu.distort-pan-eq.pan-rate` | `Pr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan rate | CC 12 | documented; code |
| S40 | `menu.distort-pan-eq.pan-sync` | `Py` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan clock sync | CC 13 | documented; code |
| S41 | `menu.distort-pan-eq.pan-start` | `Pk` ↔ `oF` `Lt` `ct` `rt` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | where the pan LFO starts after a sync event | in NRPN 22 | documented; code |
| S42 | `menu.distort-pan-eq.eq-amount` | `EA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | output EQ filter: low-pass, flat, high-pass | CC 33 | documented; code |
| S43 | `menu.distort-pan-eq.eq-freq` | `EF` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its frequency | CC 34 | documented; code |
| S44 | `menu.distort-pan-eq.eq-depth` | `Ed` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO depth | CC 37 | documented; code |
| S45 | `menu.distort-pan-eq.eq-rate` | `Er` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO rate | CC 35 | documented; code |
| S46 | `menu.distort-pan-eq.eq-sync` | `Ey` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO clock sync | CC 36 | documented; code |
| S47 | `menu.distort-pan-eq.eq-start` | `Ek` ↔ `oF` `LF` `cF` `hF` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | where its LFO starts after a sync event: off, low, centre, high (the manual prints Lo, CE, Hi) | in NRPN 22 | documented; code |
| S48 | `menu.vocoder.balance` | `ub` ↔ `oF`, `1` to `27.` | FUNCTION=SHIFT, KEY 5 | balance: off (the manual prints 0), vocoder (64), modulator only | CC 95 | documented; code |
| S49 | `menu.vocoder.sib-level` | `uL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | sibilance level | CC 15 | documented; code |
| S50 | `menu.vocoder.sib-type` | `ut` ↔ `hP` `no` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | sibilance from a high-pass or from noise | in NRPN 23 | documented; code |
| S51 | `menu.vocoder.width` | `uS` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | stereo width | CC 14 | documented; code |
| S52 | `menu.arpeggiator.condition` | `Ac` ↔ `oF` `on` `ok` `oL` `ob` | FUNCTION=SHIFT, KEY 6 | off; on; on + key sync; latched; latched + key sync | in CC 89 | documented; code |
| S53 | `menu.arpeggiator.rate` | `Ar` ↔ `64` to `91.` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | arp rate, which is also the internal tempo: 64–191 BPM | CC 9 | documented; code |
| S54 | `menu.arpeggiator.octaves` | `Ao` ↔ `1` to `4` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | range in octaves | in CC 89 | documented; code |
| S55 | `menu.arpeggiator.gate` | `Ag` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | gate time | CC 88 | documented; code |
| S56 | `menu.arpeggiator.pattern` | `AP` ↔ `uP` `dn` `Ud` `ud` `LP` `rd` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | up, down, up/down, up/down with the ends repeated, as played, random | CC 3 | documented; code |
| S57 | `menu.arpeggiator.sync` | `Ay` ↔ `3t` to `1b` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | step length: 32nd triplet to 1 bar. There is no `oF` in this OS; the manual's menu page has one, its CC list doesn't | CC 87 | documented; code |
| S58 | `menu.arpeggiator.destination` | `Ad` ↔ `1` `E` `1E` `EP` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | where the notes go: internal, MIDI OUT, both, MIDI OUT + the held notes inside | in CC 89 | documented; code |
| S59 | `menu.oscillators.unison` | `un` ↔ `oF`, `2` to `8` | FUNCTION=SHIFT, KEY 7 | voices per note | in CC 67 | documented; code |
| S60 | `menu.oscillators.detune` | `ud` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | unison detune | CC 68 | documented; code |
| S61 | `menu.oscillators.drift` | `dr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | oscillator drift | CC 69 | documented; code |
| S62 | `menu.oscillators.preglide` | `Pg` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | preglide, ±12 semitones | CC 8 | documented; code |
| S63 | `menu.oscillators.start-phase` | `oP` ↔ `oF`, `1` to `15` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | start phase: free, or 15 fixed ones (24° apart; the manual's menu page has 14, its parameter table 15) | in CC 65 | documented; code |
| S64 | `menu.oscillators.fm-level` | `FL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | osc 2 to 3 FM, fixed amount | NRPN 0 | documented; code |
| S65 | `menu.oscillators.fm-env` | `FE` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | osc 2 to 3 FM, envelope amount | NRPN 1 | documented; code |
| S66 | `menu.oscillators.fm-attack` | `FA` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | FM envelope attack | NRPN 3 | documented; code |
| S67 | `menu.oscillators.fm-decay` | `Fd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | FM envelope decay | NRPN 4 | documented; code |
| S68 | `menu.wheels.bend-osc1` | `b1` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8 | pitch bend range of osc 1, ±12 semitones | CC 42 | documented; code |
| S69 | `menu.wheels.bend-osc2` | `b2` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | the same for osc 2 | CC 50 | documented; code |
| S70 | `menu.wheels.bend-osc3` | `b3` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | the same for osc 3 | CC 58 | documented; code |
| S71 | `menu.wheels.pitch` | `PA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to pitch | NRPN 5 | documented; code |
| S72 | `menu.wheels.vibrato` | `PL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to LFO 1 on pitch | NRPN 8 | documented; code |
| S73 | `menu.wheels.filter` | `FA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to cutoff | NRPN 12 | documented; code |
| S74 | `menu.wheels.wah` | `FL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to LFO 2 on cutoff | NRPN 15 | documented; code |
| S75 | `menu.wheels.amp` | `AL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to level | NRPN 18 | documented; code |
| S76 | `menu.touch-breath.touch-pitch` | `AP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9 | aftertouch to pitch | NRPN 6 | documented; code |
| S77 | `menu.touch-breath.touch-vibrato` | `AL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to LFO 1 on pitch | NRPN 9 | documented; code |
| S78 | `menu.touch-breath.touch-filter` | `AF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to cutoff | NRPN 13 | documented; code |
| S79 | `menu.touch-breath.touch-wah` | `An` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to LFO 2 on cutoff | NRPN 16 | documented; code |
| S80 | `menu.touch-breath.touch-amp` | `AA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to level | NRPN 19 | documented; code |
| S81 | `menu.touch-breath.breath-pitch` | `bP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to pitch | NRPN 7 | documented; code |
| S82 | `menu.touch-breath.breath-vibrato` | `bL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to LFO 1 on pitch | NRPN 10 | documented; code |
| S83 | `menu.touch-breath.breath-filter` | `bF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to cutoff | NRPN 14 | documented; code |
| S84 | `menu.touch-breath.breath-wah` | `bn` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to LFO 2 on cutoff | NRPN 17 | documented; code |
| S85 | `menu.touch-breath.breath-amp` | `bA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to level | NRPN 20 | documented; code |
| S86 | `save` | the program number (the destination); SAVE LED lit as well as PROGRAM; FUNCTION LED lit = memory unprotected | MODE SELECT | the destination, three digits; `+` writes, `-` compares | none | documented; code |
| S87 | `utility` | the program number; UTILITY LED lit as well as PROGRAM; FUNCTION LED lit = memory unprotected | MODE SELECT, MODE SELECT | `+` memory protect off, `-` on; keys 1–4, 6, 7 and 8 send dumps | none | documented; code |
| S88 | `global.tuning` | `tu` ↔ `64.` to `63` | MODE SELECT, MODE SELECT, KEY 0 | master tuning in cents (the manual says ±50) | NRPN 40 | documented; code; measured 14 Dec 2026 |
| S89 | `global.local` | `Lo` ↔ `oF` `on` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | Local Control | CC 122 | documented; code |
| S90 | `global.clock-source` | `cS` ↔ `A` `1` `E` `1S` `ES` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | auto, internal, external; `1S` and `ES` also send clock. Seen on a unit 10 Dec 2026 | NRPN 38 | documented; code; measured 10 Dec 2026 |
| S91 | `global.clock-inspector` | `ci`: the name shows for an instant only, then the source (`1` internal, `E` external, `F` external but the clock has stopped) alternates with the tempo; one dot = +100, two dots = +200. The manual says it shows `--` when no clock arrives; the code never does | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | nothing: it shows the tempo | none | documented; code (what it shows) |
| S92 | `global.clock-sync-type` | `St` ↔ `nk` `Pc` `SS` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | what restarts the chorus, pan and EQ LFOs: first note after all keys are up (in the manual's parameter lists, not on its menu page), first note after a program change, MIDI Start | NRPN 45 | documented; code |
| S93 | `global.pot-persistence` | `PP` ↔ `0` to `27.` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | how long a knob value stays on the display: about 8 ms a step plus 0.2 s; `0` = never | NRPN 46 | documented; code |
| S94 | `global.velocity-curve` | `uc` ↔ `St` `hd` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | soft or hard | NRPN 41 | documented; code |
| S95 | `global.menu-initial` | `id` ↔ `oF` `on` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | what a menu key opens: the first page (`oF`) or the page last used (`on`) | NRPN 47 | documented; code |
| S96 | `global.input-sensitivity` | `iS` ↔ `Lo` `hi` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | audio input gain; **the mode LEDs become its level meter** | NRPN 42 | documented; code |
| S97 | `global.input-trim` | `it` ↔ `10.` to `20` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | input trim in dB; **the mode LEDs become its level meter** | NRPN 43 | documented; code |
| S98 | `global.input-trigger` | `iL` ↔ `0` to `127` (over 99 the hundreds are not marked) | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | input level that triggers the envelopes | NRPN 44 | documented; code |
| S99 | `restore.one-program` | `1P`, steady | MODE SELECT, MODE SELECT, KEY 9 | nothing yet. Would overwrite the selected program, from the factory program with the same last two digits (banks 3 and 4 use factory banks 1 and 2) | none | documented; code |
| S100 | `restore.bank-1` | `b1`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite the whole bank of the selected program, from factory bank 1 | none | documented; code |
| S101 | `restore.bank-2` | `b2`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite the whole bank of the selected program, from factory bank 2 | none | documented; code |
| S102 | `restore.globals` | `gL`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite all global settings, to their defaults | none | code (undocumented) |
| S103 | `confirm.one-program` | `1P` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, + | `+` does it | none | documented; code |
| S104 | `confirm.bank-1` | `b1` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` asks once more | none | documented; code |
| S105 | `confirm.bank-2` | `b2` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` asks once more | none | documented; code |
| S106 | `confirm.globals` | `gL` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` does it | none | code (undocumented) |
| S107 | `confirm-2.bank-1` | `b1` alternating with both dots | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, +, + | `+` overwrites the bank | none | documented; code |
| S108 | `confirm-2.bank-2` | `b2` alternating with both dots | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, +, + | `+` overwrites the bank | none | documented; code |
| S109 | `demo` | the program number, presumably following the factory programs the demo picks; the demo plays; UTILITY LED lit | MODE SELECT, MODE SELECT, DEMO | VOLUME; nothing else works | none | documented; code; inferred (the number) |
| S110 | `tx-channel` | the channel, `1` to `16`; MIDI TX CH LED lit as well as PROGRAM | MODE SELECT x3 | MIDI transmit channel, with PORTA/DATA | NRPN 33 | documented; code |
| S111 | `rx-channel` | the channel, `1` to `16`; MIDI RX CH LED lit as well as PROGRAM | MODE SELECT x4 | MIDI receive channel, with PORTA/DATA | NRPN 32 | documented; code |
| S112 | `os-update.new-os` | `nu` ↔ `oS` | power-on: MODE SELECT | nothing yet | none | documented; code |
| S113 | `os-update.send` | `SE` ↔ `nd` | power-on: MODE SELECT, DEMO | waits for an OS file on MIDI IN | none | documented; code |
| S114 | `os-update.receiving` | a rising percentage of the blocks received, then of the pages written | power-on: MODE SELECT, DEMO, send the file | nothing | none | documented; code |
| S115 | `os-update.done` | `tn` ↔ `oF` | power-on: MODE SELECT, DEMO, send the file, wait | nothing: switch off and on | none | documented; code; measured 5 Dec 2026 |
| S116 | `os-update.block-error` | `PA` ↔ `Er` | power-on: MODE SELECT, DEMO, send the file, a bad block | nothing; the installed OS is untouched. Switch off | none | code |
| S117 | `os-update.sum-error` | `cS` ↔ `Er` | power-on: MODE SELECT, DEMO, send the file, a bad total | the same | none | code |
| S118 | `os-restore.factory-os` | `FA` ↔ `oS`, staying on while DEMO is held | power-on: DEMO | nothing yet | none | code (undocumented) |
| S119 | `os-restore.sure` | `Su` ↔ `rE` | power-on: DEMO, DEMO+MODE SELECT | nothing yet; MODE SELECT alone goes ahead | none | code (undocumented) |

## Moves

Paths and routes count from power-on. After that, **two things depend on history**: FUNCTION to SHIFT shows the page
last open, and the key of the menu that is already open steps to its next page. So read the name before relying on a
count.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `program` | the stored power-up program (H8; the manual says the last one selected). It first shows the OS version for 0.4 s (`2.1`). FUNCTION at NORMAL; at SHIFT it starts on the first page of KEY 0 | none | documented (the mode); code (0x17D2) |
| M2 | `off` | power-on: KEY 3 | `program` | also shows the last part of the version (`02.`); the code takes any of keys 1–4 | none | documented; code (0x17D2) |
| M3 | `program` | three digits | same | selects a program: 1–4 for the bank, then two more. The digits typed so far show; here, an unfinished number is dropped by `+`, `-` or FUNCTION; MODE SELECT carries it over into Save (H11) | CC 32, then program change | documented; code (0x409C) |
| M4 | `program`, `menu.*` | + | same | next program, 499 to 100; held 0.4 s: nine further, then ten more every 0.3 s | none | documented; code (0x3E78) |
| M5 | `program`, `menu.*` | - | same | the same downwards. On a menu page the number shows for 0.4 s, then the page comes back | none | documented; code (0x3E78) |
| M6 | `program`, `tx-channel`, `rx-channel` | DEMO | same | plays a note while held, six semitones higher each time | none | documented; code |
| M7 | `program` | FUNCTION=SHIFT | `menu.vel-trig-sync.vel-amp` | the first time after power-on; later **the page last open** | none | code (0x38BC) |
| M8 | `menu.*` | FUNCTION=NORMAL | `program` |  | none | documented; code (0x38BC) |
| M9 | `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 0 | `menu.vel-trig-sync.vel-amp` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M10 | `menu.vel-trig-sync.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 1 | `menu.delay.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M11 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 2 | `menu.reverb.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M12 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 3 | `menu.chorus.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M13 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 4 | `menu.distort-pan-eq.dist-level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M14 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 5 | `menu.vocoder.balance` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M15 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 6 | `menu.arpeggiator.condition` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M16 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 7 | `menu.oscillators.unison` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M17 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.touch-breath.*` | KEY 8 | `menu.wheels.bend-osc1` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M18 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*` | KEY 9 | `menu.touch-breath.touch-pitch` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M19 | `menu.vel-trig-sync.*` | KEY 0 | next, wraps |  | none | documented; code (0x3A84) |
| M20 | `menu.delay.*` | KEY 1 | next, wraps |  | none | documented; code (0x3A84) |
| M21 | `menu.reverb.*` | KEY 2 | next, wraps |  | none | documented; code (0x3A84) |
| M22 | `menu.chorus.*` | KEY 3 | next, wraps |  | none | documented; code (0x3A84) |
| M23 | `menu.distort-pan-eq.*` | KEY 4 | next, wraps |  | none | documented; code (0x3A84) |
| M24 | `menu.vocoder.*` | KEY 5 | next, wraps |  | none | documented; code (0x3A84) |
| M25 | `menu.arpeggiator.*` | KEY 6 | next, wraps |  | none | documented; code (0x3A84) |
| M26 | `menu.oscillators.*` | KEY 7 | next, wraps |  | none | documented; code (0x3A84) |
| M27 | `menu.wheels.*` | KEY 8 | next, wraps |  | none | documented; code (0x3A84) |
| M28 | `menu.touch-breath.*` | KEY 9 | next, wraps |  | none | documented; code (0x3A84) |
| M29 | `menu.*` | DEMO | prev, wraps | FUNCTION at SHIFT: the key steps back instead of playing a note | none | documented; code (0x3A5A) |
| M30 | `menu.*` | PORTA/DATA | same | sets the value of the page | none | documented; code (0x3B34) |
| M31 | `program`, `menu.*`, `save`, `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*`, `tx-channel`, `rx-channel` | any other knob | same | changes the sound and shows its value for about 0.7 s (page `PP`), then what was there before | none | documented; code (0x364C) |
| M32 | `program`, `menu.*` | MODE SELECT | `save` |  | none | documented; code (0x34F0) |
| M33 | `save` | MODE SELECT | `utility` | nothing is saved | none | documented; code (0x34F0) |
| M34 | `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*` | MODE SELECT | `tx-channel` | closes any menu, abandons a restore; stores the globals | none | documented; code (0x34F0, 0x4976) |
| M35 | `tx-channel` | MODE SELECT | `rx-channel` | stores the globals | none | documented; code (0x34F0, 0x4976) |
| M36 | `rx-channel` | MODE SELECT | `program` | stores the globals. FUNCTION at SHIFT: the menu page last open | none | documented; code (0x34F0, 0x4976) |
| M37 | `save` | three digits | same | sets the destination | none | documented; code |
| M38 | `save` | + | `program` | **overwrites the destination program**; let go of `-` first and finish the number (H11, H12). With FUNCTION at SHIFT you land on the menu page last open. Both dots flash (the right one alone if nothing had changed). Memory protected: the FUNCTION LED flashes for a second, nothing is stored, and the mode goes back to Program all the same | none | documented; code (0x423C, 0x4328: protected) |
| M39 | `save` | hold - | same | while held: the stored program at the **destination number**, so it also previews what would be overwritten | none | documented; code (0x3FDA: the destination) |
| M40 | `save` | DEMO | same | while held: plays a note with that stored program | none | code (0x4056) |
| M41 | `utility`, `global.*` | + | same | memory protect off (FUNCTION LED on). Works with the Global menu open too | none | documented; code (0x3EEA) |
| M42 | `utility`, `global.*` | - | same | memory protect on (FUNCTION LED off) | none | documented; code (0x3EEA) |
| M43 | `utility` | KEY 1–4, 6, 7 or 8 | same | sends a dump: a bank, all banks, the current sound, the globals. By the code the display counts programs (the manual: the bank number flashes); keys and knobs wait. KEY 5 does nothing | none | documented; code (0x2C72) |
| M44 | `utility` | DEMO | `demo` | only with no menu open. **Drops unsaved edits**: the program is loaded again afterwards | none | documented; code (0x4C10) |
| M45 | `demo` | DEMO | `utility` | or when the demo ends. MODE SELECT does nothing in the code, though the manual says it stops the demo too | none | documented; code (0x4C10) |
| M46 | `utility` | KEY 0 | `global.tuning` | with page `id` at `on`: the page last used. **If this menu was closed with M51 since Utility was entered: the page after that one** | none | documented; code (0x3F38) |
| M47 | `global.*` | KEY 0 | next, wraps |  | none | documented; code |
| M48 | `global.*`, `restore.*` | DEMO | prev, wraps |  | none | documented (backwards in menus); code (0x3A5A, 0x3F12) |
| M49 | `confirm.*` | DEMO | prev, wraps | **still armed**, now for the page it steps to | none | code (0x3A5A, 0x3F12) |
| M50 | `restore.*`, `confirm.*`, `confirm-2.*` | KEY 0 | `global.tuning` | with page `id` at `on`: the page last used | none | code (0x3F38) |
| M51 | `global.*`, `restore.*`, `confirm.*`, `confirm-2.*` | KEY 5 | `utility` | any of keys 1–8 closes the menu without sending anything; a second press sends. KEY 5 never sends. Closed from `ci`, the display keeps showing the tempo, and from `iS` or `it` the LEDs stay an input meter, until MODE SELECT or another page | none | code (0x3F20) |
| M52 | `utility`, `global.*` | KEY 9 | `restore.one-program` | with page `id` at `on`: the page last used. After closing with M51: as in M46 | none | documented; code (0x3F48) |
| M53 | `restore.*` | KEY 9 | next, wraps |  | none | documented; code (0x3F48) |
| M54 | `confirm.*`, `confirm-2.*` | KEY 9 | `restore.*` | the next page, no longer armed | none | code (0x3F48) |
| M55 | `restore.*` | + | `confirm.=` |  | none | documented; code (0x3F5E) |
| M56 | `confirm.bank-1`, `confirm.bank-2` | + | `confirm-2.=` |  | none | documented; code (0x3F72) |
| M57 | `confirm.one-program` | + | `program` | **overwrites the selected program** with the factory one, and loads it | none | documented; code (0x43AC) |
| M58 | `confirm.globals` | + | `program` | **resets every global setting**: both channels 1, memory protect on | none | code (0x4440, 0xA326) |
| M59 | `confirm-2.*` | + | `program` | **overwrites 100 programs**. The old sound stays in use until you select a program, and saving it would write the old sound back | none | documented; code (0x43E4) |
| M60 | `tx-channel` | KEY 4+KEY 6 | same | held together, KEY 5 up: sends the factory OS from MIDI OUT (X6 in [midi-undocumented.md](midi-undocumented.md)); only sends | none | code (0x3432) |
| M61 | `tx-channel`, `rx-channel` | PORTA/DATA | same | sets the channel. The number keys, `+` and `-` do nothing here | none | documented; code (0x35D0, 0xA240) |
| M62 | `save`, `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*`, `tx-channel`, `rx-channel` | FUNCTION=SHIFT | same | only changes the second functions of the knobs; also drops an unfinished number | none | code (0x3888) |
| M63 | `off` | power-on: MODE SELECT | `os-update.new-os` |  | none | documented; code (0x12F8) |
| M64 | `os-update.new-os` | DEMO | `os-update.send` | after releasing MODE SELECT; any other key starts the unit normally | none | documented; code (0x1372) |
| M65 | `os-update.send` | send the file | `os-update.receiving` | Novation's `.syx` | the update file | documented; code |
| M66 | `os-update.receiving` | wait | `os-update.done` | every check passed, and the OS is written | none | documented; code (0x1440) |
| M67 | `os-update.receiving` | a bad block | `os-update.block-error` | it stops there; nothing has been written | none | code (0x1794) |
| M68 | `os-update.receiving` | a bad total | `os-update.sum-error` | the same | none | code (0x17A6) |
| M69 | `off` | power-on: DEMO | `os-restore.factory-os` |  | none | code (0x12F8) |
| M70 | `os-restore.factory-os` | DEMO+MODE SELECT | `os-restore.sure` | DEMO still held; letting go of it starts the unit normally | none | code (0x133A) |
| M71 | `os-restore.sure` | MODE SELECT | `os-update.done` | after releasing both: **writes the factory OS over the installed one**; any other key starts the unit normally | none | code (0x1358) |
| M72 | `os-update.*`, `os-restore.*` | switch off | `off` | not while a percentage is counting after the file has arrived: the OS is being written then | none | documented (the end); code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Select a program | `program` | three digits: bank 1–4, then 00–99 | documented |
| T2 | Edit an effect, the arpeggiator or a wheel depth | its `menu` page | PORTA/DATA; then FUNCTION=NORMAL | documented |
| T3 | Keep an edited sound | `utility` | `+` (the FUNCTION LED comes on), MODE SELECT x4 to `save`, all three digits of the destination, hold `-` to hear what is there now, **let go of `-`**, `+` | documented; code (what `-` plays) |
| T4 | Set the MIDI channels | `rx-channel`, `tx-channel` | PORTA/DATA, **then MODE SELECT**, which stores it | documented; code |
| T5 | Follow an external clock | `global.clock-source` | `A` or `E`; `global.clock-inspector` shows whether a clock arrives | documented; code |
| T6 | Back up the sounds | `utility` | record MIDI OUT, then KEY 6 for all banks, KEY 8 for the globals. The OS notes say KEY 7 for all banks; the code agrees with the manual | documented; code |
| T7 | Receive a bank | `utility` | `+` for memory protect off; go to `program` and select any program of the bank to overwrite; send a single-bank dump. A dump made with KEY 6 (all banks) goes back over banks 1–4 whatever is selected | documented; code |
| T8 | Set the audio input level | `global.input-trim` | with sound coming in, turn until all LEDs but PROGRAM light often | documented |
| T9 | Get one factory sound back | `restore.one-program` | select the program first; memory protect must be off | documented; code (the protection) |
| T10 | Read the OS version | `off` | hold KEY 3 while switching on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M38 | overwrites the destination program, with no second question, once memory protect is off | documented; code |
| H2 | M57, M58, M59 | the last `+` of a restore: overwrites one program, all global settings, or 100 programs. With memory protect on nothing is written, but the program or the stored globals are still loaded again, so unsaved changes go | documented; code |
| H3 | M49, and DEMO at the second confirmation | steps to another page but leaves the confirmation armed, so the next `+` acts on the page now shown. At the second one the source is then wrong: from `b1`, `1P` copies whatever lies outside the sound memory over the whole bank, `gL` copies your bank 1 over it, and from `b2` you get `b1`. Memory protect blocks it. **Use KEY 9 or MODE SELECT, never DEMO** | code (0x3F8A, 0x43E4); inferred (what `1P` copies) |
| H4 | `os-update.*`, `os-restore.*`, M71 | replace the installed OS. The restore puts back the OS the unit was made with, which may be older and store things differently ([boot-and-firmware.md](boot-and-firmware.md), K1 and K2) | documented (update); code |
| H5 | Anything that loads a program | unsaved edits go without a question: a digit entry, `+` and `-`, a program change over MIDI, **and the demo** | code (0x41D8, 0x4D00) |
| H6 | Save mode, while MIDI is arriving | a program change received there loads a program **and changes the destination** | code (0x4196) |
| H7 | Utility and its Global menu | `+` and `-` switch memory protect even when a menu page is showing; that is where a stray press unprotects the memory | code (0x3EEA) |
| H8 | Leaving Utility, MIDI TX CH or MIDI RX CH | stores all the globals at once, whatever memory protect says. With protect off, the selected program also becomes the one that loads at power-on | documented (channels); code (0x4976) |
| H9 | Local Control off | panel edits are sent but not heard, and on most pages the value shown doesn't move either. A program chosen on the panel is sent but not loaded | code (0x4A98) |
| H10 | The demo | reads no MIDI while it plays | code (0x4C78) |
| H11 | The + key in Save with one or two digits typed | writes to the **previous** destination, not to the number on the display. Digits typed in Program and left unfinished carry over into Save. Type all three | code (0x423C) |
| H12 | The + key in Save while - is still held | writes the stored program over itself, and your edit is lost: the preview and the save share one buffer | code (0x3FDA, 0x423C); inferred (that both keys register) |
| H13 | Sounds and globals arriving over MIDI | with memory protect off, program, bank and globals dumps overwrite the memory **without asking**; a received current sound replaces the one being edited | documented; code |
| H14 | A sequence of moving segments instead of the display | a panel switch stands between two positions, and the keys are ignored. Push the switches fully over | documented; code |

## Remote navigation

**No.** No message presses a key, opens a page or moves the FUNCTION switch, and none reads the display, the mode or the
page [code: the whole receive map and every SysEx type, see [midi-undocumented.md](midi-undocumented.md), M1–M5 and S3].
**It is hardly needed**: all 84 menu pages and all of the Global menu but the clock inspector can be set by message.
Only saving to a chosen place (a program dump does it), memory protect, restores and the demo need hands.

| ID | Rule | Tag |
|---|---|---|
| N1 | **Set a page without opening it**: send its message from "Set by MIDI". Ranges and the byte behind each are in [midi-undocumented.md](midi-undocumented.md) ("One map for every CC and NRPN") and the manual's lists. If the page is open, its value changes on the display | code (0x4B24, 0x4B62); measured 10 Dec 2026 (68 CCs) |
| N2 | **Read values back** with a dump request for the current sound or the globals ([midi-documented.md](midi-documented.md), D1). The globals come from the stored copy, so a change made by NRPN shows only after the mode is left by hand | measured 5 Dec 2026 (the requests); code |
| N3 | **Watch where a person is**: turning PORTA/DATA on a page sends that page's message. Moving OSC SELECT, SOURCE, PWM SOURCE or LFO SELECT sends NRPN 26: bits 0–1 the oscillator, 2–3 the source, 4–5 the PWM source, 6 the LFO, each from 0; the same byte is in a dump of the current sound | code (0x4906, 0x4A54) |
| N4 | **Make the menu keys predictable**: NRPN 47 = 0 sets the `id` page to `oF`, so that the key of another menu always opens its first page. On channel 1: `B0 62 2F 06 00`. The manual gives `oF` as the factory setting; this OS's built-in defaults have `on` | code (0x3A94, 0xA326); documented |
| N5 | NRPN 46 sets how long a knob's value hides the page (`PP`); 0 keeps the display still for a camera | documented; code |
| N6 | **One setting out of a shared message**: NRPN 104–107 carry the field and its value ([midi-undocumented.md](midi-undocumented.md), P1–P4) | code |
| N7 | **Know the mode from the lowest LED that is lit.** PROGRAM is lit in every mode and blinks the bank number; the mode's own LED is lit as well. The manual speaks of one LED per mode | code (0xC4E, 0xD62); documented |
| N8 | **LEDs that lie for a moment**: MIDI RX CH and MIDI TX CH flicker in any mode: RX with any channel message on the receive channel and with the unit's own audition notes, TX with panel dumps and with every arpeggiator step, even one that isn't sent. On `iS` and `it` all five are an input meter, filling from SAVE upwards | documented (RX, meter); code (0xC68, 0xD12, 0xD3A) |
| N9 | **Dots that lie**: in `program` the left dot (EDIT) means edited, **but for half a second after a knob turn it means "back at the stored value"**. The right one (WRITE) flashes whenever flash is written, also on leaving a global mode | documented (the two dots); code (0x39CE, 0x3A06, 0x42D8) |
| N10 | **Two names for one thing**: `AL` (KEY 8, KEY 9), `AP` (KEY 6, KEY 9), `FA` (KEY 7, KEY 8), `FL` (KEY 7, KEY 8), `PP` (KEY 4, utility KEY 0), `b1` (KEY 8, utility KEY 9), `b2` (KEY 8, utility KEY 9), `dr` (KEY 1, KEY 7), `du` (KEY 1, KEY 4). Which one you have depends on the key pressed | code |
| N11 | Seen in passing: `rS` = a sound arrived over MIDI, `rg` = globals arrived, a running number = programs arriving or being sent, `uP` then `ud` = sounds being converted on the first start of a new OS, `FA` ↔ `oS` at power-on = running the factory OS. The manual has `--` for an arriving sound | code (0x2A28, 0x2A56, 0x4E60); documented |
| N12 | **When lost**: press MODE SELECT until only PROGRAM is lit (four presses at most), then FUNCTION=NORMAL. That also drops a half-made restore. If MODE SELECT does nothing, the demo is playing: press DEMO | code |
| N13 | **To reach a page from an unknown one**: press the key of some other menu, then the key you want, and go on pressing it until the name shows | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Only the tuning and clock source pages, the dump requests and the OS update have been used on a unit. Most worth a look: the PROGRAM LED in other modes (N7), the DEMO key during a restore (H3, with a worthless bank only), `td` on page `EE` |
| Q2 | What a restore shows while it waits: the code flashes the page's name; the manual says the number of the destination |
| Q3 | The manual ends the demo with MODE SELECT too; the code reads only DEMO |
| Q4 | The manual's names for two pages are `cI` and `PI` (LFO start); the code has `ck` and `Pk`. It shows program 108 as `08`; the code leaves the first digit blank |


# A-Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Novation, *A-Station User Guide* | v1.1 (MAN-AST-UK), 2001, for OS 1.1 | [Focusrite downloads](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/A-Station%20User%20Guide%20-%20EN.pdf) (linked from [Novation's legacy synth page](https://downloads.focusrite.com/novation/synthesisers-legacy/station)) | the documented MIDI implementation |
| W2 | Novation, *A-Station OS 2.1.02 upgrade notes* | 2005, 4 pp. | inside the OS zip (R1) | update steps, clock sources |
| W3 | polynominal.com, A-Station pages and chip photos | | polynominal.com | CPU and DSP parts |

## Firmware builds read

None of these files are in this repo.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | OS 2.1.02 package | `a-station-os2.zip` | 3,021,038 | `a8dcedc0d25928dba185bb5610c9c523bdc2188303bde90aea122258b4f513a0` | [Novation (Focusrite)](https://fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/novation/downloads/10671/a-station-os2.zip) |
| R2 | OS 2.1.02 update file | `astn_2102/astat2102.syx` | 51,900 | `88619a106a9599fd43b3bfb8e2b17a4fd54f8d46bc9cdc40d8013bbfb9222d58` | inside R1 |
| R3 | R2 decoded (F3–F7 in [boot-and-firmware.md](boot-and-firmware.md)): the image the addresses refer to | | 43,008 | `070f8385e235b278a9a48722c3956c715756cd8f9fd67809b2677ab404ab8f6c` | made from R2 |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | GNU binutils built for `h8300-elf` (`objdump`) | disassembly |
| T2 | Our own Python | the decoder, a checker for every block sum and the start and end messages, and a printer for the transmit tables |
| T3 | A MIDI interface and scripts | every "measured" row |
| T4 | Ghidra 12.2 with the H8 processor module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (H8/300H, advanced mode) | decompiling the boot, update, key-handling and transmit code; its auto-analysis was seeded with every call target from the binutils listing and every code pointer in the table area, which recovered about 5 KB of panel code reached only through tables |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Sound Quest MIDI Quest 13](https://www.squest.com/Products/MidiQuest13/Instruments/NovationA-Station/index.html) | an A-Station driver for the documented SysEx (it assumes OS 2.1.02) |
| Y2 | none found | no public firmware analysis of the A-Station or K-Station |
