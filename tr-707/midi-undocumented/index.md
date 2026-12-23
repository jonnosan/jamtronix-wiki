# Roland TR-707: undocumented MIDI

Everything the firmware accepts or sends beyond what Roland's documents describe. Addresses are for MAME's dump
(see [README.md](https://wiki.jamtronix.com/tr-707/index.md)). All of it is read from the code; **nothing has been sent to a unit**.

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
| G1 | Factory, test or service modes | **present**: the documented test mode, the demo restore (it keeps the MIDI settings: undocumented), and an undocumented **boot from the cartridge RAM** ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md)). **None is reachable over MIDI**, and there is no soft reboot: no SWI, WAI or SLP anywhere, and no code jumps to the reset entry | code |
| G2 | Remote panel: read the screen | **absent**. The LCD shadow (`$E0-$F9`) and the LED shadow (`$58-$5B`) are read only by the display refresh, the renderers and the test mode; no transmit path reads them (every access in the image checked) | code |
| G3 | Remote panel: inject a key | **partial**. A Note On becomes a press of main key 1-16 (U1 below), only in Track Play, flagged as coming from MIDI so some consumers ignore it; the start/stop pedal jack injects START/STOP. Nothing reaches SHIFT, the mode keys, ENTER or the rest of the panel | code |
| G4 | Anything else undocumented | **present**: the rows below, the differences listed in [midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md#where-the-unit-differs-from-the-documents), the sync and tape behaviour in [hardware.md](https://wiki.jamtronix.com/tr-707/hardware/index.md) and [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md), and a few dead code fragments (`$C693`, `$C845`, `$C853-$C86A`, `$E028`, `$F08E`, and a timer-overflow handler nothing enables), none of them a hidden mode | code |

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

The handshake is documented ([midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md)); the byte layout of a data block is in
[file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md#sysex-bulk-dump). Everything in this table is beyond the documents.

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
