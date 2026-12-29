# A SysEx debug monitor: template spec

A debug monitor is a few hundred bytes added to a device's firmware that answer SysEx: read memory (peek), write it
(poke), run a routine (call), and, once those work, read the screen and press the keys. This page is a template for
one, drawn from the ten monitors built for the device pages here, with a table of what each of them has. The template
is a design, ours: tweak it to each device's limits ([Tweaking it for a device](#tweaking-it-for-a-device)). The facts
about the ten builds carry their tags (**code**, **measured** with a date, **inferred**; see the
[top-level README](https://wiki.jamtronix.com/about/index.md#provenance)).

## Why have one, and why first

Every finding on a device page starts as a guess from the disassembly: this byte is the screen, that routine presses a
key, this buffer is free. Without a monitor, each guess costs a new build and a flash. With one, it costs a SysEx
message: peek the RAM while the unit runs, poke a value and watch the panel, call the routine and read its result. So
put the monitor into the **first patched build**, before any feature, and keep it in every build after.

**Use that first build to read out the original boot loader.** A maker's update file usually carries only the
application, so the loader that starts it is often published nowhere, and a peek of its address range is the only
way to a copy short of reading the chip. Read it whole, before anything else is changed, then study it off line:

| ID | Look for | Why |
|---|---|---|
| B1 | What it checks before starting the application (a sum, a signature, a flag) | whether a patched application will start at all, and what a failed check does |
| B2 | What an interrupted or bad update leaves | whether the unit can be left with no way back |
| B3 | Ways to stay in the loader (keys at power-on, a bad-application fall-back) and what it accepts there (port, format) | the recovery route, and whether it needs only the stock update file |
| B4 | Anything that writes or erases, and what can reach it | the hazards to keep the monitor and the host away from |
| B5 | Whether the loader region reads back at all | some chips protect it; record that, and never clear a read protection to get past it |

Two of ours:

| ID | Device | What the first monitor build gave |
|---|---|---|
| B6 | [SR-18](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#the-flash-and-the-boot-loader-read-off-the-unit) | Alesis's update file loads only the application at `0x20000` ([F6](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#F6)), so the boot loader below it was out of sight until our own firmware was on the unit. V2.07's peek then read it off the unit (measured 18 Dec 2026): a chain of four DXEs, the flash map, and a hazard no update file could have shown: after a sector erase the loader can skip part of a block and still finish ([U7](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#U7), code) |
| B7 | [E6400](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#T4) | the whole 64 KB boot ROM read by peek (measured 17 Dec 2026), where before there was only a community dump of uncertain origin ([boot-and-firmware Q1](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#Q1)) |

What the ten monitors here were then used for, without another flash:

| ID | Device | Done through the monitor | Tag |
|---|---|---|---|
| W1 | [SR-18 V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) | a layer's MIDI channel set, the application flash rewritten over MIDI from normal running, the sound ROM rewritten sector by sector, a song played with nobody at the unit | measured 18–20 Dec 2026 |
| W2 | [E6400 EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) | the whole boot ROM read, routines uploaded into reserved RAM and hooked into MIDI clock and Song Position | measured 17 Dec 2026 |
| W3 | [A-Station OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md) | the 256 KB flash read, the demo song replaced, a sound-DSP program of our own loaded | measured 24–26 Dec 2026 |
| W4 | [Drum Station 1.4p2](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md) | the program ROM read back, the panel worked from a computer, three sound-chip programs of our own loaded | measured 25 Dec 2026 |
| W5 | [Pyramid 4.03-M3](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) | every panel control's code captured, a project loaded and played from a computer | measured 24 Dec 2026, on 4.03-M2 (the same code) |

## Framing

`F0 <header> <op> <arguments> F7`.

| ID | Case | Header | Why |
|---|---|---|---|
| F1 | **Firmware of your own**, or a device with no SysEx of its maker's to extend | `7D` (the ID set aside for non-commercial use), then a **2-byte tag** of your own ([the tag registry](#the-tag-registry)) | several such devices can share a cable without answering each other's messages |
| F2 | **A patch to a maker's OS** | the maker's own ID and model bytes, then one command or sub-command byte that the stock parser drops | a stock unit stays silent, so a host can tell the two apart by whether it answers |
| F3 | The byte chosen in F2 | at least **2 bits away from every stock command** byte | one damaged bit then can't turn a monitor message into a stock one. On the KP3+, `0x60` would have been 1 bit from `0x70`, which restarts the effects DSP, so `0x4C` was chosen [code] |
| F4 | A device or channel byte in the maker's header | accept `7F` and the unit's own value; reply with the unit's own | as the [E6400](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#the-monitor) and [A-Station](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md#messages) do; the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md#the-sysex-monitor-protocol-f1-f3) takes any device byte, as stock does |

## Encoding

| ID | Item | Template | Why, and the exceptions |
|---|---|---|---|
| N1 | Numbers | 7-bit septets, **least significant first** | five of the ten builds do so, and the KP3+'s replies, and so does much stock firmware. The Pyramid and KordBot send septets most significant first, and the Drum Station high byte first; they stay as they are. The KP3+'s requests are big-endian inside its packing, and the 828mk3 uses hex text |
| N2 | Address | 5 septets (35 bits) on a 32-bit CPU; 3 or 4 on an 8- or 16-bit one | a high alias can't then slip past a range check: the E6400 cuts addresses to 24 bits before testing them [code] |
| N3 | Length | 2 septets (up to 16,383); 5 where a whole region is hashed | |
| N4 | Data | each byte as **two nibbles, high first** | trivial on any CPU, and readable in a MIDI log; half the speed of the wire |
| N5 | Bulk data (optional) | 7 bytes packed into 8 | 87.5 % of the wire: the KP3+ add-on packs whole requests so; the E6400's uploaded sample reader streams |
| N6 | Echo | peek, poke and call replies repeat the address, and the length where there is one | a host can match a late reply to its request. The SR-18's and AVE-100's call replies, and every reply of the Pyramid and the KordBot, carry no echo, so their hosts wait for each reply and resync after a timeout [code] |
| N7 | Sequence and check (optional) | a sequence byte after the op, and two check bytes before `F7` (sums mod 127, or CRC-16/CCITT) | **needed** where the stock collector keeps a cut-off message and adds the next one to it (KP3+), or where bytes are lost on the way in (828mk3). A repeat of the last sequence number is answered `DUP` and not run, so a resend after a lost reply runs nothing twice |

## Ops

New builds use these numbers. The ten builds keep their own; [the comparison](#the-ten-monitors-compared) maps them.

| ID | Op | Name | Request arguments | Reply | Status | Seen in |
|---|---|---|---|---|---|---|
| T1 | `00` | ping | none | `40` + [the ping's contents](#the-ping) | core | nine of ten (the Pyramid is found by peeking its version text) |
| T2 | `01` | peek | address, length | `41` address length data | core | all ten |
| T3 | `02` | poke | address, length, data | `42` address length sum: the low 7 bits of the sum of the bytes **read back** | core | all ten; the sum in five |
| T4 | `03` | call | address, 0 to 4 arguments of 5 septets | `43` address, then the routine's return value | core | all ten |
| T5 | `04` | hash | address, length (5 septets) | `44` CRC-32 as 8 nibbles | optional | KordBot `56`, 828mk3 `J 53` |
| T6 | `05` | call state | none | `45` state and return value | optional: for a call queued to the main loop | 828mk3 `J 4`, `J 5` |
| T7 | `10` | read screen | 1 = all of it, 0 = what changed | `50` format, then text, segments, a bitmap or changed rectangles | panel | A-Station `07`, 828mk3 `J 10`, KordBot `70` |
| T8 | `11` | write screen | rectangle and pixels, or a row of text | `51` | panel; **no build of ours yet** | the E6400's stock remote panel (`30`) |
| T9 | `12` | read panel | none | `52` keys held, lights, knob values | panel | A-Station `07`, 828mk3 `J 12` and `J 22`, KordBot `78` |
| T10 | `13` | key | key, state (1 down, 0 up, 2 tap) | `53` | panel | A-Station `06`, 828mk3 `J 21`, KordBot `72` and `74`, Drum Station `66` |
| T11 | `14` | knob | index, kind, step or value | `54` | panel | A-Station `08`, 828mk3 `J 20`, KordBot `76` |
| T12 | `15` | release all | none | `55` | panel | the KordBot does it after 3 s of silence |
| T13 | `16` | tees | a mask | `56`; each tee's events then arrive unasked as `57` | optional | Pyramid `10`, `21`, `41` |
| T14 | `20`–`2F` | storage | write a fenced page or file, read it back, hash, commit; `2F` reboot | `60`–`6F` | optional | SR-18 through a helper, 828mk3 `J 51`–`J 58`, KordBot's card files |
| T15 | `30`–`3F` | the device's own | DSP program load, demo player, meter stream, MIDI thru… | `70`–`7F` | extension | see C13 and C15 in [the comparison](#the-ten-monitors-compared) |
| T16 | `7F` | refused (unit to host) | | `7F` op code | core | seven of ten; the 828mk3 answers `ERROR` in text |

Two rules go with the table:

- **A reply's op is the request's op + `0x40` (op OR `0x40`), and the unit ignores every op from `0x40` up.** A reply
  that comes back into MIDI IN, through an echoing host or an interface's routing, then dies at once instead of
  running as a request. Six of the ten reply with op + `0x40`; only the [E6400](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#the-monitor) also
  drops every op from `0x40` up, which is what stops the loop [code]. The others answer such an op with a refusal. The KordBot's replies are op + 1 and the Drum Station's op + `0x10`, which doesn't give this.
- **A public panel page uses the panel ops, never poke or call.** A browser page that pokes RAM breaks when the build
  changes and can crash the unit. The [KordBot's disk0rd](https://github.com/jonnosan/jtx-disk0rd/tree/main/firmware)
  page uses only its panel and file messages.

## Refusals

`7F <op> <code>`:

| ID | Code | Meaning | Seen as |
|---|---|---|---|
| E1 | `01` | unknown op | A-Station 1, KP3+ 1, KordBot 1, 828mk3 `ERROR 01` |
| E2 | `02` | wrong length, or malformed | A-Station 2, KP3+ 2, KordBot 3 |
| E3 | `03` | address refused | A-Station 3, KP3+ 3, KordBot 2 |
| E4 | `04` | address not aligned | A-Station 4 (an odd call address) |
| E5 | `05` | busy: the unit is in the middle of something; ask again | A-Station 5, KP3+ 4, 828mk3 `ERROR 02` |
| E6 | `06` | wrong check, or a transfer inside the unit didn't end | KP3+ 5 |
| E7 | `07` | not ready: the application is still starting | 828mk3 `ERROR 03` |
| E8 | `10`–`7E` | the device's own | the A-Station's DSP refusals 6 to 9 would move here in a new build |

A message whose check is wrong gets no reply at all in the 828mk3 and KP3+ builds: it may not even be for this unit.

## The ping

`00` answers `40 <version high> <version low> <build> <signature: 4 ASCII bytes> <capabilities: 2 septets> <largest peek: 2> <largest poke: 2>`.
A host learns from it which build it talks to and what it may send, and so one host can drive every build.

| ID | Field | Says | Seen in |
|---|---|---|---|
| P1 | version, build | the monitor's own version, distinct from the OS's | all nine pings |
| P2 | signature | four letters that name the build, so a `7D` monitor of someone else's isn't taken for ours | A-Station `ASM1`, KP3+ `KP3+M4`, KordBot `KB` |
| P3 | capabilities, first septet | bit 0 poke, bit 1 call, bit 2 hash, bit 3 call state, bit 4 read screen, bit 5 write screen, bit 6 read panel | the KordBot's `17` (monitor, librarian, panel, files) and the DSP1000P's state flags are the nearest |
| P4 | capabilities, second septet | bit 0 key, bit 1 knob, bit 2 release all, bit 3 tees, bit 4 storage, bit 5 device ops, bit 6 sequence and check needed | none yet |
| P5 | largest peek and poke | the caps of [Tweaking it](#tweaking-it-for-a-device) | none yet |

Show the version on the unit too, on a start-up screen or a version page, so it can be checked at the panel (S13
below).

## Safety

| ID | Rule | Seen in |
|---|---|---|
| S1 | **Poke refuses the flash and boot ROM**, the live stack and the monitor's own state | E6400 (nothing below `0x200000`), A-Station (`0x200000`–`0x3FFFFF`), KP3+ (RAM below the stack), 828mk3 (RAM only), KordBot (RAM, not its own state) |
| S2 | **Peek refuses I/O that changes when read**, or the page warns about it | refused: 828mk3, KordBot; warned: E6400, A-Station; the KP3+ reads its on-chip registers with no guard (code) |
| S3 | **Call checks the target**: aligned, and in code | A-Station (even), KP3+ (even, above the update loader), 828mk3 (in flash) |
| S4 | **The host refuses more** than the firmware does | the SR-18's host library refuses the Blackfin core registers, where a byte access halts the CPU |
| S5 | **What the monitor keeps lives in RAM**, cleared or checked by a magic word at start-up, so a power cycle undoes it | E6400 (the gate table), KP3+, Pyramid, 828mk3 |
| S6 | **Flash is written only through a fenced helper**, read back or hashed before a reboot; the only copy is never overwritten; the boot loader is never touched | SR-18 (application region only), 828mk3 (fenced pages), A-Station (the OS's own page writer) |
| S7 | **Ops run in the main loop or a scan task**; the receive interrupt only collects bytes | KordBot, Pyramid, 828mk3, E6400 |
| S8 | **Interrupts masked, and the instruction cache cleared**, around a poke and before a call | E6400, AVE-100 (barriers before a call), the SR-18's flash writer |
| S9 | **Busy is a refusal**, not a hang: a demo playing, a menu open, a stock dump running, a call not yet back | A-Station, KP3+, 828mk3; the Pyramid drops a second call |
| S10 | **The host waits for each reply**, never resends a call blindly, and resyncs after a timeout | SR-18, Pyramid, Drum Station, 828mk3, KP3+ |
| S11 | **Keys a host holds are let go** after a silence and when the host closes | KordBot (3 s) |
| S12 | **A key held at power-on** skips what the build stored | 828mk3 (VALUE), KP3+ (MUTE skips the card's effects) |
| S13 | **The version shows on the unit** as well as in the ping | SR-18, E6400, A-Station, 828mk3, DSP1000P, Pyramid, KordBot, Drum Station |
| S14 | **Shipped as a patch to the owner's own stock image**, never as an image; the stock file stays the way back | all ten |

## The tag registry

Firmware of our own uses `7D` and a tag (F1). The tags in use:

| ID | Header | Build | Tag bytes | Tag |
|---|---|---|---|---|
| G1 | `F0 7D 4A` | the [828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md) monitor | one byte, `J`, then a sequence byte | code |
| G2 | `F0 7D 41 56` | [AVE-100 MIDI++](https://github.com/jonnosan/ave100-midiplusplus) | `AV` | code |
| G3 | `F0 7D 4B 42` | [disk0rd](https://github.com/jonnosan/jtx-disk0rd/tree/main/firmware) for the KordBot | `KB` | code |
| G4 | `F0 7D` | the [Pyramid](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#the-sysex-protocol)'s 4.03-M3 to M6 | none: the op follows `7D` (`10`, `21`, `41`, `50`–`55`) | code |

**The Pyramid's frames can look like another build's.** Its SD-write tee sends `F0 7D 41 …`, the AVE-100's first
three bytes. The fourth byte tells them apart (a nibble, at most `0x0F`, against `0x56`), so a host on a shared cable
must check the whole tag [inferred]. A new tag is two letters not in this table, and its first byte is none of
`10`, `21`, `41`, `4A`, `50`–`55`.

## The ten monitors compared

| ID | Key | Device and build | CPU | Where it is described | Tried |
|---|---|---|---|---|---|
| D1 | SR18 | Alesis SR-18, V2.07 | ADSP-BF531 | [sr18/firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#the-sysex-monitor-protocol) | measured 18–25 Dec 2026 |
| D2 | E64 | E-mu E6400, EOS 4.63 | 68020 | [e6400/eos-4.63.md](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#the-monitor) | measured 17 Dec 2026 |
| D3 | AST | Novation A-Station, OS 3.0.03 to 3.0.05 | H8/3003 | [a-station/os-3.0.05.md](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md#messages) | measured 24–27 Dec 2026 |
| D4 | 828 | MOTU 828mk3, monitor v000E | AT91SAM7S256 | described here at command level; the [828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md) pages cover the stock unit | measured 28 Dec 2026 |
| D5 | KP3 | Korg KP3+, kpand0ra 1.04-M4 | H8S/2215 | [jonnosan/kpand0ra, firmware](https://github.com/jonnosan/kpand0ra/tree/main/firmware#what-it-answers); [kp3plus](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#an-unofficial-firmware-kpand0ra) | measured 26–27 Dec 2026 |
| D6 | AVE | AVE-100, MIDI++ build 5 | i.MX RT1052 | [jonnosan/ave100-midiplusplus](https://github.com/jonnosan/ave100-midiplusplus#readme); [ave-100](https://wiki.jamtronix.com/ave-100/hardware/index.md#panel-state-in-ram) | measured 24–25 Dec 2026 |
| D7 | DSP | Behringer DSP1000P, firmware 2.0; Virtualizer 303 3.03 on the same board | 8032 class | [dsp1000p/firmware-2.0.md](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md#the-sysex-monitor-protocol-f1-f3); [dsp1000p/vp303-3.03.md](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md#the-sysex-monitor); [jonnosan/virtualizer-303, manual](https://github.com/jonnosan/virtualizer-303/blob/main/MANUAL.md#sysex-monitor) | measured 19 Dec 2026 (2.0) |
| D8 | PYR | Squarp Pyramid, PyraOS 4.03-M3; M4 to M6 keep its messages | STM32F4 | [pyramid/pyraos-4.03-m6.md](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#the-sysex-protocol); M4 to M6 at command level here | measured 24–26 Dec 2026 |
| D9 | KB | ISLA KordBot, disk0rd v1.0 | STM32F405 | [jonnosan/jtx-disk0rd, mon.c](https://github.com/jonnosan/jtx-disk0rd/blob/main/firmware/mon.c); [kordbot](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U6) | measured 25 Dec 2026 |
| D10 | DS | Novation Drum Station, 1.4p2 | MN1880 | [drum-station/firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md#messages) | measured 25–26 Dec 2026 |

How to read the cells: a hex value is the build's command byte; "peek", "poke" or "call" with an address means there
is no op for it and a host does it through the core ops; "stock" means the maker's firmware does it; "–" means it is
not there, or not known. **A cell is measured, on the dates in its D row, unless it carries a tag of its own.** The
DSP column's VP-303 entries are code.

### Memory and system

| ID | Capability | SR18 | E64 | AST | 828 | KP3 | AVE | DSP | PYR | KB | DS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Ping | `00` | `00` | `00` | `J 0` | `0` | `00` | `00` | none: peek the version text at `0x0809B006` | `00` | `60` |
| C2 | What the ping says | revision `01`, `M` | version `01`, the gate table's address | `18 03` to `18 05`, `ASM1` | `OK JTX 000E` | `KP3+M4` | `05 01 02 00` | 2.0: `02 00 00` and flags; VP-303: `03 03 05` and feature bits | `4.03-M3` (M4: `4.03-M4`); M5 and M6 add a header for a host page at `0x0809B010` (code) | `KB`, version `10`, `17` | `0E 02` |
| C3 | Capability bits | – | – | – | – | – | – | flags: Timer2, sync on, clock running; VP-303: 4 feature bits | – | `17`: monitor, librarian, panel, files | – |
| C4 | Version on the unit | `V2.07` on the hidden version page | About screen, start-up, Device Inquiry | start-up display `30` (code) | start-up line ` 828mk3 JTX000E ` | – | – | `2.0` with EFFECT held at power-on | start-up screen, SETTINGS > INFO | start-up and Setup, About | 14 with AUDITION held at power-on (code) |
| C5 | Peek (most bytes) | `01` (no cap; keep under the 128-byte collector) | `01` (120) | `01` (256) | `J 1` (16; flash and RAM) | `1` (1,024) | `01` (256) | `01` (64; four spaces) | `50` (16) | `50` (256) | `61` (256); `64` the program ROM |
| C6 | Poke | `02` (any address) | `02` (249; not below `0x200000`) | `02` (128; not the flash) | `J 2`: one value of 1, 2 or 4 bytes, RAM only (code) | `2` (96; RAM, not the stack) (code) | `02` (256; any address) | `02` (1 to 4 bytes) | `52` (any address; 256 over USB) | `52` (RAM, not its own state) | `62` (no guard) |
| C7 | Call (arguments) | `03` (none; returns D0) | `03` (`f(msg, len)`) | `03` (0 to 3) | `J 3` now (code), `J 4` queued to the main loop (0 to 6) | `3` (0 to 3) | `03` (0 to 4) | `03` (registers A and B) | `54` (2) | `54` (0 to 4) | `63` (none) |
| C8 | Hash of a region | call of an uploaded helper | – | – | `J 53` (CRC-32 of a flash page) | – | – | – | – | `56` (CRC-32, up to 64 KB) | `67` keeps a running sum |
| C9 | Streamed read | – | an uploaded routine on `55 61` streams sound memory, about 2,600 bytes/s ([jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote/blob/main/jtxremote/devices/e6400/monitor.py)) | – | – | – | – | `04` meter stream | – | – | – |
| C10 | Hooks and tees | – | a gate table: clock, Song Position, two SysEx commands, the `55 61`–`55 6F` range | – | – | – | – | – | tees `21` keys, `41` card writes, set by `10` | – | notes, controllers and bend into DSP words `0x3DE0`–`0x3DE2` |
| C11 | Storage writes | call of an uploaded writer: application flash, sound ROM, user memory | none, on purpose | call of the OS's page writer (the demo song) | `J 51`, `J 52`, `J 55`, `J 56` (fenced pages); `J 58` a power-on record | – | `05` the MIDI channel, in flash (code) | EEPROM by poke (code) | – | the card's SYX folder: `58`, `5A`, `5C` write; `68`, `6A`, `6C` read | user memory by `62` |
| C12 | Way back to stock | stock 1.02 through the boot loader (REC held at power-on) | the stock 4.62 floppy | Novation's 2.1.02 file; DEMO held at power-on restores the factory OS (code) | MOTU's 1.06 through the HID boot loader (PAGE held at power-on) | Korg's 1.04, put back by the same update | Audota's V1.2.0 by the stock update (inferred) | the original EPROM (inferred) | the stock image from the card (encoder held at power-on) | the maker's file over DFU (inferred) | the original EPROM (inferred) |
| C13 | DSP program load | – | – | `09` load, `0C` back to stock, `0D` stage, `0E` gate (measured 26–27 Dec 2026); `0A`, `0B` (inferred) | `J 57` load, `J 58` at power-on | `4` to `6` (effects) | – | VP-303: `05` from EEPROM, `09` to `0B` from SysEx | – | – | `65`; `67` with no reply |
| C14 | Reboot | call of an uploaded watchdog routine; about 1 use in 3 or 4 left the unit frozen | – | – | – | – | – | – | – | – | – |
| C15 | Device's own | transport by call of stock routines | – | `04` play, `05` stop the demo | `J 30`, `J 31` replies and raw bytes to MIDI OUT; `J 35` hardware thru | – | – | VP-303: `06` note, `08` sound reload | – | `60`, `62` send and catch `.syx` files | – |

### Remote panel

| ID | Capability | SR18 | E64 | AST | 828 | KP3 | AVE | DSP | PYR | KB | DS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C16 | Read the screen | peek `0x42EB30` | stock `51`, `52` | `07` | `J 10`, from a copy of every LCD write; `J 11` the custom glyphs (code) | peek `0xFFE418` | no screen | peek IRAM `44`–`53` | peek the framebuffer at `0x1000C7DC` (64 peeks) | `70` (what changed, run-length coded) | peek CPU data |
| C17 | Write the screen | – | stock `30` | – | – | – | no screen | – | – | – | – |
| C18 | Read the keys | peek `0x42EF44` (code) | – | `07` (port B, mode bytes) | `J 22` (code) | peek `0xFFDF69` (code) | peek `0x20001340` (switch positions) | – | tee `21` | `78` (pads) | – |
| C19 | Press a key | call of an uploaded helper (its sub-op 8 calls `0xFFA09A8C`), or flip its idle bit by poke | stock `40` | `06` | `J 21` (code) | call `0x5B22` | call `0x1E478` | poke IRAM `29` | call `0x0802C7E8` | `72` key, `74` tap | `66` (held until the next `66`) |
| C20 | Read the lights | peek `0x42EB58` | stock `60` | `07` | `J 12` (code) | peek `0xFFE41C`, the pad `0xFFE22A` | peek `0x20013F48` | peek IRAM `44`–`53` | peek `0x1000D012` (step lights) | `78` | peek CPU data |
| C21 | Turn a knob | – | stock `41`, `43` (code) | `08` | `J 20` | – | call `0x1E210` | poke IRAM `54` (code) | call `0x0802C7E8` with `0x20` + n or `0x10` + n | `76` (turn, click, down, up) | – |
| C22 | Held keys let go after silence | – | – | – | – | – | – | – | – | after 3 s | – |

### Framing

| ID | Item | SR18 | E64 | AST | 828 | KP3 | AVE | DSP | PYR | KB | DS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C23 | Header | `00 00 0E 2D 08` | `18 21 dd 55 60` | `00 20 29 01 40 ch 08` | `7D 4A` | `42 21 72 7F 4C` | `7D 41 56` | `00 20 32 dd 07 48` | `7D` | `7D 4B 42` | `00 20 29 02 7D` |
| C24 | Reply op | op + `40` | op + `40` | op + `40` | text, after the sequence byte | op + `40` | op + `40` | op + `40` | `51`, `55` | op + 1 | op + `10` |
| C25 | Refusal | `7F` op | `7F` op | `7F` op code | `ERROR` nn | op `7F`, the code as its length | `7F` op | `7F` op | none | `7F` op code | none |
| C26 | Number order | LSB first | LSB first | LSB first | hex text | requests big-endian inside the packing; replies LSB first | LSB first | LSB first | MSB first | MSB first | high byte first |
| C27 | Address | 5 septets | 5 (24 bits used) | 4 | hex text | 4 bytes, packed | 5 | 3, and a space byte | 5 | 5 | 2 bytes as nibbles |
| C28 | Data | nibbles | nibbles | nibbles | hex text | 7 in 8 | nibbles | requests: 7 bits and a byte of top bits; replies: nibbles | nibbles | nibbles | nibbles |
| C29 | Sequence and check | – | – | – | sequence, two sums mod 127 | sequence, CRC-16/CCITT | – | – | – | – | – |
| C30 | Ports | DIN, USB | DIN | DIN | USB (the HID debug port, letter `J`), DIN | USB, DIN | USB | DIN | USB, DIN | USB | DIN |

### The 828mk3 and the Pyramid's later builds, at command level

The **828mk3 monitor** is a patch to MOTU's 1.06 application. On the unit's USB HID debug port it answers text
commands under the letter `J`, in hex (`J 1 addr n` reads n bytes). Since v000A the same commands also arrive over DIN
MIDI as `F0 7D 4A <seq> <text> <s1> <s2> F7`, where s1 is the sum of the sequence and text bytes mod 127 and s2 the sum
of s1's running values mod 127 (a Fletcher check). The reply is `F0 7D 4A <seq> <text> F7`; a message with a wrong
check is dropped without a reply, and a repeat of the last sequence number is answered `DUP` and not run [code;
measured 28 Dec 2026: 2,000 checked reads, none wrong]. MIDI IN reaches the monitor only with an FPGA image of ours,
which is not published. Its flash commands are fenced to spare pages: the boot loader's own FPGA image sits in flash
too, and a page write that could reach it is the one thing such a command must never allow [code]. Builds before v000B fence
too widely, so `J 52` is not used on them [code].

The **Pyramid's 4.03-M4 to M6** keep 4.03-M3's messages unchanged; M4's version text reads `4.03-M4`, and M5 and M6 add
a header at `0x0809B010`, signature `JTX5`, that gives a host page the addresses it needs
[code; M4 measured 25 Dec 2026].

## Tweaking it for a device

The caps come from the stock firmware, not from the monitor: the largest request has to fit the stock SysEx collector
or receive ring, and a reply has to fit what the unit sends and the host receives whole. Put the result in the ping (P5).

| ID | Device | What sets the limit | What the build does | Tag |
|---|---|---|---|---|
| L1 | DSP1000P | a 16-byte receive ring, shown to the main loop only once its `F7` is in | requests of at most 11 bytes after the command byte: poke 4 bytes, sent 7 bits each with a byte of top bits; nibbles only in replies | code |
| L2 | SR-18 | the stock assembled-SysEx buffer, about 128 bytes | the host splits transfers into small pieces | code |
| L3 | KP3+ | a 128-byte collector, never cleared after a cut-off message | poke 96; a CRC on every request | code |
| L4 | E6400 | EOS drops a SysEx message over 509 bytes | peek 120, poke 249 | code |
| L5 | Pyramid | SysEx over about 750 bytes arrives damaged over USB from macOS; MIDI OUT's 128-byte ring clears when it overflows | poke 256 or less; peek 16 | measured 24 Dec 2026 |
| L6 | 828mk3 | a 16-byte MIDI FIFO that lasts about 5 ms, against main-loop gaps of 24 to 59 ms; text replies up to 63 characters | a sequence byte and a check on every message; wait for each reply | measured 28 Dec 2026 |
| L7 | Drum Station | a 32-byte receive ring | wait for each reply | code |
| L8 | A-Station | the stock collector, used twice: first the length, then 2n bytes | peek 256, poke 128 | code |

What else shapes a build:

| ID | Constraint | What to do | Seen in |
|---|---|---|---|
| K1 | **RAM** | find a block nothing uses, and prove it: read the allocator, then watch it on the unit. Raise the heap base to reserve it, or take a block off the top of the heap | E6400 (32 KB reserved by raising the heap base), 828mk3 (272 bytes off the top of the heap), Pyramid (800 bytes of CCM above stock's highest address) |
| K2 | **Interrupt context** | run ops where the stock SysEx handler runs if that is the main loop; if it is an interrupt, only collect bytes there and run the op from the main loop or a task | E6400 (hooks inside an interrupt, the monitor at main-loop level), Pyramid (calls run in the 2 ms scan task), KordBot (the USB interrupt only collects) |
| K3 | **The reply path** | send through the firmware's own byte-send routine, from the same context the stock dump uses | SR-18 (the stock UART send), Pyramid (the stock MIDI OUT ring) |
| K4 | **Transport** | USB-MIDI takes bigger messages than DIN but may drop a packet when the host is slow; DIN is slow but steady. Time out and ask again either way | Pyramid (USB packets dropped when a stock send lands; none lost in 20,000) |
| K5 | **A busy unit** | while the sequencer plays, replies may be lost: talk to a stopped unit, or retry | E6400 (about a quarter of replies lost while playing) |
| K6 | **Code space** | free flash at the end of the image, unused vector slots, a shortened demo song, expendable text | E6400 (unused vectors), Drum Station (the demo song's end), SR-18 (assert text) |
