# Alesis SR18

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis (2007–) |
| I2 | Model(s) covered | the SR18 drum machine. **The Akai XR20 is the same board ("LD32") and very probably the same firmware**: one image carries both identities and picks one from a sensed hardware flag [code] |
| I3 | Firmware studied | **V1.02** (the only update ever released, 1 Oct 2008; the file is dated 26 July 2008). The decoded image is a **Blackfin boot stream** whose 260 block headers give every block's runtime address, so the whole runtime memory map is known ([hardware.md](hardware.md)). Addresses in these pages are either **image offsets** in that build or **runtime** addresses; each table or section says which. For SDRAM code, runtime = image offset − 0x14 below image 0x10016 and − 0x1E above it |
| I4 | Units examined | one SR18. **The undocumented SysEx has been sent to it and verified** (15 Dec 2026), and its firmware reports **V1.02** in its own backup header, matching the image studied. An **unofficial build with a SysEx monitor was also flashed and run on it** (18 Dec 2026), which is how the flash and boot loader were read ([firmware-v2.07.md](firmware-v2.07.md)). With it, songs built from MP3s were written into the unit and played, with nobody at the panel (19–21 Dec 2026; on 21 Dec from stock firmware to a playing song entirely with jtx-remote, from a Windows laptop over a USB MIDI interface) |
| I5 | Findings as of | 21 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the reference manual; the chart is wrong in several places. **Factory defaults measured on a reset unit** (the manual states none). **Every received message type traced through the firmware**, so what each one does, and under which setting, is known from the code | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the SysEx surface is mapped completely, **the 63 property IDs are recovered** and the parameter interface is **verified on a unit**. On stock firmware there is **no remote front panel and no read path** of any kind, read from the code | [midi-undocumented.md](midi-undocumented.md) |
| S2a | Unofficial firmware | an **unofficial build adds a SysEx monitor** (ping/peek/poke/call) — the read path stock lacks, the first custom firmware for the LD32 platform. It reaches a layer's MIDI channel (panel-only on stock), reflashes the app over MIDI, rewrites the sound ROM and the user memory, presses keys, reads the screen and runs the transport; **flashed and verified on a unit** | [firmware-v2.07.md](firmware-v2.07.md) |
| S3 | Hardware and memory map | CPU confirmed from the code (Blackfin; the L1 layout fits an ADSP-BF531); **the full runtime map from the boot-stream headers**; storage split, MIDI receive path, key matrix and message bus located | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update file's format and the boot-stream image decoded (checksum solved, stock rebuilds byte for byte); **every power-on key read from the code**; **the backup filesystem and all five backup file types (setup, pattern, song, drum kit, bass program) decoded**, and a configuration built off line written into a unit. **The boot loader and the two flash devices have since been read off the unit** through the monitor, and the NOR flash-write protocol disassembled | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | complete: the filesystem and all five file types | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the panel, from the code and the manual; on stock no remote navigation, but MIDI can start, stop and set most values (the unofficial build adds key presses and a screen read) | [menu-map.md](menu-map.md) |

## Main findings

1. **An undocumented "set any parameter" SysEx command**, `SYX_CMD_CONTROL_BATCH` (`F0 00 00 0E 2D 07 …`), and a
   streaming variant (`02`), reaching **63 properties whose IDs are known**: pads, mixer, envelopes, filter, setup,
   and the whole reverb, compressor and EQ chain. **Not gated** (the backup commands need RESTORE mode; these
   don't), and **verified on a unit** [measured 15 Dec 2026]. Its reason for existing is in the firmware too: hidden
   effect-edit pages, unreachable in this build, send the same message [code].
2. **The whole user memory can be read from a backup and built off line.** The backup is a raw image of a small
   flash filesystem; its block headers, the per-file checksum and the mount's validity rules are read from the code,
   and **all five file types are decoded**: the setup byte by byte, patterns (12 tracks of note and bass-bend
   events at 96 ticks per quarter), songs (steps and tempo changes), and drum kits and bass programs (per-pad sound,
   level, output, pan, sends, tune, envelope). The layouts rebuild every file of a unit's dump byte for byte [code;
   checked against a dump 15 Dec 2026]. A setup built this way was **restored into a unit and kept** [measured 15
   Dec 2026]; a built pattern, song or kit has not yet been restored.
3. **No remote front panel, and no MIDI path to pattern or song selection.** Keys reach the firmware only from the
   key-matrix scanner, and nothing transmits the display. Received MIDI can play notes, select kits (Program
   Change), run the transport and SPP (with CLOCK IN on), bend the bass, and set properties; Song Select is
   ignored and only CC 0/32 are read [code]. (On stock: the unofficial build adds both — finding 11.)
4. **The chart is wrong in both directions**: Start/Stop/Continue are received (with CLOCK IN on) [code; Start
   measured 26 Nov 2026], and so is **Song Position Pointer**, while stopped [code; measured 21 Dec 2026]. And a
   **firmware bug** takes each MTC quarter frame as a program change on channel 2 [code; measured 21 Dec 2026].
5. **Factory defaults measured**, which the manual never gives — including that **Perc ships on channel 10, the
   same as Drums** [measured 15 Dec 2026]; the firmware's own defaults routine agrees with every saved value [code].
6. **It is a debug build**: asserts are compiled in with file, line and expression, which give away the source tree
   (about 70 `.c` files) and the command names. A failed assert halts the unit, scrolling the failing expression on
   its LCD until it is power cycled [code].
7. **No read path at all, on stock firmware.** Nothing in the stock SysEx surface replies with memory or parameters,
   and the only bulk send is the whole-memory backup, which **only the panel starts** [code]. Factory patterns, kits
   and samples can't be got out over MIDI on stock [code]. (An unofficial build adds one — finding 10.)
8. **Power-on key modes**, several undocumented: besides the documented restore and factory reset, holding SYSTEM
   SETUP shows a hidden version page with an **undocumented second page giving the sound ROM's version**, and the
   **boot loader has a factory Diagnostics self-test menu** — hold `[1]+[2]+[3]` at power-up — with twelve tests
   (LCD, LEDs, switches, pads, footswitch, jog, audio, MIDI, flash, EEPROM, board, version). The application image
   itself carries no test/diagnostic strings; the diagnostics live in the boot loader [code; reported
   ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0))].
9. **The update file uses an unusual packing**: a continuous MSB-first bitstream of 7-bit groups, not either common
   group-of-eight scheme; its per-block checksum is the XOR of the decoded bytes including the trailing `05`, so
   stock rebuilds byte for byte; and the stock running firmware refuses the update command (`03`), so only the boot
   loader takes updates [code].
10. **An unofficial firmware adds the read path and more.** A small **SysEx monitor** (ping/peek/poke/call) spliced
    into stock V1.02 — the first custom firmware for this platform — reads and writes any address over MIDI. Built
    on top of it, host-side: **setting a layer's MIDI channel** (panel-only on stock), and **reflashing the
    application flash over MIDI from normal running mode with a watchdog self-reboot**, writing only the app region
    so the boot loader's recovery path stays intact; and **reading and writing the factory sound ROM** — its whole
    directory and sounds read out and decoded ([sound-rom.md](sound-rom.md)), and a **128 KB sound-ROM sector
    erased, reprogrammed over MIDI by a RAM-resident flash writer, and verified** against the unit's own contents
    [measured 19 Dec 2026]. The flash is a **banked 32 MB parallel
    NOR** at `0x20000000` with **128 KB uniform erase sectors** (AMD/Spansion command set, confirmed by a live CFI
    query; bank 0 = boot loader + app, the other banks = the factory samples) plus a separate serial SPI flash for
    the user filesystem. Flashed and **verified on a unit** [measured 18 Dec 2026]; it is distributed as a patcher
    you apply to your own stock image ([firmware-v2.07.md](firmware-v2.07.md)).
11. **A unit can be loaded with a new song and played with nobody at it** [measured 19–21 Dec 2026]. Sound-ROM
    sectors are rewritten by a read-modify-write on the unit itself, checked by hash before the erase and after the
    write (57 sectors, a 106-sample bank, in 81 minutes over DIN); the user memory is written straight into the
    serial flash without RESTORE mode; keys are pressed by posting the main loop's own key message, the screen
    text is read from RAM, and songs start from the top on the unit's own tempo by calling the transport routines
    ([firmware-v2.07.md](firmware-v2.07.md#operating-a-unit-remotely)). With a keymap's fixed-pitch flag, a new
    sample plays at its own pitch from any pad, so vocal phrases go on the PERC pads ([sound-rom.md](sound-rom.md)).
    [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) turns an MP3 into such a song and installs it:
    [step by step](https://github.com/jonnosan/jtx-remote/blob/main/docs/sr18-your-own-song.md).
12. **Drum and perc pads are one-shot unless DECAY is 0**: with DECAY 1–99 a note-off is ignored and the whole
    sample plays; at 0 the pad is gated. The DECAY curve and assign-group choke are measured
    ([file-formats.md](file-formats.md)) [code; measured 20 Dec 2026].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# SR18: documented MIDI implementation

What Alesis document in the SR18 reference manual, restated in our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Alesis, *SR18 Reference Manual* | System Setup pages 1–17 (pp. 45–53), MIDI sync applications (p. 54), the MIDI chart (p. 57), specifications (p. 58) |

Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN; one MIDI OUT. Setup p7 (MIDITHRU) merges what arrives at MIDI IN into MIDI OUT. No USB |
| V2 | Channels | one channel per layer (Drums, Perc, Bass): 1–16 or Omni |
| V3 | SysEx | Alesis `00 00 0E`; documented only as a whole-memory dump and restore |

## Messages

### Notes

| ID | Item | Detail |
|---|---|---|
| N1 | Receive | per layer: off, on (linear), or on with a boosted velocity curve (for controllers with limited velocity). All 127 velocities respond |
| N2 | Transmit | per layer on/off |
| N3 | Default map | Drums pads 1–12: 36, 38, 37, 42, 44, 46, 48, 47, 41, 49, 51, 53. Perc: 60, 61, 63, 64, 62, 75, 67, 68, 65, 66, 69, 80. Bass (fixed): 48–59 |
| N4 | Remapping | Drums and Perc notes reassignable, globally (all patterns) |
| N5 | Multi-drumset map | notes 0–119 = 12 pads × 10 User Drum Sets (pad 1 of each on a C); no MIDI recording into patterns while on |
| N6 | Pitch bend | Bass only |

### Other messages

| ID | Message | Detail |
|---|---|---|
| P1 | Program change | selects the Drum Set (setup option), also during playback. Bank select: MSB 0, LSB 0 = preset kits, LSB 1 = user kits |
| P2 | Control change | none listed |
| P3 | Clock | in (CLOCK IN) and out (CLOCKOUT). With both on, it generates its own clock that follows the incoming one; clock is never passed through. 30–300 BPM internally, 96 ppq |
| P4 | Song Position Pointer | chart: sent, not recognised (its remark: output only); the specifications say clock with SPP |
| P5 | Song Select | chart: sent, not recognised |
| P6 | Real-time commands | chart: neither sent nor recognised |
| P7 | STOP pressed twice | MIDI panic, internally and out of MIDI OUT |
| P8 | SysEx dump | Setup page 17 "SEND OUT MIDI?" sends all patterns and songs. Restore: power on holding SAVE/COPY, then send the file; it overwrites all patterns and songs |

## Where the unit differs from the documents

| ID | Topic | What the unit or its firmware does | Tag |
|---|---|---|---|
| D1 | **Start, Stop, Continue** | received, **only with CLOCK IN on**: they start, stop or continue the current pattern or song; Continue only while stopped. Start was seen on a unit: it starts when a recorder on its MIDI IN presses PLAY. The SR18 also sends them. The chart marks real-time commands as neither sent nor recognised | code; measured 26 Nov 2026 (Start) |
| D2 | **Song Position Pointer** | **received**, with CLOCK IN on and **only while stopped**: in a song it finds the step and the offset in it; in a pattern it takes the position modulo the pattern's length (so on a one-bar pattern a locate can look like nothing happened). The chart says it is sent only. An owner recalls it following SPP in Song mode but not in Pattern mode, which the modulo would explain. Seen on a unit: stopped on a pattern, `F2 06 00` placed it at tick 144 (6 × 24) and `F2 28 00` at 960; with CLOCK IN off it was ignored | code; measured 21 Dec 2026 (pattern mode; the wrap at the pattern's end and Song mode not tested); reported |
| D3 | Notes and program change | the chart marks note numbers, velocity and program change as not recognised; the body text says they are, and the code receives all three (below) | documented (body text over chart); code |
| D4 | MIDI panic on the wire | CC 123 (All Notes Off) and CC 120 (All Sound Off), value 0, on **all 16 channels** (32 messages) | code (image 0x4C5F2); measured 15 Dec 2026 |
| D5 | SysEx | the chart says SysEx is recognised only in RESTORE mode. The firmware accepts **six** commands, two of them ungated: see [midi-undocumented.md](midi-undocumented.md) | code |
| D6 | **Control change** | **only CC 0 and CC 32 are read**, as a 14-bit bank per channel for Program Change; every other CC is ignored. No NRPN/RPN (CC 98 appears nowhere in the image), no CC to parameter, no CC to transport | code |
| D7 | Program change | selects the drum set (drums and perc) or bass program for **every layer whose channel matches**, when the bank is 0 (preset) or 1 (user); a bank of 2 or more is ignored. **It selects kits only, never a pattern or a song.** Gated by Setup p8 | code |
| D8 | **Song Select** | **ignored**: parsed and dropped. Nothing selects a pattern or song over MIDI. The chart also marks it as sent; no transmit path sends it | code |
| D9 | **MTC quarter frame (`F1`)** | **a firmware bug: taken as a Program Change on channel 2.** The receive state machine rests in the program-change state after an `F1` status, so the data byte runs the program-change action with the status byte's low nibble (1) as the channel. With PROG CHANGE on and a layer listening on channel 2 or Omni, a quarter frame changes that layer's kit to the frame's data value. Seen on a unit: drums on channel 2, `F1 26` selected kit 38; with PROG CHANGE off, nothing. A further lone data byte after it did **not** act again, so there is no running status into it: each quarter frame is one kit change. The MTC action itself is unreachable | code; measured 21 Dec 2026 |
| D10 | Program change transmit | the chart lists program change as sent; no transmit path sends one | code |
| D11 | Setup changes | lost at power-off unless saved (SAVE/COPY + REC) | documented |
| D12 | Setup page 1's channel | governs **transmit as well as receive**: moving a layer's channel moved its transmitted notes. The manual describes the page in terms of reception only | measured 15 Dec 2026 |
| D13 | Device Inquiry | not answered | measured 15 Dec 2026 |

### How the firmware handles each received message

All read from the code; **runtime** addresses. A UART interrupt fills a 256-byte ring (`0x42F1C0`) and the main loop
drains it one byte per pass (`0x4354`). Real-time bytes are taken out there, before any parsing. Everything else goes
to one running-status state machine (`0x3FA0`, `midi\midi.c`): a status byte is classified into a type, a 32-state ×
16-type transition table at `0x401070` gives the next state, and the 33-entry table at `0x42540C` is the switch on
that state. Both tables are fixed data, not built at run time. Each action posts a message on the firmware's message
bus, and the subsystems listening for that message act on it.

| ID | Received | What the SR18 does | Gate |
|---|---|---|---|
| R1 | Note on (`9n`, velocity > 0) | for each layer whose channel and note-receive setting match (`0xED9A`): applies that layer's velocity curve (`0xEE82`); drums and perc find the **pad** whose note matches (NOTE MAP normal) or take kit = note ÷ 12, pad = note mod 12 for notes below 120 (multi-drumset); bass plays the note. The hit plays, and is recorded when recording or entered at the cursor in step edit | per-layer channel, Setup p2 |
| R2 | Note off, or note on with velocity 0 | a note-off for each matching layer | as R1 |
| R3 | Poly pressure (`An`), channel pressure (`Dn`) | nothing | — |
| R4 | Control change (`Bn`) | CC 0 and CC 32 kept as the channel's bank (`0x42EBFC`); everything else ignored (D6) | — |
| R5 | Program change (`Cn`) | kit or bass program selection, as D7 (`0xF6F2`, `0xA9A8`) | Setup p8 (`0x42EED7`) |
| R6 | Pitch bend (`En`) | a bend for the bass voices, if the bass layer's channel matches | bass channel |
| R7 | Clock `F8` | advances the sequencer 4 ticks (96 ppq) | CLOCK IN on, and only after a Start or Continue |
| R8 | Start `FA`, Continue `FB`, Stop `FC` | transport for the current pattern or song player (`0x15276`, `0x1534E`, `0x1530E`); Continue only while stopped. **After a Start the sequencer waits for `F8`** (transport state `0x42F0B4` = 1) and never falls back to its own tempo, even if CLOCK IN is then switched off: running, display frozen, silent until clock arrives [measured 19 Dec 2026] | CLOCK IN on (`0x42EED4`); with it off all three are ignored |
| R9 | Song Position Pointer `F2` | position in 16ths × 24 ticks; locates the song (`0x10C6C`) or the pattern, modulo its length (`0x932E`) | CLOCK IN on, only while stopped |
| R10 | Song Select `F3` | nothing | — |
| R11 | MTC quarter frame `F1` | the program-change action on channel 2 (D9) | as R5 |
| R12 | Tune Request `F6`, undefined `F4`/`F5`, `F9`/`FD`, Active Sensing `FE`, System Reset `FF` | nothing | — |
| R13 | SysEx `F0`…`F7` | fed byte by byte to the SysEx parser ([midi-undocumented.md](midi-undocumented.md)) | — |

**Velocity curve V2** (Setup p2, "ON V2"): a velocity *v* above 50 becomes 50 + (*v* − 50) × 77/38, capped at 127;
V1 passes velocity through [code].

**MIDITHRU** (Setup p7, flag `0x42EED6`) is a software merge: every received message is retransmitted as parsed,
real-time bytes at once and SysEx after its `F7` (from a 64 KB buffer). It echoes the messages that are otherwise
ignored too [code].

**What it transmits** [code]: there is one routine that writes the UART (`0x1569C`), and its callers are: notes
from the sequencer and the pads on each layer's channel, with their timed note-offs; bass pitch bend; MIDI panic (D4);
clock, Start, Stop, Continue and SPP; the MIDITHRU echo; and SysEx — the backup, and a `07` property batch from the
hidden effect-edit pages ([midi-undocumented.md](midi-undocumented.md)). **Nothing sends the display, key
events, program changes or any state on request.** The panel's own buttons send nothing; striking pads sends notes
when that layer's transmit is on [measured 15 Dec 2026].

## Factory defaults, measured on a reset unit (15 Dec 2026)

The manual states **no defaults** for any of this. These were read off a unit immediately after a factory reset
(SAVE/COPY + ERASE held at power-on), by striking every pad and capturing what it sent. The firmware's defaults
routine writes the same values ([file-formats.md](file-formats.md), the saved setup) [code].

| ID | Setting | Factory value | Tag |
|---|---|---|---|
| F1 | Transmit enables, all three layers | **OFF** — a factory-fresh unit sends no notes at all until they are switched on | measured 15 Dec 2026 |
| F2 | Drums MIDI channel | **10** | measured 15 Dec 2026 |
| F3 | **Perc MIDI channel** | **10 — the same as Drums** | measured 15 Dec 2026 |
| F4 | Bass MIDI channel | **1** | measured 15 Dec 2026 |
| F5 | Drums pad map | 36, 38, 37, 42, 44, 46, 48, 47, 41, 49, 51, 53 — **matches the documented default** (N3) | measured 15 Dec 2026 |
| F6 | Perc pad map | 60, 61, 63, 64, 62, 75, 67, 68, 65, 66, 69, 80 — **matches the documented default** (N3) | measured 15 Dec 2026 |
| F7 | Pad map order | positions 1–6 are the **bottom** row, 7–12 the top, for both layers | measured 15 Dec 2026 |

- **F3 is worth knowing before anything else.** Perc ships on the drums' channel, with nothing on the panel to
  warn you, so perc hits arrive indistinguishable from drum hits and a capture looks nonsensical until one layer
  is moved. Setup page 1 sets each layer's channel separately.
- **An unresolved discrepancy.** The manual gives the Bass map as a **fixed 48–59** (N3). Striking the bass layer's
  top row on a factory-reset unit produced **40, 42, 44, 46, 49, 51**, and the two bottom corners gave 41 and 50 —
  which fits neither 48–59 nor the layout of the other two layers. Repeated across two sessions with the same values
  [measured 15 Dec 2026, **unexplained**]. The saved setup has a bass pad map field, but the firmware does not use it
  [code].


# SR18: undocumented MIDI

Everything firmware V1.02 accepts over MIDI beyond the documented dump and restore, and what it does not. The
SysEx parser and command addresses are **image offsets** in V1.02; the rest say **runtime**. SDRAM code runs at
image offset − 0x14 below image 0x10016 and − 0x1E above it ([hardware.md](hardware.md)).

Facts read from code and then confirmed on a unit are tagged `measured`; the rest say `code`.

> **Caution before sending anything.** This firmware is a debug build with its asserts live, so a message a handler
> dislikes may stop the unit with `file.c:line expression` scrolling on its LCD until it is power cycled. The
> property commands write without replying, so nothing on the wire tells you whether a write worked — you have to
> observe the effect.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | The SysEx parser accepts two headers: Alesis SR18 **and Akai XR20** | code |
| X2 | Six command bytes are accepted; **two (`02`, `07`) are an undocumented parameter interface** | code |
| X3 | **`07` `SYX_CMD_CONTROL_BATCH`**: set properties by ID, in batches; **not gated** on anything | **measured** 15 Dec 2026 |
| X4 | **`02`**: the same, streaming (applied every 4 bytes, before `F7`); not gated | code |
| X5 | `04`, `05`, `06`: the backup's header, data packets and end; **gated on RESTORE mode** | **measured** 15 Dec 2026 |
| X6 | **No read command of any kind**: nothing replies with memory or parameters | code |
| X7 | `03`, the firmware-update command, is **not** accepted by the running application | code |
| X8 | **63 property IDs are known**, so the effects, the per-pad mix and the setup menus can all be set remotely — none of which the manual offers | **measured** 15 Dec 2026 |
| X9 | **No remote front panel**: no message injects a key, and nothing transmits the display | code |
| X10 | **The backup dump has no MIDI trigger**: only the System Setup page starts it | code |
| X11 | **Hidden effect-edit pages** (reverb, compressor, EQ) send a `07` batch of their effect's properties; unreachable in this build | code |

Everything above is the **stock** surface. An unofficial build adds a command `0x08` **monitor** that gives the
read path X6 lacks (peek/poke/call) and, host-side over it, the remote key injection X9 rules out and a reflash
X7 rules out — see [firmware-v2.07.md](firmware-v2.07.md). [measured 18 Dec 2026]

## Messages

### Headers

From the byte-by-byte parser at image 0x139FC, a state machine that resets to idle on any byte out of place [code]:

| ID | Header | For |
|---|---|---|
| H1 | `F0 00 00 0E 2D <cmd> … F7` | Alesis (`00 00 0E`), product `2D`: the SR18 |
| H2 | `F0 47 6E <cmd> … F7` | Akai (`47`), product `6E`: the XR20 |

### Commands

The dispatch at image 0x13A70 accepts exactly these; any other value resets the parser [code]:

| ID | `cmd` | What it does |
|---|---|---|
| C1 | `00` | resets the parser |
| C2 | **`02`** | **streaming property set**: `02` then repeated `<id> <v0> <v1> <v2>`. Its collector (image 0x13842) acts on every 4 bytes without waiting for `F7`; same value encoding and setter as C6 |
| C3 | `04` | **backup header**: two NUL-terminated strings, the **firmware and boot versions** — one unit sent `V1.02` and `V1.06d` [measured 15 Dec 2026]. On restore, its handler reads none of the message's bytes [code] |
| C4 | `05` | **`SYX_CMD_BACKUP_PACKET`**: the backup's data packets (an assert at `file\restore.c:322` names it) |
| C5 | `06` | **end of backup**: a 2-byte block count checked against the packets received (error 5 on mismatch), then the restore closes |
| C6 | **`07`** | **`SYX_CMD_CONTROL_BATCH`**: sets properties (below) |

The backup commands go through a dispatcher at image 0x0D8EE, and `04`'s handler (image 0x0D72A) requires the
filesystem to be in **RESTORE mode**; the two property commands are gated on nothing [code]. The dispatcher
branches `< 5` to 0xD934, `== 5` to 0x0D864 and `== 6` to a `CALL` of 0x0D790, an ordinary function that decodes
the block count, so **all six commands are consumed, and none of them requests anything** [code]. The backup format
is in [boot-and-firmware.md](boot-and-firmware.md).

### `SYX_CMD_CONTROL_BATCH` (`07`) — verified on a unit

```
F0 00 00 0E 2D 07   [ 02 <id> <v0> <v1> <v2> ] [ 02 … ] …   F7
```

| ID | Rule | Tag |
|---|---|---|
| B1 | Records are exactly 5 bytes; up to **25** fit in one message (the receive buffer is 128 bytes) | code |
| B2 | Byte 0 of every record must be `02`; anything else aborts the whole batch and nothing after it is applied | code |
| B3 | `<id>` is bounds-checked (image 0x0D08C); an out-of-range id is **skipped and the batch carries on** | code |
| B4 | Value = `v0 \| (v1 << 7) \| (v2 << 14)`, 21 bits, least significant first, **sign-extended** (so negative values work for pan, tuning and dB) | code |
| B5 | Each record goes to the setter (image 0x0D12C), which calls the property's handler and raises a change notification. **No reply, ever** | code |
| B6 | **Nothing set this way is saved.** A power cycle reverts it; only the panel's own save makes a setting persist | **measured** 15 Dec 2026 |

**How it was proven.** `SETUP_MIDI_THRU` (`0x3B`) was chosen because its effect is observable over MIDI alone:
with MIDITHRU on, a note sent to MIDI IN is echoed from MIDI OUT. `02 3B 00 00 00` stopped the echo and
`02 3B 01 00 00` restored it [measured 15 Dec 2026].

### The property IDs

Recovered from the `Property` structs in the image, not guessed. Each 24-byte struct holds its **handler** (a
runtime code address, called by the message dispatcher at runtime 0xFFA097BE) as its first word, a pointer to its
name at 0x08, and its `Id` at 0x0C. **All 63 handler words are function entries** [code]. The structs for ids
`0x01`–`0x0E` and `0x25`–`0x3F` are in L1 data SRAM at runtime 0xFF8079BC–0xFF807F8C (e.g. `PROGRAM_BNK` at
0xFF807CA4), and those for `0x0F`–`0x24` in SDRAM data at runtime 0x401870–0x401A68 [code]. **63 IDs, a dense
ascending run:**

| ID | Range | Properties |
|---|---|---|
| P1 | `0x01`–`0x13` | `FX_REVERB_` ENABLE, INPUTLEVEL, FILTER0_ENABLE, FILTER0_FREQ, FILTER1_ENABLE, FILTER1_FREQ, FEEDBACK, DAMPING, WIDTH, PREDELAY, NEARLY, EARLYLEVEL, NCOMB, NALLPASS, GATE_ENABLE, GATE_THRESHOLD, GATE_ATTACK, GATE_HOLD, GATE_RELEASE |
| P2 | `0x14`–`0x19` | `FX_COMPRESSOR_` ENABLE, THRESHOLD, ATTACK, RELEASE, RATIO, GAIN |
| P3 | `0x1A`–`0x23` | `FX_EQ_` ENABLE, BAND0_FREQ, BAND0_GAIN, BAND1_FREQ, BAND1_GAIN, BAND1_Q, BAND2_FREQ, BAND2_GAIN, BAND2_Q, BAND3_FREQ |
| P4 | `0x24` | not matched to a name; `FX_EQ_BAND3_GAIN` by position [inferred] |
| P5 | `0x25`–`0x32` | `PROGRAM_` BNK, **PAD (`0x26`)**, SOUND, MIXLVL, MIXPAN, TUNE, AMPLATK, AMPLDCY, AMPLREL, FILTFREQ, ASNMODE, **MIXDEST (`0x30`)**, MIXFXLVL, MIXEQ |
| P6 | `0x33`–`0x38` | `SETUP_RECORD_` QUANTIZE, GATE, SWING, CLICK, CLICKVOL, VELOCITY |
| P7 | `0x39`–`0x3F` | `SETUP_MIDI_` CLOCKIN, CLOCKOUT, **THRU (`0x3B`)**, PGMCHANGE; `SETUP_PANEL_BACKLIGHT`, `SETUP_BATTERY_THRESHOLD`, `SETUP_TEMPO_MODE` |

**Finding the table without knowing the data base.** The names sit contiguously in read-only data, so the
*differences* between their offsets form a signature; a run of pointers sharing those differences locates the
table, and the base falls out of the match. Two traps: the pointers are **strided** by the struct size rather than
adjacent, and **value-name tables** (enum labels such as `SOFT`, `LOUD`, `GROUP1`) have the same shape — they are
told apart by the handler field, a real function address for a property and a small integer for an enum.

### Notes on specific properties

| ID | Finding | Tag |
|---|---|---|
| S1 | **`PROGRAM_MIXDEST` (`0x30`) is the Main/Aux output routing**, and the stored values are **0-based: 0 = Main, 1 = Aux**, where the panel uses the number buttons 1 and 2 (the page shows `MAIN` or `AUX`) | **measured** 15 Dec 2026 |
| S2 | `PROGRAM_PAD` (`0x26`) selects which pad the other `PROGRAM_*` writes apply to | **measured** 15 Dec 2026 |
| S3 | **Each `PROGRAM_*` handler writes one byte of the current pad's voice record**: MIXLVL `+0x9`, MIXPAN `+0xA`, AMPLATK `+0xB`, AMPLDCY `+0xC`, AMPLREL `+0xD`, TUNE `+0xE`, FILTFREQ `+0xF`, ASNMODE `+0x10`, MIXDEST `+0x11`, MIXEQ `+0x12`, MIXFXLVL `+0x13`. These are the fields the drum-kit file stores, so its value ranges apply ([boot-and-firmware.md](boot-and-firmware.md)) | code |
| S4 | `PROGRAM_TUNE`'s handler clamps to −12…+12 semitones; `PROGRAM_MIXDEST`'s (runtime 0xC0DE) stores the value as a raw byte with **no range check** | code |
| S5 | **There is no MIDI-channel property.** `SETUP_MIDI_*` is exactly CLOCKIN, CLOCKOUT, THRU and PGMCHANGE, and no channel property exists anywhere in the image, so the per-layer channels **cannot be set this way** — only from the panel, or through a restore of a built setup ([boot-and-firmware.md](boot-and-firmware.md)) | code |
| S6 | Each `SETUP_*` property is a get/set pair on one field of the saved setup (bus message 0x40000F get, 0x400010 set): e.g. THRU is setup byte `0x03`, BACKLIGHT `0x53` (0 off … 10 full) | code |

### The hidden effect-edit pages

The EFFECTS key steps through a four-page list — the normal EFFECTS page, then **`REVERB EDIT`, `COMPRESSOR EDIT`
and `EQ EDIT`** — only if the byte at runtime 0x42EB2C is set (0x15C30). Nothing in the image writes that byte and
no pointer to it exists, so those pages cannot be reached in this build. On them, SAVE/COPY sends that effect's
whole property set out of MIDI OUT as a `F0 00 00 0E 2D 07 [02 id v0 v1 v2]… F7` batch (runtime 0x165DC →
0xD1A0) [code]. That looks like the maker's voicing tool for the effect presets, and the reason the `07` receiver
exists [inferred].

### What can't be done over MIDI

| ID | Question | Answer | Tag |
|---|---|---|---|
| N1 | Read a parameter or memory | no: both property commands are writes with no reply and no address | code |
| N2 | Get factory patterns, kits or samples out | no. The only outbound bulk path is the backup, which walks the **serial flash** in 64-byte blocks over SPI and skips free blocks: user patterns, songs, setup and user kits. The factory content is on the **parallel flash**, read only by the audio engine's streaming cache | code |
| N3 | Start a firmware update from the running app | no: `03` is not in the dispatch, so only the boot loader takes update blocks | code |
| N4 | **Trigger the backup dump remotely** | **no.** `BackupStart` (runtime 0x04) and `BackupSend` (0xCE) each have exactly one caller, the System Setup page's message handler (`ui\uisysset.c`, runtime 0x1A46E). On a key-down message with key code 0x29 — REC by the manual's page 17, inferred — and no backup running, it starts the backup, then sends one packet per periodic message until the end, showing `SENDING` / `MIDI`. Key messages come only from the panel (N5) | code |
| N5 | **Press a key remotely** (half of a remote panel) | no. The panel is a 6-row key matrix scanned by a timer interrupt (runtime 0xFFA0B388) into RAM that nothing else writes; the main loop turns changes into key-down, key-up and dial messages on the message bus, and **that loop is the only place in the image that posts them** (all 79 broadcast call sites checked). No MIDI path writes the key state or posts a key message | code |
| N6 | **Read the screen remotely** (the other half) | no: no transmit path carries display text ([midi-documented.md](midi-documented.md), "What it transmits") | code |
| N7 | **Select a pattern or a song** | no MIDI path at all: not Song Select (ignored), not a CC, not a note, not a property. Program Change selects kits only | code |

What remote control there is: notes, bass bend, Program Change for kits (with PROG CHANGE on),
Start/Continue/Stop and SPP (with CLOCK IN on), and the `02`/`07` property writes. A whole configuration — setup,
patterns, songs, kits — can also be written by a restore, which needs RESTORE mode entered at the panel and replaces
all user memory.

## How it was found

The V1.02 update file was unpacked (see [boot-and-firmware.md](boot-and-firmware.md)); the image turned out to be a
Blackfin boot stream, so it was loaded into Ghidra (with a Blackfin module) block by block at the runtime address
each block header gives, and decompiled; GNU binutils built for `bfin-elf` served for spot disassembly. The strings
came first: this is a debug build, so asserts carry file, line and the expression itself, and they named
`SYX_CMD_BACKUP_PACKET`, `SYX_CMD_CONTROL_BATCH` and the handler `OnPropetySysEx` (the maker's spelling). The parser,
dispatch and handlers were then read from their own entry points, so each command byte is the value the code
compares against, not a guess.

**The property IDs** came from the `Property` structs in initialised data, located by the difference-signature
method described above.

**The receive path and the remote-panel answer** came from following every byte from the UART ring through the
parser's tables to the message bus, listing every handler registered on the bus and every call site that posts a
message, and every caller of the one transmit routine.

**The hardware verification** (15 Dec 2026) was done by sending to a unit and observing effects, because nothing
replies: `SETUP_MIDI_THRU` was toggled and the MIDITHRU echo watched; `PROGRAM_MIXDEST` was changed and the result
heard on the outputs; and the backup format was confirmed by restoring a config and reading the value back from the
panel. Captures were taken before and after each change and diffed.

**Method notes** that may save time on other devices:

- **Prefer a check the data can fail.** The 7-bit packing was settled by asking which scheme makes a checksum come
  out, not by which output looks plausible.
- **Beware a check that cannot fail.** Two different checksum relations on these packets both hold perfectly and
  are algebraically the same statement, true of any data whatsoever. Which byte is the checksum had to be settled by
  behaviour instead.
- **A checksum cannot see where high bits go.** Moving bit 7 between the bytes of one packed group keeps the sum,
  and a packer that inverts its unpacker round-trips anyway. Text in the payload, which never carries bit 7, settles
  the order.
- **Look for boot-stream block headers before inferring a memory map.** A Blackfin image that is a boot stream
  carries every block's runtime address; deltas inferred from call targets or switch tables can be off by a few
  bytes per block and still look right, because "every switch-table entry lands in code" survives a small shift.
- **A uniform array makes a wrong data delta look right**: off by a multiple of the record size, it still lands on
  "a valid struct". Pin it by the array's ends, or by what the code does with the address.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which pad index is the kick (a test deliberately set all twelve at once, so the index was never isolated) |
| Q2 | The value range of each effect property; the pad properties' ranges follow from the kit file and `MIXDEST` is measured |
| Q3 | SPP past the end of a pattern (the wrap modulo its length), and SPP in Song mode, are read from code only ([midi-documented.md](midi-documented.md), D2) |
| Q4 | The remote-panel negative rests on the message bus being the only route from the parser to the UI. The parser's own actions call nothing but the bus, the SysEx parser and the transmit routine, so the gap (a direct call from L1 code the disassembly did not follow) is small |


# SR18: hardware

Alesis' service manual is titled "SR-18 (LD32)", P/N 8-31-0183-A [reported]; we haven't seen it. The CPU, storage
and memory map below come from the firmware.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | **Analog Devices Blackfin**: 896 `LINK` and 1,264 `UNLINK` frame instructions, 6,497 load-immediate-half words, long calls in the `E3xx` form. Two 16 KB L1 instruction banks at 0xFFA08000 and 0xFFA10000, exactly an ADSP-BF531's; the part is also reported as a BF531 | code (architecture, L1 layout); reported (part) |
| H2 | Board | "LD32", shared with the Akai XR20; the firmware senses which product it is in | reported (name); code (sensing) |
| H3 | Storage | three areas, below | code |
| H4 | Outputs | Main L/R (two TS jacks), Aux L/R (one TRS jack), phones; an instrument input mixed into the output | documented |
| H5 | MIDI | IN; one OUT (MIDITHRU merges IN into it) | documented |
| H6 | Panel | a 6-row key matrix and LEDs, scanned by a timer interrupt; a VALUE dial; two footswitch inputs (inferred, below) | code |
| H7 | Power | 12 V DC 500 mA, **centre-negative** (the rear-panel symbol; the manual doesn't say), or 6 × AA | documented; measured (polarity, from the unit's panel) |

**The three storage areas** [code]:

| ID | Where | Holds | Driver |
|---|---|---|---|
| S1 | Banked parallel flash | **the samples**, plus factory programs, kits and effect presets: sample descriptors (2 bytes per sample, loop index, rate, channels) and a streaming cache with RAM copies of end and loop regions. Its table header carries the sound ROM's version string, shown on a hidden page at power-on ([boot-and-firmware.md](boot-and-firmware.md)) | `drivers\flash.c`, `tables\cache.c` |
| S2 | Serial (SPI) flash, paged, with a RAM shadow | **the filesystem**: user patterns, songs, setup, user drum kits and bass programs, in 64-byte blocks over the whole part. The driver knows two sizes: 1 MB (16,384 blocks) and 128 KB (2,048 blocks) | `drivers\sflash.c`, `file\sflashcache.c` |
| S3 | Application flash | the firmware image (the update file replaces only this) | the boot loader |

So a firmware update should not disturb patterns or sounds: they are on other chips [inferred]. No PCM audio and no
instrument names are in the image [code]. Which serial-flash size a unit has is not read from the code; the manual's
note capacity, about 150,000, fits 1 MB (16,384 × 60 bytes ÷ 6 bytes per note ≈ 164,000) and not 128 KB [inferred].

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Blackfin (ADSP-BF531 reported) | CPU | UART at 0xFFC00400 (written by one transmit routine, runtime 0x1569C, its init and its TX interrupt); SPI status at 0xFFC00508 (SPI_STAT) | code; reported (part) |
| C2 | SPI NOR flash | the filesystem (S2); read with opcode `03`, the standard SPI NOR read | on SPI | code |
| C3 | parallel flash, banked | samples and factory tables (S1) | not placed | code |
| C4 | key matrix | 6 rows: row select written at 0x2030A000, columns read at 0x2030C000; LEDs at 0x20306000. The scan interrupt (runtime 0xFFA0B388) keeps the key state at 0x42EF34 | external bus | code |
| C5 | product sense | a probe in L1 instruction memory, result stored at 0x42EBE4 (0 = Alesis SR18, else Akai XR20), tested in about 16 places | written at image 0x023BC, read at image 0x03878 | code |
| C6 | footswitch inputs | two port-F inputs (mask 0xC000, read at runtime 0xFFA08CCC) sampled into the key state at boot and on every scan | GPIO | code (inputs); inferred (that they are the footswitch jacks) |

### The panel keys, named

The boot loader's Diagnostics `Switch` test names every panel key (switch → name table at runtime `0xFFA097C4`,
strings based at `0xFF8044C0`). In its index order the keys are: 1–12 `Pad1`–`Pad12`; 13 `Stop`, 14 `Play`,
15 `Rec`, 16 `A`, 17 `B`, 18 `Fill`, 19 `Mute`, 20 `NotRep` (Note Repeat), 21 `Roll`, 22 `TapTem` (Tap Tempo),
23 `Copy`, 24 `Erase`, 25 `RecSet`, 26 `SysSet` (System Setup), 27–36 `0`–`9`, 37 `<Page`, 38 `Page>`, 39 `Dec`,
40 `Inc`, 41 `Preset`, 42 `PatSng`, 43 `PatPly`, 44 `DrmSet`, 45 `Effect`, 46 `StpEdt` (Step Edit), 47–51
`Drum`/`1Shot`/`Perc`/`Synth`/`Bass`, then `Count`/`Start`. (This is the boot-loader index numbering; the running
application scans the same matrix but numbers its key ids differently.) [code]

## Memory map

The update file loads 327,632 bytes at 0x00020000–0x0006FFD0, but that is the loader's staging area. **The image is
a Blackfin BF53x boot stream**: 260 blocks, each a 10-byte header (u32 runtime address, u32 byte count, u16 flag:
`0x0001` zero-fill with no data following, `0x0010` ignore, `0x8000` final) followed by its data. The blocks tile the
image exactly and only the last is flagged final, so every runtime address is given by the file itself [code]. The
boot loader that reads these headers is below 0x20000 and not in the file.

| ID | Blocks | Runtime | In the image | What |
|---|---|---|---|---|
| A0 | 1, ignore | (0xFF800060, 4 bytes) | 0x0000A | not loaded |
| A1 | 1 | 0x00004–0x10001 | from 0x00018 (runtime + 0x14) | SDRAM code, first block |
| A2 | 1 | 0x10002–0x1E9B5 | from 0x10020 (runtime + 0x1E) | SDRAM code, second block |
| A3 | 188 | 0x400000–0x42F893 | headers 0x1E9D4–0x4777E | SDRAM data and `.bss`: small blocks alternating data and zero-fill; tables 0x40517C–0x420710; most strings (the asserts) 0x425270–0x42E6E2; `.bss` 0x42EB18–0x42F894 |
| A4 | 67 | 0xFF804000–0xFF807FB3 | headers 0x47788–0x48054 | L1 data SRAM bank A: initialised data — the `Property` structs, the message-bus handler slots, zeroed templates |
| A5 | 1 | 0xFFA08000–0xFFA0BFB3 | from 0x4805E | L1 instruction SRAM bank A |
| A6 | 1, final | 0xFFA10000–0xFFA13FB3 | from 0x4C01C | L1 instruction SRAM bank B |

Laid out this way, 3,355 of 3,767 direct call targets and 588 of 704 absolute ones land on a `LINK` (the misses are
frameless leaf routines such as `memcpy` and the divide helpers), and all 63 property handlers are function entries
[code].

**Places in RAM** (runtime) [code]:

| ID | Address | What |
|---|---|---|
| R1 | 0x42EE90 | the `Setup` struct, the saved setup's source ([file-formats.md](file-formats.md)) |
| R2 | 0x42F1C0 | the 256-byte MIDI receive ring, filled by the UART interrupt |
| R3 | 0x401008 | the status → message-type tables of the MIDI parser |
| R4 | 0x401070 | the parser's 32-state × 16-type transition table |
| R5 | 0x42540C | the 33-entry switch on the parser state |
| R6 | 0x42EBFC | the bank (CC 0/32) per channel |
| R7 | 0xFF804174 | the message bus: 20 handler slots, each a bit mask, a handler and a name; broadcast at 0xFFA09764, register at 0xFFA09834 |
| R8 | 0x42EF34 | the key state, written only by the scan interrupt |
| R9 | 0x42EED4, 0x42EED6, 0x42EED7 | the CLOCK IN, MIDITHRU and PROG CHANGE flags the receive path tests |
| R10 | 0x42EB2C | the flag that would open the hidden effect-edit pages (never written) |

**SDRAM: 2 MB in each 4 MB bank, mirrored** [code; measured 21 Dec 2026: `0x62EB30` read the same screen text as `0x42EB30`, `0x200200` the app's code at `0x000200`, and `0x300000` the same as `0x100000`]. The boot loader's memory test checks
only `0x000000`-`0x1FFFFF`, `0x400000`-`0x5FFFFF`, `0x800000`-`0x9FFFFF` and `0xC00000`-`0xDFFFFF`, and every
buffer and heap in the app stops at its bank's base + 2 MB, so the upper half of each bank repeats the lower:
`0x200000` reads and writes `0x000000`, `0x300000` is `0x100000`, `0x62EB30` is `0x42EB30` [inferred mechanism:
the controller is set for 16 MB with 8-bit columns, `EBIU_SDBCTL = 0x0001`, which takes row address bits up to A21,
and a 64 Mbit part has one row line fewer]. The low 2 MB holds the app's code, then the sequencer's event pool
(`0x1E9B8`-`0x1F35B8`, 1,920,000 bytes); only `0x1F35B8`-`0x1FFFFF` (about 48 KB) is used by nothing [code].

What the 320 KB image holds, by content [code]:

| ID | Image offset | Size | Contents |
|---|---|---|---|
| M1 | 0x00014–0x21000 | ~132 KB | application code (SDRAM) |
| M2 | ~0x22000–0x3E000 | ~110 KB | DSP lookup tables (smooth curves), some strings interleaved |
| M3 | 0x3E000–0x46000 | ~32 KB | strings, mostly asserts; `V1.02` at 0x42AF4 |
| M4 | 0x46000–0x4805E | ~8 KB | the C library's strings, then the L1 data blocks (A4) |
| M5 | 0x4805E–0x4FFD0 | ~32 KB | code that runs in L1 instruction SRAM (A5, A6) |

**Interrupts** [code]: the UART receive interrupt fills R2 and the main loop drains it one byte per pass (runtime
0x4354), taking real-time bytes out before the parser; a timer interrupt scans the key matrix (C4); the UART
transmit interrupt drains what 0x1569C queues.

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | Firmware V1.02, its boot-stream headers, disassembled and decompiled | everything tagged code |
| Z2 | Alesis, SR18 Reference Manual | outputs, MIDI, power, the note capacity |
| Z3 | Reports of the service manual's title and parts list | board name, CPU part |

Details in [sources.md](sources.md).


# SR18: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | units shipped with V1.01 or V1.02; **V1.02 (1 Oct 2008) is the only update ever released**: SysEx data exchange between two SR18s, and stability | reported |
| F2 | Distribution | a 223 KB zip holding one file, `ld32-app-1.02.syx`, offered by Alesis behind a name-and-email form; the file itself was never archived publicly | reported |
| F3 | The file | **1,707 SysEx messages**, each `F0 00 00 0E 2D 03 <232 bytes> F7`. `2D` and `03` are constant throughout (product and message type, presumably) | code |
| F4 | **Packing** | each payload byte contributes its **low 7 bits, most significant first, to one continuous big-endian bitstream**, which is cut into 8-bit bytes: 232 × 7 / 8 = 203 bytes per message. Neither common group-of-eight scheme (high bits first or last) decodes: they give plausible-looking noise with no strings | code |
| F5 | Block | 192 bytes of image, a **little-endian load address**, five zero bytes, a constant `05`, one checksum byte. The checksum is the **XOR of every decoded byte before it** — the 192 image bytes, the 4 address bytes, the 5 zeros and the `05` (the trailing `05` must be included, which is why image-only and image+address spans fail). With it the format is closed: the stock `.syx` rebuilds **byte for byte**, so a patched update can be built ([firmware-v2.07.md](firmware-v2.07.md)) | code |
| F6 | Image | addresses run 0x00020000 to 0x0006FFD0 in steps of 0xC0, no gaps or overlaps; the last message carries 80 bytes. So **327,632 bytes loaded at 0x20000**, a staging area. The boot loader below 0x20000 is **not** in the file (but has since been read off the unit's flash — see [The flash and the boot loader](#the-flash-and-the-boot-loader-read-off-the-unit)) | code |
| F7 | **Image format** | a **Blackfin BF53x boot stream** of 260 blocks, each with a 10-byte header giving its runtime address, byte count and flags; the boot loader scatters them into SDRAM and L1 SRAM. The runtime map is in [hardware.md](hardware.md) | code |
| F8 | Build | a **debug build**: asserts with `__FILE__`, line and expression, `__func__` names, about 70 source files (`midi/`, `sequence/`, `song/`, `pattern/`, `program/`, `property/`, `page/`, `ui/`, `voices/`, `effects/`, `drivers/`, `file/`, `panel/`, `message/`, `tables/`, `utils/`) | code |
| F9 | Hidden modes | the **application** has no test/factory/diagnostic mode (no such strings in the app image), but the **boot loader has a factory Diagnostics self-test menu** — hold `[1]+[2]+[3]` at power-up (see "Boot-loader diagnostics" below). The app's own hidden things are the power-on version page (B3) and three effect-edit pages no code can reach ([midi-undocumented.md](midi-undocumented.md)) | code; reported ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0)) |

## Boot sequence

The boot loader isn't in the update file; the application's own start-up was read from the code (runtime
addresses: main start-up 0x38AC, first page 0x15E2A). Key codes are the scanner's bit index + 1; their names come from
the manual's key combinations and from the page each code opens elsewhere in the firmware [code; inferred for
ERASE and REC].

| ID | Held at power-on | What it does | Tag |
|---|---|---|---|
| B1 | SAVE/COPY (key 0x18) | mounts the filesystem in **RESTORE** mode and shows `RESTORE MIDI`: the only mode in which `04`/`05`/`06` are accepted | code; documented |
| B2 | SAVE/COPY + ERASE (0x18 + 0x12) | LCD `SYSTEM` / `REINIT`, then the serial-flash filesystem is wiped (0x105F2) and mounts empty: the **factory reset** | code; documented |
| B3 | **SYSTEM SETUP** (0x19) | a read-only two-page list, `HIDDEN` in the code (a name it isn't seen to draw): `VERSION`, the application version (`V1.02`), and **`SOUNDROM`**, the version string from the sample flash's table header (`V1.06d` on the unit seen). The `SOUNDROM` page is undocumented. Seen on a unit: holding SYSTEM SETUP at power-on opened it on `VERSION`, and a panel control stepped to `SOUNDROM V1.06d` | code; measured 21 Dec 2026 |
| B4 | REC | the boot loader's download mode ("Download Ready"); a blank screen instead means a hardware fault. Not in this image | reported |
| B5 | Footswitch | two inputs are sampled into the key state at boot and on every scan; that they are the footswitch jacks, and how the polarity the manual mentions is learned, is not traced | inferred |

No other key is tested during start-up: every call of the key-held test (0x1305E) outside these two routines is in a
page handler at run time [code].

**A failed assert halts the unit** (0x37E0): it loops forever, scrolling `Assert` and the failing `file.c:line
expression` on the LCD. A power cycle is the only way out [code].

## The whole-memory backup and restore

The manual documents only that Setup page 17 "SEND OUT MIDI?" dumps patterns and songs, and that powering on with
SAVE/COPY held restores them. The format below was worked out from captures and the firmware, and **used to build a
configuration off line and write it into a unit**. Code addresses in this section are **runtime**.

### On the wire

A dump is one `04` header, then one `05` message per occupied flash block, then one `06` end. **Only the panel starts
a dump** (System Setup page 17); there is no MIDI trigger ([midi-undocumented.md](midi-undocumented.md), N4) [code].

| ID | Message | Detail | Tag |
|---|---|---|---|
| W1 | `F0 00 00 0E 2D 04 … F7` | 21 bytes: two NUL-terminated strings, the **firmware and boot versions** (`V1.02`, `V1.06d` on the unit read) | measured 15 Dec 2026 |
| W2 | `F0 00 00 0E 2D 05 <80 packed bytes> F7` | 87 bytes: **70 data bytes** 7-bit packed | measured 15 Dec 2026 |
| W3 | `F0 00 00 0E 2D 06 <3 packed bytes> F7` | 10 bytes: a packed u16, the number of `05` packets, checked against the packets received | measured 15 Dec 2026; code |

### The 7-bit packing: groups of eight, first byte carries

| ID | Fact | Tag |
|---|---|---|
| K1 | Each group of 8 bytes on the wire is **one high-bit carrier followed by seven payload bytes**, the carrier holding bit 7 of each of the next seven, **most significant first**: carrier bit 6 belongs to the first payload byte, bit 0 to the seventh. 80 packed bytes → 70 data bytes | measured 15 Dec 2026 |
| K2 | This is **not** the eighth-byte-carries scheme used by several other makers. The firmware file itself (F4 above) uses a third scheme again — a continuous MSB-first bitstream — so this device uses two different packings in two places | measured 15 Dec 2026 |

**How the packing was settled**: by a test the data could fail. Under the eighth-byte scheme **no** checksum form
held for a single packet; under the first-byte scheme a complemented sum held for **all twelve** packets across two
captures.

**A sum cannot settle the carrier's bit order**, because moving high bits between the bytes of one group leaves
their sum unchanged. Three tests that can, all from captures of a unit holding drum kits, patterns and a setup:

- **Text** never carries bit 7. Of 1,110 letters in runs of letters, MSB-first gives **0** a high bit; LSB-first
  gives 177.
- **Packet numbers** run 0 to 80 in order under MSB-first, against 0–11, then 140, 141, 158, 42… under LSB-first.
- **Block indices** form clean runs (0–5, 228–233, 700–731…).

### Inside a 70-byte packet

| ID | Byte | Field | Tag |
|---|---|---|---|
| S1 | 0–1 | **packet number**, u16 little-endian, from 0. The restore refuses a packet whose number isn't its own count of packets so far, so byte 1 is non-zero only from the 257th packet on | code; measured 15 Dec 2026 (byte 1 zero in all 93 packets seen) |
| S2 | **2** | **checksum**: chosen so all 70 bytes sum to **0xFF** (mod 256) | measured 15 Dec 2026; code |
| S3 | 3 | zero in all 93 packets seen | measured 15 Dec 2026 |
| S4 | 4–5 | **flash block index** the dump read the block from, little-endian. **The restore ignores it** and writes packet *n* to flash block *n*, so a restored filesystem is packed into blocks 0 upward wherever the dump found it | measured 15 Dec 2026; code |
| S5 | 6–69 | the **64 bytes** of that flash block | measured 15 Dec 2026 |

**Which byte is the checksum could not be decided arithmetically.** "Byte 2 is the complement of the sum of the
rest" and "byte 69 is the complement of the sum of bytes 0–68" are **the same statement** — both reduce to "all 70
sum to 0xFF" — so the data cannot choose between them. Behaviour does: byte 69 holds steady per packet number across
every dump, while byte 2 moves to absorb any change; and the restore's check (0xD59C) is on the sum of all 70.

### The restore path

| ID | Step | What the firmware does | Tag |
|---|---|---|---|
| P1 | `04` | starts the restore (only in RESTORE mode) and zeroes its two counters (0xD716); reads none of the message's bytes | code |
| P2 | each `05` | K1-decodes 70 bytes (0xD850); requires all 70 to sum to 0xFF and bytes 0–1 to equal the packets received so far (0xD59C); requires that count to be below the filesystem's block count and writes bytes 6–69 to flash block *count* (0xD7CA) | code |
| P3 | `06` | K1-decodes a u16 and fails (error 5) unless it equals the packets received (0xD77C) | code |
| P4 | next power-on | the mount checks every block and file and frees what breaks the rules below (H1–H6, F1–F2) | code |

The **decoded byte layouts** — the filesystem's 64-byte block header, the five file types and each file's fields (setup, pattern, song, drum kit, bass program) — are in [file-formats.md](file-formats.md). The restore writes each packet's 64 data bytes straight into one flash block.

### Restoring, and the trap in it

Power on holding SAVE/COPY; the display reads `RESTORE MIDI`. Send the header, the packets and the end.

| ID | Fact | Tag |
|---|---|---|
| R1 | The display **counts each packet** (`restore 1`, `restore 2`, …) and then shows `CLEANUP` with a rising counter before returning to `RESTORE MIDI` | measured 15 Dec 2026 |
| R2 | Replaying a unit's own dump restores it correctly, verified by reading the value back from the panel after a power cycle | measured 15 Dec 2026 |
| R3 | **A packet count on the display does not mean the configuration was kept.** A restored file whose checksum (F2) is wrong is counted and cleaned up, and then **silently freed at the next boot** by the mount (F3), leaving the unit with nothing saved | measured 15 Dec 2026; code |
| R4 | With the file checksum recomputed, an edited setup is accepted **and kept**: a MIDI channel set to a value the unit had never held read back from the panel after a power cycle | measured 15 Dec 2026 |
| R5 | A restore replaces all user memory: patterns and songs by the manual, and with them the kits and setup, which are files in the same filesystem | documented; inferred (kits, setup) |

**So a configuration can be built off line and written to a unit.** The chain: capture a dump (or start from
nothing), unpack the packets, reassemble the files, edit or add fields, recompute each file's checksum, put the bytes
into blocks with valid headers, number the packets from 0, recompute each packet's checksum, repack, and send in
RESTORE mode with an `06` count that matches. A setup built this way is proven on a unit; a built pattern, song or
kit has not yet been restored.

**If you try this**: always power cycle and read the result back. Nothing on the wire reports failure — the device
never replies to any of these three commands — and the display's packet count looks identical either way.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | hold REC at power-on (B4), then send the `.syx` from a computer (Alesis named MIDI-OX and SysEx Librarian) | reported |
| U2 | What it writes | the application flash only; patterns and sounds are on other chips | code; inferred |
| U3 | Safety | the running application ignores command `03`, so only the boot loader can take update blocks | code |
| U4 | **Risk** | owners on three separate forums (among them [talkbass.com](https://www.talkbass.com/threads/alesis-sr-18-firmware-update-1-02-problem.973524/), [homerecording.com](https://homerecording.com/bbs/threads/sr-18-firmware-update-unit-is-dead.360106/)) report units left stuck or dead after this update, including one who sent it as a rescue to a blank-screen unit, saw every expected message, and stayed bricked | reported |
| U5 | **Reflash from running mode** | the stock application has no update path, but an **unofficial build with a SysEx monitor can reprogram the application flash over MIDI from normal running mode, and reboot itself** by the watchdog — proven on a unit, writing the app region only ([firmware-v2.07.md](firmware-v2.07.md)) | measured 18 Dec 2026 |

## The flash and the boot loader (read off the unit)

A stock SR-18 has no read command, so this was blank until an unofficial firmware with a SysEx monitor was built
([firmware-v2.07.md](firmware-v2.07.md)); with its **peek** the flash and the boot loader were read directly off
the unit. All of the following is our own reverse engineering of the device, not a service manual.

| ID | Item | Detail | Tag |
|---|---|---|---|
| D1 | **Two flash devices** | the app and boot loader are on a **banked parallel NOR** mapped into the Blackfin async bank at `0x20000000` (offset *N* reads at `0x20000000 + N`); the user filesystem (setup, patterns, songs, kits) is a **separate serial SPI flash** on chip-select SSEL2 | code; app region proven by peek, measured 18 Dec 2026 |
| D2 | **The NOR** | AMD/Spansion command set, **32 MB** (`FLASH_BYTES = 0x2000000`) in **32 × 1 MB banks** (`FLASH_NUM_BANKS = 0x20`), active bank selected by a register at `0x20100000`. The boot loader (`0x0`–`0x1FFFF`) and the app (`0x20000`–`0x6FFD0`) are in bank 0; the **factory samples live in the other banks** | code |
| D3 | **The boot loader** | flash `0x0`–`0x1FFFF` (used to ~`0xADEE`, ~44 KB), the part the update file doesn't carry. Three concatenated Blackfin boot streams: a small loader, the **updater** (code to L1 `0xFFA08000`–`0xFFA0B752`), and a third L1 bank. Holds the RAM test, a **baud menu** (MIDI 31250 up through ~2 Mbaud), the SysEx download and the flash writer | code |
| D4 | **No firmware-version gate** | the updater asserts a **SysEx update *format* version** (0 or 1) and parses the payload accordingly; there is **no comparison against the installed firmware version**, so the loader does not reject a same-version or modified image | code |
| D5 | **Flash-write protocol** | **sector erase** `AA→0x555, 55→0x2AA, 80→0x555, AA→0x555, 55→0x2AA, 30→sector` then poll; **page program** (32-byte / 16-word) `AA→0x555, 55→0x2AA, 25→page, (nwords−1)→page, <16 words>, 29→page` then poll. Command cycles go to word offsets `0x555`/`0x2AA` (byte `0x20000AAA`/`0x20000554`). This is the path a reflash drives ([firmware-v2.07.md](firmware-v2.07.md)) | code |

Because the NOR is memory-mapped, the monitor reads any of it — app, boot loader and sample banks — with plain
peek. **Recovery is unaffected**: an unofficial build writes only the app region, never the boot loader, so the
hold-REC → `Download Ready` path (U1) always brings a unit back with stock `ld32-app-1.02.syx`.

## Boot-loader diagnostics and power-up modes

The boot loader's three Blackfin boot streams (D3) are three separate DXEs (executables) that load to the same L1
address, so only one runs: a **first-stage** loader (RAM test, reads the power-up keys), the **updater**
(`Download`/`Baud`, the firmware download), and a **diagnostics** self-test menu. Which runs is chosen by the key
combo held at power-up. The first-stage loader reads the panel — the timer-scanned key matrix
([hardware.md](hardware.md), C4) plus two direct port-F GPIOs (REC = bit `0x200`, footswitch = bits `0xC000`) —
so these are plain key combos, no case opening.

| ID | Hold at power-up | Mode | Tag |
|---|---|---|---|
| M1 | `[1]` + `[2]` + `[3]` | **Diagnostics** self-test menu (`Diags LCD`) | reported ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0)); matches our firmware read |
| M2 | `[REC]` | firmware **download** (`DOWNLOAD READY` → `MIDI Baud`; `[INC]` steps the baud rate, a manufacturing option) | reported; code |
| M3 | `[PLAY]` | **RAM test** (`RAM Test Wait..` → `Passed`/`Failed`) | reported; code (the `RAM Test`/`Wait..`/`Passed`/`Failed` strings) |
| M4 | `[SYSTEM SETUP]` | application **version** page (`VERSION Vn.nn`, then `SOUNDROM`: `V1.04` reported, `V1.06d` on the unit seen) — the `HIDDEN` page (B3) | reported; code; measured 21 Dec 2026 |
| M5 | `[SAVE/COPY]` + `[ERASE]` | factory reset (`SYSTEM REINIT`) — (B2) | reported; code |
| M6 | `[SAVE/COPY]` | MIDI restore (`RESTORE MIDI`) — (B1) | reported; code |

In the Diagnostics menu, `[PLAY]` runs the selected test, `[STOP]` exits it, and `[PAGE UP]`/`[PAGE DOWN]` select
the next/previous test; exit by power-cycling. The twelve tests — **read independently from the boot-loader image
(the menu table and each handler) and matching the reported list exactly**:

| ID | Test | What it does |
|---|---|---|
| T1 | `LCD` | all LCD segments on |
| T2 | `LED` | both LEDs on |
| T3 | `Switch` | press each upper-panel button; names it, `Passed` when all seen |
| T4 | `Pads` | press each pad; shows pad number + velocity, `Passed` when all seen |
| T5 | `Footsw` | operate both footswitches (`Count`/`Start`) |
| T6 | `Jog` | rotate the data dial both ways |
| T7 | `Audio` | output a tone; `[PAGE]` selects All / MainL / MainR / AuxL / AuxR |
| T8 | `MIDI` | loop MIDI OUT→IN; `Passed`/`Failed` |
| T9 | `Flash` | `FLASH Write 100% Passed` (no user data overwritten) |
| T10 | `EEPROM` | `EEPROM Passed` (no user data overwritten) |
| T11 | `Board` | `BOARD ID Passed` (checks two internal boards are compatible) |
| T12 | `Vers.` | `BootVers 1.00` (the boot-loader version) |

Our firmware read gave the same twelve tests, in this order, and the same `BootVers 1.00`; the diagnostics menu
code is the renderer at runtime `0xFFA0B304`, its table at `0xFF80412C`, and the key-index→name table at
`0xFFA097C4`. (The exact internal routing that selects a DXE from the key combo is not yet read out; the combos
above are the observable behaviour.)

## Recovering a sound-ROM sector

The download mode (hold `[REC]` at power-on → `Download Ready`, M2) is **bank-aware**, so it can rewrite any sector
of the 32 MB flash, not only the application. This is the way back from a **sound-ROM sector write that is
interrupted**: an unfinished write leaves the sector erased, and the application then asserts at boot on the blank
sample's header and never reaches its command loop — so an in-application monitor cannot repair it, but the boot
loader, which runs first, still can.

Send a firmware-update `.syx` (F3–F5) whose blocks carry the sector's correct bytes, each block's **load address
being that byte's physical NOR offset**. What the updater does with a block (read from the updater code, confirmed
on a unit):

| ID | Step | Detail | Provenance |
|---|---|---|---|
| C1 | Bank select | the updater reads the bank from the load address and writes the bank latch at `0x20100000`, then addresses within the 1 MB window — so a sound-ROM address is written to its own bank, not bank 0 | code |
| C2 | Sector erase | the per-page writer is called with a **word** address, so its `address & 0xFFFF == 0` erase test is a **128 KB** byte boundary: the 128 KB sector is erased once, by the block at the sector base, and later blocks only program | code; measured 19 Dec 2026 |
| C3 | Page program | 32-byte pages, `0xFF`-padding a short final page; the write length is the block's own | code |
| C4 | Checksum | each block's XOR (F5) is re-checked, and on a mismatch the loader prints `download csum!` and **stops** — it never writes a bad block | code; measured |

Three constraints on the `.syx` follow, each of which shows on the unit if broken:

| ID | Rule | Symptom if broken | Provenance |
|---|---|---|---|
| C5 | Use the stock **192-image-byte** block size only | a larger block overflows the receive buffer and the counter stays at `Download 0k` | measured 19 Dec 2026 |
| C6 | No short final block with a zero-padded 7-bit tail | it mis-decodes and fails the checksum (`download csum!`) | measured 19 Dec 2026 |
| C7 | The checksum is the full **8-bit** XOR (F5), not masked to 7 bits | every block fails the checksum | code |

Because 192 bytes does not divide a 128 KB sector, tile the sector with 192-byte blocks and let the **final block
overlap** its neighbour so it ends exactly on the sector boundary; the overlap reprograms identical bytes, which is
idempotent on this NOR. On the unit the write-address counter then climbs to the sector end with no `csum!`;
power-cycle normally afterwards, and the rebuilt sector reads back byte-identical to its source. **The source must
be that unit's own bytes** for the sector (from a prior read-back of the same unit) — banks differ between units
and firmware builds.

## Open questions

| ID | Question |
|---|---|
| Q1 | The factory **sample ROM** (the other NOR banks, D2) is read out and its layout decoded, and the **write path is proven** — a 128 KB sound-ROM sector was erased, reprogrammed over MIDI and verified against the unit's own contents ([sound-rom.md](sound-rom.md), "Writing a sample"). Open is installing a **different** sample ≤ its slot and confirming it plays correctly |
| Q3 | Whether the XR20's release is the same image (no second image is known to exist) |
| Q4 | Whether a pattern, song or kit built off line restores and plays as built; the layouts are proven only on files the unit wrote |
| Q5 | The range of bass notes the pattern player accepts: the firmware checks a bass note plus transpose against bounds not yet read |
| Q6 | Which serial-flash size a unit has (1 MB inferred, [hardware.md](hardware.md)); the MEM FREE page after a restore of known size would tell |
| Q7 | The effect of a song tempo above 255 BPM, read from code only |


# SR18: file and filesystem formats

The SR18 keeps all user data in one filesystem on its serial flash — no card, no disk. The whole-memory MIDI
dump that reads and restores it (the `04`/`05`/`06` messages and their 7-bit packing) is the transport and lives in
[boot-and-firmware.md](boot-and-firmware.md#the-whole-memory-backup-and-restore); the application firmware image is
there too. Below is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | serial flash (~1 MB inferred; [hardware.md](hardware.md)) | the filesystem: the setup, user patterns, songs, drum kits and bass programs | the whole-memory MIDI dump / restore (panel-started) |
| M2 | parallel flash | the factory patterns, kits and samples | not in any dump; read-only to the user |
| M3 | application flash | the firmware (not user data) | the SysEx update (boot-and-firmware.md) |

The filesystem is the whole serial flash in 64-byte blocks; files are allocated across blocks, not stored at fixed
addresses, so a file is found by its type and number, never by block.

## Formats

### Inside a flash block: a header, then part of a file

The filesystem is the whole serial flash in 64-byte blocks (mount at 0x2128). Each block is a 4-byte little-endian
header, then up to 60 bytes of one file. The header's fields are as the filesystem code reads and asserts them
(0x1970, which asserts `block->Hdr.Type == filenode->Type` and the like):

| ID | Bits | Field | Tag |
|---|---|---|---|
| H1 | 0–3 | `Type`: **1 setup, 2 pattern, 3 song, 4 drum kit, 5 bass program**; 0 is never opened in V1.02; 6 or more is invalid; `0xF` is a free block | code; measured 15 Dec 2026 (all five types seen in a dump) |
| H2 | 4–10 | `Id`: the item's number, 0–99 | code |
| H3 | 11–22 | `Sequence`: the block's place in its file, from 0 | code |
| H4 | 23–28 | `NBytes`: data bytes in this block, 60 when full | code |
| H5 | 29–30 | must be 0 | code |
| H6 | 31 | carried, never used: nothing tests or sets it, the allocator (0x1848) and block writer (0x13F4) keep it, and a freed block is written all ones. So it is the erased flash's 1; every block seen has it set, and a restore may carry either value | code; measured 15 Dec 2026 |

| ID | Fact | Tag |
|---|---|---|
| F1 | **A file is its blocks in `Sequence` order**, `NBytes` of each. All 16 files in our captures reassemble with no gap | code; measured 15 Dec 2026 |
| F2 | **Every file ends in a checksum byte**: the complement of the sum of the bytes before it, so a whole file sums to 0xFF. Checked on all 16 files, of five types | code; measured 15 Dec 2026 |
| F3 | **The mount's rules** (block check 0x2050, file check 0x1D22): a block is valid if `Type` < 6, `Id` < 100, `NBytes` ≤ 60, `Sequence` is below the filesystem's block count and bits 29–30 are zero; a file is valid if its blocks run `Sequence` 0, 1, 2… with every block but the last full and its bytes sum to 0xFF. **A block or file that fails is freed, silently** (0x1DD0), and a counter is bumped | code |
| F4 | **Blocks are allocated, not fixed.** A factory-reset unit kept its setup in blocks 700–702; the same unit before the reset held a pattern there and the setup in 753–755. Find a file by `Type` and `Id`, never by block number | measured 15 Dec 2026 |

| ID | Type | File | Written / read by | Size (bytes) |
|---|---|---|---|---|
| FT1 | 1 | the **setup** (`Id` 0) | `setupfile.c`: write 0xF8B8, read 0xFA2E | 129 |
| FT2 | 2 | a **user pattern**, 00–99 | `pattfile.c`: write 0x83B2, read 0x7F7C | 59 + 6 per note + 4 per bend |
| FT3 | 3 | a **song**, 00–99 | `songfile.c`: write 0x11042, read 0x112B0 | 28 + 3 per step + 4 per tempo change |
| FT4 | 4 | a user Drum Set's **drum kit**: 24 pads, 12 drums then 12 perc | `programfile.c`: write 0xACF4, read 0xAF6A | 353 |
| FT5 | 5 | a user Drum Set's **bass program**: 1 pad | the same code | 33 |

The firmware's word for a kit or a bass sound is a *program*; a pattern names one of each. **The layouts below were
checked against a unit's whole dump** (a setup, 2 patterns, a song, 7 drum kits and a bass program): every file is
rebuilt byte for byte from its decoded fields, checksums included, and every pattern event lies inside its
pattern's length, in time order, with a non-zero velocity [code; checked 15 Dec 2026 dump]. That proves the layouts
account for every byte; the field *names* carry the tags given per row.

### What the dump contains

| ID | Fact | Tag |
|---|---|---|
| D1 | The dump reflects **saved** state only. A setting changed but not saved does not appear | measured 15 Dec 2026 |
| D2 | A unit with nothing saved sends the header and the end with **no `05` packets at all** | measured 15 Dec 2026 |
| D3 | The saved System and Record Setup is **one 129-byte file** (`Type` 1, `Id` 0) across three blocks: 128 bytes of settings and the checksum | code; measured 15 Dec 2026 |
| D4 | **Not in any file**: the factory patterns, kits and samples (on the parallel flash) | code |

### The saved setup, byte by byte

The firmware writes the setup with one function (0xF8B8) that zeroes 128 bytes and copies each setting into place
from the RAM struct `Setup`, and reads it back with one (0xFA2E) that refuses a file whose first byte isn't 1.
**Every byte not listed is a written zero.** "Factory" is what the firmware's defaults routine (0xF4EE) writes, and
every value equals a factory-reset unit's dump. "pN" is the System Setup page in the manual, whose order the
firmware's parameter list follows; "Rec pN" a Record Setup page.

| ID | Byte | Setting | Values | Factory | Tag |
|---|---|---|---|---|---|
| T1 | `0x00` | format | must be 1 | 1 | code |
| T2 | `0x01` | CLOCK IN (p5) | 0 off, 1 on | 0 | code |
| T3 | `0x02` | CLOCK OUT (p6) | 0 off, 1 on | 0 | code |
| T4 | `0x03` | MIDITHRU (p7) | 0 off, 1 on | 0 | code |
| T5 | `0x04` | program change receive (p8) | 0 off, 1 on | 0 | code |
| T6 | `0x09` / `0x1D` / `0x31` | Drums / Perc / Bass **MIDI channel** (p1) | 0 = omni (receives all, sends on 1), 1–16 | 10 / 10 / 1 | code; measured 15 Dec 2026 |
| T7 | `0x0A` / `0x1E` / `0x32` | **note receive** (p2) | 0 off, 1 on (V1, velocity as sent), 2 on (V2: v above 50 becomes 50 + (v − 50) × 77/38, capped at 127) | 1 / 1 / 1 | code |
| T8 | `0x0B` / `0x1F` / `0x33` | **note transmit** (p3) | 0 off, 1 on | 0 / 0 / 0 | code; measured 15 Dec 2026 (nothing sent after a reset) |
| T9 | `0x0C` / `0x20` / `0x34` | **note map mode** (p10) | 0 normal, *n* = multi-drum-set group (*n* − 1)×10 to +9; not for Bass | 0 | code |
| T10 | `0x11`–`0x1C` / `0x25`–`0x30` / `0x39`–`0x44` | **pad → MIDI note**, 12 pads (p4); pads 1–6 are the bottom row | MIDI note | the manual's tables; Bass all 0 (stored, not used) | code; measured 15 Dec 2026 (pad rows) |
| T11 | `0x49` | record quantize (Rec p1) | 0 off (one tick); 1 = 1/4, 2 = 1/4 triplet, 3 = 1/8, 4 = 1/8T, 5 = 1/16, 6 = 1/16T, 7 = 1/32, 8 = 1/32T (96, 64, 48, 32, 24, 16, 12, 8 ticks at 96 per quarter) | 5 (1/16) | code |
| T12 | `0x4A` | swing (Rec p3) | 0 off (50%), 1 54%, 2 58%, 3 62% | 0 | code |
| T13 | `0x4B` | click (Rec p4) | 0 off; 1–6 as T11's scale (1/4 … 1/16T) | 1 (1/4) | code |
| T14 | `0x4C` | click volume (Rec p5) | 0–99 | 70 | code |
| T15 | `0x4D` | pad velocity (Rec p6) | 0 SOFT, 1 MEDIUM, 2 LOUD (three strike curves), 3–10 FIXED1–FIXED8 (velocity 16 × *n*, FIXED8 = 127) | 1 MEDIUM (2 LOUD on an XR20) | code |
| T16 | `0x4E` | gate (Rec p2: step-entered note length) | 0–99 (%) | 80 | code |
| T17 | `0x53` | backlight (p13) | 0 off, 1–9, 10 full | 10 | code |
| T18 | `0x54` | LEDs (p12) | 0 off, 1 on | 1 | code; inferred (page) |
| T19 | `0x55` | low-battery warning (p15) | 0–99; per cent by the manual, but the page's text has the form `@ #.#V`, which would make 70 read 7.0 V | 70 | code; measured 15 Dec 2026 (factory value; not written by the defaults routine); inferred (volts) |
| T20 | `0x56` | tempo mode (p9) | 0 per pattern, 1 global | 0 | code; inferred (value order) |
| T21 | `0x57` | drum-set mode (p11) | 0 manual, 1 per pattern | 1 | code; inferred (value order) |
| T22 | `0x68`–`0x7F` | **Pattern Play pad assignments**, 12 × (pattern number, flags): flags bit 0 = preset pattern (else user), bit 1 = part B (else A) | pad *k* → preset pattern *k*, part A | code |
| T23 | `0x80` | file checksum | complement of the sum of `0x00`–`0x7F` | — | code; measured 15 Dec 2026 |

Every pad velocity is one of 16, 32 … 112, 127: the pads' eight loudness levels [code]. **Not saved**: the selected
layer and pad, the selected drum set for each layer, and the three layer mutes [code]. So a restored setup sets the
System and Record Setup pages and the Pattern Play pads, and nothing else.

**The map is proven against the unit**: editing the Perc channel from 10 to 9 in a captured dump, recomputing the
file checksum and the packet checksums, reproduces — **byte for byte, all five messages** — the dump the unit itself
sent after the same change was saved at its panel [measured 15 Dec 2026].

### Pattern file (type 2)

A 34-byte header [code]:

| ID | Bytes | Field | Tag |
|---|---|---|---|
| A1 | 0 | format, 1 (the reader rejects anything else) | code |
| A2 | 1 / 2 / 3 | beats per bar / beat unit (4, 8 or 16) / length in bars. Length in ticks = beats × 384 × bars ÷ unit, at most 12,288 | code; inferred (the names of the first and third) |
| A3 | 4–5 | tempo, BPM | code |
| A4 | 6–9, 23–33 | zero | code |
| A5 | 10–17 | name, 8 characters | code |
| A6 | 18–19 / 20–21 | the **drum kit** / **bass program** it uses: bit 15 = preset, bits 0–14 = number | code |
| A7 | 22 | transpose, signed, −12…+12 | code |

Then **12 tracks**: drums, perc, bass, each as A, A fill, B, B fill. Each track is a u16 event count, then its events
in time order, each opening with a u16 whose bits 2–15 are the **time in ticks, 96 per quarter note** and bits 0–1
a tag [code]. Then the file checksum.

| ID | Tag | Event | Bytes | Tag (provenance) |
|---|---|---|---|---|
| E1 | 1 | **note**: tag word, pad, velocity (> 0), u16 length in ticks. On drums and perc "pad" is the pad index 0–11; on the bass it is a **MIDI note**: playback adds the pattern's transpose (−12…+12) and drops a result outside 0–127, and the note picks the zone and the pitch. The bass pads play notes 52–63 (bottom row 53 55 57 59 60 62, top row 52 54 56 58 61 63), an octave up or down by the octave setting | 6 | code |
| E2 | 2 | **bass pitch bend**: tag word, s16 = the MIDI pitch-wheel value − 8192 (−8192…+8191), stored as received; legal only on the bass track. The voice adds value × 200 / 8192 cents, so the bend range is a fixed ±2 semitones; a pattern start resets it | 4 | code (not yet heard) |
| E3 | 0 | a note without its length; read, never written by V1.02 | 4 | code |

The length grows every tick while a recorded pad is held [code]. Step-entered notes in a dump have lengths of 19–21
ticks, the factory gate of 80 % of a 24-tick 1/16 [measured 15 Dec 2026 dump].

### Song file (type 3)

A 23-byte header: format 1 (byte 0), name (1–8), **tempo** in BPM (9; 120 for a new song, clamped 30–300 on read —
saved as one byte, so a song tempo above 255 would not survive a save [code, untested]), zero (10–22). Then a u16
step count and **3 bytes per step**, a pattern reference:

| ID | Bits | Field | Tag |
|---|---|---|---|
| G1 | u16 bits 0–13 | **fill start**, in ticks from the step's start; 0 = no fill. Clamped to 1 … the pattern's length and compared with the play position | code; inferred (that the fill plays from there to the step's end) |
| G2 | u16 bit 14 | part **B** (else A) | code |
| G3 | u16 bit 15 | **preset** pattern (else user): the number is clamped to 0–124 when set, 0–99 when not | code |
| G4 | byte 2 | pattern number | code |

Then a u16 tempo-change count and 4 bytes each: the step index, the beat within the step, and a u16 whose bits 0–8
are the tempo in BPM (30–300) [code]. Then the file checksum.

### Factory (ROM) patterns and songs

The 182 preset patterns and the demo song are not files on the serial flash — they live in the parallel-flash sound
ROM, in its `PATT TBL` and `SONG TBL` directories ([sound-rom.md](sound-rom.md)). Their on-ROM layout has a compact
fixed header instead of the filesystem's block header, but the **event encoding is identical** (E1–E3 above), so a
preset pattern reads out as the same 12 tracks of notes.

A preset pattern is a 48-byte (0x30) header, then the tracks:

| ID | Bytes | Field | Tag |
|---|---|---|---|
| R1 | 0–0x0F | format string `LD32 PATT V0.04` | measured (ROM read 19 Dec 2026) |
| R2 | 0x10–0x17 | time signature / length in bars (same meaning as A2) | code; inferred |
| R3 | 0x18–0x1B | u32 total length: this header + the 12 track headers + every event | measured (ROM read 19 Dec 2026) |
| R4 | 0x1C–0x23 | name, 8 characters (`Rock 1`, `Blues 1`, `Funk 1`, …) | measured (ROM read 19 Dec 2026) |

Then **12 tracks** — drums, perc, bass, each as A, A fill, B, B fill — each a 4-byte header whose bytes 2–3 are a
u16 event count, then that many **6-byte events in the same encoding as a backup pattern's notes** (E1): a u16
time/tag word (bits 2–15 the time in ticks, 96 per quarter note), then the pad (0–11 on drums and perc, a MIDI note
on the bass), the velocity and a u16 length. All 182 preset patterns decode with R3's length accounting for every
byte [measured, ROM read 19 Dec 2026].

`SONG TBL` holds a single preset song, `SR18DEMO`: a flag byte, the 8-character name, then a list of
pattern-reference steps with tempo, in the spirit of the backup song (type 3) above [code]. The exact step-record
layout is not yet pinned.

### Drum kit and bass program files (types 4 and 5)

A 16-byte header [code]: byte 0 format, 3 (1 and 2 are also read; in format 1 the tune and assign mode were stored
doubled); 1, zero; 2, the pad count (bits 0–5: 24 for a kit, 1 for a bass program); 3, bytes per pad (14 for a kit,
16 for a bass program); 4, the **EQ/compressor preset** (0 off, *n* = the *n*-th); 5, the **reverb type** (0 off);
6 and 7, the **layer volumes** of the Drum Set's VOLUME page, 0–99: in a kit, 6 is the drums and 7 the perc; in a
bass program, 6 is the bass and 7 is unused [code; the factory presets' values measured]. The voice applies it as a
gain ahead of the pad's pan and reverb send: 99 is 0 dB, 93 −3.8 dB, 78 −9.2 dB, 50 −19.8 dB, 10 −41.5 dB, and
0 is silent [code: the curve read from its table]. Format 1 and 2 files take 99 for both. 8–15, the name. Then the pad records (drums are pads 1–12, perc 13–24) and the file
checksum. Each field is the byte its `PROGRAM_*` property writes in the pad's voice record
([midi-undocumented.md](midi-undocumented.md), S3), packed as follows [code]:

| ID | Byte | Field (property) | Values |
|---|---|---|---|
| K1 | 0–7 | **sound, by name** (`PROGRAM_SOUND`) | 8 characters |
| K2 | 8 | level (`MIXLVL`) bits 0–6; **output** (`MIXDEST`) bit 7 | 0–99; 0 Main, 1 Aux |
| K3 | 9 | **pan** (`MIXPAN`) bits 0–6; **EQ/comp on** (`MIXEQ`) bit 7 | 0–100, 50 centre; the panel's seven positions are 0, 17, 33, 50, 67, 83, 100 |
| K4 | 10–11 | u16: reverb send (`MIXFXLVL`) bits 0–6; **assign mode** (`ASNMODE`) bits 7–10; **tune** (`TUNE`) bits 11–15 | 0–99; 0 single, 1 multi, 2–9 group 1–8; signed semitones −12…+12 |
| K5 | 12 | filter (`FILTFREQ`) | 0–99 |
| K6 | 13 | decay (`AMPLDCY`) | 0–99 |
| K7 | 14, 15 | attack, release (`AMPLATK`, `AMPLREL`) — **bass program only** | 0–99 |

The value names (single/multi/group, the pan positions) are the panel's own value tables [code].

**How a pad sounds** (drum and perc pads):

- **One-shot unless DECAY is 0** [code]. With DECAY 1-99 the voice starts straight in its release stage, falling at
  the DECAY rate (99: no fall, the sample plays as it is), and a note-off acts only on voices that haven't reached
  that stage (the note-off path `0x1BE22` → `0xFFA0B65A`), so the whole sample plays however long the pad or note is
  held. With **DECAY 0** the voice starts held flat and a note-off releases it at a fixed fast rate: the pad is
  **gated** and sounds only while held. So a recorded note's length matters to a drum or perc pad only at DECAY 0.
  Programs with the full attack/decay/release envelope (K7) take a third path, chosen by a flag in the program: the
  bass [inferred].
- **DECAY in milliseconds** [measured 20 Dec 2026; set live with the `07` batch, a closed-hat sample whose own ring
  is about 80 ms, time to −20 dB above 7 kHz, ±5 ms]:

  | ID | DECAY | 99 | 80 | 60-40 | 30 | 20 | 10 | 0 |
  |---|---|---|---|---|---|---|---|---|
  | DC1 | ms | 80 | 70 | 64-66 | 61 | 44 | 19 | as long as the note is held (50 in this test) |

- **Assign group** (K4, 2-9 = group 1-8): two pads in the same group cut each other. An open hat in group 1 was cut
  by the next closed hat in group 1 after 106-108 ms, against its own ring of about 280 ms [measured 20 Dec 2026].


# Alesis SR18: menu map

How to get to every screen of an SR18 running **V1.02**, and what each button does there. The pages, their order, the
dialogs and the key handling were read from the firmware and compared with Alesis' reference manual and quick start
guide; where those disagree, the row says so. All modes, menus and questions are covered. Almost nothing here has been
stepped through on a unit: the few rows tagged "measured" say what was seen.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route sr18 STATE` prints a
route.

## Panel

No control has a MIDI message: **on stock firmware there is no remote panel** (see [Remote navigation](#remote-navigation)). In this
page `hold X` is pressing X and keeping it down, and `release X` is letting go; `X+Y` is holding X and pressing Y.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATTERN/SONG | on a mode's main screen: changes between Pattern and Song mode. **From a menu it first goes to a main screen** (M27–M30) | none | documented (the first); code (the second) |
| C2 | PTN PLAY | Pattern Play mode. It opens the mode but doesn't close it: PATTERN/SONG does | none | documented (opening); code (leaving) |
| C3 | STEP EDIT | step edit of the pattern, or of the Song in Song mode; again to leave | none | documented; code |
| C4 | RECORD SETUP | opens and closes its menu; in Song mode, the Song name page instead | none | documented; code |
| C5 | DRUM SET, SYSTEM SETUP, EFFECTS | each opens and closes its menu, in every mode. A menu opens on **the page last used since power-on**. The manual offers EFFECTS in Pattern Mode only | none | code; documented (apart from EFFECTS elsewhere) |
| C6 | PAGE UP / PAGE DOWN | next / previous page, **stopping at both ends**. On a name page they move the letter cursor; in step edit, the step; while playing, see M44 and M74 | none | documented; code (the ends) |
| C7 | VALUE, INC / DEC | change the value shown; on the main screens, the pattern or Song | none | documented |
| C8 | Numbers 0–9 | enter a value; a number not finished within 2 s is dropped | none | documented |
| C9 | REC | **also the "yes" or ENTER button**. Its LED is lit while recording, and blinks while a question waits for it or in Practice mode | none | documented; code (Practice) |
| C10 | PLAY | starts, pauses, carries on. Its LED blinks when Practice is about to turn into recording | none | documented; code (the LED) |
| C11 | STOP | stops and goes back to the start. Pressed again at the start: MIDI panic | none | documented; code |
| C12 | A, B, FILL | choose the part. While playing, A or B is queued and its LED blinks until it comes in; FILL comes in at once (M131) | none | documented; code (the LED) |
| C13 | PRESET/USER | changes between preset and user patterns, or kits on any Drum Set or Effects page. The screen shows `USER` for user | none | documented; code (kits) |
| C14 | ERASE | held: asks what to erase | none | documented |
| C15 | SAVE/COPY | held: asks where to save | none | documented |
| C16 | DRUMS, PERC, BASS | choose the layer that the pads play and that the menu pages edit. MUTE+layer mutes it. BASS held: transpose | none | documented |
| C17 | TAP TEMPO | tapped: sets the tempo. Held with VALUE, INC/DEC or a number: the same, **only on screens that show the tempo** (not in menus or pattern step edit) | none | documented; code (where it works) |
| C18 | PAD 1–12 | play; on a page with a pad number, also choose the pad; in Pattern Play, start patterns | none | documented |
| C19 | ROLL | held with a pad: a roll | none | documented |
| C20 | START/STOP footswitch | starts when stopped, stops when playing | none | documented; code |
| C21 | COUNT/A/B/FILL footswitch | FILL while playing, TAP TEMPO while stopped | none | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power-on
    off --> version: hold SYSTEM SETUP
    off --> restore: hold SAVE/COPY
    off --> reinit: hold SAVE/COPY and ERASE
    off --> download: hold REC
    version --> pattern: PATTERN/SONG
    reinit --> pattern: by itself
    pattern --> song: PATTERN/SONG
    song --> pattern: PATTERN/SONG
    pattern --> pattern_play: PTN PLAY
    song --> pattern_play: PTN PLAY
    pattern_play --> pattern: PATTERN/SONG
    pattern --> step_edit: STEP EDIT
    step_edit --> pattern: STEP EDIT
    pattern --> demo: PATTERN/SONG+PLAY
    demo --> pattern: STOP
    pattern --> record_setup: RECORD SETUP
    pattern --> drum_set: DRUM SET
    pattern --> effects: EFFECTS
    pattern --> system_setup: SYSTEM SETUP
    song --> song_setup: RECORD SETUP
    pattern --> save_pattern: hold SAVE/COPY
    pattern --> erase_pattern: hold ERASE
    song --> save_song: hold SAVE/COPY
```

Drum Set, Effects and System Setup open from every mode; Record Setup opens from all but Song mode.

## States

"You see" gives the two lines of text, with `#` for a value. The manuals add signs at the edges of the display:
`PATTERN`, `SONG`, `PATTERN PLAY`, `STEP EDIT`, `RECORD SETUP`, `DRUM SET` or `SYSTEM SETUP` for where you are, `USER`
for a user pattern, and bottom right the page number (in a menu) or the tempo (on a main screen) [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.stopped` | the pattern's name, or `EMPTY PATT`, or `NO NAME`; its number; the tempo | (home) | **at power-on always preset pattern 00, part A**, so press PRESET/USER before recording or erasing. Pattern 00–99, A, B, FILL, PRESET/USER, layer, tempo | code; documented |
| S2 | `pattern.playing` | `BEAT ###` / the pattern. With a pattern queued: `### NEXT` / `PATT##`. PLAY LED lit | PLAY | the next pattern or part (queued); tempo | code; documented |
| S3 | `pattern.practice` | as stopped, with the metronome running and the **REC LED blinking**. The pads play but nothing is recorded | PRESET/USER, REC | | documented; code (the LED) |
| S4 | `pattern.recording` | as playing, with the REC LED lit | PRESET/USER, REC+PLAY | pads record; ROLL; quantize, swing and the rest from Record Setup | documented; code |
| S5 | `refused.record` | `CANT REC` / `PRESET` | REC | a preset pattern can't be recorded | code |
| S6 | `refused.erase` | `NO ERASE` / `PRESET` | hold ERASE | a preset pattern can't be erased | code |
| S7 | `transpose.octave` | `TRANSPOS` / `## OCT` | hold BASS | octave of the bass pads, −1 to +1 | code; documented |
| S8 | `transpose.pattern` | `PATTRANS` / `###` | hold BASS, PAGE UP | transpose the pattern's bass part, −12 to +12 semitones; stored with the pattern when saved | code; documented |
| S9 | `save-pattern.save` | `SAVE TO` / `PATT##` | hold SAVE/COPY | destination: a user pattern; it offers the **same number**, so a preset saved straight away overwrites the user pattern of that number. Saves all its parts | code; documented |
| S10 | `save-pattern.copy` | `COPY TO` / `PATT##` | hold SAVE/COPY, PAGE UP | destination pattern and its part (A, B, FILL). Copies the part shown only, **in working memory**: save the destination too (H5) | code; documented |
| S11 | `save-pattern.append` | `APPND TO` / `PATT##` | hold SAVE/COPY, PAGE UP x2 | destination pattern; it must have the same time signature; in working memory, as COPY TO | code; documented |
| S12 | `erase-pattern.main` | `PATTERN` / `ERASE?` | PRESET/USER, hold ERASE | | code; documented |
| S13 | `erase-pattern.fill` | `FILL` / `ERASE?` | PRESET/USER, FILL, hold ERASE | shown first if a Fill is selected; otherwise it follows `PATTERN ERASED` | code; documented (the second) |
| S14 | `erase-pattern.layer` | `DRUMS`, `PERC` or `BASS` / `ERASE?` | PRESET/USER, hold ERASE, DRUMS | the layer whose notes to erase in this part | code; documented |
| S15 | `step-edit` | `###/##` (beat / sub-beat) and the pad / `VOL #`, or a note name for the bass, or `EMPTY` | STEP EDIT | add a note with a pad; volume 1–8 | code; documented |
| S16 | `erase-step` | `ERASE` / `STEP?` | STEP EDIT, hold ERASE | one note (pattern) or one step (Song) | code; documented |
| S17 | `pattern-play.stopped` | `PATTERN` / `PLAY` | PTN PLAY | | code; documented |
| S18 | `pattern-play.playing` | the beat, or the next pattern as in S2. The code lights an LED for the pad that plays and blinks the queued one's; the manuals mention no pad LEDs | PTN PLAY, PAD | pad, A, B, FILL, PRESET/USER: what plays next | code; documented |
| S19 | `pattern-play.recording` | as playing, with the REC LED lit | PTN PLAY, PAD, REC | what you play goes into the current Song, which the manual says must be empty | documented; code |
| S86 | `pattern-play.armed` | `PATTERN` / `PLAY`, with the REC LED lit; nothing plays yet | PTN PLAY, REC+PLAY | the first pad starts the recording | code; documented |
| S20 | `pattern-play-assign` | `PAD## TO` / `PATT##` | PTN PLAY, PAGE UP | the pad; its pattern, A or B, PRESET/USER | code; documented |
| S21 | `save-setup` | `SAVE` / `SETUP?` | SYSTEM SETUP, hold SAVE/COPY | saves System Setup, Record Setup (pages 1–6) and the Pattern Play pads together | code; documented (System Setup) |
| S22 | `song.stopped` | the Song's name, or `EMPTY SONG`, or `NO NAME`; its number | PATTERN/SONG | Song 00–99; tempo | code; documented |
| S23 | `song.playing` | `###: ###` (step: beat) / `PATT##`; `NEXT ###` / `PATT##` when the next step is near or chosen | PATTERN/SONG, PLAY | FILL; tempo | code; documented |
| S24 | `song.step` | `STEP ##` / `PATT##`; `END` after the last step. **REC LED lit, though nothing is being recorded** | PATTERN/SONG, STEP EDIT | the step's pattern, A, B, FILL, PRESET/USER | code; documented (the LED too) |
| S25 | `song.recording` | as playing, with the REC LED lit | PATTERN/SONG, REC, PLAY | patterns chosen after the last step are added as steps; FILLs are recorded anywhere | documented; code |
| S26 | `save-song.save` | `SAVE TO` / `SONG##` | PATTERN/SONG, hold SAVE/COPY | destination Song | code; documented |
| S27 | `save-song.append` | `APPND TO` / `SONG##` | PATTERN/SONG, hold SAVE/COPY, PAGE UP | destination Song; 254 steps at most; in working memory, as COPY TO | code; documented |
| S28 | `erase-song` | `SONG` / `ERASE?` | PATTERN/SONG, hold ERASE | | code; documented |
| S29 | `insert-step` | `INSERT` / `PATT##` | PATTERN/SONG, STEP EDIT, hold SAVE/COPY | the pattern to insert before this step | code; documented |
| S30 | `fill-start` | `START AT` / `###/##` | PATTERN/SONG, STEP EDIT, hold FILL | where in the step the Fill starts: beats with the numbers, sub-beats with INC/DEC or VALUE | code; documented |
| S31 | `step-tempo` | `BEAT ###` / `###BPM` | PATTERN/SONG, STEP EDIT, TAP TEMPO+PAGE UP | a tempo change at a beat of the step | code; documented |
| S32 | `song-setup` | `########` / `NAME` | PATTERN/SONG, RECORD SETUP | the Song's name | code; documented |
| S33 | `demo` | `PLAYING` / `DEMO` | PATTERN/SONG+PLAY | | code; documented |
| S34 | `record-setup.quantize` | `QUANTIZE` / `SELECT` | RECORD SETUP | recording grid; also the step size in step edit | code; documented |
| S35 | `record-setup.gate` | `GATE` / `##` | RECORD SETUP, PAGE UP to page | length of recorded notes | code; documented |
| S36 | `record-setup.swing` | `SWING` / `SELECT` | RECORD SETUP, PAGE UP to page | OFF, 54, 58, 62 % | code; documented |
| S37 | `record-setup.click` | `CLICK` / `SELECT` | RECORD SETUP, PAGE UP to page | metronome OFF or one of six rhythms | code; documented |
| S38 | `record-setup.click-volume` | `CLICK` / `VOL ##` | RECORD SETUP, PAGE UP to page | metronome volume | code; documented |
| S39 | `record-setup.velocity` | `VELOCITY` / `######` | RECORD SETUP, PAGE UP to page | pad response: `SOFT`, `MEDIUM`, `LOUD`, `FIXED1`–`FIXED8` | code; documented |
| S40 | `record-setup.beats` | `BEAT` / `##` | RECORD SETUP, PAGE UP to page | this pattern's beats in a bar; REC to accept. A user pattern only, stopped | code; documented |
| S41 | `record-setup.note-value` | `NOTE VAL` / `##` | RECORD SETUP, PAGE UP to page | this pattern's beat: 4, 8 or 16; REC to accept. A user pattern only, stopped | code; documented |
| S42 | `record-setup.length` | `PATT LENGTH` / `###` | RECORD SETUP, PAGE UP to page | this pattern's length in **bars** (at most 128 beats in all); REC to accept. A user pattern only, stopped | code; documented |
| S43 | `record-setup.offset` | `###/384` / `OFFSET` | RECORD SETUP, PAGE UP to page | shift the pattern, or one pad's notes after pressing that pad; REC to do it. A user pattern only, stopped | code; documented |
| S44 | `record-setup.name` | `########` / `NAME` | RECORD SETUP, PAGE UP to page | this pattern's name. A user pattern only, stopped | code; documented |
| S45 | `drum-set.kit` | the kit's name / `DRM###`, or `BAS###` with BASS | DRUM SET | kit; PRESET/USER; with BASS, the bass program | code; documented |
| S46 | `drum-set.layer-volume` | `VOLUME` / `##` | DRUM SET, PAGE UP to page | volume of the layer, 0–99 | code; documented |
| S47 | `drum-set.sound` | the sound's name / its number | DRUM SET, PAGE UP to page | the pad's sound (bass: the one sound for all pads). The quick start guide calls this page 2; it is page 3 | code; documented (reference manual) |
| S48 | `drum-set.pad-volume` | `PAD VOL` / `##`; `N/A` for BASS | DRUM SET, PAGE UP to page | pad volume, 0–99 | code; documented |
| S49 | `drum-set.pan` | `PANNING` / a `<` or `>` mark | DRUM SET, PAGE UP to page | seven positions; `<>` is the centre | code; documented |
| S50 | `drum-set.tuning` | `TUNING` / `###` | DRUM SET, PAGE UP to page | −12 to +12 semitones | code; documented |
| S51 | `drum-set.attack` | `ENV ATTK` / `##`; `N/A` unless BASS | DRUM SET, PAGE UP to page | bass attack | code; documented |
| S52 | `drum-set.decay` | `ENV DEC` / `##` | DRUM SET, PAGE UP to page | decay; 0 holds the sound while the pad is down | code; documented |
| S53 | `drum-set.release` | `ENV REL` / `##`; `N/A` unless BASS | DRUM SET, PAGE UP to page | bass release | code; documented |
| S54 | `drum-set.filter` | `FILTER` / `##` | DRUM SET, PAGE UP to page | low-pass; lower is duller | code; documented |
| S55 | `drum-set.assign-mode` | `ASN MODE` / `######` | DRUM SET, PAGE UP to page | `MULTI`, `SINGLE`, `GROUP1`–`GROUP8` | code; documented |
| S56 | `drum-set.output` | `OUTPUT` / `MAIN` or `AUX` (number buttons 1 and 2) | DRUM SET, PAGE UP to page | the pad's output pair; the bass goes as a whole | code; documented |
| S57 | `drum-set.name` | `########` / `NAME` | DRUM SET, PAGE UP to page | the name, user kits only | code; documented |
| S58 | `save-set` | `SAVE SET` / `##` | DRUM SET, hold SAVE/COPY | destination: a user kit | code; documented |
| S59 | `effects.reverb` | the type's name / `REVERB` | EFFECTS | reverb type. The manual allows Effects changes on user patterns only; the code has no such check here | code; documented |
| S60 | `effects.send` | `SEND AMT` / `##` | EFFECTS, PAGE UP to page | the pad's reverb amount | code; documented |
| S61 | `effects.eq-comp` | the type's name / `EQ&CMP` | EFFECTS, PAGE UP to page | EQ and compression type. The manual allows Effects changes on user patterns only; the code has no such check here | code; documented |
| S62 | `effects.eq-comp-on` | `EQ&COMP` / `ON` or `OFF` | EFFECTS, PAGE UP to page | whether the pad goes through it | code; documented |
| S63 | `system-setup.midi-channel` | `MIDI CH` / `##` | SYSTEM SETUP | the layer's MIDI channel | code; documented |
| S64 | `system-setup.notes-in` | `DRUM IN`, `PERC IN` or `BASS IN` / `#####` | SYSTEM SETUP, PAGE UP to page | the layer's notes from MIDI: `OFF`, `ON V1`, `ON V2` (velocity curve) | code; documented |
| S65 | `system-setup.notes-out` | `DRUM OUT` (or the other layers) / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | the layer's notes to MIDI | code; documented |
| S66 | `system-setup.pad-note` | `NOTE` and the note / its number | SYSTEM SETUP, PAGE UP to page | the pad's MIDI note | code; documented |
| S67 | `system-setup.clock-in` | `CLOCK IN` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | follow MIDI clock, and obey Start, Continue, Stop and SPP | code; documented (clock) |
| S68 | `system-setup.clock-out` | `CLOCKOUT` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | send MIDI clock | code; documented |
| S69 | `system-setup.thru` | `MIDITHRU` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | merge MIDI IN into MIDI OUT | code; documented |
| S70 | `system-setup.program-change` | `PRG CHNG` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | let Program Change select kits | code; documented |
| S71 | `system-setup.tempo-mode` | `TEMPO` / `PERPATT` or `GLOBAL` | SYSTEM SETUP, PAGE UP to page | each pattern's own tempo, or one for all | code; documented |
| S72 | `system-setup.note-map` | `NOTE MAP` / `NORMAL`, or `D##-##` (drums), `P##-##` (percussion); not for BASS | SYSTEM SETUP, PAGE UP to page | the layer's: normal, or ten kits at once across the MIDI notes, `00-09` to `90-99`. The manual counts five groups, the firmware has ten | code; documented (as noted) |
| S73 | `system-setup.set-mode` | `SET MODE` / `MANUAL` or `PATT` | SYSTEM SETUP, PAGE UP to page | keep the current kit, or take each pattern's own | code; documented |
| S74 | `system-setup.leds` | `LEDS` / `ON` or `OFF` | SYSTEM SETUP, PAGE UP to page | panel LEDs; with them off, modes told by an LED can't be told apart | code; documented |
| S75 | `system-setup.backlight` | `BACKLITE` / `####` | SYSTEM SETUP, PAGE UP to page | OFF, 1–9, FULL | code; documented |
| S76 | `system-setup.battery-level` | `BATT LVL` / volts, or `DC IN` on the adapter | SYSTEM SETUP, PAGE UP to page | read only | code; documented |
| S77 | `system-setup.battery-warning` | `LO BATT` / `@ #.#V` | SYSTEM SETUP, PAGE UP to page | level for the low-battery warning: the page text reads as volts, the manual says per cent | code; documented (as noted) |
| S78 | `system-setup.memory` | `MEM FREE` / `###%` | SYSTEM SETUP, PAGE UP to page | read only | code; documented |
| S79 | `system-setup.send-out` | `SEND OUT` / `MIDI?` | SYSTEM SETUP, PAGE UP to page | back up the user memory over MIDI | code; documented |
| S80 | `sending` | `SENDING` / `MIDI` | SYSTEM SETUP, PAGE UP to page, REC | every button is ignored until it ends | code; documented (the screen) |
| S81 | `version.application` | `VERSION` / `V#.##` | power-on: SYSTEM SETUP | read only; not in the manual | code; reported |
| S82 | `version.soundrom` | `SOUNDROM` / a version | power-on: SYSTEM SETUP, PAGE UP | read only; not in the manual | code |
| S83 | `restore` | `RESTORE` / `MIDI`; then counts `RESTORE #` and `CLEANUP #` as data arrives | power-on: SAVE/COPY | waits for a backup; every button is ignored | code; documented; measured 15 Dec 2026 |
| S84 | `reinit` | `SYSTEM` / `REINIT` | power-on: SAVE/COPY+ERASE | wipes the user memory, then starts as usual | code; documented; measured 15 Dec 2026 (that it resets) |
| S85 | `download` | `Download Ready` | power-on: REC | the boot loader, waiting for a firmware file | reported |

Two things can appear over any state. **Error texts** (such as `MEMORY FULL`, `TOO MANY EVENTS`, `TIME SIG DIFFER`,
`SONG TOO LONG`, `CANNOT SAVE`) stay until shortly after the next button press [code]. A failed internal check scrolls
`Assert` and a file name for ever: only power-off helps ([boot-and-firmware.md](boot-and-firmware.md)) [code].

Nineteen reverb, six compressor and eleven EQ edit pages are in the firmware but can't be reached from the panel
([midi-undocumented.md](midi-undocumented.md)) [code].

## Moves

A question (`save-…`, `erase-…`, `insert-step`) or a held screen (`fill-start`, `step-tempo`, `transpose`) **shows
only while its button is held**. Letting go cancels a question; while REC is also down, either button keeps it up
[code]. No mode or menu can be changed while one is up [code].

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `pattern.stopped` | always Pattern mode, whatever was open before | none | code |
| M2 | `off` | power-on: SYSTEM SETUP | `version.application` | | none | code; reported |
| M3 | `off` | power-on: SAVE/COPY | `restore` | after a few seconds | none | documented; code |
| M4 | `off` | power-on: SAVE/COPY+ERASE | `reinit` | **no question is asked** | none | documented; code |
| M5 | `off` | power-on: REC | `download` | | none | reported |
| M6 | any | power-off | `off` | **loses every unsaved edit** (H6) | none | documented |
| M7 | `reinit` | (wait) | `pattern.stopped` | when the wipe is done | none | code |
| M8 | `version.*` | PATTERN/SONG | `pattern.stopped` | the menu buttons also work from here | none | code |
| M9 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `step-edit`, `drum-set.*`, `effects.*`, `system-setup.*` | RECORD SETUP | `record-setup.*` | opens the page last used; from a menu, unless that was opened in Song mode | none | code; documented (from Pattern mode) |
| M10 | `song.*` | RECORD SETUP | `song-setup` | | none | documented; code |
| M11 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `effects.*`, `system-setup.*` | DRUM SET | `drum-set.*` | opens the page last used; playing goes on | none | code; documented (from Pattern mode) |
| M12 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `drum-set.*`, `system-setup.*` | EFFECTS | `effects.*` | opens the page last used; the manual has it in Pattern Mode only | none | code; documented (from Pattern mode) |
| M13 | `pattern.*`, `pattern-play.*`, `pattern-play-assign`, `song.*`, `step-edit`, `record-setup.*`, `song-setup`, `drum-set.*`, `effects.*` | SYSTEM SETUP | `system-setup.*` | opens the page last used | none | code; documented (from Pattern mode) |
| M14 | `record-setup.*`, `song-setup` | RECORD SETUP | back | to the main screen of the mode it was opened from, or the step in pattern step edit | none | documented; code |
| M15 | `drum-set.*` | DRUM SET | back | as M14 | none | documented; code |
| M16 | `effects.*` | EFFECTS | back | as M14 | none | documented; code |
| M17 | `system-setup.*` | SYSTEM SETUP | back | as M14 | none | documented; code |
| M18 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*`, `version.*` | PAGE UP | next | stops at the last page; on a name page, moves the letter cursor on and round | none | documented; code |
| M19 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*`, `version.*` | PAGE DOWN | prev | stops at the first page; on a name page, only from the first letter | none | documented; code |
| M20 | `record-setup.*` | PAGE DOWN x17 | `record-setup.quantize` | from any page: 10 pages, and up to 7 letters on the name page | none | code |
| M21 | `drum-set.*` | PAGE DOWN x19 | `drum-set.kit` | from any page, as M20 | none | code |
| M22 | `effects.*` | PAGE DOWN x3 | `effects.reverb` | from any page | none | code |
| M23 | `system-setup.*` | PAGE DOWN x16 | `system-setup.midi-channel` | from any page | none | code |
| M24 | `record-setup.beats`, `record-setup.note-value`, `record-setup.length` | REC | same | accepts the new value. **Notes past a shorter end are deleted for good**, in every part and layer (a larger NOTE VAL shortens the pattern too). Until then the REC LED blinks, and changing page or leaving drops it | none | documented; code |
| M25 | `record-setup.offset` | REC | same | stopped only; shows `OFFSET DONE` and goes back to 0 | none | documented; code |
| M26 | `system-setup.send-out` | REC | `sending` | | none | documented; code |
| M27 | `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | PATTERN/SONG | `pattern.stopped` | menu opened in Pattern mode (a playing pattern plays on); opened from Pattern Play or pattern step edit, it leaves that mode as M29 does | none | code |
| M28 | `drum-set.*`, `effects.*`, `system-setup.*`, `song-setup` | PATTERN/SONG | `song.stopped` | menu opened in Song mode (a playing Song plays on) | none | code |
| M29 | `pattern-play.*`, `pattern-play-assign`, `step-edit` | PATTERN/SONG | `pattern.stopped` | **goes to whichever of Pattern or Song mode was used last**, and stops playing | none | code |
| M30 | `pattern.*` | PATTERN/SONG | `song.stopped` | stops a playing pattern | none | documented; code (the stop) |
| M31 | `song.stopped`, `song.playing` | PATTERN/SONG | `pattern.stopped` | stops a playing Song | none | documented; code (the stop) |
| M32 | `song.step`, `song.recording` | PATTERN/SONG | `song.stopped` | ends recording first; a second press goes to Pattern mode | none | code |
| M33 | `pattern.*`, `song.*` | PATTERN/SONG+PLAY | `demo` | PATTERN/SONG first, and kept down | none | documented; code |
| M34 | `demo` | STOP | `pattern.stopped` | the only button that leaves, apart from the layer buttons, which work; Pattern mode even if it began in Song mode | none | code |
| M35 | `demo` | (wait) | `pattern.stopped` | at the end of the demo | none | code |
| M36 | `pattern.stopped` | PRESET/USER | same | changes between preset and user patterns | none | documented |
| M37 | `pattern.stopped` | FILL | same | selects or leaves the part's Fill | none | documented; code |
| M38 | `pattern.stopped` | PLAY | `pattern.playing` | from where it was paused | none | documented |
| M39 | `pattern.playing` | PLAY | `pattern.stopped` | pause: stays where it is | none | documented |
| M40 | `pattern.playing`, `pattern.recording`, `pattern.practice` | STOP | `pattern.stopped` | and back to the first beat | none | documented |
| M41 | `pattern.stopped` | STOP | same | at the start already: MIDI panic | none | documented; code |
| M42 | `pattern.stopped` | REC+PLAY | `pattern.recording` | user pattern (PRESET/USER until `USER` shows) | none | documented |
| M43 | `pattern.playing` | REC+PLAY | `pattern.recording` | user pattern (PRESET/USER until `USER` shows); recording starts where it is, without a restart | none | code |
| M44 | `pattern.playing` | PAGE UP | same | jumps to the queued pattern at once, or restarts with nothing queued; PAGE DOWN restarts the pattern. Stopped, both do nothing | none | documented; code |
| M45 | `pattern.recording` | REC | `pattern.playing` | stops recording; the pattern plays on | none | code |
| M46 | `pattern.stopped` | REC | `pattern.practice` | user pattern (PRESET/USER until `USER` shows) | none | documented |
| M47 | `pattern.practice` | REC | `pattern.stopped` | | none | code |
| M48 | `pattern.practice` | PLAY | `pattern.recording` | **it does record**: from the metronome's next first beat, the PLAY LED blinking until then | none | code |
| M49 | `pattern.stopped`, `pattern.playing` | REC | `refused.record` | preset pattern | none | code |
| M50 | `refused.record` | release REC | back | | none | code |
| M51 | `pattern.stopped`, `step-edit` | hold ERASE | `refused.erase` | preset pattern | none | code |
| M52 | `refused.erase` | release ERASE | back | | none | code |
| M53 | `pattern.recording` | ERASE+PAD | same | erases that pad's notes as they go by, while both are held | none | documented |
| M54 | `pattern.*`, `pattern-play.*`, `song.*`, `step-edit`, `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | hold BASS | `transpose.octave` | also selects the bass layer | none | code; documented |
| M55 | `transpose.octave` | PAGE UP | `transpose.pattern` | only in Pattern mode and pattern step edit | none | documented; code |
| M56 | `transpose.pattern` | PAGE DOWN | `transpose.octave` | | none | code |
| M57 | `transpose.*` | release BASS | back | keeps the value | none | code |
| M58 | `pattern.stopped` | hold SAVE/COPY | `save-pattern.save` | stopped only, and not while a menu is open | none | documented; code |
| M59 | `save-pattern.*` | PAGE UP | next, wraps | | none | documented; code (that it goes round) |
| M60 | `save-pattern.*` | PAGE DOWN | prev, wraps | | none | code |
| M61 | `save-pattern.*` | REC | same | **overwrites the destination at once**: `SAVE DONE`, `COPY DONE` or `APPEND DONE`, or an error text. Only SAVE TO writes to permanent memory | none | documented; code |
| M62 | `save-pattern.*` | release SAVE/COPY | `pattern.stopped` | | none | documented; code |
| M63 | `pattern.stopped` | hold ERASE | `erase-pattern.main` | stopped, user pattern, A or B selected | none | documented; code |
| M64 | `pattern.stopped` | hold ERASE | `erase-pattern.fill` | stopped, user pattern, a Fill selected | none | code |
| M65 | `erase-pattern.main` | REC | `erase-pattern.fill` | erases the part (`PATTERN ERASED`), then **goes straight on to ask about its Fill** | none | documented; code |
| M66 | `erase-pattern.fill` | REC | same | erases the Fill: `FILL ERASED` | none | documented; code |
| M67 | `erase-pattern.*` | DRUMS | `erase-pattern.layer` | or PERC, or BASS | none | documented; code |
| M68 | `erase-pattern.layer` | REC | same | erases the layer's notes in this part | none | documented; code |
| M69 | `erase-pattern.*` | PAD | same | **erases that pad's notes at once, without REC** | none | documented; code |
| M70 | `erase-pattern.*` | release ERASE | `pattern.stopped` | | none | documented; code |
| M71 | `song.stopped` | PLAY | `song.playing` | the manual says an empty Song doesn't play | none | documented |
| M72 | `song.playing` | STOP | `song.stopped` | and back to the first step; PLAY pauses instead | none | documented |
| M73 | `song.playing` | (wait) | `song.stopped` | at the end of the Song | none | inferred |
| M74 | `song.playing` | PAGE UP | same | on to the next step; PAGE DOWN restarts this one | none | documented; code |
| M75 | `song.stopped` | STEP EDIT | `song.step` | | none | documented; code |
| M76 | `song.stopped` | REC | `song.step` | the same screen as STEP EDIT | none | code; documented |
| M77 | `song.step` | STEP EDIT | `song.stopped` | | none | code |
| M78 | `song.step` | REC | `song.stopped` | | none | code |
| M79 | `song.step` | PLAY | `song.recording` | **starts from the step shown, with recording on**; REC then makes it plain playing | none | documented; code |
| M80 | `song.stopped` | REC+PLAY | `song.recording` | | none | documented |
| M81 | `song.playing` | REC | `song.recording` | Fills are recorded | none | documented; code |
| M82 | `song.playing` | STEP EDIT | `song.recording` | while playing it turns recording on; it doesn't open step edit | none | code |
| M83 | `song.recording` | REC | `song.playing` | | none | documented; code |
| M84 | `song.recording` | STOP | `song.step` | recording stays on, so you land in step edit | none | code |
| M85 | `song.step` | PAGE UP | same | next step; PAGE DOWN the one before | none | documented |
| M86 | `song.step` | hold FILL | `fill-start` | not at `END`. Puts a Fill on the step, or opens the one it has; to remove it, ERASE (M87) or the step's own A or B button | none | code; documented |
| M87 | `fill-start` | ERASE | same | removes the Fill | none | documented; code |
| M88 | `fill-start` | release FILL | `song.step` | | none | code |
| M89 | `song.step` | TAP TEMPO+PAGE UP | `step-tempo` | keep TAP TEMPO down | none | documented; code |
| M90 | `step-tempo` | PAGE UP | same | next beat; PAGE DOWN the one before; ERASE removes the tempo change | none | documented; code |
| M91 | `step-tempo` | release TAP TEMPO | `song.step` | | none | documented; code |
| M92 | `song.step` | hold SAVE/COPY | `insert-step` | | none | documented; code |
| M93 | `insert-step` | REC | same | inserts the step: `INSERT DONE`, or `SONG TOO LONG` | none | documented; code |
| M94 | `insert-step` | release SAVE/COPY | `song.step` | | none | documented; code |
| M95 | `song.step`, `step-edit` | hold ERASE | `erase-step` | a Song step, or a user pattern's note | none | documented; code |
| M96 | `erase-step` | REC | same | erases what was shown: `STEP ERASED` | none | documented; code |
| M97 | `erase-step` | release ERASE | back | | none | documented; code |
| M98 | `song.stopped` | hold SAVE/COPY | `save-song.save` | | none | documented; code |
| M99 | `save-song.*` | PAGE UP | next, wraps | PAGE DOWN does the same, there being two | none | documented; code |
| M100 | `save-song.*` | REC | same | **overwrites or lengthens the destination at once**: `SAVE DONE` or `APPEND DONE`. Only SAVE TO writes to permanent memory | none | documented; code |
| M101 | `save-song.*` | release SAVE/COPY | `song.stopped` | | none | documented; code |
| M102 | `song.stopped` | hold ERASE | `erase-song` | | none | documented; code |
| M103 | `erase-song` | REC | same | erases the Song: `SONG ERASED` | none | documented; code |
| M104 | `erase-song` | release ERASE | `song.stopped` | | none | documented; code |
| M105 | `pattern.*`, `record-setup.*`, `drum-set.*`, `effects.*`, `system-setup.*` | STEP EDIT | `step-edit` | in Pattern mode or Pattern Play; stops a playing pattern. In Song mode it is M75 | none | documented; code |
| M106 | `pattern-play.*`, `pattern-play-assign` | STEP EDIT | `step-edit` | | none | code |
| M107 | `step-edit` | PAGE UP | same | on by one quantize step, or to the next note on the same one; PAGE DOWN back | none | documented; code |
| M108 | `step-edit` | STEP EDIT | `pattern.stopped` | STOP does the same | none | code; documented (STOP) |
| M109 | `step-edit` | STOP | `pattern.stopped` | | none | documented; code |
| M110 | `step-edit` | PLAY | `pattern.playing` | | none | documented; code |
| M111 | `pattern.*`, `song.*`, `step-edit` | PTN PLAY | `pattern-play.stopped` | stops what is playing | none | documented; code (the stop) |
| M112 | `drum-set.*`, `effects.*`, `system-setup.*`, `record-setup.*`, `song-setup` | PTN PLAY | `pattern-play.stopped` | or back to it, if the menu was opened there | none | code |
| M113 | `pattern-play.stopped` | PAD | `pattern-play.playing` | PLAY starts the pad used last | none | documented; code |
| M114 | `pattern-play.playing` | PAD | same | queues that pad's pattern | none | documented; code |
| M115 | `pattern-play.playing`, `pattern-play.recording` | STOP | `pattern-play.stopped` | | none | documented; code |
| M116 | `pattern-play.stopped` | REC+PLAY | `pattern-play.armed` | into the current Song, so choose an empty one in Song mode first | none | documented; code |
| M131 | `pattern.playing` | FILL | same | the Fill comes in **at once**, then the other main part follows; held past the first beat of the next bar, the same part comes back. While recording, the Fill is queued instead | none | documented; code |
| M132 | `pattern.recording` | PLAY | `pattern.stopped` | pauses **and ends the recording** | none | code |
| M133 | `pattern.recording` | remote: Stop | `pattern.stopped` | CLOCK IN `ON`; as M132 | `FC` | code |
| M134 | `pattern-play.armed` | PAD | `pattern-play.recording` | | none | documented; code |
| M135 | `pattern-play.playing` | REC | `pattern-play.recording` | from PLAY first, then REC | none | code |
| M117 | `pattern-play.*` | PAGE UP | `pattern-play-assign` | | none | documented; code |
| M118 | `pattern-play-assign` | PAGE DOWN | `pattern-play.stopped` | or the playing screen | none | code |
| M119 | `pattern-play-assign` | PTN PLAY | `pattern-play.stopped` | or the playing screen. On that screen PTN PLAY does nothing more: PATTERN/SONG leaves the mode (M29) | none | documented; code (the last part) |
| M120 | `pattern-play.stopped`, `pattern-play-assign`, `system-setup.*` | hold SAVE/COPY | `save-setup` | in Pattern Play, stopped only | none | documented (System Setup); code |
| M121 | `save-setup` | REC | same | saves: `SETUP SAVED` | none | documented; code |
| M122 | `save-setup` | release SAVE/COPY | back | | none | documented; code |
| M123 | `drum-set.*`, `effects.*` | hold SAVE/COPY | `save-set` | stopped only; while playing nothing happens | none | documented; code (stopped only) |
| M124 | `save-set` | REC | same | **writes at once**: `SET SAVED` | none | documented; code |
| M125 | `save-set` | release SAVE/COPY | back | | none | documented; code |
| M126 | `sending` | (wait) | `system-setup.send-out` | when the backup has gone out | none | code |
| M127 | `pattern.stopped` | remote: Start | `pattern.playing` | CLOCK IN `ON`; it then moves only as clock (`F8`) arrives | `FA` | code; measured 26 Nov 2026 (Start is received) |
| M128 | `pattern.playing` | remote: Stop | `pattern.stopped` | CLOCK IN `ON` | `FC` | code |
| M129 | `song.stopped` | remote: Start | `song.playing` | as M127 | `FA` | code |
| M130 | `song.playing` | remote: Stop | `song.stopped` | as M128 | `FC` | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Record a pattern | `pattern.stopped` | PRESET/USER until `USER` shows, choose a pattern, then REC+PLAY; pads; STOP | documented |
| T2 | Keep a pattern | `save-pattern.save` | choose the destination, REC, let go of both. An unsaved pattern is lost at power-off | documented |
| T3 | Edit a preset pattern | `save-pattern.save` | with the preset selected, save it to a user pattern and edit that | documented |
| T4 | Copy one part to another pattern or part | `save-pattern.copy` | destination number, then A, B or FILL, then REC. Then choose that pattern and save it (T2) | documented |
| T5 | Erase one sound from a pattern | `erase-pattern.main` | press its pad, **not REC** | documented |
| T6 | Change a pattern's time signature or length | `record-setup.beats` | a user pattern, stopped; set it, REC; the same on the two pages after it. Shortening deletes notes (M24) | documented |
| T7 | Hear every pattern with the same kit | `system-setup.set-mode` | `MANUAL`, then save (T10) | documented |
| T8 | Send a pad to the Aux outputs | `drum-set.output` | DRUMS or PERC, the pad, `AUX`; then `save-set` | documented; code |
| T9 | Keep an edited kit or its effects | `save-set` | choose a user kit, REC | documented |
| T10 | Keep the System Setup, Record Setup and pad assignments | `save-setup` | REC. Record Setup has no save of its own: do it from any System Setup page | documented (System Setup); code |
| T11 | Build a Song by hand | `song.step` | choose a pattern, PAGE UP, the next one; then `save-song.save` | documented |
| T12 | Add a step to a Song | `insert-step` | at the step it should come before: pattern number, REC | documented |
| T13 | Follow an external clock | `system-setup.clock-in` | `ON`; also set CLOCKOUT `OFF`. The manual's sync section calls these Record Setup pages; they are in System Setup | documented; code (which menu) |
| T14 | Back up the user memory | `system-setup.send-out` | start the receiving end, then REC | documented |
| T15 | Put a backup back | `restore` | send the file, wait for the count to stop, switch off and on | documented; measured 15 Dec 2026 |
| T16 | See the firmware version | `version.application` | PAGE UP for the sound ROM's | code; reported (the first) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `reinit` | **wipes all user patterns, Songs, kits and the setup**, with no question: the keys held at power-on are the only check | documented; code |
| H2 | `restore` | no button works, so the only way out is power-off. Data sent to it **replaces the whole user memory** | documented; code |
| H3 | `download` | the boot loader, waiting to rewrite the firmware; owners report units left dead after an update ([boot-and-firmware.md](boot-and-firmware.md), U4) | reported |
| H4 | M24, M53, M65, M66, M68, M69, M87, M96, M103 | erase, with no undo; so does ERASE in M90. For patterns and Songs, switching off without saving should bring the saved version back. **REC twice on the pattern question erases the Fill as well, and a pad needs no REC at all** | documented; code; inferred (switching off) |
| H5 | M61, M100, M121, M124 | overwrite the destination, with no second question. SAVE TO offers the number you are on. **Copied and appended patterns and Songs aren't permanent** until the destination is chosen and saved | documented; code |
| H6 | M6 | patterns, Songs, kits and setup that weren't saved are lost. An unsaved pattern does survive choosing another | documented; code |
| H7 | Choosing another pattern with an edited kit | loses the kit's edits by the manual; by the code only a preset kit's, while an edited user kit waits until power-off. With SET MODE `MANUAL` the kit stays. The screen's DRUMSET EDITED sign is the only warning | documented; code |
| H8 | Practice (REC alone), then PLAY | it starts recording into the pattern | code |
| H9 | Song steps | on the STEP screen a turn of VALUE or a number replaces the step shown, without REC | documented; code |
| H10 | The demo | while it plays, CLOCK IN, CLOCKOUT and PRG CHNG are off, so MIDI transport can't stop it; it puts them back after | code |

## Remote navigation

**Not on stock firmware.** Nothing received over MIDI presses a button, and nothing sends the display or the LEDs
([midi-undocumented.md](midi-undocumented.md), X9, N5, N6). A script can't move through these pages or learn which one
shows. **On the unofficial V2.07 it can**: keys are pressed by posting the main loop's own key message, with the
key codes measured, and the screen text is read from RAM, so a script can walk these pages and see where it is
([firmware-v2.07.md](firmware-v2.07.md#operating-a-unit-remotely)) [measured 19 Dec 2026]. On stock, what a script
can do without the panel:

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Run and stop** the pattern or Song that is selected, with `FA`, `FB` and `FC`, if CLOCK IN is `ON`. After a start you must send clock as well (`F8`, 24 a quarter), or it stands still. `FB` works only while stopped | code; measured 26 Nov 2026 (Start) |
| N2 | **Place it**, while stopped, with Song Position Pointer (`F2`), under the same setting | code |
| N3 | **A pattern or Song can't be selected**: Song Select is ignored, and no CC, note or SysEx does it (N7 in the undocumented page). Program Change doesn't either: it selects kits | code |
| N4 | **Select a kit**, the same as `drum-set.kit`: bank with CC 0 = 0 and CC 32 = 0 (preset) or 1 (user), then Program Change on the layer's channel, if PRG CHNG is `ON` | documented; code |
| N5 | **Set a page's value without opening the page**: `F0 00 00 0E 2D 07 02 <id> v0 v1 v2 F7` covers Record Setup pages 1–6, System Setup 5–9, 13 and 15, Drum Set 3–12 and the pad settings in Effects. Drum Set and Effects values go to the **current pad**: choose it first with ID `26` ([midi-undocumented.md](midi-undocumented.md)). It isn't saved, and nothing answers | code; measured 15 Dec 2026 (MIDITHRU, OUTPUT) |
| N6 | The MIDI channels, NOTE MAP, SET MODE, names, saving, erasing and the pages in Record Setup after VELOCITY need the panel | code |
| N7 | **A known state needs a hand**: power-on always ends on `pattern.stopped`. From a running unit, STOP, then PATTERN/SONG until `PATTERN` shows with the tempo bottom right | code; documented (the signs) |
| N8 | A whole setup can be written by a restore, but `restore` has to be entered at power-on, by hand (V2.07 writes the user memory directly instead) | code; measured 15 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | The page order, dialogs and button rules come from the code and the manual. Seen on a unit: the restore screens, the factory reset, and the effect of the MIDITHRU and OUTPUT pages. The rest hasn't been walked through |
| Q2 | RECORD SETUP in pattern step edit: the manual says it leaves step edit; in the code it opens the Record Setup menu, and pressing it again returns to the step |
| Q3 | LO BATT in volts (code) or per cent (manual), and ten NOTE MAP groups (code) or five (manual): a look at the two pages would settle it |
| Q4 | Whether `FC` leaves the pattern where it stopped, as a pause, where the STOP button goes back to the start. The code suggests so |
| Q5 | The boot loader's download screen is known only from owners' reports, and whether it can be left without an update isn't known |


# SR18: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Alesis, *SR18 Reference Manual* | | alesis.com (SR18 product page) | the documented MIDI implementation, power-on keys, specifications |
| W2 | Alesis' archived SR18 download listing ("SR18 – Firmware Update [v1.02]", 223 KB zip) | archived 2010 | [Wayback Machine](https://web.archive.org/web/20100414120002/http://www.alesis.com/sr18?tt=5) | the release; the file itself sat behind a form and was never crawled |
| W3 | Owner reports on the 1.02 update | | an Alesis drummers' forum thread; [talkbass.com](https://www.talkbass.com/threads/alesis-sr-18-firmware-update-1-02-problem.973524/); [homerecording.com](https://homerecording.com/bbs/threads/sr-18-firmware-update-unit-is-dead.360106/) | version, date, procedure, "Download Ready", the failure reports |
| W4 | Alesis, *SR18 Preset Pattern & Sound List* | 2 pages | Alesis' own document CDN, linked from the SR18 product page's downloads; the CDN copy is gone, archive.org has it: [Wayback Machine](https://web.archive.org/web/20220524101200/https://7132afa424c2f1a2ab6d-54d68a14e2e7c1f76563a2d8c3e9fd82.ssl.cf2.rackcdn.com/919/documents/sr18_patternsoundlist.pdf) | the factory content's names (below) |
| W5 | Alesis, *SR18 Quick Start Guide* | rev C | [Wayback Machine](https://web.archive.org/web/20210818224700/https://7132afa424c2f1a2ab6d-54d68a14e2e7c1f76563a2d8c3e9fd82.ssl.cf2.rackcdn.com/919/documents/sr18_quickstart_guide_revc.pdf) | lists no kits, patterns or sounds |
| W6 | "Accumulated info on the SR18" (an owners' compilation) | 2023 | [alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0) | the power-up key combos, the diagnostics menu entry (`[1]+[2]+[3]`) and its test list, `SOUNDROM V1.04`; a reply quoting the `NBytesPerSample == 2` assert from a bricked unit |

**What the Preset Pattern & Sound List (W4) holds**, so you know whether you need it: every preset pattern's name,
tempo and meter (P00–P99, plus 76 marked "U"); the names of 101 drum kits (000–100) and 50 bass programs (000–049);
and 571 sounds by number, grouped by kind (kicks, snares, rims, hi-hats, toms, cymbals, acoustic and electronic
percussion). **It does not say which kit or bass program any pattern uses, nor which sounds are on any kit's pads.**
The firmware stores kits and bass programs by number ([boot-and-firmware.md](boot-and-firmware.md), pattern field
A6), and the list's numbering agrees: user kits saved from a preset kit carry that preset's number and the list's
name for it, and a saved copy of a preset pattern carries the list's name, tempo and meter [measured 15 Dec 2026
dump, compared 16 Dec 2026]. A kit file names its sounds by 8-character names that sometimes differ in spelling
from the list's. The 76 "U" patterns are not what V1.02 puts in user memory: a factory-reset unit holds no user
patterns at all [measured 15 Dec 2026].

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | V1.02 update zip | `sr18-fw-1.02.zip` | 228,060 | `d0d9c08ba78aacd1869b6d4e0fcb6f12f378b452fd0e4a6c403995df89c8ef3f` | an owner's copy, attached in an owners' forum thread |
| R2 | its one file | `ld32-app-1.02.syx` (dated 26 July 2008) | 407,845 | `01ab6ea6a5001d3afa3959c51eccc6de570aaa6baa3f1110c3422dc606197429` | inside R1 |
| R3 | R2 unpacked (F4–F6 in [boot-and-firmware.md](boot-and-firmware.md)): the boot-stream image the addresses refer to | | 327,632 | `52488e8dd5e2cf06f917bc309edf5eea95fe93270535f7bd6382dfa02f706805` | made from R2 |
| R4 | our unofficial **V2.07** build (stock V1.02 + the SysEx monitor; [firmware-v2.07.md](firmware-v2.07.md)) | `ld32-app-v2.07.syx` | 407,845 | `34f7b0349015a55680b8173fa92b26cb1d0a11cc14e4abb371537890addddb0a` | built from R2 by the patcher on that page |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | GNU binutils 2.43.1 built for `bfin-elf` (`objdump`, `as`, `ld`, `objcopy`) | spot disassembly (code the decompiler missed), and assembling the monitor and flash-writer in [firmware-v2.07.md](firmware-v2.07.md) |
| T2 | Our own Python | the update-file unpacker (checks every block), the boot-stream block lister and address converter, the MIDI receive-table printer, string extraction, the property-table finder, the backup decoder and a decoder/builder for every backup file type |
| T3 | Ghidra 12.2 with the Blackfin module from [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (a fork of [geepot/ghidra-blackfin](https://github.com/geepot/ghidra-blackfin)) | decompiling and cross-references, with a pre-script that maps every boot-stream block at its header's runtime address. Another module exists, [sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin) |
| T4 | [jtx-remote](https://github.com/jonnosan/jtx-remote) (our own) | the host-side driver for the V2.07 monitor: ping/peek/poke/call, and `read_flash`/`read_bank` to download the banked NOR (boot loader, app, sample banks) — see [sound-rom.md](sound-rom.md) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Sound Quest MIDI Quest 13](https://www.squest.com/Products/MidiQuest13/Instruments/AlesisSR-18/index.html) | lists the SR18 (the documented dump) |
| Y2 | none found | no public firmware analysis, and no custom firmware, for the SR18, the XR20 or the LD32 board. The V2.07 monitor ([firmware-v2.07.md](firmware-v2.07.md)) is the first |
