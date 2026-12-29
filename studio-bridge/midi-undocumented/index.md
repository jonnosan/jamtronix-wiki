# Studio Bridge: undocumented control (USB, and what MIDI doesn't do)

Nothing in TASCAM's documents describes a way to read or control the recorder from a computer except DAW control
mode (where the unit is the controller). The firmware has one: a **USB vendor channel**, shared with the rest of
TASCAM's mixer/recorder family. Its command set was first read from TASCAM's own host software, then read again —
and settled — from the unit's **de-substituted firmware image** (the command task in `..\src\uquest\async_tsk.c`),
so what each command *does* is now known, not just that it exists.

> **Hazard: this channel can freeze the unit.** On 14 Dec 2026, after about 250 context probes (`61 <block> 62
> <channel> <parameter as a flag>`, see "Grammar") on top of about 150 sweep messages, the Studio Bridge hung
> completely: no answer on USB (the host could not even read the sample rate), the display frozen, the armed tracks'
> REC lights out and STOP lit. A power cycle brought it back completely normal; nothing was changed or damaged.
>
> **A single MIDI Start (FA) left its MIDI OUT a few seconds before the first USB error**, with nobody touching the
> panel. So a unit entering this failure **can start everything clocked from it**. What triggered it at that moment
> is unknown: the last control message was one to three minutes earlier.
>
> **An immediate reply proves nothing**: every probe pass ended with the identity query answering normally, and the
> freeze came a minute or two later. Probe this channel only with someone at the unit who can power it off, and with
> anything it could start switched off. The four read queries below were run many times over hours without trouble
> and are the known-safe set [measured 14 Dec 2026].

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | A **USB vendor control channel** on the ordinary USB cable, working alongside audio and MIDI with no kernel driver detached | measured 14 Dec 2026 |
| X2 | Its command dispatch is **fully mapped from the firmware**: every id either has a handler or is logged-and-ignored | code |
| X3 | The one useful control write is a **virtual front-panel key press** (`1C`): transport, MENU, ENTER, F1–F4 and the dial — proven on a unit | code; measured 15 Dec 2026 |
| X4 | Four reads answer: **identity** (`31`), **sample rate** (`18`), a **per-channel level stream** (`71`) and the **24 tracks' record-arm state** (`3B`) | measured 14 Dec 2026 |
| X5 | There is **no record-arm setter** and **no key code for the track-REC, SHIFT or CLICK keys**, so per-track arming over USB is impossible | code |
| X6 | `3A` is a **set-serial-number** command, gated by a four-byte `TEAC` magic; it writes flash | code |
| X7 | Over MIDI the unit is **transmit-only** (clock/SPP/MTC/transport out); it acts on no received MIDI except LED/switch/display feedback in DAW control mode | code; documented |

## Messages

### The transport

All rows: measured 14 Dec 2026 (the channel in use, X1).

| ID | Direction | Setup packet | Use |
|---|---|---|---|
| U1 | OUT | `bmRequestType 0x40`, `bRequest 0x1D`, value 0, index 0 | send a command message (≤ 64 bytes) |
| U2 | IN | `bmRequestType 0xC0`, `bRequest 0x1E`, value 0, index 0, length 64 | read the unit's reply queue |

A message is a list of entries `[id][type][payload]` ended by `00 00`. Types: 0 end, 1 flag (no payload), 2 u8,
3 u16 LE, 4 u32 LE, 5 blob (`[len][bytes]`). Replies carry entry `A1` = 1 when the unit is ready (TASCAM's app waits
for it before each command) and `12` for debug text [code; measured 14 Dec 2026].

**The reply queue is a stream, not one answer per question.** A long answer takes many `1E` reads; a sweep that asks
the next question before draining the last answer credits the leftovers to the wrong id. Drain first [measured 14 Dec 2026].

### What the firmware does with each command

Read from the V1.01 image's command task (`async_tsk.c`), which dispatches on each entry's id [code]. The last
column is what our unit (V1.00) did where it was tried.

All rows: code (the V1.01 command task); the last column as its own tags say, unless a row says otherwise.

| ID | id | What the firmware does | On the unit |
|---|---|---|---|
| C1 | `18` | reply `18` = the sample rate | **answers 48000** [measured 14 Dec 2026] |
| C2 | `1C` | **virtual key press** (see below) | **works** [measured 15 Dec 2026] |
| C3 | `1D` | nothing — the "key up" half is skipped | — |
| C4 | `21`, `25`, `26` | firmware-update steps (write-start, data transfer) — **never send** | not sent |
| C5 | `22`, `27` | reply flags for update status | not sent |
| C6 | `29` | writes a system-reset register and spins: **reboots the unit** — never send | not sent |
| C7 | `31` | identity reply (`32`–`37`: version, build, product name, date, time, signature) | **answers** [measured 14 Dec 2026] |
| C8 | `38` | reply `39` = the serial-number string | **answers** [measured 14 Dec 2026] |
| C9 | `3A` | **set serial number** (below) — never send | not sent |
| C10 | `3B` | reply `3B` = the 24-byte record-arm blob; **no setter exists** | **answers** [measured 14 Dec 2026] |
| C11 | `71` | start the per-channel level stream | **answers** [measured 14 Dec 2026] |
| C12 | every other id | **logged as unknown and ignored** — so `13` (all LEDs), `14`/`15` (power save), `17`, `41`–`62` (the family's mixer commands) and `A2` do nothing in this firmware | no reply [measured 14 Dec 2026] |

### The virtual key press (`1C`)

Command `1C` carries a u32 key code, which the firmware maps through a table to one internal key event posted to
the UI [code]. So a computer can drive the front panel. The map (V1.01 code; the verified subset was tried on a
V1.00 unit) [code; measured 15 Dec 2026]:

All rows: code (the V1.01 key map); the Proven column measured 15 Dec 2026.

| ID | Key code | Panel key | Proven |
|---|---|---|---|
| P1 | 1 | MENU | yes |
| P2 | 2 | ENTER | yes |
| P3 | 6 | PLAY | yes |
| P4 | 7 | STOP | yes |
| P5 | 8 | locate to start (◀◀) | yes |
| P6 | 9 | locate to end (▶▶) | yes |
| P7 | 10 | REC | yes |
| P8 | 11 / 12 | dial one step back / forward | partly (the dial moved) |
| P9 | 26–29 | F1–F4 | yes |
| P10 | 0, 3–5, 13–25, and any code not above | nothing (NONE), except code 98: it posts an event that only the recording screen and the Meter let through, and no handler was found that acts on it | — |

**What it cannot reach:** the table has **no code that produces a track-REC button, SHIFT or CLICK**. Those keys
exist in the panel scanner (the factory key test reads all 24 track-REC, 24 INPUT and 24 MON switches), but the
`1C` table never emits them. Combined with there being no `3B` setter, **per-track record-arming from a computer
is not possible over this channel** [code]. The ready-made remote-transport route is instead the footswitch jack.

**Driving menus:** because `1C` reaches MENU, ENTER, F-keys and the dial, a computer can navigate the menus, not
just the transport: [menu-map.md](https://wiki.jamtronix.com/studio-bridge/menu-map/index.md) has every page and the messages that lead there. It is open-loop,
since the screen cannot be read back over this channel. **DAW control mode can be left this way (F1, then F4) but
probably not started**: its last question acts when F4 is let go, and `1C` sends only a press [code; not tried].

### `3A`: set the serial number

Command `3A` carries an 11-character string. The firmware requires the first four bytes to be the ASCII magic
**`TEAC`**; the remaining seven become the unit's serial. It writes them into a 512-byte parameter block (header
`TASCAM_M`, the serial at offset 0x28 — the same field the `38`→`39` read returns), recomputes the block's
checksum and **saves it to flash**. A wrong length, a missing payload or the wrong magic each raise an assert and
change nothing. **Never send it** — it overwrites the unit's stored serial and writes flash [code].

### `3B`: record-arm and recording state

A 24-byte blob, byte *n*−1 = track *n*, following each track's REC button [measured 14 Dec 2026]:

All rows: measured 14 Dec 2026.

| ID | Value | REC button | Meaning |
|---|---|---|---|
| A1 | `00` | unlit | not armed |
| A2 | `02` | blinking | armed, standby |
| A3 | `01` | lit | recording |

Steady across repeated reads. It does **not** show the transport: armed tracks stay `02` through play and stop.
The firmware raises only a reply flag for `3B`; **nothing else in the firmware touches the arm state over USB**,
so there is no way to set it [code].

### `71`: the per-channel stream

One `71` query returns about 160 reads' worth of entries: `61 <block>`, then per channel `62 <channel 1–24>` and
`72 <value>`, for four blocks [measured 14 Dec 2026]:

All rows: measured 14 Dec 2026, unless a row says otherwise.

| ID | Block | Holds | Evidence |
|---|---|---|---|
| B1 | 4 | **level**, a linear peak: dBFS = 20·log10(value / 32767) | 0–1 on quiet channels, 29 (−61 dBFS) on idle gear noise, ~11,000–14,000 (about −9 dBFS) with sound in the room |
| B2 | 6 | **a level**, in the same scale; probably the signal feeding the recorder and monitor (inferred) | with a −30 dBFS tone played in on USB 21/22, both blocks read 1036 on 21 and 22; at rest they carry the levels of idle inputs. Measured 15 Dec 2026, one run |
| B3 | 7 | the same; it read the same as block 6 each time | the same |
| B4 | 3 | **the computer (USB playback) level** | the same tone read 1036 on 21 and 22, exactly −30 dBFS, and 0 elsewhere; all zeros when the computer plays nothing. Measured 15 Dec 2026 |

24 channels = the 22 inputs plus the main mix L/R. TASCAM's app reads only block 4, for its meter bridge. The values
are the **peak since the last `71` read** [measured 15 Dec 2026, one run]. Which tracks are armed: `3B`, above.

### Grammar

Read from TASCAM's host library's channel setters [code]: a request sets a context, then names a parameter.

    61 <block>   62 <channel>   <parameter id> [value]

The family's **mixer** commands (`41`–`62`: route, fader, pan, mute, EQ, compressor — digital faders on the Model
12/16/24) ride this grammar. On the Studio Bridge the firmware **logs and ignores them** (C12): the Studio Bridge's
mixer is analogue, so it has no such parameters [code]. [The Linux kernel's TASCAM US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) (2017,
reverse-engineered from USB captures) documents the same channel and grammar for the US-16x08 independently
[reported], which is where the parameter-id meanings come from.

### TEAC's control SysEx (ignored)

TASCAM's Update Manager can wrap the same messages in SysEx (`F0 4E 50 23 00`, the message's bytes repacked 7 bits
to a byte, `F7`) [code: Update Manager]. Sent to the Studio Bridge's DIN MIDI IN (proven to arrive — the unit
forwards MIDI IN to USB cable 0, where it echoed) and on all four USB MIDI cables, the identity and record queries
got **no reply** anywhere [measured 14 Dec 2026]. So **USB is the only way into this channel**; the DIN/USB MIDI
ports do not carry it.

### MIDI is transmit-only

Over MIDI the Studio Bridge sends sync and transport from its own clock and never follows: no clock/SPP/MTC/MMC
input, no CC or note handling [code; documented — see [midi-documented.md](https://wiki.jamtronix.com/studio-bridge/midi-documented/index.md)]. The one receive
path is **DAW control mode**, where per TASCAM's DAW manual it recognises MCU/HUI **LED, switch and display
feedback** (lighting its buttons and updating its display from the DAW) — documented, not a hidden feature, and it
still takes no transport or sync even then.

## How it was found

The channel was read out of TASCAM's ModelMixer Settings Panel for Mac, which statically links TEAC's internal
`usctl` factory-test library (its `ustest/usctl.c`, `usmsg.c`, `usbdevs.c` source paths remain in the binary);
Ghidra decompiled every `usctl_*` function, and the Update Manager's build added the SysEx wrapping and the update
steps. Each query was then tried on the unit over USB. Later the firmware image itself was de-substituted and
disassembled, which gave the authoritative command handler, the `1C` key table, the `3A` serial write and the
absence of any arm setter. No other public work on the Studio Bridge or the Model series was found (searched
14 Dec 2026).

## Open questions

| ID | Question |
|---|---|
| Q1 | What, if anything, key code 98 does, and the dial codes 11/12 on the unit (one stepped unexpectedly) |
| Q2 | The host→device USB-MIDI path in full (the manual: passed to DIN OUT, does not control the unit) |
| Q3 | Testing on a unit that key presses over USB can leave DAW control mode |
