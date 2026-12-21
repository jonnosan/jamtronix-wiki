# Roland TR-707 (and TR-727)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (service notes 1st edition July 1985) |
| I2 | Model(s) covered | the **TR-707** Rhythm Composer: 15 PCM voices, a 64-pattern / 4-track sequencer, an LCD step grid, MIDI IN and OUT, DIN sync, tape save and tape sync, a trigger out and the M-64C RAM cartridge. Its sibling the **TR-727** (Latin percussion) shares the board, the program and the MIDI protocol, and is covered where it differs |
| I3 | Firmware studied | three OS builds, all 16 KB images for the Hitachi HD6303X: **MAME's dump** (the TR-707 OS in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set; version not labelled, **Ver.2 or later, inferred**; SHA-256 `7ffa2940…`), a **Ver.0** build (labelled Ver.0 by the owner who dumped it; not in MAME; `176115e0…`) and the **TR-727 OS v1.0** (`7bca69d3…`). Also the four TR-707 voice ROMs, for their format only. **Addresses in this folder are for MAME's dump** unless a row says otherwise. Hashes in [sources.md](sources.md) |
| I4 | Units examined | **none yet.** Everything here is an off-line read of the images and of Roland's documents. Nothing has been sent to a unit, so nothing is tagged "measured" |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the owner's manual's MIDI pages, chart and implementation restated; where the code differs (a misprinted SysEx opcode, unreachable velocities, OMNI and note assignment only from Track Play) | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the whole receive and transmit surface traced: MIDI notes press main keys, the bulk dump accepts single pages, a lone handshake freezes the panel, a real-time soft thru, no device or model ID. No remote front panel | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU, chips, ports, interrupts and the memory map; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s map confirmed against the code | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | reset path, every power-on key combination (one undocumented: **boot from the cartridge RAM**), the test mode, the memory check, the differences between the three builds; updates are an EPROM swap | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | **all user data decoded from the code** (no dump from a unit decoded yet): battery RAM, pattern and track layout, step encoding, the SysEx bulk dump, the tape format, the M-64C cartridge, and the voice-ROM layout (no sample data) | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for both models, from the manuals and the code; where those two disagree; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **Power-on with PATTERN CLEAR + INST SELECT and a cartridge inserted runs code from the cartridge RAM**
   (`JMP $3000`). Without a cartridge the same keys open Roland's documented test mode. The cartridge branch is in
   all three builds, byte for byte, and no document mentions it. (code)
2. **The demo restore (TRACK + GROUP A at power-on) keeps the MIDI channel, OMNI and the receive note map.** It
   clears `$2000-$2EFF` only; the MIDI settings live above it. That the restore exists is documented; that it
   spares the MIDI settings is not. (code)
3. **A received MIDI note is a press of a main key.** In Track Play the note is looked up in the user note map and
   OR'd into the panel's key-event bytes, so it plays the pad, takes part in note assignment and, held with
   SHUFFLE/FLAM, flams. This is the only remote key injection there is. (code)
4. **The SysEx bulk load accepts any subset of its 15 pages, in any order, and writes each to RAM before testing
   its checksum.** So want-to-send, one data block, end-of-file rewrites one 256-byte page. (code)
5. **The bulk dump carries no device ID and no model ID, and the TR-727 v1.0 exclusive code is identical to the
   TR-707's**, instruction for instruction and constant for constant. The report on the
   [HKA Design TR-707 expansion page](https://hkadesign.org.uk/tr707expansion.html) that the 727's program ROM has a
   "different SysEx ID" does not hold for 727 v1.0 (reported claim; our check: code). Either it describes the
   different meaning of the voice data, or a later 727 OS differs; no other 727 OS image was found.
6. **The receive table's `F0 41 42` in the owner's manuals is a misprint for `52`**: the code compares the data
   opcode with `$52` and accepts no `$42` anywhere. (code)
7. **A lone want-to-send or request freezes the unit** (timers off, LEDs and LCD dark) until enough MIDI bytes
   arrive or the power is cycled: no step of the handshake has a timeout. (code)
8. **Ver.0 and later builds**: all 200 functions pair one-to-one across the three images. MAME's dump adds a bar
   reset after pattern and song selection, ends a step on `>=` where Ver.0 tests `=` (in Ver.0 an overshoot runs
   past an 8-entry jump table into data and the computed jump faults through the TRAP vector to the reset entry
   `$C000` — Roland's documented Ver.0 reset), defers a STOP that lands in a clock tick, gives master F8 its own
   transmit slot and stops echoing FE. The 727 v1.0 differs from MAME's 707 dump only in data (demo, note maps,
   flam-out tables) and one test-mode delay. (code; only the final runaway→TRAP hop inferred)
9. Transmitted velocities top out at **112 (118 on a flam's second hit)**, not the chart's 124; shuffle changes
   **timing only**, where the manual describes a volume bounce; OMNI and note assignment are reachable **only from
   Track Play**, where the manual says Track Write in two places and Track Play in two others. (code)
10. **Standing goals.** Factory / test modes: **present** (the documented test mode, the demo restore, the
    undocumented cartridge boot; none reachable over MIDI, and there is no soft reboot). Remote panel, read the
    screen: **absent** (nothing transmits LCD or LED state). Remote panel, inject a key: **partial** (MIDI notes
    press main keys 1-16 in Track Play only; nothing reaches SHIFT, the mode keys or ENTER). Other undocumented
    behaviour: **present**, listed in [midi-undocumented.md](midi-undocumented.md). (code)

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Compared with the TR-808 and TR-909

The three machines were read side by side; [the comparison](compare-tr-707-808-909.md) lines them up row by row.
In short (each point inferred from separate code reads; no Roland document states a lineage): the 707 and the 909
share one SysEx bank-dump protocol (the same opcodes, two-nibble encoding, checksum and missing device ID; a
different format byte and block count, so the dumps do not cross over); both later revisions fixed the same class
of MIDI clock and STOP/CONTINUE races; and each of the three has a hidden boot path fed from outside, none
reachable over MIDI (the 808 a factory RAM loader, the 909 a signed ROM-cartridge hook, the 707 the cartridge-RAM
boot above).


# Roland TR-707: documented MIDI implementation

What Roland documents, restated in our own words. Rows say where the code differs. Addresses are for MAME's dump
(see [README.md](README.md)); nothing here has been tried on a unit.

## Sources

- **TR-707 Owner's Manual**: MIDI operation and note tables p.42-46, the MIDI chart p.50, quick reference p.53, the
  MIDI implementation and bulk-dump handshake p.55-56. The scan of the implementation pages is hard to read.
- **TR-727 Owner's Manual**: chart p.49, implementation p.50-51. The same protocol, and the legible copy.
- **TR-707/727 Service Notes** (1st edition, July 1985): MIDI implementation p.17 (a poor scan).

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | What the documents say | Tag |
|---|---|---|---|
| C1 | Channel | one channel for send and receive, 1-16, kept through power-off. The factory value, 10, is not in the documents: it is what the memory check sets | documented; factory value code |
| C2 | OMNI | on or off from the panel, and by CC 7C (off) / 7D (on) | documented |
| C3 | Mode gate | notes, Song Select and Song Position act only in Track Play | documented |
| C4 | Tape | all MIDI is ignored while a tape operation runs | documented |
| C5 | SysEx header | `F0 41 <op>`: Roland's maker ID and an operation byte, with **no device or model byte** | documented |
| C6 | Bulk data | each RAM byte sent as two 7-bit bytes, a checksum per block (details from the code in [file-formats.md](file-formats.md)) | documented; details code |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On, receive | plays a voice; velocity sets the level; notes 35-98, user-assignable map (factory map below) | owner's manual p.42-45, p.55 | documented |
| M2 | Note Off, receive | ignored | chart | documented |
| M3 | Note On, transmit | in transmit-notes mode the pattern goes out as notes from one of two fixed tables (A, B); the internal voices are silent meanwhile | p.44-46 | documented |
| M4 | Note Off, transmit | sent as Note On with velocity 0 | p.55 | documented |
| M5 | Velocity, transmit | stated as 40-124 | chart | documented |
| M6 | CC 7C 00 / 7D 00 | OMNI off / on | p.55 | documented |

### Transmit note tables

Order of the 15 sounds: BD1 SD1 LT MT HT CH RS HCP BD2 SD2 OH CB TAMB CRASH RIDE.

| ID | Table | Notes | Tag |
|---|---|---|---|
| N1 | Setting A | 35 38 41 45 48 42 37 39 36 40 46 56 54 49 51 | documented (owner's manual p.46); the image's tables at `$FFA4` / `$FFB3` match (code) |
| N2 | Setting B | 36 38 40 41 42 47 43 45 37 39 48 44 46 49 50 | as N1 |

### Factory receive map

| ID | Notes | Sound | Tag |
|---|---|---|---|
| R1 | 35 / 36 | BD1 / BD2 | documented; code (table `$FF6C`) |
| R2 | 37 / 39 | rim shot / hand clap | as R1 |
| R3 | 38 / 40 | SD1 / SD2 | as R1 |
| R4 | 41 and 43 / 45 and 47 / 48 and 50 | low / mid / high tom | as R1 |
| R5 | 42 / 44 | closed hat (main keys 12 and 13: the same sound) | as R1 |
| R6 | 46 | open hat | as R1 |
| R7 | 49 / 51 | crash / ride | as R1 |
| R8 | 54 / 56 | tambourine / cowbell | as R1 |
| R9 | 52, 53, 55, 57-98 | nothing | as R1 |

The TR-727 v1.0 uses notes 60-74 for its factory map and transmit Setting A (code).

### System messages

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | F8 / FA / FB / FC | sent as master; received only in MIDI sync mode | documented |
| Y2 | FE, FF | marked as sent, with a footnote limiting that to when they arrive in MIDI sync mode | documented |
| Y3 | F2 Song Position | sent and received, stopped, in Track Play | documented |
| Y4 | F3 Song Select | sent and received, stopped, in Track Play; 0-3 = tracks I-IV | documented |

### SysEx: the bulk-dump handshake

An early Roland handshake dump of the pattern and track memory.

| ID | Message | Bytes | Function | Tag |
|---|---|---|---|---|
| X1 | WSF, want to send | `F0 41 50 F7` | the sender offers a dump | documented |
| X2 | RQF, request | `F0 41 51 F7` | asks the unit to dump | documented |
| X3 | DAT, data | `F0 41 52 …` | one block of data | documented |
| X4 | ACK | `F0 41 53 F7` | block received, send the next | documented |
| X5 | CNT | `F0 41 54 F7` | ready to receive | documented |
| X6 | EOF | `F0 41 55 F7` | end of the dump | documented |
| X7 | ERR | `F0 41 71 F7` | checksum error, resend the block | documented |
| X8 | RJC, reject | `F0 41 70 F7` | the request is refused | documented |

## Where the unit differs from the documents

All read from the code; none tried on a unit.

| ID | Point | Documents | Code | Tag |
|---|---|---|---|---|
| D1 | DAT opcode in the receive table | the receive table prints `F0 41 42` (both owner's manuals) | the code compares the DAT opcode with `$52` and accepts no `$42` anywhere: the table is a misprint; the handshake section's `52` is right (`$E50C`) | code |
| D2 | Top transmitted velocity | 40-124 | 2 × the accent code: 40 unaccented, up to 70 weak, up to 112 strong, +6 on a flam's second hit (at most 118). 124 cannot be reached in any of the three builds (`$E1BC-$E200`, tables `$FF1E` / `$FF2E`) | code |
| D3 | Where OMNI and note assignment are set | the manual contradicts itself: Track Write on p.43 and p.45, Track Play on p.44 and in the operation table on p.53 | the MIDI settings page (SHIFT + MIDI CH) opens **only from Track Play, stopped**; the running loop ignores it (`$C2B4-$C2F0`, `$D210-$D2FE`) | code |
| D4 | Re-assigning a note | the old assignment is dropped and the new one made in one step | assigning a note that is already assigned **clears** it; a second press assigns it to the held key (`$D2B6-$D2EA`) | code |
| D5 | CC 7C / 7D with OMNI on | not stated | acted on **only on the basic channel**, even with OMNI on, only in Track Play, and only with value 0; the result is stored in battery RAM (`$ED82-$ED98`, `$EAB6-$EAE6`) | code |
| D6 | Note-on outside Track Play | not received | not parsed; and while not in Track Play the parser discards only one ring byte per 2.8 ms pass, slower than MIDI fills the 32-byte ring (no overflow check), so a dense stream wraps it and stale bytes can be parsed on return to Track Play (`$EA52`, `$EDA6`) | code; consequence inferred |
| D7 | Song Position | per the chart | stopped, Track Play: measure = SPP / 16 + 1 (clamped); the remainder × 6 clocks is walked through the steps, so SPP is honoured **below bar resolution** (it assumes 16 SPP beats per bar) (`$E11A-$E17F`) | code |
| D8 | Song Select 4-127 | not stated | ignored (`$E3EE`, `$E0FB`) | code |
| D9 | F8 out | sent as master | one per 24 ppqn tempo cycle, **not gated by running**: clock goes out while stopped whenever the oscillator runs; not sent in MIDI sync (`$E754`) | code; free-running inferred |
| D10 | Real-time in, MIDI sync | received | F8 FA FB FC acted on; every byte `F8`-`FF` **except FE** is also echoed to MIDI OUT (F9, FD, FF included). Outside MIDI sync all real-time bytes are dropped (`$EDDE-$EDE5`) | code |
| D11 | Bulk dump contents | the pattern and track memory | 15 blocks of 256 bytes, `$2000-$2EFF`; the MIDI channel, OMNI and note map are **not** in it | code |
| D12 | Pitch bend, aftertouch, program change | not received | pitch bend dropped at the interrupt on every channel; the rest skipped to the next status byte | code |


# Roland TR-707: undocumented MIDI

Everything the firmware accepts or sends beyond what Roland's documents describe. Addresses are for MAME's dump
(see [README.md](README.md)). All of it is read from the code; **nothing has been sent to a unit**.

## Summary

The TR-707 has no hidden SysEx family: outside a transfer the only exclusive messages accepted are `F0 41 50 F7`
and `F0 41 51 F7`, and the whole transmit surface is the handful of messages listed below. What the documents
leave out is how the documented messages behave:

- a **received note is a press of a main key**, which is the only remote key injection there is;
- the **bulk load is random access** (any subset of the 15 pages, in any order, written before its checksum is
  tested), so one 256-byte page can be rewritten on its own;
- a **lone want-to-send or request freezes the unit** until more MIDI arrives or the power is cycled;
- the dump has **no device ID and no model ID**, and the TR-727 v1.0 exclusive code is identical to the 707's;
- in MIDI sync the unit is a **real-time-only soft thru**;
- a dump that lacks the validity word **resets the MIDI settings**.

### Standing goals

| ID | Goal | State | Tag |
|---|---|---|---|
| G1 | Factory, test or service modes | **present**: the documented test mode, the demo restore (it keeps the MIDI settings: undocumented), and an undocumented **boot from the cartridge RAM** ([boot-and-firmware.md](boot-and-firmware.md)). **None is reachable over MIDI**, and there is no soft reboot: no SWI, WAI or SLP anywhere, and no code jumps to the reset entry | code |
| G2 | Remote panel: read the screen | **absent**. The LCD shadow (`$E0-$F9`) and the LED shadow (`$58-$5B`) are read only by the display refresh, the renderers and the test mode; no transmit path reads them (every access in the image checked) | code |
| G3 | Remote panel: inject a key | **partial**. A Note On becomes a press of main key 1-16 (U1 below), only in Track Play, flagged as coming from MIDI so some consumers ignore it; the start/stop pedal jack injects START/STOP. Nothing reaches SHIFT, the mode keys, ENTER or the rest of the panel | code |
| G4 | Anything else undocumented | **present**: the rows below, the differences listed in [midi-documented.md](midi-documented.md#where-the-unit-differs-from-the-documents), the sync and tape behaviour in [hardware.md](hardware.md) and [file-formats.md](file-formats.md), and a few dead code fragments (`$C693`, `$C845`, `$C853-$C86A`, `$E028`, `$F08E`, and a timer-overflow handler nothing enables), none of them a hidden mode | code |

## Messages

### Receive: what the parser does

The parser runs in phase 3 of the 0.7 ms timer tick, once every 2.8 ms, from a 32-byte receive ring at `$2F60`.

| ID | Message | Handling | Address | Tag |
|---|---|---|---|---|
| U1 | `9n` Note On | parsed only in **Track Play** (mode byte `$6D` = `$0C`); channel from `$2F00`, or any with OMNI; notes 35-98; velocity 0 ignored. The note is looked up in the map at `$2F10 + (note − 35)` and **OR'd into the panel event bytes `$54` / `$55` as a press of main key n** (flagged in `$C0` bit 1). Velocity / 2 goes to the shared accent DAC; crash and ride get at least 15; voices fired together share the last value. Blocked while any row-2/3 key other than ENTER (ACCENT) or SHUFFLE/FLAM is held; held main keys do not block, which is how note assignment works. Plays while running too | `$EA27-$EA44`, `$E395-$E3ED`, `$DD32` | code |
| U2 | Note On with SHUFFLE/FLAM held | a received snare or tom note **flams**, like a pad; its second hit takes the last sequencer accent, not the velocity | `$EBB6-$EBC3` | code |
| U3 | `8n` Note Off | ignored | `$EA94` | code |
| U4 | `Bn` | dropped at the interrupt unless on the basic channel `$2F00`; only `7C 00` and `7D 00` act, and only in Track Play (see midi-documented D5) | `$ED82-$ED98` | code |
| U5 | `En` pitch bend | dropped at the interrupt on every channel | `$ED82` | code |
| U6 | `Cn`, `Dn`, `An`, `F1`, `F4`-`F7` | skipped to the next status byte; two-byte messages first wait in the ring for a third byte | `$EA1B`, `$EA94` | code |
| U7 | `F8 FA FB FC` | acted on **only in MIDI sync**. F8 runs one tick (deferred to the end of a busy handler, at most one remembered); FB is ignored if running; FC is ignored if stopped and waits for the current tick | `$EDD6-$EE63` | code |
| U8 | `F8`-`FF` in MIDI sync | **echoed straight to MIDI OUT, except FE**: a real-time-only soft thru (the Ver.0 build echoes FE too) | `$EDDE-$EDE5` | code |
| U9 | `F0` outside a transfer | only `F0 41 50 F7` and `F0 41 51 F7` are accepted; anything else is skipped silently | `$EAE8-$EB19` | code |
| U10 | Data byte after a valid WSF or RQF | running status is not cleared, so it is parsed under the previous `9n` | `$EAE8-$EB1C` | code |

A received note sounds about 0.7-5.6 ms after its last byte (the phase-3 parse, the main loop, then the next
trigger phase). (inferred)

### Transmit: the complete surface

The transmit-ring writer has 15 callers and the SCI transmit register is written in one place (`$EE85`), so this is
everything the unit sends. Nothing transmits LCD or LED state.

| ID | Message | When | Address | Tag |
|---|---|---|---|---|
| T1 | `9n` notes | Track Play with transmit-notes mode on (`$C5` bit 5; the internal voices are then not triggered): one status byte plus up to 15 note/velocity pairs at clock 0 of a step, the same notes at velocity 0 two clocks later | `$E83F`, `$E272`, `$E2B9` | code |
| T2 | velocity | 2 × the accent code: 40 unaccented, 40-70 weak, 40-112 strong (the level follows the accent knob), +6 on a flam's second hit | `$E1BC-$E200` | code |
| T3 | flam second hit | four notes (Setting A: 40, 41, 45, 48; Setting B: 39, 40, 41, 42) for SD, LT, MT, HT after the flam interval; a snare flam goes out on SD2's number | `$E2EB`, tables `$FFC2` / `$FFC6` | code |
| T4 | `F8` | one per 24 ppqn tempo cycle, sent while stopped too; not in MIDI sync | `$E754` | code |
| T5 | `FA` / `FB` / `FC` | start / continue / stop; not in MIDI sync | `$DF7A-$DFF2` | code |
| T6 | `F2` | (measure − 1) × 16 when the measure is changed from the panel, Track Play | `$E185` | code |
| T7 | `F3` | 0-3 on SHIFT + track I-IV, Track Play | `$CB47` | code |
| T8 | echo | U8 above | | code |

Transmit-notes mode and the choice of table A or B are not stored: both are off / A at every power-on. (code)

### SysEx: how the bulk dump really behaves

The handshake is documented ([midi-documented.md](midi-documented.md)); the byte layout of a data block is in
[file-formats.md](file-formats.md#sysex-bulk-dump). Everything in this table is beyond the documents.

| ID | Point | Behaviour | Address | Tag |
|---|---|---|---|---|
| S1 | When WSF is accepted | only in Track Play, stopped, outside any modal panel routine, and **not while a cartridge bank is selected** (the answer is RJC) | `$E4DC` | code |
| S2 | When RQF is accepted | the same mode and run gate, no cartridge test; it **always dumps internal RAM**, even with a cartridge bank selected | `$E461` | code |
| S3 | Block order | **random access**: any block 0-14 is accepted in any order, as a subset or repeated; EOF may follow any count. So WSF, one DAT, EOF rewrites one 256-byte page | `$E51D-$E52E`, `$E6BE-$E6F4` | code |
| S4 | Checksum timing | each block is **written to RAM as it arrives, before its checksum is tested**; a bad checksum gets ERR, but the bytes are already in place | as S3 | code |
| S5 | After every exchange | the boot-time memory check runs: a block 14 without the validity word `$707A` at `$2E00` **resets the MIDI channel to 10, OMNI to off and the note map to factory**, and bad track ends are zeroed | `$E0ED`, `$D916` | code |
| S6 | Timeouts | **none in any step of the handshake**, and the timer interrupts are off during a transfer (no key scan, LCD, LEDs or sequencer). A WSF or RQF with no follow-up leaves the unit frozen, LEDs dark, until enough MIDI bytes arrive (real-time bytes and filtered `Bn` / `En` do not count; a Note On aborts) or the power is cycled | `$E65A`, `$E483`, `$E4E7`, `$E544` | code |
| S7 | Malformed message in a transfer | ends the transfer silently, with no RJC or ERR | `$E5A2` | code |
| S8 | Device and model ID | **none**. The exclusive code and its constants are identical in MAME's 707 dump, the Ver.0 build and the TR-727 v1.0 (compared instruction by instruction, immediate operands included) | | code |
| S9 | Format byte | must be `02` | `$E639-$E6BD` | code |

The [HKA Design TR-707 expansion page](https://hkadesign.org.uk/tr707expansion.html) lists a "different SysEx ID"
among the differences between the 707 and 727 program ROMs (reported). It is not borne out by the 727 v1.0 image
(S8). Two readings fit: the page means that the same bytes stand for different voices on the 727, or a later 727
OS differs. A second 727 OS image, or a dump from a 727, would separate them.

## How it was found

The three images were disassembled as HD6301/6303 code in Ghidra (with the
[sigurasg/GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) language), and the decode was cross-checked with
[Arakula/f9dasm](https://github.com/Arakula/f9dasm) with no disagreements. The serial interrupt, the receive parser,
the transmit ring and every caller of the ring writer were read in full in MAME's dump. The exclusive handlers were
then compared across the three builds by mnemonic and by immediate-operand hash. Small scripts written for this read
encode and decode the bulk format and simulate the trigger paths; each topic was re-read by a second, independent
reader, and the few points that reader could not confirm are marked so. Port and register meanings follow the service notes and
[MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp).

### Cautions for anyone trying this on a unit

These follow from the code and have not been tried:

- Always complete a handshake you start: a lone WSF or RQF freezes the panel until more MIDI bytes arrive or the
  power is cycled.
- Take an RQF dump before any WSF; the dump is the only backup over MIDI.
- Never send a block 14 without `$707A` at its first two bytes (`$2E00`): the MIDI settings reset.
- A dump does not carry the MIDI channel, OMNI or the note map; note them from the panel (SHIFT + MIDI CH).

## Open questions

| ID | Question |
|---|---|
| Q1 | Does a stock unit act as read: an RQF dump of 15 blocks with valid checksums, and a one-page partial load (WSF, one DAT, EOF) taking effect? |
| Q2 | Is a lone WSF or RQF really a freeze (LEDs dark, panel dead), and does a running MIDI clock leave it frozen? |
| Q3 | Real-time echo in MIDI sync: are F8 FA FB FC F9 FD FF echoed and FE not? Does F8 go out while stopped in internal sync? |
| Q4 | Transmit-notes mode: is the top velocity 112 (118 on a flam's second hit), and does a flammed SD1 step send note 40 as its second hit? |
| Q5 | A reported garbled display on the MIDI CH page ([Yahoo tr-707 list, msg 1238](https://www.florian-anwander.de/yahoo/tr-707/1238.html)): is it key-assign mode (ENTER leaves)? The code suggests an external start (FA / FB in MIDI sync, a DIN start in DIN sync) while the page is open may disturb its counters |
| Q6 | A later TR-727 OS, or a 727 bulk dump, to settle the "different SysEx ID" report on the [HKA Design page](https://hkadesign.org.uk/tr707expansion.html) |


# Roland TR-707: hardware

The parts and the CPU port wiring are from Roland's service notes. The service notes print no memory map; the map
here is the one in [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp),
written from the same notes, and every block of it is used by the code as described at the addresses given.
Addresses are for MAME's dump (see [README.md](README.md)). The TR-727 uses the same board.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Hitachi HD6303X (IC5), a 6801-family CPU with no on-chip ROM; 4 MHz crystal, E = 1 MHz | documented (service notes p.4, p.13, p.16) |
| H2 | Program memory | 16 KB ROM IC13 (a 27128 EPROM or an HN613128 mask ROM) at `$8000-$BFFF`, mirrored at `$C000-$FFFF` | documented (service notes p.3, p.13); mirror reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| H3 | Battery RAM | 4 KB: two HM6116LP-4 (IC14, IC15) on the backup rail, at `$2000-$2FFF`; two AA cells | documented (service notes p.13; owner's manual p.5) |
| H4 | CPU RAM | 192 bytes on chip (`$0040-$00FF`), zeroed at every reset | code (`$C010`) |
| H5 | Voices | 15 PCM voices. 12 drum sounds in 8-bit PCM on 8 multiplexed channels through one DAC and 8 sample-and-holds; crash and ride in 6-bit PCM, each with its own ROM, counter and DAC. Format in [file-formats.md](file-formats.md#voice-roms) | documented (service notes p.5-8); 6-bit reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| H6 | Accent | **one 6-bit accent DAC for all voices** (a total accent) | code (`$5000` writes); documented (service notes p.7-8) |
| H7 | Display | segment LCD driven by an HD61602 (1/4 duty): a 10 × 16 step grid, three 7-segment digits, instrument triangles, mode labels and track numbers | documented (service notes p.3, p.10); layout code |
| H8 | MIDI | IN (PC900 opto, IC6) and OUT on the CPU's serial port, 31,250 baud | documented; baud inferred (from the register values and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s HD6303X model) |
| H9 | Sync | DIN sync in and out; tape sync in and out; a start/stop pedal jack; a trigger out (rim shot on the 707, hi agogo on the 727) | documented (service notes p.1, p.16) |
| H10 | Tempo | analogue oscillator, about 38-250 BPM (trimmed with TM1), timed by the CPU's input capture with 1 µs resolution | documented (service notes p.9); code |
| H11 | Cartridge | M-64C RAM cartridge, two banks seen through one 4 KB window | documented (owner's manual p.35-36); code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | HD6303X (IC5) | main CPU | on-chip registers `$0000-$001F` | documented |
| C2 | 27128 / HN613128 (IC13) | program ROM | `$8000-$FFFF` (16 KB twice) | documented; code |
| C3 | 2 × HM6116LP-4 (IC14, IC15) | battery RAM | `$2000-$2FFF` | documented; code |
| C4 | RD63H114 gate array (IC30; MAME calls it MB63H114) | eight 13-bit sample address counters clocked from 1.6 MHz | started by the trigger writes at `$6000` | documented (service notes p.6, p.16); reported ([MAME `mb63h114.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp)) |
| C5 | 2 × HN61256P (IC34, IC35) + µPC624C 8-bit DAC | the 12 multiplexed drum sounds | not on the CPU bus | documented (service notes p.6-7) |
| C6 | 2 × HN61256P (IC19 crash, IC22 ride) | cymbals, each with its own counter and DAC | not on the CPU bus | documented (service notes p.5, p.8) |
| C7 | HD61602 (LCD board) | LCD driver | `$1000` | documented; code |
| C8 | PC900 (IC6) | MIDI IN opto | CPU port P23 | documented |
| C9 | M5218L (IC17) | tape interface (save, load, sync) | CPU ports P20, P25 | documented |
| C10 | 4013 (IC4) | one half the tempo flip-flop, the other half the accent-knob "ADC" (a capacitor timed by the CPU) | P20, P22, IRQ2 | documented (service notes p.13); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |

### CPU ports

| ID | Pin | Use | Tag |
|---|---|---|---|
| P1 | P20 (TIN) | tempo clock in (internal oscillator, DIN, tape, or none in MIDI sync), timestamped by input capture | documented (service notes p.16); code |
| P2 | P21 | DIN sync clock out | documented; code (`$E742`) |
| P3 | P22 | pulse that starts an accent-knob reading | documented; code (`$ECE6`) |
| P4 | P23 / P24 | MIDI in / out (serial port) | documented |
| P5 | P25 | tape save and tape-sync tone (timer output compare 2) | documented; code (`$ED2B`) |
| P6 | P26 / P27 | DIN continue out / DIN start-stop out | documented; code (`$DF98`, `$DFB4`) |
| P7 | P51 (IRQ2) | accent-knob reading done | documented; code (`$ED54`) |
| P8 | P54 | cartridge present (low = inserted) | documented (service notes p.16); meaning reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); code (`$CC0D`) |
| P9 | P55 / P56 | DIN continue in / DIN start-stop in | documented; code (`$EB1F`) |
| P10 | P57 | start/stop pedal jack | documented; code (`$EC35`) |
| P11 | P60-P63 | key and LED scan rows | documented; code (`$EBE6`) |
| P12 | P64 / P65 / P66 | tempo source: internal / DIN / tape (all clear = MIDI sync) | documented; code (`$CBBF`) |
| P13 | P67 | trigger out | documented (service notes p.1); code (`$DD48`) |

### Timers and interrupts

Output compare 1 adds `$2BC` per interrupt, a 0.7 ms system tick; input capture times the tempo clock; output
compare 2 drives P25; timer 2 clocks the serial port (RMCR `$24`, TCONR 0). RCR is written `$FC` at reset, so IRQ1
and IRQ2 start disabled; IRQ2 is armed for each accent reading and disarmed in its handler. (code, `$C058-$C07D`,
`$C06E`, `$ECF0`, `$ED54`)

| ID | Vector | Handler | What it does | Tag |
|---|---|---|---|---|
| V1 | OCI `$FFF4` | `$E9A0` | **the 0.7 ms scheduler, in four phases (a 2.8 ms cycle), free-running and never tied to tempo.** Phase 0 fires pending triggers, writes voice select, runs the flam and MIDI note-off countdowns and scans one key/LED row; phase 1 handles DIN start/stop and a pulled cartridge; phase 2 releases the triggers (pulses last 1.4 ms); phase 3 parses MIDI. Every tick also refreshes one LCD byte, and every 56 ms one starts an accent reading. Its OCF2 branch toggles P25 for the tape tone | code (`$E9B0`, `$EC94`, `$EB89-$EBC3`, `$EC68`) |
| V2 | ICI `$FFF6` | `$E71F` | tempo clock edge: DIN clock out, MIDI F8 out, the step sequencer (24 clocks per quarter note) | code |
| V3 | SCI `$FFF0` | `$ED61` | MIDI receive into a 32-byte ring at `$2F60`, real-time bytes handled at once; transmit from two priority bytes, then a 32-byte ring | code |
| V4 | IRQ2 `$FFEA` | `$ED54` | accent reading done: the elapsed time into `$9B` | code |
| V5 | TOI `$FFF2` | `$E998` | **dead code**: no write to the timer control register ever enables it | code |
| V6 | CMI, TRAP, IRQ1, SWI, NMI, RESET | `$C000` | all point at reset, so an illegal opcode (TRAP) reboots the unit | code |

There is no ROM self-check in the reset path. (code)

### Voice timing

| ID | Point | Behaviour | Tag |
|---|---|---|---|
| T1 | Step placement | **steps land on the free-running 2.8 ms grid, not on the clock edge**: the tempo interrupt builds the trigger word and writes the accent DAC, and the trigger write waits for the next phase 0, so every sequenced hit is 0-2.8 ms after its clock (`$DD67`, `$EBA7`) | code; spread inferred |
| T2 | Accent levels | none `$14`; weak `$14 + k`; strong from `$14` up to `$38`, where k = the accent-knob reading 0-15. **With the knob at minimum, weak = strong = no accent** (tables `$FF1E` / `$FF2E`) | code |
| T3 | Accent knob | read every 56 ms by timing a capacitor (P22 pulse, then IRQ2) against 15 thresholds (5.5-9.7 ms) and averaged over four readings (`$ECA7-$ECF0`, `$C5DD`) | code |
| T4 | Tempo display | internal sync only: BPM = round(39062.5 / S), S = clock period in µs / 64; within ±1 it holds, 2-4 off it steps by 1, 5 or more off it jumps on the second such reading; 16 readings are ignored after a start; no clamp (`$C519-$C5D1`) | code |
| T5 | Trigger out | starts when a rim-shot step is built and lasts 28 timer periods (19.6-20.3 ms; the specification says 20 ms). It fires for the RS pad, a MIDI note mapped to RS, and **the tap-write guide click** (the rim shot on every beat). The rim shot and cowbell are the same voice but on different trigger-word planes; the trigger-out test reads only the rim-shot plane, so **the cowbell never fires the trigger out** (`$DD3E-$DD48`, `$EC9A`) | code; documented (service notes p.1, owner's manual p.15, p.37) |
| T6 | Trigger pulses | 1.4 ms (two timer phases) | code |
| T7 | MIDI note latency | about 0.7-5.6 ms from the last byte to the trigger | inferred |

### Sync

| ID | Item | Behaviour | Tag |
|---|---|---|---|
| Y1 | Sync mode | SHIFT + SYNC MODE cycles internal → DIN → tape → MIDI → internal, in Track Play **with the sequencer stopped** (while it runs, the key loop ignores SHIFT; `$C29B`, `$C48A`). It is held only in the port latch, so the unit is **back in internal sync at every power-on** (`$CBBF`, `$C038`) | code; the cycle documented (owner's manual p.38-39) |
| Y2 | START / STOP in DIN or MIDI sync | **the panel and pedal START/STOP are discarded**: only the external clock starts the unit (`$EC54-$EC5E`). This fits a [Yahoo tr-707 list report](https://www.florian-anwander.de/yahoo/tr-707/1230.html) of a unit that seemed dead after a sync change and was "fixed" by a restart (the restart restores internal sync) | code; the link to the report inferred |
| Y3 | DIN sync out | P21 follows each clock edge **in internal mode only**; in tape mode it is driven from the tape decoder; P27 start/stop, P26 continue (`$E742-$E751`, `$DF98`, `$DFB4`) | code |
| Y4 | DIN sync in | 24 ppqn on P20; P56 start/stop and P55 continue read in timer phase 1 (`$EB1F-$EB62`) | code |
| Y5 | Tape sync | the tape FSK tones; format in [file-formats.md](file-formats.md#tape) | code |
| Y6 | STOP in tape-sync mode | **switches the sync mode back to internal**; so does the end of the track (`$E94F`) (`$E006-$E017`) | code |

### LCD

The HD61602 (1/4 duty) is refreshed **one logical address per 0.7 ms tick**, cycling 27 slots; a renderer rebuilds
the shadow bytes (`$E0`–`$F9`) between pushes, and the 27th slot writes the chip's control word that sets the 1/4
duty. The 26 shadow addresses map as: **0–19** the 10 × 16 dot grid; **20–22** the three 7-segment digits (with a
dedicated MEASURE/TEMPO indicator segment, not a decimal point); **23–25** the annunciators — one byte for the
bass/accent triangles plus the TRACK WRITE/PLAY labels, one for the cymbal/hi-hat/hcp/rim triangles plus the
TAP/STEP/PATTERN labels, and one for the four track-number indicators. In STEP WRITE the ten instrument triangles
double as a selected-instrument cursor. The per-bit segment assignment was read from the renderer and matches
MAME's panel layout (`$D5CA`–`$D6CD` rebuild, `$EC68` push) [code; cross-checked against MAME's HD61602 model].

## Memory map

From [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) (reported), each
block confirmed by its uses in the code. The RAM layout is in [file-formats.md](file-formats.md).

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | `$0000-$001F` | HD6303X on-chip registers: ports, timers, serial port, RCR | documented |
| M2 | `$0040-$00FF` | on-chip RAM, 192 bytes, zeroed at every reset | code (`$C010`) |
| M3 | `$0800` (mirrored to `$0FFF`) | key-matrix read; the row is selected on P60-P63 | code (`$EC0B`) |
| M4 | `$1000` (to `$1FFF`) | HD61602 LCD: a write is data, a read is the reset strobe (read twice at reset) | code (`$C000`) |
| M5 | `$2000-$2FFF` | battery RAM; stack top `$2FFF` | code (`$C00D`) |
| M6 | `$3000-$3FFF` | M-64C cartridge window, one bank at a time; the bank is chosen by A10/A11 of a trigger write (M9) | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| M7 | `$4000` | LED column latch (shadow `$58-$5B`) | code |
| M8 | `$5000` | accent level latch, the 6-bit DAC for all voices | code (`$DD2B`, `$DD34`, `$DDE4`) |
| M9 | `$6000-$6FFF` | voice triggers, **with the data in the address**: A0-A7 the 8 multiplexed voices, A8 crash, A9 ride, A10/A11 the cartridge bank and its red/green LED; active low; the data byte is ignored | code (`$DD4B-$DD67`); bit meanings reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| M10 | `$7000` | voice select (the second sound of each pair) | code (written only at `$EBB0`) |
| M11 | `$8000-$FFFF` | program ROM, 16 KB twice; vectors `$FFEA-$FFFF` | documented; code |

### Panel

| ID | Row (state / event byte) | Bits 0-7 | Tag |
|---|---|---|---|
| K1 | R0 `$50` / `$54` | main keys 1-8 | code (`$EBE6-$EC66`); names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| K2 | R1 `$51` / `$55` | main keys 9-16 | as K1 |
| K3 | R2 `$52` / `$56` | START, STOP/CONT, ENTER, SHIFT, PATTERN CLEAR, SCALE, LAST STEP, INST SELECT | as K1 |
| K4 | R3 `$53` / `$57` | TEMPO, TRACK, PATTERN, SHUFFLE/FLAM, GROUP A, B, C, D | as K1 |

- One row is scanned per 2.8 ms cycle; a key's state is the OR of its last four samples (about 45 ms of release
  debounce, inferred); newly pressed bits are OR'd into the event byte, a bit set rather than a queue. (code)
- The mode byte `$6D`: `$0C` Track Play (the power-on default), `$0A` Track Write, `$04` Pattern Play, `$01` Step
  Write, `$00` Tap Write (`$C64A-$C69D`). (code)
- The LCD has 26 addresses (shadow `$E0-$F9`, one byte per 0.7 ms tick): 0-19 the 10 × 16 step grid, 20-22 the
  three digits (digit table `$FF4E`), 23-25 the triangles, mode labels and track numbers (`$EC68`, `$D5CA-$D6CD`).
  (code)

## Sources

The TR-707/727 Service Notes (parts, schematic, circuit description, CPU port table) and the owner's manual; the
memory map from [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)
and its [MB63H114 counter model](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp). The
trigger-out circuit is described by
[synthhacker, "S-triggers from the TR-707"](https://synthhacker.blogspot.com/2015/04/s-triggers-from-tr-707-drum-machine.html).
Details in [sources.md](sources.md).


# Roland TR-707: boot and firmware

Addresses are for MAME's dump (see [README.md](README.md)). Nothing here has been tried on a unit.

## Firmware images

The OS is a plain 16 KB image in IC13, at `$8000-$BFFF` and mirrored at `$C000-$FFFF`; the code runs in the upper
copy, so the image's first byte is the reset entry `$C000` and its last 22 bytes are the vectors `$FFEA-$FFFF`.
There is no header, no version string and no checksum. (code)

Roland's service notes list three OS versions and their parts (documented, service notes p.3):

| ID | Version | Part | Notes |
|---|---|---|---|
| R1 | Ver.0 | EPROM HN4827128G-25 | can re-initialise as at power-on when the pattern scale is changed during repeated STOP and START/CONTINUE |
| R2 | Ver.1 | EPROM HN4827128G-25, or mask ROM HN613128PE95 | as master, can send a stray F8 after more than 30 STOP/CONTINUE; as slave, can miss an F8 followed by STOP within 1 ms |
| R3 | Ver.2 | mask ROM HN613128PG24, from serial 533100 | Roland recommends Ver.2 or later as the spare |

### The three builds read

| ID | Build | Tag |
|---|---|---|
| B1 | **MAME's dump** (the OS image in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set). Not labelled. **Ver.2 or later**: it carries changes exactly where the service notes place the Ver.1 bugs, but no labelled Ver.1 or Ver.2 dump exists to compare, and the mechanism of the 30-repetition bug was not found. The file is described as a 27128 EPROM, which fits a Ver.2 EPROM upgrade of the kind [reported on the Yahoo tr-707 list](https://www.florian-anwander.de/yahoo/tr-707/1270.html) and [on MatrixSynth](https://www.matrixsynth.com/2010/07/roland-tr-707-rhythm-composer-drum.html) | inferred; not independently confirmed |
| B2 | **Ver.0**, as labelled by the owner who dumped it. Not in MAME's set; a different revision, not a bad copy of B1 | reported (the label); code (the differences below) |
| B3 | **TR-727 OS v1.0**, the image in MAME's `tr727` set | code |

All 200 functions pair one-to-one across the three. (code)

| ID | Pair | Differences | Tag |
|---|---|---|---|
| W1 | MAME's dump against **Ver.0** | 16 instruction runs in 6 functions. (1) MAME's dump adds three calls that reset the bar position when a pattern is chosen while stopped, and after a song select or a bulk transfer (`$C6B2`, `$C702`, `$E112`). (2) It ends a step on `>=` (BLT) where Ver.0 tests `=` (BNE, Ver.0 `$E8FB`): in Ver.0 a step index that overshoots (one step case advances it by a variable amount) indexes past the 8-entry step jump table (Ver.0 `$FE6A`; `$FE9D` in MAME's dump) into the bitmask data just after it, so the computed `JMP` leaves the code, and the HD6303 faults through its TRAP vector `$FFEE` = `$C000` (the reset entry) — a reboot that keeps only the pattern/song RAM. **This is the documented Ver.0 "re-initialise as at power-on"**; later builds' `>=` test cannot overshoot and so never trip it. (3) It defers a STOP that arrives during a MIDI clock tick (`$BB` bits 3-4). (4) It gives master F8 its own transmit slot (`$2FB1`) and sends FC through the priority slot. (5) It no longer echoes FE in MIDI sync. The factory demo data is byte-identical | code; only the final "runaway → undefined opcode → TRAP" hop inferred |
| W2 | MAME's dump against **TR-727 v1.0** | 6 runs in 3 places: the demo track ends (the 727 has one 75-bar demo on track I), the default receive map (727: notes 60-74), the test-mode LED-walk delay. Data: demo patterns, receive map, transmit Setting A (727: 60-74) and B, the flam-out tables. **No code tests which model it is.** The 727 v1.0 contains every change of W1 | code |
| W3 | Ver.0 filler | `$FF97-$FFE9` holds `00 00 FF FF` following address bit A1 exactly and is never referenced: a fill artefact of how it was programmed or read, not used by the firmware. The other two fill with `FF` | code |

- Leads for the Ver.1 master bug, not followed to the end: the transmit-ring writer has no full check and is not
  atomic; the stop routine's CLI re-enables interrupts inside the handlers that call it; and `$2FB0` is shared by
  the echo, FC and tape-mode F8. (code; consequences inferred)
- A TR-727 is [reported to run the 707 OS](https://www.florian-anwander.de/yahoo/tr-707/1270.html); the code agrees
  as far as checked (no model test, the same hardware addresses). (reported; not confirmed)

The handler addresses shift by small amounts between the builds: Ver.0's IRQ2, SCI, TOI and OCI handlers sit 25
bytes lower than MAME's dump's and its ICI handler 11 bytes lower; the 727's are all 6 bytes lower. (code)

## Boot sequence

The reset path (`$C000-$C114`) (code):

1. Read the LCD reset strobe twice and blank the LCD; stack at `$2FFF`.
2. Clear the on-chip RAM and `$2F50-$2FFF` (the work area; the stored data below `$2F50` is kept).
3. Set the cartridge latch to `$63FF` (A10 = A11 = 0); set up ports, timers and the serial port.
4. Run the memory check (below).
5. Select Track Play and track I; wait about 0.36 s (inferred) while the tick debounces the keys.
6. Mask interrupts and test the held keys (table below), then clear the key events, so a held key never reaches
   the main loop.
7. Render the display and enter the main loop at `$C11B`.

### Power-on key combinations

The code tests **exactly two** combinations, each with nothing else held; the first has two outcomes, depending on
the cartridge.

| ID | Hold at power-on | Effect | Documented? | Tag |
|---|---|---|---|---|
| K1 | **PATTERN CLEAR + INST SELECT**, no cartridge | the **test mode** (below) | yes (service notes p.8) | code (`$C089-$C0B3`); documented |
| K2 | **PATTERN CLEAR + INST SELECT with a cartridge inserted** (P54 low) | **`JMP $3000`: runs code from the cartridge RAM** instead of the test mode. MIDI and the tempo clock are off; the timer tick keeps scanning keys and refreshing the LEDs and LCD for it | **no** | code (`$C0AB-$C0B0`, byte-identical in all three builds) |
| K3 | **TRACK + GROUP A**, SHIFT not held | demo restore ("factory reset"): clears `$2000-$2EFF`, copies the demo from ROM, writes the validity word `$707A`. **It keeps the MIDI channel, OMNI and the receive note map** (`$2F00-$2F4F`) | the demo restore yes (owner's manual p.8); that the MIDI settings survive, no | code (`$C0B6-$C0F5`); documented |

Published versions of K3 name it "TRACK + PATTERN GROUP A"
([HKA Design install manual](https://www.hkadesign.org.uk/tr707expansion/tr707expansion-manual-rev2.pdf)) and
"TRACK WRITE + TRACK 1" ([Yahoo tr-707 list, msg 367](https://www.florian-anwander.de/yahoo/tr-707/367.html);
[Polynominal](https://www.polynominal.com/Roland-Tr707/index.html)). These are the same two keys, since GROUP A is
track I in the track modes (`$CB66`). (reported; code)

The ENTER + step 1-8 bank select of the
[HKA Design expansion](https://hkadesign.org.uk/tr707expansion.html) belongs to the microcontroller on that board,
which watches the switch matrix; the stock OS has no such combination. (reported; code)

### K2: the cartridge boot

- The branch is taken only when the cartridge-present line P54 is low; the CPU then jumps to `$3000`, the first
  byte of the cartridge window, and runs whatever the cartridge RAM holds there. (code)
- At this point the cartridge latch has A10 = A11 = 0. On the M-64C that makes the cartridge's bank line (A12) 0,
  so the **lower chip pair** is what runs at `$3000` — the boot half is fixed. What is **not** settled is which of
  the OS's two numbered banks (2 or 3) maps onto that A12 = 0 half: the host drives A10 for bank 2 and A11 for bank
  3, and how the main board folds those onto the cartridge's single A12 is not on the M-64C schematic;
  [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) models only A10. (code; schematic; the bank↔half mapping open)
- No document mentions it. A cartridge of patterns run as code would do whatever those bytes decode to; treat the
  combination as unsafe with a data cartridge inserted. (inferred)

### K1: the test mode

Documented in the service notes (p.8-9); the code (`$EE98-$F06A`) agrees step for step:

| ID | Step | What the code does | Tag |
|---|---|---|---|
| T1 | LED walk | one LED at a time (main keys 1-16, then the scale and group LEDs; the cartridge LED red and green alternately); ENTER advances | code; documented |
| T2 | All on | every LED and all 26 LCD bytes; ENTER advances | code; documented |
| T3 | Keys and accent | clears the dot matrix, then for ever shows held keys 1-16 on the bass-drum row and 17-32 on the snare row, and the accent reading 1-16 in the digits | code; documented |
| T4 | Accent trim | uses the T3 reading (trimmers TM2, TM3) | documented (service notes p.9) |

- **No exit except power-off, no hidden further step, MIDI off** (serial interrupts disabled). It writes only the
  on-chip RAM, the stack area (already cleared) and hardware latches: **non-destructive**. (code)
- T3 clears only the dot matrix (`$E0-$F3`); the annunciators lit in T2 (LCD addresses 23-25) stay lit, where the
  service notes say the whole LCD clears (`$EF4E-$EF5C`). (code; the visible result inferred)
- The service notes' 32 numbered buttons map as: 1-16 main keys, 17 SHIFT, 18 START, 19 STOP/CONT, 20 PATTERN
  CLEAR, 21 SCALE, 22 LAST STEP, 23 INST SELECT, 24 SHUFFLE/FLAM, 25 TEMPO, 26 TRACK, 27 PATTERN, 28-31 GROUP A-D,
  32 ENTER. (code, table `$F06B`; key names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)))
- Ver.0 and the 727 run the same test mode; only the T1 step delay differs (707 `$7000` loops, 727 `$4000`).
  (code)

### The memory check

Run at every boot, after a cartridge bank change and after every bulk SysEx exchange (`$D916-$D984`) (code):

- It passes when `$2E00` holds `$707A`, the four track-end words never decrease, and the last is at most 998.
- On failure it rewrites the validity word, sets **MIDI channel 10, OMNI off and the factory receive map**, zeroes
  the track ends (in the *selected* bank, which may be a cartridge bank) and clears bits 6-7 of the four group-end
  attribute bytes `$2E4F`, `$2E5F`, `$2E6F`, `$2E7F`.
- **Patterns are never checked or cleared, and there is no checksum anywhere.**
- The validity word is always read from internal RAM, so **selecting a cartridge bank with bad track ends also
  resets the internal MIDI settings** (`$CC2A`, `$D91C`). (code; consequence inferred)

## Firmware update

There is no loader of any kind: no SysEx, tape or cartridge route writes program memory, and nothing reached over
MIDI can reboot the unit into another mode. An update is a **chip swap**: Ver.0 and Ver.1 units carry a 27128
EPROM, and Ver.2 EPROM copies are [reported](https://www.florian-anwander.de/yahoo/tr-707/1270.html) as an upgrade.
(code; the parts documented, the upgrade reported.) Because the reset path has no ROM self-check, a modified image
would run as burned (code), and recovery is putting the old chip back (inferred). Whether IC13 is socketed on a
given unit was not checked.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which build a given unit has: the IC13 part (EPROM HN4827128 = Ver.0 or Ver.1; HN613128PE95 = Ver.1; HN613128PG24 = Ver.2) and the serial number tell it |
| Q2 | The Ver.1 master bug (an extra F8 after more than 30 STOP/CONTINUE): run Ver.0 and MAME's dump in an emulator as master and log the serial output |
| Q4 | With an M-64C: which cartridge half is bank 2 and which bank 3, and which appears at `$3000` at boot (K2). An M-64C schematic is [reported on the midibox forum](https://forum.midibox.org/t/yamaha-data-cartridges/6060) to have been in the Yahoo tr-707 group's files |
| Q5 | Test mode T3: do the annunciators stay lit on a unit? |
| Q6 | Any labelled Ver.1 or Ver.2 dump, to settle which MAME's dump is |


# Roland TR-707: file and filesystem formats

What user data the TR-707 stores and how. The firmware image is in [boot-and-firmware.md](boot-and-firmware.md);
the handshake that carries a dump over MIDI is in [midi-documented.md](midi-documented.md) and
[midi-undocumented.md](midi-undocumented.md). Addresses are for MAME's dump (see [README.md](README.md)).

Everything here is read from the code. The decoders written for this read have been run only on the ROM's own
factory demo data and on their own encoders: **no dump, tape or cartridge from a real unit has been decoded yet.**

## Storage

| ID | Medium | What it holds | How it is reached | Tag |
|---|---|---|---|---|
| F1 | Battery RAM, 4 KB at `$2000-$2FFF` | 64 patterns, 4 tracks, the MIDI settings, work RAM | directly by the CPU | documented; code |
| F2 | M-64C RAM cartridge | two banks, each the same 3,840-byte layout as `$2000-$2EFF` | one bank at a time through the window `$3000-$3EFF`; **played and edited in place** | code |
| F3 | SysEx bulk dump | `$2000-$2EFF`, 15 blocks of 256 bytes | MIDI (below) | documented; code |
| F4 | Tape | `$2000-$2EFF` with a file number | tape save / load / verify (below) | documented; code |
| F5 | Voice ROMs | the factory sounds; not writable | the voice board's address counters, not the CPU | documented; code |

What travels, by SysEx, tape or cartridge copy, is exactly `$2000-$2EFF` in address order. The tempo (an analogue
knob), the sync mode, transmit-notes mode and table A/B are not stored anywhere. (code)

## Formats

### Battery RAM

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `$2000-$27FF` | pattern step bytes in two planes. Pattern p = group × 16 + n (group A-D = 0-3); plane 0 at `$2000 + $200·group + $10·n + step`, plane 1 at plane 0 + `$100` | code |
| R2 | `$2800-$29FF` | step nibbles at `$2800 + $10·(p mod 32) + step`; groups A and B in the low nibble, C and D in the high nibble | code |
| R3 | `$2A00-$2DE5` | 998 track bars, one byte each = that bar's pattern (for a chain, its first pattern); the four tracks follow one another | code |
| R4 | `$2DE6-$2DED` | four big-endian cumulative bar counts (the ends of tracks I-IV) | code |
| R5 | `$2E00-$2E01` | validity word `$707A` (the 727 uses the same word) | code (`$C0EC`, `$D91F`) |
| R6 | `$2E40-$2E7F` | attribute A, one byte per pattern: bits 0-3 last step − 1; bits 4-5 scale; bit 6 "the next pattern is chained to this one"; bit 7 is **masked off on read, so it has no field meaning** | code |
| R7 | `$2E80-$2EBF` | attribute B, one byte per pattern: bits 0-1 flam interval, bit 3 flam on; bits 4-5 shuffle amount, bit 7 shuffle on; bits 2 and 6 never set | code |
| R8 | `$2DEE-$2DFF`, `$2E02-$2E3F`, `$2EC0-$2EFF` | never referenced by the code, but carried in every dump, tape save and cartridge copy | code (operand census); inferred (indexed accesses cannot all be enumerated) |
| R9 | `$2F00` / `$2F01` | MIDI channel − 1 (factory 9, i.e. channel 10) / OMNI | code (`$D243`, `$EA27`) |
| R10 | `$2F10-$2F4F` | receive note map, notes 35-98: main-key index 0-15; `$10` or above = none | code |
| R11 | `$2F50-$2FFF` | work RAM, cleared at every reset: MIDI-out velocity and note slots, the receive ring `$2F60` (read pointer `$2F82`, write pointer `$2F83`), the transmit ring `$2F90`, the priority bytes `$2FB0` / `$2FB1`, the stack | code (`$C01C`) |

R9-R10 lie outside every dump, tape save and cartridge bank. (code)

### Step encoding

Bit i of plane 0 OR plane 1 fires trigger line i; plane 1 alone selects the second sound of the pair through the
voice-select latch. Line names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); the
rest code.

| ID | Bit | Line | Plane 0 only | Plane 1 only | Both planes |
|---|---|---|---|---|---|
| E1 | 0 | BD | BD1 | BD2 | not written by the panel |
| E2 | 1 | SD | SD1 | SD2 | flam (plays SD2, or SD1 after SHIFT + INSTRUMENT, a toggle lost at power-off) |
| E3 | 2-4 | LT / MT / HT | the tom | never written | flam |
| E4 | 5 | HH | closed | open | — |
| E5 | 6 | RS / CB | rim shot (also the trigger out) | cowbell | — |
| E6 | 7 | HCP / TAMB | hand clap | tambourine | — |

The step nibble: bits 0-1 accent (0 none, 1 weak, 2 strong; 3 never occurs), bit 2 crash, bit 3 ride. Main keys
map to step bits through the table at `$FEC9`. How a flam is stored (both planes) and the per-pattern flam enable
(attribute B bit 3, set by every flam write) are undocumented; the flam itself is documented (owner's manual p.20).
(code)

### Pattern attributes

| ID | Field | Values | Tag |
|---|---|---|---|
| A1 | Scale | 0: 6 clocks per step (16ths), 1: 3 (32nds), 2: 8 (8th triplets), 3: 4 (16th triplets), at 24 clocks per quarter note (table `$FE99`) | code; note values inferred |
| A2 | Shuffle | scales 0-1 only, as documented. Delays the odd steps by 1 / 2 / 3 / 4 clocks on scale 0 (58, 67, 75, 83 %), or 1 / 1 / 2 / 2 on scale 1, so settings 2 and 3, and 4 and 5, are the same there. **Timing only**: the manual describes the bounce as a change in volume, and no accent change was found (`$E882-$E8B7`, tables `$FF46` / `$FF4A`) | code |
| A3 | Flam | second hit = the same voices at accent + 3, after 8 / 11 / 15 / 20 trigger-phase passes: **19.6, 28, 39.2, 53.2 ms** ((N − 1) × 2.8 ms), whatever the tempo (`$DD82-$DD97`, table `$FF3E`). [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) gives N × 2.8 ms for the 727 (reported); only a timing on a unit will settle it | code |
| A4 | Chains | attribute A bit 6 links patterns within a group; a track bar stores the chain's first pattern | code |
| A5 | Tap-write quantise | per scale, thresholds 4 / 2 / 5 / 3 clocks: each hit goes to the nearer step (`$C995`, table `$FEFC`) | code |

### SysEx bulk dump

| ID | Item | Format | Tag |
|---|---|---|---|
| X1 | Message | `F0 41 52 02 <40+b> <512 bytes> <cs> F7` | code (`$E639-$E6BD`) |
| X2 | Block | b = 0-14 is RAM `$2000 + $100·b`; the byte after the opcode is the format byte and must be `02` | code |
| X3 | Data | each RAM byte as two bytes, **low nibble first** | code |
| X4 | Checksum | (− sum of the 512 data bytes) AND `$7F` | code |
| X5 | Whole dump | 15 blocks, 3,840 bytes of RAM, `$2000-$2EFF`; no MIDI settings | code |

How the handshake and the receiver behave (blocks in any order, written before the checksum is tested, no
timeouts) is in [midi-undocumented.md](midi-undocumented.md#sysex-how-the-bulk-dump-really-behaves).

### Tape

No Roland document gives the format; all of it is from the code. Frequencies follow from E = 1 MHz.

| ID | Item | Format | Tag |
|---|---|---|---|
| T1 | Tones | FSK on P25 from output compare 2: **1,196 Hz** (half-period 418 µs, "long") and **2,392 Hz** (209 µs, "short") | code; frequencies inferred |
| T2 | Pilot | 32,768 short half-cycles (6.85 s) | code (`$F258-$F2E2`) |
| T3 | Byte framing | start bit 0 (4 long halves), 8 data bits LSB first (0 = 4 long halves, 1 = 8 short halves), stop bit 1; 1,672 µs per bit, about 598 bit/s | code |
| T4 | Header | the two 7-segment codes of the file number | code |
| T5 | Body | 15 × (256 bytes from `$2000` + a checksum byte, (− sum) AND `$FF`): 3,857 bytes, about 71 s | code |
| T6 | Source | always internal RAM, whatever bank is selected | code |
| T7 | Load / verify | waits for 64 pilot cycles, matches the file number (showing P while passing others), verify compares instead of writing, main key 1 aborts, `Err` on error. Serial interrupts are off while it runs (the documented "MIDI ignored in tape mode"); it works only from internal sync (`$F08B-$F190`) | code |
| T8 | Load decode timing | the file-load decoder is a polled busy-wait (distinct from the interrupt-driven tape-sync decoder): at E = 1 MHz its edge-poll loop is 11 µs, and a bit is called short-vs-long by whether the sum of two half-periods falls under a 48-loop (~528 µs) threshold — between a short pair (418 µs) and a long pair (836 µs). It resyncs the level every 28 µs. Byte-identical across the three builds | code; cycle counts from the CPU datasheet (reported) |

The same tones serve tape sync: stopped, a 1,196 Hz pilot; running (internal or DIN), 2,392 Hz for the half-cycle
after each tick. The decoder counts two short periods as a tick and two long as clock high; an edge serviced more
than 100 µs late is not classified (`$ED2B-$ED47`, `$E78C-$E799`, `$E7A2-$E80D`). (code)

### M-64C cartridge

| ID | Item | Behaviour | Tag |
|---|---|---|---|
| M1 | Sensing and protect | present only by P54 (low = inserted). No verify, no checksum. The write-protect switch is **on the cartridge** (SW1, gating the write-enable line) with **no sense line back to the host**, which is why the firmware reads no protect state | code; protect switch documented (M-64C owner's manual schematic) |
| M2 | Banks | bank code `$A9` = 0 internal (bank 1), 4 = bank 2 (red LED), 8 = bank 3 (green LED); the host drives CPU address line A10 for bank 2 and A11 for bank 3 on a trigger write. Each bank holds the 3,840-byte layout of `$2000-$2EFF` at `$3000-$3EFF` and is **played and edited in place** (every accessor subtracts `$F000`) | code; LED colours documented (owner's manual p.35) |
| M6 | Cartridge hardware | the M-64C is **8 KB = four 2K×8 static RAMs selected by a 3-to-8 decoder**: on the cartridge A0–A10 address within a chip and **A11/A12 are the bank/chip selects**, so cartridge A10 is an ordinary address line, not a bank line. The host's two bank bits (A10, A11) therefore map onto the cartridge's single bank line (A12) through the main board — a mapping the M-64C schematic does not show | documented (M-64C owner's manual schematic); the host→cartridge mapping inferred |
| M3 | Copy | SHIFT + COPY + key 1/2/3 + ENTER in Track Play: the destination is the selected bank, the source is the key's bank; `$F00` bytes; no validity check after loading into internal RAM (`$CF6F-$D03E`) | code |
| M4 | Pulling the cartridge | while a cartridge bank is selected: stops, returns to bank 1 (`$EB6A`) | code |
| M5 | Selecting a bad bank | the memory check runs on a bank change; bad track ends there reset the **internal** MIDI settings ([boot-and-firmware.md](boot-and-firmware.md#the-memory-check)) | code |

A TR-909 uses the same M-64C, but its bank layout (4,096 bytes) differs, so a cartridge written by one model is not
usable on the other (inferred; see [the comparison](compare-tr-707-808-909.md)).

### Voice ROMs

The format only; no sample data is in this repo. Read from the four TR-707 voice ROMs (32 KB each); the layout
agrees with the map on the [HKA Design TR-707 expansion page](https://hkadesign.org.uk/tr707expansion.html) and
the voice-ROM tool in [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765)
(reported).

| ID | Item | Format | Tag |
|---|---|---|---|
| V1 | Encoding | 8-bit unsigned PCM, centred on `$80`, mono, no header, no compression | code |
| V2 | Slots | eight 8 KB slots: slot n at n × `$2000`, slots 0-3 in IC34, 4-7 in IC35 | code |
| V3 | Interleave | slots 0, 1, 6, 7 hold two sounds each on even and odd bytes (4,096 samples each); slots 2-5 hold one sound (8,192 samples) | code |
| V4 | Rates | the toms at 12.5 kHz, everything else at 25 kHz; the voice board updates each voice every 40 µs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); documented (service notes p.7) |
| V5 | Byte order | the dumps are already in playing order (no swap of two address lines gives a better-ordered stream) | code |
| V6 | Cymbals | IC19 crash, IC22 ride: one sound each over the whole 32 KB at 25 kHz. The ROMs hold 8-bit data of which the board plays only D7-D2 (a 6-bit DAC); the low bits look like real data, not filler | code; 6-bit DAC reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); low bits inferred |

| ID | Slot | ROM | Sound(s) | Rate | Length played |
|---|---|---|---|---|---|
| S1 | 0 | IC34 `$0000` | BD1 (even bytes) / BD2 (odd) | 25 kHz | 91 ms each |
| S2 | 1 | IC34 `$2000` | SD1 / SD2 | 25 kHz | 138 / 143 ms |
| S3 | 2 | IC34 `$4000` | low tom | 12.5 kHz | about 652 ms |
| S4 | 3 | IC34 `$6000` | mid tom | 12.5 kHz | about 652 ms |
| S5 | 4 | IC35 `$0000` | high tom | 12.5 kHz | about 652 ms |
| S6 | 5 | IC35 `$2000` | hi-hat, one sample for closed and open | 25 kHz | 328 ms |
| S7 | 6 | IC35 `$4000` | rim shot / cowbell | 25 kHz | 68 / 159 ms |
| S8 | 7 | IC35 `$6000` | hand clap / tambourine | 25 kHz | 160 / 161 ms |
| S9 | — | IC19 | crash | 25 kHz | 1,255 ms |
| S10 | — | IC22 | ride | 25 kHz | 1,281 ms |

Lengths are each sound's length as found in the ROM data (code). **BD1 and BD2 are one recording with a
different attack** (correlation 0.993; they differ in samples 78-233). The hi-hat is still sounding at the end of
its 8 KB slot, so an open hat ends with the sample; whether the analogue envelope has closed by then is open. The
closed/open difference is the hat's envelope, not the data. (code; the envelope point inferred)

The TR-727's four voice ROMs were not available; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) marks them as not dumped.


# Roland TR-707 and TR-727: menu map

There are no menus. The unit is always in one of five modes: **TRACK PLAY, TRACK WRITE, PATTERN PLAY, STEP WRITE, TAP
WRITE**, named on the LCD. Four habits explain most surprises:

- **Modes are changed while stopped.** Running, only STEP WRITE and TAP WRITE swap with each other; TRACK and PATTERN
  do nothing.
- **The same buttons mean different things by mode**, and again while running. [Buttons by mode](#buttons-by-mode)
  has both tables.
- **Function pages last only while SHIFT is held.** Let go before ENTER and nothing happens.
- **Sync, MIDI, cartridge and tape are reached only from TRACK PLAY, stopped.**

This one map covers both models. The TR-727's version 1.0 program has the same panel code; it differs in voice
names ([Voices](#voices)), the demo, the factory MIDI notes and the voice behind the trigger socket.

No unit was examined: everything is from the owner's manuals, the service notes and an off-line read of the program
([which build](README.md)). Where those disagree, both are given. The format is explained in
[the template](../TEMPLATE/menu-map.md).

## Panel

Labels with an outlined background are the functions you get while holding SHIFT. The map uses the label for the
function: `SHIFT+COPY` is SHIFT held, then main key 11.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Main keys 1–16 | pads, pattern numbers, steps or voices, by mode. With SHIFT: 1–9 and 10 (= 0) are digits, 11 COPY, 12 INSERT, 13 DELETE, 14 SAVE, 15 VERIFY, 16 LOAD | pads only: notes, in TRACK PLAY ([note map](midi-documented.md)) | documented; code |
| C2 | TRACK | TRACK PLAY. With SHIFT: TRACK WRITE | none | documented; code |
| C3 | PATTERN | PATTERN PLAY. With SHIFT: STEP WRITE, or swaps STEP and TAP WRITE | none | documented; code |
| C4 | PATTERN GROUP A–D | the group of 16 patterns. With SHIFT: TRACK NUMBER I–IV | track only: `F3 00` to `F3 03`, TRACK PLAY stopped | documented; code |
| C5 | START | starts from the beginning. Ignored while running | `FA`, in MIDI sync only | documented; code |
| C6 | STOP/CONT | stops; when stopped, goes on from where it stopped | `FC` and `FB`, in MIDI sync only | documented; code |
| C7 | ENTER (ACCENT) | ends an entry; writes a bar in TRACK WRITE; the accent in the write modes and on pads. With SHIFT: CARTRIDGE, next memory bank | none | documented; code |
| C8 | SHIFT | hold for the outlined functions. Does nothing while running, except in STEP WRITE and TAP WRITE | none | documented; code |
| C9 | CLEAR | hold with a key to erase: a pattern, a voice or a track | none | documented; code |
| C10 | SCALE (BACK) | write modes: steps per beat, four choices. Track modes: one bar back | none | documented; code |
| C11 | LAST STEP (FWD) | write modes: hold with a key for the pattern's length. Track modes: one bar on | none | documented; code |
| C12 | INSTRUMENT/GUIDE (LAST MEAS) | write modes: hold with a key to choose the voice; in TAP WRITE, running, the guide sound on and off. Track modes: the last bar | none | documented; code |
| C13 | SHUFFLE/FLAM | hold with a key for shuffle, flam interval, or a flam on a pad. With SHIFT: MIDI CH | none | documented; code |
| C14 | TEMPO/MEAS | track modes: digits show the tempo or the bar. With SHIFT: SYNC MODE | none | documented; code |
| C15 | TEMPO knob, ACCENT slider, level sliders, VOLUME | sound and speed; no effect on the state | none | documented |
| C16 | START/STOP pedal socket (rear) | stopped: starts from the beginning. Running: stops. It never continues | none | documented; code |
| C17 | Cartridge slot | an M-64C adds banks 2 and 3 | none | documented |

### The LCD

| ID | Indicator | Meaning | Tag |
|---|---|---|---|
| D1 | Grid, 10 rows × 16 steps | the selected pattern. Most rows hold two voices: a steady dot is one, a flashing dot the other ([Voices](#voices)). On the ACCENT row steady is strong, flashing is weak. A flam is steady | documented; code |
| D2 | Three digits with MEASURE | the bar number; blank in TRACK PLAY if the track is empty (TRACK WRITE shows 1) | documented; code |
| D3 | Three digits with TEMPO | beats per minute, or the clock source: `S-d` DIN, `S-t` tape, `S-n` MIDI | documented; code |
| D4 | Mode words | TRACK PLAY, TRACK WRITE, PATTERN PLAY, STEP WRITE or TAP WRITE | documented; code |
| D5 | TRACK I–IV | the selected track. Lit in all modes, the pattern modes too | documented; code |
| D6 | Triangle beside a row | STEP WRITE only: the voice the step keys write. Flashing = normal, steady = flam | documented; code |
| D7 | `---` | entry refused; release SHIFT | documented; code |

The track modes start on MEASURE. The pattern modes always show TEMPO, and TEMPO/MEAS does nothing there. [code]

### The LEDs

| ID | LED | Meaning | Tag |
|---|---|---|---|
| L1 | Main keys, not writing steps | the selected pattern blinks with the tempo clock; the rest of a block or chain is steady. With an outside clock that has stopped, the blink should stop too | documented; code; inferred (the stopped blink) |
| L2 | Main keys, STEP WRITE running | the written steps of the chosen voice; accents too | documented; code |
| L3 | Main keys, running | a light walks along the steps. It **inverts** the LED it passes, so a lit one goes dark for a moment | documented (the light); code |
| L4 | Main keys, SHUFFLE/FLAM held in STEP WRITE | the settings: shuffle on 1–5, flam interval on 9–13 | documented; code |
| L5 | PATTERN GROUP | the group of the selected pattern | documented; code |
| L6 | Scale | the scale of the pattern shown, in every mode | documented; code |
| L7 | CARTRIDGE | dark = bank 1 (internal), red = bank 2, green = bank 3 | documented; code |
| L8 | All dark | tape working, key assignment open, or a [bulk dump](midi-undocumented.md) under way or stuck | documented (tape, key assignment); code |

### Voices

| ID | LCD row | Keys | TR-707: steady, flashing | TR-727: steady, flashing | Tag |
|---|---|---|---|---|---|
| V1 | 1 | 16, 15 | ride, crash cymbal | star chime, quijada | documented; code |
| V2 | 2 | 12 or 13, 14 | closed, open hi-hat | short, long whistle | documented; code |
| V3 | 3 | 10, 11 | hand clap, tambourine | cabasa, maracas | documented; code |
| V4 | 4 | 8, 9 | rim shot, cowbell | hi, low agogo | documented; code |
| V5 | 5 | 7 | hi tom | low timbale | documented; code |
| V6 | 6 | 6 | mid tom | hi timbale | documented; code |
| V7 | 7 | 5 | low tom | low conga | documented; code |
| V8 | 8 | 3, 4 | snare 1, 2 | mute, open hi conga | documented; code |
| V9 | 9 | 1, 2 | bass drum 1, 2 | hi, low bongo | documented; code |
| V10 | 10 | ENTER | accent | accent | documented; code |

Two voices of one row can't share a step. Flams are for keys 3–7.

## Overview

```mermaid
stateDiagram-v2
    off --> track_play_stopped: power on
    track_play_stopped --> track_play_running: START
    track_play_stopped --> sync: SHIFT+SYNC MODE
    track_play_stopped --> midi: SHIFT+MIDI CH
    track_play_stopped --> cartridge: SHIFT+COPY
    track_play_stopped --> tape: SHIFT+SAVE, VERIFY, LOAD
    track_play_stopped --> track_write: SHIFT+TRACK
    track_play_stopped --> pattern_play: PATTERN
    track_play_stopped --> step_write: SHIFT+PATTERN
    step_write --> tap_write: SHIFT+PATTERN
    off --> test: CLEAR+INSTRUMENT held
```

When stopped, TRACK leads back to TRACK PLAY from every mode.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `track-play.stopped` | TRACK PLAY, the track number, the bar number with MEASURE. After power-on: track I, bar 1, bank 1 | (home) | the track, the bar, the memory bank; pads can be played | documented; code (power-on) |
| S2 | `track-play.running` | the bar number counts; the light walks; the LEDs show the pattern of each bar | START | nothing. Pads can be played on top | documented; code |
| S3 | `track-play.bar-number` | the digits you type, with MEASURE | SHIFT+digit | the bar to go to | documented; code |
| S4 | `sync.din` | TRACK PLAY, `S-d` with TEMPO | SHIFT+SYNC MODE | clock, start and stop come from DIN SYNC | documented; code |
| S5 | `sync.tape` | `S-t` with TEMPO | SHIFT+SYNC MODE x2 | clock from the tape socket | documented; code |
| S6 | `sync.midi` | `S-n` with TEMPO | SHIFT+SYNC MODE x3 | clock, start and stop come from MIDI | documented; code |
| S7 | `midi.settings` | left digit `n`, then the channel. **A bar above the `n` = OMNI on** | SHIFT+MIDI CH | channel (main key 1–16); OMNI (ENTER); **without any display**: send notes instead of sounding (INSTRUMENT), note table A or B for sending (LAST STEP) | documented; code |
| S8 | `midi.key-assign` | main key and group LEDs all dark; the LCD still shows `n` and the channel | SHIFT+MIDI CH, SHIFT+MIDI CH | which received notes play which voice | documented; code (the LCD) |
| S9 | `cartridge.copy` | `-` and the selected bank, which is the **destination**; with a source chosen, source-destination, as `1-2` | SHIFT+COPY | the source bank (main key 1–3) | documented; code |
| S10 | `tape.save` | left digit `S`, then the file number if you type one | SHIFT+SAVE | file number 1–99, or none | documented; code |
| S11 | `tape.verify` | left digit like a `U`, then the file number | SHIFT+VERIFY | file number, or none = the first found | documented; code |
| S12 | `tape.load` | left digit `L`, then the file number | SHIFT+LOAD | file number, or none = the first found | documented; code |
| S13 | `tape.working` | all LEDs dark; dots run along the fifth row. Reading: `P` = passing another file, `F` = found, `Err` = error | SHIFT+SAVE, ENTER | nothing; the panel and MIDI are dead but for main key 1 | documented; code |
| S14 | `track-write.stopped` | TRACK WRITE, the track, the bar number | SHIFT+TRACK | the pattern for each bar | documented; code |
| S15 | `track-write.running` | the selected pattern loops; **the bar number doesn't move** until ENTER | SHIFT+TRACK, START | as stopped | documented; code |
| S16 | `track-write.bar-number` | the digits you type | SHIFT+TRACK, SHIFT+digit | the bar to go to | documented; code |
| S17 | `track-write.copy` | the current bar, then the bars you type. COPY pressed again, SHIFT still held: the **number of free bars** in memory | SHIFT+TRACK, SHIFT+COPY | first bar, ENTER, last bar; LAST MEAS can stand for a number | documented; code (when the free bars show) |
| S18 | `track-write.insert` | no change | SHIFT+TRACK, SHIFT+INSERT | nothing; it inserts the selected pattern or chain | documented; code (no change) |
| S19 | `track-write.delete` | the bar number, then what you type | SHIFT+TRACK, SHIFT+DELETE | the last bar to delete, or LAST MEAS; none = this bar only | documented; code |
| S20 | `pattern-play.stopped` | PATTERN PLAY, the tempo, the pattern on the grid | PATTERN | the pattern, or a block (two keys together) | documented; code |
| S21 | `pattern-play.running` | the light walks; the pattern loops | PATTERN, START | the next pattern or block; it takes over when the present one ends | documented; code |
| S22 | `step-write.stopped` | STEP WRITE, the triangle flashing at the chosen voice, the selected **pattern** on the key LEDs | SHIFT+PATTERN | which pattern; erase and chain; scale, length, shuffle, flam, voice. **No steps** | documented; code |
| S23 | `step-write.running` | STEP WRITE, the **steps** of the chosen voice on the key LEDs, the light walking over them | SHIFT+PATTERN, START | steps 1–16 of the chosen voice; voice, scale, length, shuffle, flam | documented; code |
| S24 | `step-write.copy` | the pattern to copy from: the grid and LEDs follow your choice | SHIFT+PATTERN, SHIFT+COPY | the source (group and main key) | documented; code |
| S25 | `tap-write.stopped` | TAP WRITE, no triangle, the selected pattern on the key LEDs | SHIFT+PATTERN, SHIFT+PATTERN | as `step-write.stopped` | documented; code |
| S26 | `tap-write.running` | TAP WRITE, the light walking; what you tap appears on the grid | SHIFT+PATTERN, SHIFT+PATTERN, START | hits, accents and flams in time; scale and length | documented; code |
| S27 | `tap-write.copy` | as `step-write.copy` | SHIFT+PATTERN, SHIFT+PATTERN, SHIFT+COPY | the source | documented; code |
| S28 | `test.leds` | one LED after another, round and round | power-on: CLEAR+INSTRUMENT | nothing | documented; code |
| S29 | `test.all-on` | all LEDs and the whole LCD lit | power-on: CLEAR+INSTRUMENT, ENTER | nothing | documented; code |
| S30 | `test.keys` | a dot for each button held, on LCD rows 8 and 9; the digits read the ACCENT slider as 1–16 | power-on: CLEAR+INSTRUMENT, ENTER, ENTER | nothing | documented; code |
| S31 | `cartridge-boot` | unknown: the unit runs whatever the cartridge holds | power-on: CLEAR+INSTRUMENT | unknown | code |

**Where am I?** The mode word and whether the light walks settle most cases. Two things don't show:

- The clock source is kept through every mode change and shows only on the TEMPO display. If START does nothing, press
  TRACK, then TEMPO/MEAS: `S-d` or `S-n` means the unit is waiting for another machine. Only switching off or SHIFT+SYNC
  MODE ends it (tape sync also ends with STOP, at the end of the track and when the cartridge is pulled). [code]
- Sending notes instead of sounding has no indicator: silent playing in TRACK PLAY may be that. It is off again after
  switching on. [code]

## Moves

`SHIFT+digit` means main keys 1–10 while SHIFT stays down. On every page opened with SHIFT, hold it until ENTER. With
an outside clock selected, a move to `track-play.stopped` ends in the matching `sync` state, and the digits may show the
bar instead of `S-d`, `S-t` or `S-n` until you press TEMPO/MEAS.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `track-play.stopped` | always track I, bar 1, bank 1, internal clock | none | documented; code |
| M2 | `off` | power-on: TRACK+TRACK NUMBER I | `track-play.stopped` | **erases everything** and restores the demo (H1) | none | documented; code |
| M3 | `off` | power-on: CLEAR+INSTRUMENT | `test.leds` | no cartridge in the slot | none | documented; code |
| M4 | `off` | power-on: CLEAR+INSTRUMENT | `cartridge-boot` | with a cartridge in the slot (H2) | none | code (`$C0AB`) |
| M5 | `test.leds` | ENTER | `test.all-on` | | none | documented; code |
| M6 | `test.all-on` | ENTER | `test.keys` | | none | documented; code |
| M7 | `test.*`, `cartridge-boot` | power-off | `off` | the test has no other way out | none | documented; code; inferred (from `cartridge-boot`) |
| M8 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped` | TRACK | `track-play.stopped` | at bar 1 | none | documented; code (`$C64A`) |
| M9 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped`, `sync.*` | SHIFT+TRACK | `track-write.stopped` | at bar 1 | none | documented; code |
| M10 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `step-write.stopped`, `tap-write.stopped`, `sync.*` | PATTERN | `pattern-play.stopped` | | none | documented; code |
| M11 | `track-play.stopped`, `track-write.stopped`, `pattern-play.stopped`, `tap-write.stopped`, `sync.*` | SHIFT+PATTERN | `step-write.stopped` | always STEP WRITE first. Coming from a track mode, **you now edit the pattern of the current bar** (H9) | none | documented; code |
| M12 | `step-write.stopped` | SHIFT+PATTERN | `tap-write.stopped` | | none | documented; code |
| M13 | `step-write.running` | SHIFT+PATTERN | `tap-write.running` | keeps running | none | documented; code |
| M14 | `tap-write.running` | SHIFT+PATTERN | `step-write.running` | keeps running | none | documented; code |
| M15 | `track-play.stopped` | START | `track-play.running` | from bar 1; nothing if the track is empty | none | documented; code |
| M16 | `track-play.stopped` | STOP/CONT | `track-play.running` | from the bar shown | none | documented; code |
| M17 | `track-play.running` | STOP/CONT | `track-play.stopped` | internal clock or tape sync; tape sync ends with it | none | documented; code |
| M18 | `track-play.running` | end of track | `track-play.stopped` | it stops by itself, back at bar 1 | none | documented; code |
| M19 | `track-write.stopped` | START | `track-write.running` | STOP/CONT goes on from where it stopped | none | documented; code |
| M20 | `track-write.running` | STOP/CONT | `track-write.stopped` | | none | documented; code |
| M21 | `pattern-play.stopped` | START | `pattern-play.running` | as M19 | none | documented; code |
| M22 | `pattern-play.running` | STOP/CONT | `pattern-play.stopped` | | none | documented; code |
| M23 | `step-write.stopped` | START | `step-write.running` | as M19 | none | documented; code |
| M24 | `step-write.running` | STOP/CONT | `step-write.stopped` | | none | documented; code |
| M25 | `tap-write.stopped` | START | `tap-write.running` | as M19 | none | documented; code |
| M26 | `tap-write.running` | STOP/CONT | `tap-write.stopped` | | none | documented; code |
| M27 | `track-play.stopped` | SHIFT+SYNC MODE | `sync.din` | | none | documented; code |
| M28 | `sync.din` | SHIFT+SYNC MODE | `sync.tape` | | none | documented; code |
| M29 | `sync.tape` | SHIFT+SYNC MODE | `sync.midi` | | none | documented; code |
| M30 | `sync.midi` | SHIFT+SYNC MODE | `track-play.stopped` | internal clock; the digits show the tempo | none | documented; code |
| M31 | `sync.midi` | MIDI start | `track-play.running` | MIDI sync starts the other modes too. The panel's START, STOP/CONT and the pedal are ignored | `FA`; with no clock it starts but doesn't move | documented; code (`$EC54-$EC5E`) |
| M32 | `sync.din` | DIN start | `track-play.running` | the start line goes high; panel and pedal are ignored | none | documented; code (`$EC54-$EC5E`) |
| M33 | `sync.tape` | START | `track-play.running` | press it before the pilot tone changes | none | documented; code |
| M34 | `track-play.stopped`, `sync.*` | SHIFT+digit | `track-play.bar-number` | | none | documented; code |
| M35 | `track-play.bar-number` | ENTER | `track-play.stopped` | at that bar; a number past the end gives the last bar | none; but see N3 | documented; code |
| M36 | `track-play.bar-number` | release SHIFT | `track-play.stopped` | cancelled, the old bar | none | code |
| M37 | `track-play.stopped`, `sync.*` | SHIFT+MIDI CH | `midi.settings` | | none | documented; code |
| M38 | `midi.settings` | release SHIFT | `track-play.stopped` | changes are kept at once | none | code |
| M39 | `midi.settings` | SHIFT+MIDI CH | `midi.key-assign` | the second press; SHIFT may then be released | none | documented; code |
| M40 | `midi.key-assign` | ENTER | `track-play.stopped` | the only way out | none | documented; code |
| M41 | `midi.key-assign` | CLEAR | same | empties the whole note map (H8) | none | documented; code |
| M42 | `midi.key-assign` | INSTRUMENT | same | puts the factory note map back | none | documented; code |
| M43 | `track-play.stopped`, `sync.*` | SHIFT+COPY | `cartridge.copy` | | none | documented; code |
| M44 | `cartridge.copy` | ENTER | `track-play.stopped` | **overwrites the whole destination bank** (H3). Refused (`---`) with no cartridge, no source, or source = destination | none | documented; code |
| M45 | `cartridge.copy` | release SHIFT | `track-play.stopped` | nothing copied | none | code |
| M46 | `track-play.stopped`, `sync.*` | SHIFT+CARTRIDGE | same | bank 1, 2, 3, 1; nothing without a cartridge. Needs care (H10) | none | documented; code |
| M47 | `track-play.stopped` | SHIFT+SAVE | `tape.save` | internal clock only | none | documented; code (`$D108`) |
| M48 | `track-play.stopped` | SHIFT+VERIFY | `tape.verify` | internal clock only | none | documented; code (`$D108`) |
| M49 | `track-play.stopped` | SHIFT+LOAD | `tape.load` | internal clock only | none | documented; code (`$D108`) |
| M50 | `tape.save`, `tape.verify` | ENTER | `tape.working` | | none | documented; code |
| M51 | `tape.load` | ENTER | `tape.working` | **overwrites the internal memory** as it reads (H4) | none | documented; code |
| M52 | `tape.save`, `tape.verify`, `tape.load` | release SHIFT | `track-play.stopped` | cancelled | none | code |
| M53 | `tape.working` | main key 1 | `track-play.stopped` | also happens by itself at the end. After `Err` it goes on listening until you press this | none | documented; code |
| M54 | `track-write.stopped` | SHIFT+digit | `track-write.bar-number` | | none | documented; code |
| M55 | `track-write.bar-number` | ENTER | `track-write.stopped` | at that bar | none | documented; code |
| M56 | `track-write.bar-number`, `track-write.copy`, `track-write.insert`, `track-write.delete` | release SHIFT | `track-write.stopped` | cancelled | none | code |
| M57 | `track-write.stopped` | SHIFT+COPY | `track-write.copy` | | none | documented; code |
| M58 | `track-write.copy` | ENTER | `track-write.stopped` | the second ENTER copies; later bars move up. Refused (`---`) if memory is too small if the current bar is the first of the range or lies inside it, if a bar number is past the end of the track, or if the last comes before the first. It copies within the selected track only: choosing another track for the source, as the manual allows, has no effect in the code | none | documented; code |
| M59 | `track-write.stopped` | SHIFT+INSERT | `track-write.insert` | | none | documented; code |
| M60 | `track-write.insert` | ENTER | `track-write.stopped` | later bars move up. With all 998 bars used nothing happens, and no `---` shows | none | documented; code |
| M61 | `track-write.stopped` | SHIFT+DELETE | `track-write.delete` | | none | documented; code |
| M62 | `track-write.delete` | ENTER | `track-write.stopped` | removes the bars (H6) | none | documented; code |
| M63 | `track-write.stopped`, `track-write.running` | ENTER | same | **replaces the bar shown** with the selected pattern or chain and goes to the next (H6). With all 998 bars used it can't add one at the end, and shows nothing | none | documented; code |
| M64 | `track-write.stopped` | CLEAR+TRACK NUMBER | same | **erases that track** and selects it (H5). Without SHIFT | none | documented; code |
| M65 | `track-play.stopped`, `track-write.stopped`, `sync.*` | SHIFT+TRACK NUMBER | same | selects track I–IV, bar 1 | `F3 00` to `F3 03`, TRACK PLAY only | documented; code |
| M66 | `step-write.stopped` | SHIFT+COPY | `step-write.copy` | choose the destination pattern first | none | documented; code |
| M67 | `tap-write.stopped` | SHIFT+COPY | `tap-write.copy` | choose the destination pattern first | none | documented; code |
| M68 | `step-write.copy` | ENTER | `step-write.stopped` | **replaces** the destination pattern (H7) | none | documented; code |
| M69 | `tap-write.copy` | ENTER | `tap-write.stopped` | **replaces** the destination pattern (H7) | none | documented; code |
| M70 | `step-write.copy` | release SHIFT | `step-write.stopped` | nothing copied, but the **source** pattern stays selected | none | code |
| M71 | `tap-write.copy` | release SHIFT | `tap-write.stopped` | as M70 | none | code |
| M72 | `step-write.stopped`, `tap-write.stopped` | CLEAR+main key | same | **erases that pattern** (H5) | none | documented; code |
| M73 | `tap-write.running` | CLEAR+main key | same | erases that voice, and the other one of its row, at the steps that pass while held. CLEAR+ENTER erases accents in the same way | none | documented; code |
| M74 | `track-play.running` | MIDI stop | `track-play.stopped` | only in MIDI sync, which stays on (`sync.midi`); STOP/CONT on the panel is ignored | `FC` | documented; code |
| M75 | `track-play.running` | DIN stop | `track-play.stopped` | only in DIN sync, which stays on (`sync.din`): the start line goes low | none | documented; code |

### Buttons by mode

"—" = nothing happens. Stopped, with START and STOP/CONT as in Moves:

| ID | Button, stopped | TRACK PLAY | TRACK WRITE | PATTERN PLAY | STEP WRITE, TAP WRITE | Tag |
|---|---|---|---|---|---|---|
| B1 | Main key | plays the voice; hold ENTER for accent, SHUFFLE/FLAM for flam | selects the pattern; two together: a block | selects the pattern; two together: a block | selects the pattern | documented; code |
| B2 | PATTERN GROUP | — | selects the group | selects the group | selects the group | documented; code |
| B3 | ENTER | — | writes the bar, goes to the next | — | hold two keys + ENTER: chain; hold one + ENTER: takes it out of its chain | documented; code |
| B4 | CLEAR | — | + TRACK NUMBER: erases the track | — | + main key: erases the pattern | documented; code |
| B5 | SCALE (BACK) | a bar back; BACK held first, then FWD: fast back | the same | — | next scale | documented; code |
| B6 | LAST STEP (FWD) | a bar on; FWD held first, then BACK: fast forward | the same | — | + main key: length | documented; code |
| B7 | INSTRUMENT (LAST MEAS) | shows the last bar's number while held | goes to the bar **after** the last | — | + main key or ENTER: the voice to write; the same key again (3–7): flam | documented; code (what differs between the track modes) |
| B8 | SHUFFLE/FLAM | with a main key only: flam | — | — | + 1–5: shuffle; + 9–13: flam interval | documented (STEP WRITE); code (TAP WRITE) |
| B9 | TEMPO/MEAS | tempo or bar | tempo or bar | — | — | documented; code |
| B10 | SHIFT+digit | bar number | bar number | — | — | documented; code |
| B11 | SHIFT+COPY | copies a cartridge bank | copies bars | — | copies a pattern | documented; code |
| B12 | SHIFT+INSERT, DELETE | — | inserts, deletes bars | — | — | documented; code |
| B13 | SHIFT+SAVE, VERIFY, LOAD | tape | — | — | — | code; documented (the functions) |
| B14 | SHIFT+TRACK NUMBER | selects the track | selects the track | — | — | documented; code |
| B15 | SHIFT+SYNC MODE, MIDI CH, CARTRIDGE | clock, MIDI, bank | — | — | — | documented, with contradictions (below); code |
| B16 | SHIFT+INSTRUMENT | — | — | — | swaps which voice of row 8 takes the flam; nothing shows it | documented; code |

B7 needs the digits to be on MEASURE; on TEMPO it does nothing [code].

Running:

| ID | Button, running | TRACK PLAY | TRACK WRITE | PATTERN PLAY | STEP WRITE | TAP WRITE | Tag |
|---|---|---|---|---|---|---|---|
| B17 | Main key | plays the voice | next pattern, from the next bar | next pattern, when this one ends | **step on or off**; on the accent: weak, strong, off | records the voice | documented; code |
| B18 | ENTER | accent for a pad | writes the bar, goes to the next | — | with INSTRUMENT: chooses the accent. **Alone: writes into the next pattern (H14)** | records an accent; again: strong, weak | documented; code |
| B19 | PATTERN GROUP | — | next group | next group | — | — | documented; code |
| B20 | INSTRUMENT | — | — | — | + main key: the voice; again (3–7): flam | alone: guide sound on or off | documented; code |
| B21 | CLEAR + main key or ENTER | — | — | — | — | erases the voice, or the accents, as they pass | documented; code |
| B22 | SCALE; LAST STEP + key | — | — | — | scale; length. Not LAST STEP + ENTER (H14) | scale; length | documented; code |
| B23 | SHUFFLE/FLAM + key | flam on a pad | — | — | 1–5 shuffle, 9–13 flam interval | flam on keys 3–7 | documented; code |
| B24 | TEMPO/MEAS | tempo or bar | tempo or bar | — | — | — | documented; code |
| B25 | SHIFT + anything | — | — | — | PATTERN: TAP WRITE; INSTRUMENT: as B16 | PATTERN: STEP WRITE; INSTRUMENT: as B16 | documented; code |
| B26 | TRACK, PATTERN, START | — | — | — | — | — | code |

In the write modes the pattern can't be changed while running: stop first [code].

### Where the manual and the code disagree

| ID | Point | Manual | Code | Tag |
|---|---|---|---|---|
| A1 | OMNI: how it shows | a bar above the `n` while it is on | the same, so there is **no disagreement about the display** | documented; code |
| A2 | OMNI and key assignment: where | both: TRACK WRITE on p.43 and p.45, TRACK PLAY on p.44, in the operation table (p.53) and in the display figures | only TRACK PLAY, stopped | documented; code (`$D210-$D2FE`) |
| A3 | Clock source: where | TRACK PLAY (p.38), TRACK WRITE (the operation table at the end) | only TRACK PLAY, stopped | documented; code |
| A4 | Insert and copy: where the new bars go | the text says after the chosen bar; its worked examples put them in front of it | **in front of** the chosen bar | documented; code |
| A5 | Guide sound in TAP WRITE | heard as soon as you press START | off after switching on, until INSTRUMENT is pressed while running | documented; code |
| A6 | Setting the length | the operation table starts the rhythm first | works stopped too | documented; code |
| A7 | Shuffle | makes the bounce louder | changes only the timing ([file-formats.md](file-formats.md)) | documented; code |
| A8 | Giving a voice a note that another voice has | the other voice loses it and the new one gets it | the first send only frees the note, the second assigns it | documented; code (`$D2B6-$D2EA`) |
| A9 | Copying bars from another track | allowed (p.28) | copies only within the selected track | documented; code |
| A10 | STOP after editing bars in TRACK WRITE | reads as if it finishes the job (p.22) | the bars are only put back in order when you leave the mode (H11) | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a track | `track-play.stopped` | SHIFT+TRACK NUMBER, START | documented |
| T2 | Play from a bar | `track-play.bar-number` | type the number, ENTER, then STOP/CONT (START would go to bar 1) | documented |
| T3 | Write a pattern by steps | `step-write.stopped` | choose the group and pattern, CLEAR+that key to erase it, START, INSTRUMENT+voice, press steps | documented |
| T4 | Write by tapping | `tap-write.stopped` | choose the pattern, START, tap; INSTRUMENT for the guide sound | documented; code |
| T5 | Correct a hit | `step-write.running` | INSTRUMENT+voice, press the step | documented |
| T6 | Set length or scale | `step-write.stopped` | LAST STEP+key, or SCALE until the right LED lights | documented; code |
| T7 | Write a flam | `step-write.running` | INSTRUMENT held, voice key twice (triangle steady), then the steps; SHUFFLE/FLAM+10–13 for the interval, 9 = off | documented |
| T8 | Chain patterns for a longer bar | `step-write.stopped` | hold the first and last key, ENTER. They must be neighbours in one group | documented |
| T9 | Copy a pattern | `step-write.stopped` | choose the **destination**, hold SHIFT: COPY, source group and key, ENTER | documented |
| T10 | Write a track | `track-write.stopped` | SHIFT+TRACK NUMBER, CLEAR+that track, then pattern and ENTER for each bar | documented |
| T11 | Add to the end of a track | `track-write.stopped` | LAST MEAS, pattern, ENTER | documented |
| T12 | Delete bars | `track-write.stopped` | go to the first bar, hold SHIFT: DELETE, the last bar's number or LAST MEAS, ENTER | documented |
| T13 | Set the MIDI channel or OMNI | `midi.settings` | main key = channel; ENTER = OMNI on or off; release SHIFT | documented; code |
| T14 | Change which note plays a voice | `midi.key-assign` | hold the voice's main key and send the note; ENTER to leave. A note already in use is only freed the first time: send it again | documented; code (the second send) |
| T15 | Save to a cartridge | `track-play.stopped` | SHIFT+CARTRIDGE to bank 2 or 3 (red or green), protect switch off, hold SHIFT: COPY, 1, ENTER, protect switch on | documented |
| T16 | Load from a cartridge | `track-play.stopped` | at bank 1 (LED dark) hold SHIFT: COPY, 2 or 3, ENTER. Overwrites bank 1 | documented |
| T17 | Save to tape | `tape.save` | file number if wanted; start the recorder; ENTER; then check with `tape.verify` | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M2 | erases **all patterns and tracks**, then puts the demo back. The MIDI channel, OMNI and the note map stay | documented (the restore); code |
| H2 | `cartridge-boot` | undocumented. The unit runs the cartridge's memory as a program: with patterns in it, anything can happen. Take the cartridge out before using the test mode | code (`$C0AB`); inferred (the result) |
| H3 | M44 | replaces all patterns and tracks of the destination, the bank **selected now**. At bank 1 that is the internal memory. The unit can't tell whether the cartridge is write-protected | documented; code |
| H4 | M51 | the internal memory is overwritten while the tape plays, whatever bank is selected. A load stopped or failed half-way leaves a mixture; after a failure it goes back to listening and takes the next file. Nothing checks the memory until the next power-on | documented (loading replaces); code; inferred (the mixture) |
| H5 | M64, M72 | erased at once, with no question. M72 also resets length, scale, shuffle, flam and the chain link | documented; code |
| H6 | M62, M63 | the old bars are gone. Pressing ENTER in TRACK WRITE to "confirm" anything overwrites a bar | documented; code |
| H7 | M68, M69 | the destination pattern is replaced | documented; code |
| H8 | M41 | no received note plays anything until notes are assigned again or INSTRUMENT restores the factory map | documented; code |
| H9 | Going from TRACK PLAY to STEP WRITE | the pattern being edited is the one the current bar uses, after power-on the first of track I. Choose your own pattern before pressing steps or CLEAR | code |
| H10 | M46 | bank 2 and 3 are not copies: writing there changes the cartridge. Choosing a bank whose track data is damaged empties **its tracks** and sets the MIDI channel, OMNI and note map back to factory | documented (used in place); code (`$D916`); inferred (the MIDI reset) |
| H11 | Switching off in TRACK WRITE | **track data is lost**: the bars are kept moved about in memory until you leave the mode, and STOP doesn't put them back. Press TRACK first | documented; code |
| H12 | Pulling the cartridge | **in TRACK WRITE with bank 2 or 3 selected it overwrites the internal memory**, from the end of the current track upward, and the display stays on TRACK WRITE. In TRACK PLAY the unit stops and returns to bank 1 with nothing changed. The manual wants it inserted only in TRACK PLAY, stopped, protect switch on | documented (the manual's rule); code; inferred (the result: the program run on an emulator) |
| H13 | Bulk dump over MIDI | a lone handshake message can freeze the panel, LEDs dark, until more data comes or the power is cycled ([midi-undocumented.md](midi-undocumented.md)) | code |
| H14 | ENTER in STEP WRITE, running | **pressed alone it writes a hit or accent on step 1 of the next pattern**, and nothing shows it. Hold INSTRUMENT first to choose the accent. LAST STEP + ENTER sets the length to 1 and changes the scale; in Ver.0 it can make the program run away | code; inferred (the result: the program run on an emulator) |
| H15 | Changing the batteries | do it **with the unit switched on**, about once a year, or the memory is lost; and don't switch on again straight after switching off | documented |

## Remote navigation

**No.** No message works SHIFT, the mode buttons or ENTER, and nothing reports the mode, the LCD or the LEDs [code].
What can be done from outside:

| ID | What | How | Limits | Tag |
|---|---|---|---|---|
| N1 | Start, continue, stop | `FA`, `FB`, `FC`, with `F8` clock | only after MIDI sync was chosen by hand; it is lost at power-off. Works in any mode | documented; code |
| N2 | Choose the track | `F3 00` to `F3 03` | TRACK PLAY, stopped | documented; code |
| N3 | Choose the bar | `F2`, 16 counts to a bar: `F2 00 00` = bar 1, `F2 10 00` = bar 2 | TRACK PLAY, stopped | documented; code |
| N4 | Play the pads | notes on the MIDI channel, factory 10 | TRACK PLAY only | documented; code |
| N5 | OMNI off, on | `B9 7C 00`, `B9 7D 00` (for channel 10) | the unit's own channel only, and only in TRACK PLAY; kept after power-off | documented; code |

After switching on, the unit is always in TRACK PLAY with track I, so N2–N4 work with no hand on the panel [code].
Details of the messages: [midi-documented.md](midi-documented.md), [midi-undocumented.md](midi-undocumented.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most useful to try: A4 (where inserted bars land), A5 (the guide sound), L1 (the blink without a clock) |
| Q2 | Version 0 of the TR-707 program answers the buttons in the same way, with two differences read in the code: choosing a pattern or group while stopped doesn't rewind the step position, and a step can run away (H14). Neither has been seen on a unit |
| Q3 | Whether an outside start while a SHIFT page is open disturbs the page, as the code suggests |
| Q4 | Whether the unit still plays what an interrupted tape load leaves behind (H4) |
| Q5 | What `cartridge-boot` does with an ordinary data cartridge |


# Roland TR-707: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-707 Owner's Manual | 1985 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-707_OM.pdf) | backup cells p.5; demo restore, panel and keys 12/13 p.8; accents and the guide p.11, p.15; scale, flam, shuffle p.17-21; tape p.31-34; cartridge p.35-36; trigger out p.37; sync p.38-41; MIDI operation and note tables p.42-46; DIN socket p.47; MIDI chart p.50; quick reference p.53; MIDI implementation and handshake p.55-56 |
| D2 | TR-727 Owner's Manual | 1985 | [Roland's PDF](https://cdn.roland.com/assets/media/pdf/TR-727_OM.pdf) | MIDI chart p.49, implementation p.50-51 (the legible copy of the shared protocol) |
| D3 | TR-707/727 Service Notes | 1st edition, July 1985 | [a scan on archive.org](https://archive.org/download/roland_Roland_TR707/Roland_TR707_text.pdf) | specifications and trigger out p.1; parts list and OS versions p.3; parts p.4; circuit description and timing p.5-8; test mode p.8-9; schematic p.13; IC data and CPU ports p.16; MIDI implementation p.17 |
| D4 | M-64C / M-16C Owner's Manual + schematic | Roland service document, 15 Jun 1984 | [a scan on llamamusic.com](https://llamamusic.com/super-jx/M-64C_M-16C_Owners_Manual.pdf) | the M-64C cartridge circuit: four 2K×8 static RAMs + a 3-to-8 decoder (A11/A12 select), the on-cartridge write-protect switch gating the write-enable line, the connector pinout |

Page numbers are the printed pages of D1 and D2 and the scan pages of D3. Facts are paraphrased from these
documents, not quoted.

## Firmware builds read

None of these files is in this repo, and Roland issued none of them as a download, so no link to an image is given.
Check your own copy against the SHA-256.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-707 OS, **MAME's dump** (IC13, 27128): not labelled, Ver.2 or later (inferred). The build the addresses in this folder refer to | 16,384 | `7ffa2940856ed7d30e9d230f5259e3b60a30ac748cc213926cd6c7d516a0edb2` | a dump shared on a public EPROM-dump archive; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set lists it as `os_rom_firmware.ic13` (matching hashes) |
| B2 | TR-707 OS **Ver.0** (as labelled by the owner who dumped it) | 16,384 | `176115e08153924bf166bd923270324226a2b321045dc126b3d440838e9d59ec` | an owner's dump of a Ver.0 unit, shared on a public archive; not in MAME's set |
| B3 | TR-727 OS **v1.0** (IC13, HN4827128) | 16,384 | `7bca69d382e0deaa13cceed95f15a0bc104b2a3473dcbc7508b95a2e88598122` | the same EPROM-dump archive as B1; MAME's `tr727` ROM set lists it as `osv_1.0_hd4827128.ic13` (matching hashes) |
| B4 | TR-707 voice ROM IC34 ("BD-MT", HN61256P) | 32,768 | `1d17662d522f2ecfcb8e9a7690cda3f4a3d93eb5164e85e57061f7ce8c029403` | the same archive as B1; MAME's `tr707` set lists it as `hn61256p_c71_15179694.ic34`. Read for its format only |
| B5 | TR-707 voice ROM IC35 ("HT-TAMB", HN61256P) | 32,768 | `36caed502da7823ec6b455a645d55b1e571a77cf0119cd301daeaa8fc2a99259` | as B4; MAME: `hn61256p_c72_15179695.ic35` |
| B6 | TR-707 crash cymbal ROM IC19 (HN61256P) | 32,768 | `78ca08d12a080ea69eeca59a43bc43475498a285a5f9ec529df976979c63d072` | as B4; MAME: `hn61256p_c73_15179696.ic19` |
| B7 | TR-707 ride cymbal ROM IC22 (HN61256P) | 32,768 | `82c74701bcadd918ff6a76fc8644f2f5ca271d9d8d89cd6b562294045563fee1` | as B4; MAME: `hn61256p_c74_15179697.ic22` |

The TR-727's four voice ROMs were not found; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) marks them as not dumped. No firmware image, decoded image, dump
or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2, run headless | disassembly and decompilation of B1-B3 |
| T2 | [sigurasg/GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) | the HD6301/6303 processor language for Ghidra, with an HD6303X register setup of our own |
| T3 | [Arakula/f9dasm](https://github.com/Arakula/f9dasm) | an independent disassembly of B1 to cross-check Ghidra's decode (no disagreements) |
| T4 | small scripts written for this read (not published) | comparing the three builds function by function, encoding and decoding the bulk-dump, tape and RAM formats, reading the voice-ROM layout, simulating the trigger and flam paths |

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| P1 | [MAME `roland_tr707.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) | the TR-707 / TR-727 driver: memory map, CPU port wiring, LCD layout, cartridge banking, the voice board, the ROM sets and their hashes. The source of the memory map and of several *reported* bit meanings here |
| P2 | [MAME `mb63h114.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp) | the gate array's eight sample address counters |
| P3 | [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) | a plugin that plays the TR-707/727 voice ROMs, with a provenance-tagged read of the **TR-727 OS v1.0** (vectors, the MIDI parser, note tables, accent, the 0.7 ms / 2.8 ms timing, the flam table) and a voice-ROM layout. Checked against B3 here: most claims agree; this read finds pitch bend dropped on every channel and CC 7C = OMNI off, 7D = OMNI on |
| P4 | [HKA Design TR-707 expansion](https://hkadesign.org.uk/tr707expansion.html) | a sound-ROM expansion: the voice-ROM map, and the differences between the 707 and 727 program ROMs (including the "different SysEx ID" claim discussed in [midi-undocumented.md](midi-undocumented.md)) |
| P5 | [HKA Design TR-707 expansion install manual, rev 2](https://www.hkadesign.org.uk/tr707expansion/tr707expansion-manual-rev2.pdf) | the factory-reset key combination; board tap points |
| P6 | [Polynominal TR-707 page](https://www.polynominal.com/Roland-Tr707/index.html) | the factory-reset key combination |
| P7 | [Yahoo tr-707 list archive](https://www.florian-anwander.de/yahoo/tr-707/topic.html) | owners' list, 2004-2019. Messages used: [367](https://www.florian-anwander.de/yahoo/tr-707/367.html) (reset keys), [1230](https://www.florian-anwander.de/yahoo/tr-707/1230.html) (sync lock-up), [1238](https://www.florian-anwander.de/yahoo/tr-707/1238.html) (MIDI CH display), [1270](https://www.florian-anwander.de/yahoo/tr-707/1270.html) (Ver.2 ROM; a 727 running the 707 OS), [310](https://www.florian-anwander.de/yahoo/tr-707/310.html) (voice-ROM pinout) |
| P8 | [MatrixSynth, 31 Jul 2010](https://www.matrixsynth.com/2010/07/roland-tr-707-rhythm-composer-drum.html) | a unit offered with a Version 2 EPROM upgrade: OS revisions were sold as EPROMs |
| P9 | [synthhacker: S-triggers from the TR-707](https://synthhacker.blogspot.com/2015/04/s-triggers-from-tr-707-drum-machine.html) | the internal voice triggers and the trigger-out circuit |
| P10 | [midibox forum: Yamaha data cartridges](https://forum.midibox.org/t/yamaha-data-cartridges/6060) | a pointer to an M-64C schematic in the Yahoo tr-707 group's files |

No public disassembly of the TR-707 OS itself was found; [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765)
read the TR-727's.
