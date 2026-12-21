# Behringer DEQ2496 (Ultracurve Pro)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe). Two hardware versions: V1 (firmware up to 1.4) and V2 (firmware 2.x) |
| I2 | Model(s) covered | the DEQ2496 Ultracurve Pro, **V2 hardware** in full; V1 hardware only for its update file (it is a different processor) |
| I3 | Firmware studied | **2.5** (the last V2 release) read in full; **1.4** (V1) unpacked and identified. All firmware addresses in this folder are for **2.5** |
| I4 | Units examined | one V2 unit running 2.5, over DIN MIDI on 15 Dec 2026: identify, screen dumps, 21 of its 33 menu pages, the edit buffer and all 64 preset slots read; all five self-sent streams switched on and off; value and selector parameters written, read back and restored; direct-mode CCs; a preset stored, read back and recalled; **test tones played through the unit** to name every stream field and measure its compressor and limiter; a power cycle under a steady tone; the power-on logo editor; `62` in NRPN mode |
| I5 | Findings as of | 15 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | Behringer's SysEx implementation document (V1.4) and the manual's chart, both checked against the code and the unit; several differences | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | **the five unknown reply commands named** (self-sent streams), an undocumented "send everything" command, and **the edit buffer's layout mapped**, so every setting can be read back | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the external bus (flash, both SHARCs), the LCD drive, the peripherals the code uses | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | update format for both hardware versions, the V2 boot stream, and **seven power-on key combinations**, including a factory test and a hidden boot-logo editor | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | storage mapped; settings decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for every menu page, the questions and the power-on modes; 21 pages seen on a unit, the rest from the code; **a script can open every menu page but auto-EQ, and read the screen** | [menu-map.md](menu-map.md) |

## Main findings

1. **The edit buffer is a full read-back of the unit.** Behringer's document offers no way to read one value; but
   the reply to "request preset 0" carries every setting, and its byte layout is mapped here for every value
   parameter [measured 15 Dec 2026]. Any EQ, dynamics, width, delay or bypass setting can be read over MIDI.
2. **Five self-sent streams**, switched on by writing offset 127 = 1 in a module: meters (`26`), compressor and
   limiter levels and gain reduction (`27`), the selected dynamic-EQ band (`28`), **the 61-band RTA** (`29`, while
   its page is shown) and the **measured input sample rate** (`2A`), each field named and scaled with test tones
   [code; measured 15 Dec 2026]. [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) had listed these as replies of unknown purpose.
3. **`62` makes the unit send every parameter as NRPN messages**, all thirteen modules including those the edit
   buffer lacks, about 300 values [code; measured 15 Dec 2026]. It needs CC mode NRPN, which (like every MIDI switch
   on the UTILITY page) can only be set at the panel [code; measured].
4. **Replies carry the unit's own channel as the device byte**, not `00`; a channel above 15 silences every reply
   [code; the first measured].
5. **A value write (`22`) is ignored unless its channel-mode byte matches the unit's current mode** (dual mono or
   stereo link) [code; measured]. In stereo link, left offsets set both sides and right offsets are ignored, with
   exceptions (DEQ timing and frequency, the right-side GEQ CCs) that set the right side alone [measured].
6. **The NRPN layout differs from the document's chart**: CC 99 is the module, CC 98 the offset, CC 6/38 the value,
   and CC 38 commits the write [code].
7. **The flash-write command (`34`) is accepted by the running application**, not only by the boot loader [code].
8. **Power-on keys**: GEQ+PEQ+DEQ runs a factory hardware test, WIDTH+FBD+DYN the audio tests, PAGE opens a
   **boot-logo editor** that sends the logo out as a ready-to-flash SysEx file (a logo backup from the unit itself),
   METER turns off the front LED meter [code; the logo editor and its dump measured].
9. **Settings save themselves to flash** a few seconds after a change, so MIDI edits survive power-off [code;
   measured]. Power-cycling the unit in a signal chain costs a 2–3 ms gap and no click [measured].
10. **V1 and V2 hardware are different machines**: V2 is a Blackfin, V1 an ARM; they share the MIDI protocol but
   not firmware [code].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer DEQ2496: documented MIDI implementation

What Behringer documents, restated in our own words. The last section says where the unit and its firmware differ.

## Sources

The user manual's MIDI chart and UTILITY page description, and Behringer's separate "DEQ2496 MIDI SysEx
Implementation" document, V1.4 (January 2004), which Behringer no longer publishes (details in
[sources.md](sources.md)). The document was written for V1 hardware; its protocol holds for V2 [code; measured],
its firmware-transfer section does not (see [boot-and-firmware.md](boot-and-firmware.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Frame | `F0 00 20 32 <device> <model> <command> <data> F7`; all data bytes 7-bit | documented |
| C2 | Manufacturer | `00 20 32` (Behringer) | documented |
| C3 | Model | `12` (DEQ2496) | documented |
| C4 | Device | 0–126, `7F` = any | documented |
| C5 | Channel | one channel for receive and send, set on UTILITY page 2; MIDI OFF there ignores all MIDI; sending and receiving CC, program change and SysEx each switch separately | documented |
| C6 | Two-byte values | 7-bit high byte then 7-bit low byte | documented |
| C7 | Parameter address | module (0–12), channel mode (0 dual mono, 1 stereo link), offset; the document's table gives every module's offsets, ranges and units | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | SysEx `01` | identify; answered `02` + an ASCII product and version string | SysEx document | documented; measured 15 Dec 2026 (`DEQ2496 V 2.5`) |
| M2 | SysEx `20` | write one preset (1–64) or, with preset 0, the edit buffer: preset number, 14-bit length, data | SysEx document | documented; measured (a store to preset 1) |
| M3 | SysEx `21` | write one module of a preset | SysEx document | documented |
| M4 | SysEx `22` | write one value: module, channel mode, offset, length (1 or 2), value | SysEx document | documented; measured |
| M5 | SysEx `24` | set the MIDI channel | SysEx document | documented |
| M6 | SysEx `34` / `35` | firmware block transfer and its acknowledgement | SysEx document | documented (V1 format; see [boot-and-firmware.md](boot-and-firmware.md)) |
| M7 | SysEx `60` | request a preset (1–64) or the edit buffer (0); answered `20` | SysEx document | documented; measured |
| M8 | SysEx `61` | request one module of a preset; answered `21` | SysEx document | documented |
| M9 | SysEx `76` | request a screen dump; answered `36`: 80 rows of 46 seven-bit groups, one bit per pixel | SysEx document | documented; measured |
| M10 | CC 1–31 / 33–63 (DIRECT mode) | graphic EQ bands 20 Hz–20 kHz, left / right; value 0–60 | chart | documented; measured |
| M11 | NRPN (NRPN mode): CC 99, 98, 6, 38, 96, 97 | any module value, plus increment and decrement | chart | documented; see D6 |
| M12 | Program change | 1–64 recall a user preset, 0 the read-only initial data | chart | documented |
| M13 | Module 127, offset 0 | select which menu the panel shows (0–12) | SysEx document | documented; measured |
| M14 | Offset 127 in modules 2, 4, 5, 9, 12 | "switch" entries the document names but does not explain | SysEx document | documented; explained in [midi-undocumented.md](midi-undocumented.md) |
| M15 | Clock, transport, SPP, notes | not used | chart | documented |

## Where the unit differs from the documents

| ID | The document | The firmware and the unit | Tag |
|---|---|---|---|
| D1 | replies carry device `00` | replies carry **the unit's MIDI channel (0–15)**; the device byte the unit accepts is that same channel or `7F` | code; measured 15 Dec 2026 |
| D2 | model `12` | model `7F` is also accepted, as a wildcard | code |
| D3 | `24` sets channel 0–15 | larger values are stored too, after which the unit sends no SysEx at all (its reply header is suppressed above 15) | code |
| D4 | `22` writes a value | **ignored without a word unless the channel-mode byte matches the unit's current mode** | code; measured |
| D5 | replies need SEND SYSEX | replies to `01`, `60`, `61` and `76` need only MIDI ON and RECEIVE SYSEX; SEND SYSEX gates the unit's own messages (the `22` echo of a panel edit, the streams) | code; measured 15 Dec 2026 |
| D6 | NRPN: CC 6 = module, CC 38 = offset | **CC 99 = module, CC 98 = offset, CC 6 = value high, CC 38 = value low, and CC 38 commits the write**; CC 6 alone does nothing. NRPN carries no channel mode | code |
| D7 | GEQ CCs 0–60 | **inverted**: stored value = 60 − CC value, so 0 = −15 dB, 30 = 0 dB, 60 = +15 dB; values above 60 are ignored. In stereo link, CC 1–31 set both sides and **CC 33–63 set the right side alone** | code; measured 15 Dec 2026 |
| D8 | the screen dump | the reply is the full 80 × 46 groups (3,688-byte message) on 2.5 | code; measured |
| D9 | the flash transfer is a boot-loader matter | the running application accepts `34` and writes flash | code |
| D10 | preset requests | an empty preset slot gets no reply at all | code; measured |
| D11 | UTIL (module 8) offsets 3–11 set MIDI on/off, channel, send/receive switches and CC mode | over MIDI these writes are ignored; only page, contrast and the message-box switch are taken | code; measured |


# Behringer DEQ2496: undocumented MIDI

Everything the 2.5 firmware accepts or sends that Behringer's documents do not describe. "Index" below is a byte's
position in the whole edit-buffer message, counting the opening `F0` as 0.

## Summary

- **Five self-sent streams** give the meters, both gain reductions, the 61-band RTA and the measured sample rate
  as numbers, many times a second [code; measured 15 Dec 2026].
- **The edit buffer is a full read-back**: request preset 0 and every setting is in the reply, at the positions
  mapped below [measured 15 Dec 2026].
- **`62` sends every parameter as NRPNs** [code; measured 15 Dec 2026].
- **The write rules in stereo link** are not what the parameter table suggests (left writes set both sides; right
  writes mostly ignored) [measured].

## Messages

### The streams

Each is switched on by a `22` write of **offset 127 = 1** in its module (0 switches it off; NRPN increment and
decrement toggle it too), and needs SEND SYSEX on. The firmware's periodic task runs a module's update whenever
its page is shown **or** its stream is on, so a stream runs whatever page is on screen. Each message is thinned to
every 5th pass of its task (every 10th for `2A`) [code]. **`26`, `27` and `28` share one throttle counter**, so
with two of them on, one gets nothing: switch on one at a time [code; measured 15 Dec 2026]. Rates, scales and
meanings below were measured with test tones through a unit on 15 Dec 2026 unless marked.

| ID | Message | Switched by | Payload after the command byte | Rate | Tag |
|---|---|---|---|---|---|
| S1 | `26` meter | module 12 | `06`, then three 14-bit values: **left, right**, and a third that stayed 0 with no measurement mic (presumably the SPL reading). Display units, about 2.4 per dB, clamped at 239 | about 9/s | code; measured |
| S2 | `27` DYN | module 4 | `08`, then eight values, left/right pairs: **compressor input level** (about 1 unit per dB, counted down from the top of the bar), **compressor gain reduction** (about 2.7 units per dB), **limiter level**, **limiter gain reduction**; each clamped 0–61 (61 at rest for the level pairs) | about 9/s | measured (the first two pairs); code (the limiter pairs, from the second DSP) |
| S3 | `28` DEQ | module 2 | `04`, then **the band selected on the DEQ page** (module 2 offset 2: left #1–#3, right #1–#3): its level left and right (about 1 unit per dB, counted down), then its gain change left and right (a cut reads positive, about 1.7 units per dB; signed, ±29, sent as 7 bits) | about 10/s | code; measured (a band-pass band cutting 5.7 dB read 10) |
| S4 | `29` RTA | module 9 | `40`, then **61 band values** and three bytes (the first is the RTA page's level bar). **The bands only update while the RTA page is shown**; otherwise they read 0. Band k is centred on **20 Hz × 2^(k/6)**; values are **2 units per dB** of the RTA's window (with MAX −20 dB and RANGE 30 dB: value = 2 × (level + 50), clamped 0–60). The RTA watches the input | about 8/s | code; measured |
| S5 | `2A` sample rate | module 5 | `02`, then a 14-bit value: the **measured input sample rate ÷ 10** (read 9,472–9,727, i.e. about 96 kHz, on an internal 96 kHz clock) | about 5/s | code; measured |

### Other commands

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `62` | send every parameter as NRPNs (CC 99 module, CC 98 offset, CC 6/38 value) through the same path as a panel edit, so it needs SEND CC on and CC mode NRPN: about 300 values covering **all thirteen modules 0–12**, UTIL, RTA, MEM and METER included. In this dump **PEQ frequency is numbered one offset per filter** (23–32 left, 33–42 right), not two apart as `22` writes take it. Firmware 2.5 `0x2D2F0` | code; measured 15 Dec 2026 |
| X2 | `20` with preset 0 | replace the edit buffer; every module is re-applied and the screen shows "MIDI: EDIT BUFFER RECEIVED!" | code |
| X3 | `22` module 127, sent twice | a second select of the same menu steps to its next page, as a second key press does | measured 15 Dec 2026 |
| X5 | `22` to module 8 (UTIL) | only offsets 0 (page), 1 (contrast) and 2 (message boxes on/off) are acted on; **MIDI on/off, channel, the send/receive switches and CC mode cannot be changed over MIDI**, whatever the document's table suggests | code; measured (CC mode stayed DIRECT) |
| X6 | Program change n | recalls preset n into the live settings (all modules, the title too) | documented; measured |
| X4 | menu numbers 10 and 13 via module 127 | 10 is the COMPARE action (it swaps edited and stored settings); 13 is the auto-EQ page | code |

The command dispatcher (2.5 `0x2EC56`) handles exactly `01 20 21 22 24 34 60 61 62 76`; every other command byte
is ignored [code].

### The edit buffer (reply to `60 00`)

378 bytes: `F0 00 20 32 <ch> 12 20 <preset> 02 5D`, then one block per module 0–7 (0x15D bytes in all), the
channel mode (index 359: 1 = stereo link), the 16-character title (360–375), one more byte (376), `F7`. Positions
measured by writing each value and seeing which bytes moved [measured 15 Dec 2026]; the block sizes match the
firmware's unpacking code (2.5 `0x2DA8C`) [code].

| ID | Module | Indexes | Layout |
|---|---|---|---|
| E1 | 0 GEQ | 10–78 | 10 channel, 11 GEQ mode (1 = true response), 12 selected band; **band k (0–30): left at 13 + 2k, right at 14 + 2k**; gain offset left 75, right 76 |
| E2 | 1 PEQ | 79–185 | 79–81 page, channel, filter number; **5 bytes per filter n (0–9): left at 82 + 5n, right at 132 + 5n**: bandwidth, frequency (2 bytes), gain, filter mode |
| E3 | 2 DEQ | 186–258 | 186–188 page, channel, band; **11 bytes per band b (0–2): left at 189 + 11b, right at 222 + 11b**: gain, threshold, ratio, attack (2), release (2), filter mode, frequency (2), bandwidth |
| E4 | 3 WIDTH | 259–271 | in offset order: index = 259 + offset |
| E5 | 4 DYN | 272–308 | 272 page; compressor/expander **left at 275, right at 284**: mode, gain, threshold, ratio, attack (2), release (2), knee; **limiter left at 293, right at 299**: hold (2), threshold (2), release (2) |
| E6 | 5 I/O | 309–330 | in offset order: index = 309 + offset |
| E7 | 6 FBD | 331–341 | in offset order: index = 331 + offset |
| E8 | 7 BYPASS | 342–358 | 342 selected module; then **(left, right) pairs** for GEQ, PEQ, DEQ, DYN, WIDTH, LIMIT (343–354). The bypass relay is not stored |
| E9 | — | 376 | 2 when the buffer came from read-only preset 0, and a preset stored with 2 there came back locked: presumably the protection state [inferred] |

Values are stored in the units of the document's parameter table; DEQ band gain 30 is 0 dB and higher values cut,
about 0.5 dB a step (measured: 42 cut a tone in band by 5.7 dB) (for example DYN threshold 0–60 = 0 to −60 dB,
WIDTH 0–30 = 0.0 to 3.0). The DYN ratio steps, from the firmware's own label table: 1:1.1, 1.2, 1.4, 1.6, 1.8, 2.0,
2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 8.0, 10, 20, 100 (indexes 0–15) [code].

### Write rules in stereo link

| ID | Write | Effect | Tag |
|---|---|---|---|
| W1 | a left-side offset (GEQ, PEQ, DEQ, DYN, limiter values) | sets **both** sides | measured |
| W2 | a right-side offset | ignored | measured |
| W3 | DEQ's two-byte right offsets (attack, release, frequency) | set **the right side alone** | measured |
| W4 | FBD's left on/off switch | sets the left side only; the right needs its own write | measured |
| W5 | PEQ frequency of a filter whose mode is OFF; DEQ band 3's attack, release and frequency; I/O noise gain | **never take** (two values tried each) | measured |
| W6 | BYPASS module flags (offsets 1–6 left, 7–12 right) | set both sides of the pair | measured |
| W7 | "channel (dual mono)" selectors | ignored | measured |
| W8 | DYN mode (left) | reaches the right side **about a second later**; a right-side write can't undo it in stereo link, a preset recall can | measured |

## How it was found

The 2.5 update file was unpacked (see [boot-and-firmware.md](boot-and-firmware.md)) and its Blackfin application
decompiled whole in Ghidra with a community Blackfin module ([sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin)). The SysEx dispatcher, the outgoing-message header,
the five stream senders and the setters that set their flags were read; every finding above was then tried on a
V2 unit running 2.5 over DIN MIDI: one write at a time, each read back through the edit buffer and restored, with
the whole buffer compared before going on. The streams were named by playing test tones (sines at known levels
and frequencies) through the unit while recording its output and reading the streams.

## Open questions

- The meter stream's third value with a measurement mic connected.
- The remaining I/O and FBD selectors were not each written and read back (their modules are stored in offset
  order, so their positions follow).


# Behringer DEQ2496: hardware

V2 hardware unless said otherwise. Addresses are runtime addresses in firmware 2.5.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor (V2) | Analog Devices Blackfin ADSP-BF531 | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code (the instruction set) |
| H2 | Host processor (V1) | an ARM core: the 1.4 application opens with an ARM exception vector table | code |
| H3 | Audio DSPs | 2 × Analog Devices ADSP-21065L (SHARC) | reported |
| H4 | Program flash | 512 KB, SST39SF040 | reported; code (its unlock sequence) |
| H5 | RAM | 2 MB SDRAM | reported |
| H6 | Converters | AKM 24-bit (AK5393 ADC, AK4393 DAC, AK4524 codec), AK4114 digital audio transceiver | reported |
| H7 | Display | 320 × 80 monochrome LCD with no controller of its own (see M6) | code |
| H8 | MIDI | DIN in, out and thru on the UART | documented; code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | SST39SF040 | program, presets, settings, boot logo | async bank 0, `0x2000_0000` | code |
| C2 | ADSP-21065L (A) | audio DSP | async bank 1, `0x2010_0000` | code; that it is the DSP's host port is inferred |
| C3 | ADSP-21065L (B) | audio DSP | async bank 2, `0x2020_0000` | code; inferred as C2 |
| C4 | AKM converters / AK4114 | audio I/O | SPI (master, 16-bit words) | code (the SPI set-up); the target inferred |

## Memory map

From the code: the application's boot-stream block headers give every load address, and the code's own
accesses give the rest.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x0000_8000`–`0x0006_B312` | SDRAM: application code and data (the boot stream loads them here) | code |
| M2 | `0x2000_0000`–`0x2007_FFFF` | flash: JEDEC unlock at `0x2000_5554` / `0x2000_AAAA` (the chip's `5555` / `2AAA`). Accesses up to `0x200F_BFFF` also occur, presumably a mirror reaching the preset and settings areas | code; the mirror inferred |
| M3 | `0x2010_0000`, `0x2020_0000` | the two SHARCs: a 32-bit word moved as four byte accesses to one address, register = offset ÷ 2 | code |
| M4 | `0xFF80_6000`–`0xFF80_7937` | L1 data, zero-filled at boot: DMA buffers for SPORT0 receive (`0xFF80_6010`), SPORT1 transmit (`0xFF80_6024`) and the **LCD frame** (`0xFF80_6038`, 6,400 bytes) | code |
| M5 | `0xFFA0_8000`–`0xFFA0_8211` | L1 instruction memory: the start-up code (the entry point) | code |
| M6 | PPI + DMA channel 0, timers 0 and 1 | **the LCD is driven directly**: the PPI streams the frame buffer in an endless DMA loop; timer 0 is the line pulse and timer 1 the frame pulse (every 80 lines) | code; the pulse roles inferred from their periods |
| M7 | Timer 2 (PWM, period 1,000) | set from the CONTRAST value | code; that it is the LCD bias is inferred |
| M8 | SPORT0 receive and transmit, SPORT1 transmit | 32-bit words, small 4-word DMA loops: the running link to the DSPs or converters | code; the role inferred |
| M9 | UART | MIDI; the receive state machine reads `UART_RBR` (`0xFFC0_0400`) | code |
| M10 | GPIO | pins 2, 6 and 7 inputs, the rest outputs | code |

## Sources

Chip list from [Malvineous' write-up and photo](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) of the main board; everything else from the 2.5 code
([sources.md](sources.md)).


# Behringer DEQ2496: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Distribution | SysEx files sent over MIDI; Behringer support supplies them on request (2.5 for V2, 1.4 for V1); the product page has none | reported |
| F2 | V2 flash layout | boot loader `0x00000`–`0x03FFF` (in no update file), application `0x04000`–`0x73FFF` (2.5 fills to `0x5AFFF`), presets `0x74000`–`0x7BFFF`, settings `0x7C000`–`0x7DFFF`, boot logo `0x7E000`–`0x7FFFF` (320 × 80, 1 bit per pixel, 3,200 bytes) | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code |
| F3 | V1 application | flash `0x02000`–`0x51FFF` in the 1.4 file | code |
| F4 | Update file | one `34` message per 256 bytes; the first and last are LCD text (block number `FF00`): "UPDATING FIRMWARE", "READY... PLEASE CYCLE POWER" | code |
| F5 | Layers, outermost first | 7/8 coding (seven data bytes, then a byte of their high bits, first byte's in bit 6); XOR with `TZ'04` (V2) or `TZ'02` (V1), whose key text shows through the zero padding of the LCD messages; then block number (16-bit), checksum, 256 data bytes; then a 16-bit LFSR XOR per 4 KB keyed by the 4 KB block number | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code (all 1,394 V2 checksums hold) |
| F6 | What reaches flash | the application is still XOR'd with a 56-byte ASCII key the boot loader removes when it loads it: `- ORIGINAL BEHRINGER CODE - COPYRIGHT 2004 - BGER/TZ - ` and a NUL on V2, **the same with 2002 on V1** | reported (V2); code (V1: only that key at that alignment leaves the image's zero runs) |
| F7 | V1 block checksum | not the V2 form, and not the V1.4 document's "over block number and data"; not identified | code |
| F8 | V2 application format | a length word (`0x56124`), a checksum word, then a standard **BF53x boot stream**: 1,214 blocks of 10-byte headers (address, count, flags), ending in a FINAL block exactly at the stated length. Its load addresses are the runtime map ([hardware.md](hardware.md)) | code |

## Boot sequence

The boot loader copies and decrypts the application, then runs it from `0xFFA0_8000` [reported; code]. The
application reads the front panel once at start and acts on the **exact** set of keys held [code, 2.5 `0xD164`]:

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | UTILITY | the boot loader's update mode (identifies as `DEQ2496V2 BOOTLOAD`) | reported |
| K2 | MEMORY | erases the settings (flash `0x7C000`–`0x7DFFF`); presets kept | code; reported |
| K3 | COMPARE + MEMORY | asks to clear all presets; yes rewrites the boot logo to Behringer's own, erases all presets, then the settings | code |
| K4 | GEQ + PEQ + DEQ | **factory test**: LCD contrast trimmer adjustment, LED check, every button and knob, then self-tests (MIDI I/O, DSP access, DSP memory, DSP DMA, the 44.1/88.2 and 48/96 kHz clocks, word clock), then the audio tests. A failed self-test stops there until the power is switched off | code |
| K5 | WIDTH + FBD + DYN | the **audio tests** alone: digital-zero noise floor, 1 kHz level and THD+N, analog mute on the aux output, relay bypass, main and RTA inputs at 96 kHz, both digital inputs, phantom power (with a test adapter). **After the last one it asks whether to clear all presets: A = no, B = yes** | code |
| K6 | PAGE | a **boot-logo editor**: a rectangular brush sized by the data wheels, moved by the eight module keys; A draws, B erases, PAGE as well fills or clears the picture; MEMORY **sends the logo out over MIDI as a ready-to-send `34` file**; hold COMPARE for Behringer's logo; hold MEMORY to save it and exit. The dump: 16 `34` messages (device byte `7F`, the V2 key, valid checksums) for flash block `0x7E000`, the logo first (80 rows of 40 bytes, high bit leftmost) and the text `*ORIGINAL BEHRINGER DEQ2496 STUFF*TZ'02*` after it | code; measured 15 Dec 2026 (editor opened, dump received and decoded) |
| K7 | METER | turns off the front-panel LED level meter until the next power-on | code; the effect inferred from the one flag it clears |

**Settings are saved by themselves** [code]: the panel task runs about every 16 ms and, roughly every 300 passes
(5–6 s, the count restarting at each key press), journals the live settings to flash if any module or the menu has
changed: the next free 512-byte slot of `0x7C000`–`0x7DFFF`, stamped `CC 54` at its end, a 4 KB half erased when
full (2.5 `0xBA1C`). Every edit-buffer request saves too; COMPARE and auto-EQ pause it. At power-on the newest
stamped slot is read back (2.5 `0xB848`). So settings changed over MIDI survive power-off without a preset
[code; measured 15 Dec 2026: settings intact after a power cycle].

**Power cycling in a signal chain** [measured, a steady 1 kHz tone through the unit]: switching off leaves a **3 ms
gap** (the signal falls by about 50 dB) while the relays change over to the hard bypass, which then passes the
signal 0.2 dB louder than the processed path; switching on leaves a **2.5 ms gap** as processing takes over again.
No click either way.

K4 and K5 drive test signals to every output: not something to run with the unit in a signal chain [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | send the update file with RECEIVE SYSEX on, from the boot loader (hold UTILITY at power-on) or from the running application, which also accepts `34` | reported; code |
| U2 | Per 4 KB | the application gathers 16 blocks, erases and writes the 4 KB, shows "UPDATING BLOCK n" and answers `35` with the block number and a status (0 ok, 1 missing block, 2 erase failed, 3 write failed) | code; documented (the status values) |
| U3 | Recovery | updates never touch the boot loader, so a failed update can be redone from it | reported |
| U4 | Custom firmware | feasible in principle: the format is fully known for V2, and owners already flash their own boot logos | inferred; reported |

## Open questions

- The V1 block checksum.
- The boot loader itself (not in any update file).


# DEQ2496: file and filesystem formats

What the DEQ2496 stores for the user, read from the 2.5 firmware. It has no removable media: the application, the
user presets, the settings and the boot logo all live in one program flash. The firmware image and the hidden
boot-logo editor are in [boot-and-firmware.md](boot-and-firmware.md); the settings map and the self-sent streams
are in [midi-undocumented.md](midi-undocumented.md). Below is the stored data.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | program flash (SST39SF040, 512 KB) | the application, the **user presets**, the **settings** and the **boot logo** | reported; code (the chip and its unlock) |

A mirror of the flash window reaches the preset and settings areas ([hardware.md](hardware.md), M2).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **settings / edit buffer** | fully mapped, so every setting reads back: `62` sends everything as NRPN, and the edit buffer's fields are decoded in [midi-undocumented.md](midi-undocumented.md) | code |
| C2 | a **user preset** | the stored form of a settings set; the on-flash byte layout is not separately decoded, but its content is the mapped settings of C1 | code; inferred |
| C3 | the **boot logo** | an editable bitmap reached through a hidden power-on editor ([boot-and-firmware.md](boot-and-firmware.md)) | code |

There is no filesystem: presets and settings sit at fixed areas of the one flash, and travel over SysEx as NRPN.


# Behringer DEQ2496: menu map

Every page of the front panel of a V2 unit on **firmware 2.5**, and what moves between them. The pages and key actions
come from the code, checked against the manual; about two thirds of the menu pages were also seen on a unit, by screen
dump. The map is complete for the menus, their questions and the power-on modes. Two things are not in the manual: a
third UTILITY page, `MODULE LOCK`, and holding METER to reach the contrast setting. Every menu page but the auto-EQ can
be opened over MIDI; the softkeys and wheels can't be worked that way.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route deq2496 STATE` prints a
route.

## Panel

A short press acts when the key is let go; a hold acts once, after about a second, and then letting go does nothing
[code]. In "Remote", "menu 4" is the menu-select message with that number; the complete ones are in Moves.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | UPPER | the upper data wheel, right of the screen: turn, press. What it does is written beside it | none; the value itself can be written ([midi-documented.md](midi-documented.md)) | documented; code |
| C2 | LARGE | the middle data wheel: turn, press. In a question on the screen a press means OK | as UPPER | documented; code |
| C3 | LOWER | the lower data wheel: turn, press, hold | as UPPER | documented; code |
| C4 | A | the upper softkey left of the screen; its label is on the screen. Short press and hold differ | none | documented; code |
| C5 | B | the lower softkey; as A | none | documented; code |
| C6 | PAGE | next page of the open menu, round and round | a second select of the same menu | documented; code; measured 15 Dec 2026 (remote) |
| C7 | GEQ | opens the graphic EQ. Hold: bypass that module on or off | menu 0 | documented; code; measured 15 Dec 2026 (remote) |
| C8 | PEQ | opens the parametric EQ. Hold: bypass | menu 1 | documented; code; measured 15 Dec 2026 (remote) |
| C9 | DEQ | opens the dynamic EQ. Hold: bypass | menu 2 | documented; code; measured 15 Dec 2026 (remote) |
| C10 | WIDTH | opens the stereo imager. Hold: bypass | menu 3 | documented; code; measured 15 Dec 2026 (remote) |
| C11 | DYN | opens the compressor/expander and the limiter. Hold: bypass | menu 4 | documented; code; measured 15 Dec 2026 (remote) |
| C12 | FBD | opens the feedback filters. Hold does nothing | menu 6 | documented; code; measured 15 Dec 2026 (remote) |
| C13 | I/O | opens the inputs and outputs. Hold does nothing | menu 5 | documented; code; measured 15 Dec 2026 (remote) |
| C14 | BYPASS | opens the bypass page; the press itself bypasses nothing. Hold: relay bypass of both sides, at once | menu 7 (the page only) | documented; code; measured 15 Dec 2026 (remote) |
| C15 | UTILITY | opens the setup pages. Hold: lock or unlock the panel | menu 8 (no lock) | documented; code; measured 15 Dec 2026 (remote) |
| C16 | RTA | opens the analyser, and from it the auto-EQ. Hold does nothing | menu 9 | documented; code; measured 15 Dec 2026 (remote) |
| C17 | COMPARE | swaps the edited and the stored settings (M70) | menu 10: acts at once; not tried | documented; code |
| C18 | MEMORY | opens the presets. Hold does nothing | menu 11 | documented; code; measured 15 Dec 2026 (remote) |
| C19 | METER | opens the level meters. **Hold: opens UTILITY page 1 with the cursor on CONTRAST**, a way back when the screen can't be read; not in the manual | menu 12 (no hold) | documented; code (the hold); measured 15 Dec 2026 (remote) |

## Overview

```mermaid
stateDiagram-v2
    off --> menu_geq: power on
    menu_geq --> menu_peq: PEQ
    menu_geq --> menu_deq: DEQ
    menu_geq --> menu_width: WIDTH
    menu_geq --> menu_dyn: DYN
    menu_dyn --> menu_limiter: LIMIT MENU
    menu_limiter --> menu_dyn: DYN MENU or PAGE
    menu_geq --> menu_fbd: FBD
    menu_geq --> menu_io: I/O
    menu_geq --> menu_bypass: BYPASS
    menu_geq --> menu_util: UTILITY
    menu_util --> entry_password: first use of MODULE LOCK
    menu_geq --> menu_rta: RTA
    menu_rta --> menu_aeq: AUTO EQ
    menu_aeq --> menu_rta: DONE
    menu_geq --> menu_memory: MEMORY
    menu_memory --> dialog: store, recall, unprotect
    dialog --> menu_memory: CANCEL or OK
    dialog --> entry_preset_name: OK to overwrite
    menu_memory --> entry_preset_name: STORE PRESET
    menu_geq --> menu_meter: METER
    menu_geq --> compare: COMPARE
    menu_geq --> panel_locked: hold UTILITY
    off --> clear_presets: COMPARE and MEMORY
    off --> logo_editor: PAGE
    off --> factory_test: GEQ, PEQ and DEQ
    off --> audio_tests: WIDTH, FBD and DYN
    factory_test --> audio_tests: all passed
    audio_tests --> clear_presets: DONE
```

The diagram starts every menu from GEQ to stay readable: any menu key works from any menu. The boot loader's update
mode is left out.

## States

`menu.geq` stands as home because the unit starts there after its settings are erased. **Otherwise it starts on the menu
last used** [code]. A menu opens on the page it last showed, not on page 1 [code; measured 17 Dec 2026]. The screen's top left corner shows the menu's name in a black box with its page tabs underneath, the
open one black with its number, the others grey. Most texts quoted are softkey and wheel labels. In stereo link A does
nothing on GEQ, PEQ, DEQ, DYN and FBD; in dual mono it picks the side shown [documented; code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `menu.geq` | `GEQ`, tab 1; 31 faders; `FREQ:`, `GAIN:`, `BW/OCT`; `RESET GEQ` | (home) | UPPER: band; LARGE: gain; LOWER: bandwidth, or after a press of LOWER a low or high shelf. **Press UPPER for `FULL`: LARGE then moves the whole curve** (not in the manual). B: band to 0; hold B: all to 0; `ACCEPT VALUES` on B means a new bandwidth or shelf can be **heard but isn't kept yet**: B or LARGE press keeps it, and leaving the page, by hand or by a remote select, drops it | documented; code; measured 15 Dec 2026 (the screen) |
| S2 | `menu.peq.curve` | `PEQ`, tab 1 of 2; the curve; `PEQ NO` and the filter's number on B | PEQ, PAGE to page | UPPER: frequency; LARGE: gain; LOWER: bandwidth or type. B or LARGE press: next filter; hold B: that filter flat | documented; code; measured 15 Dec 2026 (the screen) |
| S3 | `menu.peq.list` | `PEQ`, tab 2 of 2; a table of ten filters, `NO.` `MODE` `FREQ(Hz)` `BW(OCT)` `GAIN(dB)`; `VALUE:`; `RESET PEQ` | PEQ, PAGE to page | UPPER: column; LOWER: row; LARGE: value; LARGE press on `MODE`: PARAM or OFF. B: that filter's gain to 0; hold B: all PARAM filters. Filters used by FBD can't be changed here | documented; code; measured 15 Dec 2026 (the screen) |
| S4 | `menu.deq.threshold` | `DEQ`, tab 1 of 3; `M-GAIN:` `THRESHOLD:` `RATIO:` | DEQ, PAGE to page | the three, top to bottom, with UPPER, LARGE, LOWER (a press switches coarse and fine). B: which of the 3 filters; hold B: reset it | documented; code; measured 15 Dec 2026 (the screen) |
| S5 | `menu.deq.timing` | `DEQ`, tab 2 of 3; `ATTACK(ms):` `THRESHOLD:` `RELEASE(ms):` | DEQ, PAGE to page | as the labels; B as on page 1 | documented; code; measured 15 Dec 2026 (the screen) |
| S6 | `menu.deq.filter` | `DEQ`, tab 3 of 3; `MODE:` `FREQUENCY:` `BW(OCT.):`; the last only for a band-pass | DEQ, PAGE to page | as the labels; B as on page 1 | documented; code; measured 17 Dec 2026 (the screen) |
| S7 | `menu.width.image` | `WIDTH`, tab 1 of 2; the fan diagram; `ASYMMETRY:` `STEREOWIDTH:` `ROTATION:` | WIDTH, PAGE to page | as the labels. `RESET WIDTH`: **hold** B; a short press does nothing | documented; code; measured 15 Dec 2026 (the screen) |
| S8 | `menu.width.shuffle` | `WIDTH`, tab 2 of 2; `BASS TRIM:` `FREQUENCY:` `SHUFFLE:` | WIDTH, PAGE to page | as the labels; B as on page 1 | documented; code; measured 15 Dec 2026 (the screen) |
| S9 | `menu.dyn.curve` | `DYN`, tab 1 of 2; `GAIN:` `THRESHOLD:` `RATIO:`; `EXPA.` `COMP.` | DYN, PAGE to page | as the labels; B: expander or compressor; hold B: reset | documented; code; measured 15 Dec 2026 (the screen) |
| S10 | `menu.dyn.timing` | `DYN`, tab 2 of 2; `ATTACK[ms]:` `KNEE[ΔdB]:` `RELEASE[ms]:`; `LIMIT MENU` | DYN, PAGE to page | as the labels (knee: compressor only); hold B: reset | documented; code; measured 15 Dec 2026 (the screen) |
| S11 | `menu.limiter` | `DYN`, one wide tab reading `LIMIT`; `HOLD[ms]:` `THRESHOLD:` `RELEASE[ms]:`; `DYN MENU` | DYN, PAGE to page, B | the peak limiter: as the labels, threshold 0 to −24 dB; hold B: reset. The unit counts it as page 3 of DYN | documented; code; measured 17 Dec 2026 (the screen) |
| S12 | `menu.fbd.curve` | `FBD`, tab 1 of 3; the curve; `FBD NO` and a number on B | FBD, PAGE to page | one feedback filter: as `menu.peq.curve`. Opens only if a filter is set to AUTO or SNGL | documented; code |
| S13 | `menu.fbd.list` | `FBD`, tab 2 of 3; the same ten filters as PEQ page 2; `RESET FBD`, or `LOCK` / `UNLOCK` on a SNGL filter | FBD, PAGE to page | UPPER: column; LOWER: row; LARGE: value; on `MODE`: AUTO, SNGL or OFF. B: reset an AUTO filter, lock or unlock a SNGL one; hold B: reset all feedback filters | documented; code; measured 15 Dec 2026 (the screen) |
| S14 | `menu.fbd.detection` | `FBD`, tab 3 of 3; the table; `SENS:` `THRESHOLD:` `MAX. DEPTH:`; `LEARN MODE`, `RUN` `STOP` | FBD, PAGE to page | as the labels. A: start or stop learning (H9); B: let the filters hunt, or stop them; hold B: reset the AUTO filters (by the code, the unlocked SNGL ones too) | documented; code; measured 15 Dec 2026 (the screen) |
| S15 | `menu.io.input` | `I/O`, tab 1 of 4; `SELECT INPUT` under a signal diagram; `SAMPLERATE:` `CLOCK:` `NOISE-GAIN:` | I/O, PAGE to page | LARGE: main, pink noise, digital XLR or optical; UPPER: internal clock; LOWER: noise level. A changed input or clock waits for B (`ACCEPT SOURCE`, `ACCEPT S.RATE`), or a press of LARGE or UPPER; leaving the page drops it | documented; code; measured 15 Dec 2026 (the screen) |
| S16 | `menu.io.aux-digital-out` | `I/O`, tab 2 of 4; `SELECT AUX/DIG. OUT`; `DITHER`; `S/PDIF` `AES3`; `NOISE SHAPER` | I/O, PAGE to page | LARGE: where in the chain the aux and digital outputs take their signal; UPPER: dither; A: format; B: noise shaper | documented; code; measured 15 Dec 2026 (the screen) |
| S17 | `menu.io.rta-input` | `I/O`, tab 3 of 4; `SELECT RTA INPUT` | I/O, PAGE to page | LARGE: what the analyser listens to; A: left, right or both, or on the RTA/MIC input line or mic. B: **+15 V phantom power**, mic only | documented; code; measured 17 Dec 2026 (the screen) |
| S18 | `menu.io.delay` | `I/O`, tab 4 of 4; `DIGITAL DELAY`; `DELAY LEFT:` `DELAY RIGHT:` | I/O, PAGE to page | LARGE: delay; UPPER: ms, feet or metres; LOWER: air temperature (feet and metres only). A: side (hold: both), whatever the channel mode; B: main or aux outputs; hold B: delays to 0 | documented; code; measured 17 Dec 2026 (the screen) |
| S19 | `menu.bypass` | `BYP`, tab 1; the chain `GEQ` `PEQ` `DEQ` `DYN` `WIDTH` `LIMIT`, a bypassed one crossed out; `BYPASS ALL` twice | BYPASS | LARGE or LOWER: module; B or LARGE press: bypass it; hold B: clear all six. Press UPPER or LOWER: relay bypass (in dual mono, left and right) | documented; code; measured 15 Dec 2026 (the screen) |
| S20 | `menu.util.general` | `UTIL`, tab 1 of 3; `GENERAL SETUP` and the firmware version | UTILITY, PAGE to page | UPPER or LOWER: row; LARGE: value. Contrast, channel mode (needs B, `ACCEPT MODE`; dropped on leaving), GEQ mode, EQ gain offset, RTA noise correction, message boxes, RTA/MIC input and its levels | documented; code; measured 15 Dec 2026 (seen on the unit) |
| S21 | `menu.util.midi` | `UTIL`, tab 2 of 3; `MIDI SETUP`; `DUMP EDIT`, `DUMP ALL` | UTILITY, PAGE to page | UPPER or LOWER: row; LARGE: value. MIDI on, channel, send and receive switches, CC mode. A: send the edit buffer; B: send all presets. With MIDI off the other rows are hidden | documented; code; measured 15 Dec 2026 (the screen) |
| S22 | `menu.util.module-lock` | `UTIL`, tab 3 of 3; `MODULE LOCK` | UTILITY, PAGE to page | **not in the manual.** Any wheel: one of GEQ, PEQ, DEQ, DYN, WIDTH, FBD, I/O; B or LARGE press: lock or unlock it; A: all of them. Asks for a password first (M66) | code; measured 17 Dec 2026 (the screen) |
| S23 | `entry.password` | the character screen of `entry.preset-name` with `PASSWORD:`; `ENTER NEW PASSWORD` if nothing is locked, else `ENTER PASSWORD` | UTILITY, PAGE to page, A | 16 characters, entered as a preset name | code |
| S24 | `menu.rta.main` | `RTA`, tab 1 of 3; the graph; `MAX:` `LEVEL:` or `PEAKH:` `RANGE:`; `AUTO EQ` | RTA, PAGE to page | UPPER: top of the scale (press: automatic); LARGE: band to read; LOWER: range. A: source; hold A: left, right or both. Hold B: clear the peaks | documented; code; measured 15 Dec 2026 (the screen) |
| S25 | `menu.rta.rate-peak` | `RTA`, tab 2 of 3; `RATE:` on A, `PEAK:` on B | RTA, PAGE to page | A: how fast it moves; B: peak hold time; the wheels as on page 1 | documented; code; measured 17 Dec 2026 (the screen) |
| S26 | `menu.rta.full-screen` | the graph alone, edge to edge: no menu name, no tab, no softkey labels | RTA, PAGE to page | A, B, UPPER and LOWER work as on page 2, unlabelled; LARGE does nothing | documented; code; measured 15 Dec 2026 (the screen) |
| S27 | `menu.aeq.target` | box `AEQ`, tab 1, otherwise like GEQ; for a moment `EDIT TARGET CURVE AND PRESS 'PAGE'` | RTA, PAGE to page, B | the curve the auto-EQ aims at: UPPER: band; LARGE: gain; LARGE press: leave the band out; B: reset | documented; code |
| S28 | `menu.aeq.measure` | box `AEQ`, tab 2; `START/STOP AUTOEQ` on A, `ROOM CORR.` on B; `MAX:` `NOISE-GAIN:` and the speed | RTA, PAGE to page, B, PAGE | as the labels; A starts and stops (H8) | documented; code |
| S29 | `menu.aeq.limits` | box `AEQ`, tab 3; START/STOP on A, `DONE` on B; `ΔMAX:` `NOISE-GAIN:` `MAX. SPAN:` | RTA, PAGE to page, B, PAGE x2 | as the labels; **B keeps the result** | documented; code |
| S30 | `menu.memory.presets` | `MEM`, tab 1 of 2; `NO.` `TITLE`; `STORE PRESET`, `RECALL PRESET`, `PROTEC ON/OFF`. Preset 0 is `INITIAL DATA`, `READONLY` | MEMORY, PAGE to page | LARGE: preset 0–64; UPPER or LOWER press: one up or down; hold LOWER: protect it | documented; code; measured 15 Dec 2026 (the screen) |
| S31 | `menu.memory.modules` | `MEM`, tab 2 of 2; `MODULE ONLY` up the side; `STORE MODULE`, `RECALL MODULE` | MEMORY, PAGE to page | LARGE: preset; LOWER: GEQ, PEQ, DEQ, WIDTH, DYN or I/O, already the one you came from; UPPER, for GEQ: recall replaces (`COPY`), adds to or subtracts from the present curve | documented; code; measured 15 Dec 2026 (the screen) |
| S32 | `entry.preset-name` | the title under a cursor, rows of characters, `OVR` or `INS`; `CANCEL` on A, `OK` on B | MEMORY, PAGE to page, A | 16 characters. UPPER: row; LARGE: character, press to enter it; LOWER: position, press to delete, hold to erase all; PAGE: overwrite or insert | documented; code |
| S33 | `menu.meter.level` | `METER`, tab 1 of 3; `PEAK/RMS METER`; two bars, −80 to 0 | METER, PAGE to page | A: input, output or digital output; B: clear the peaks | documented; code; measured 15 Dec 2026 (the screen) |
| S34 | `menu.meter.spl` | `METER`, tab 2 of 3; `SPL-METER (SOURCE: RTA/MIC IN)`; one bar, 40 to 120 | METER, PAGE to page | A: weighting A, C or off; B: clear the peak | documented; code; measured 15 Dec 2026 (the screen) |
| S35 | `menu.meter.vu` | `METER`, tab 3 of 3; two VU needles | METER, PAGE to page | A: input, output or digital output | documented; code; measured 17 Dec 2026 (the screen) |
| S36 | `dialog.recall-preset` | `RECALL ALL DATA?`; A is `CANCEL`, B is `OK`, here and in the four below | MEMORY, PAGE to page, B | nothing | documented; code |
| S37 | `dialog.overwrite-preset` | `OVERWRITE PRESET?` | MEMORY, PAGE to page, A | nothing | documented; code |
| S38 | `dialog.unprotect-preset` | `UNLOCK PRESET?` | MEMORY, PAGE to page, hold LOWER | nothing | code |
| S39 | `dialog.store-module` | `STORE MODULE DATA?` | MEMORY, PAGE to page, A | nothing | code |
| S40 | `dialog.recall-module` | `RECALL MODULE DATA?`, or `RECALL LEFT MODULE AND COPY TO RIGHT CHANNEL?` from a dual-mono preset into stereo link | MEMORY, PAGE to page, B | nothing | code |
| S41 | `compare` | the page it was pressed on, with the other settings in it; for a moment `COMPARE ON (MODULE)` or `(ALL)`. Every other key and wheel answers `COMPARE ACTIVE!` | COMPARE | nothing | documented; code |
| S42 | `panel-locked` | the page it was locked on; `PANEL LOCKED!`, then `PANEL LOCK ACTIVE!` at every key and wheel | hold UTILITY | nothing | documented; code |
| S43 | `firmware-update` | the boot loader's update screen; identifies itself over MIDI as `DEQ2496V2 BOOTLOAD` | power-on: UTILITY | waits for an update file | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)) |
| S44 | `logo-editor` | a picture with a blinking brush, no text | power-on: PAGE | UPPER, LARGE: brush width; LOWER: its height (LARGE changes both); the module keys move it; hold A to draw, B to erase, PAGE as well to fill or clear all; hold COMPARE: Behringer's logo ([K6](boot-and-firmware.md)) | code; measured 15 Dec 2026 (opened) |
| S45 | `factory-test` | `ADJUST VR1`, then `CHECK THE LEDS`, `CHECK ALL BUTTONS/KNOBS`, the wheels and the self-tests | power-on: GEQ+PEQ+DEQ | nothing. B goes on from the first two and the last; the button test wants every key, the wheel test every wheel turned fully both ways ([K4](boot-and-firmware.md)) | code |
| S46 | `audio-tests` | nine numbered tests; `PREV` on A, `NEXT` on B, `DONE` at the ninth | power-on: WIDTH+FBD+DYN | nothing ([K5](boot-and-firmware.md)) | code |
| S47 | `clear-presets` | `CLEAR ALL PRESETS, ARE YOU SURE?` | power-on: COMPARE+MEMORY | nothing | code |

## Moves

A menu key opens the page last used in that menu. The unit has no EXIT key: any menu key leaves any menu page. "Remote"
gives whole messages for a unit in stereo link; in dual mono the byte after the module number is `00` instead of `01`.
`remote: set page` rows have no key of their own; "When" says how to do it by hand. They change the screen only while
that menu is open, otherwise they choose the page it will open on [code].

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `menu.*` | the menu and page open at the last automatic save (a few seconds after a change); RTA if that was auto-EQ; GEQ if the settings were erased. MEMORY seems always to open at page 1 | none | code |
| M2 | `menu.*` | GEQ | `menu.geq` | one page only: a second press does nothing | `F0 00 20 32 7F 12 22 7F 01 00 01 00 F7` | documented; code; measured 15 Dec 2026 |
| M3 | `menu.*` | PEQ | `menu.peq.*` | page 1 gives way to page 2 if no filter is PARAM, with `NO PEQ IS SET TO PARAM!` | `F0 00 20 32 7F 12 22 7F 01 00 01 01 F7` | documented; code; measured 15 Dec 2026 |
| M4 | `menu.*` | DEQ | `menu.deq.*` |  | `F0 00 20 32 7F 12 22 7F 01 00 01 02 F7` | documented; code; measured 15 Dec 2026 |
| M5 | `menu.*` | WIDTH | `menu.width.*` | in dual mono it opens with `NOT ACTIVE IN DUAL MONO MODE!` | `F0 00 20 32 7F 12 22 7F 01 00 01 03 F7` | documented; code; measured 15 Dec 2026 |
| M6 | `menu.*` | DYN | `menu.dyn.*` | the limiter if that was the last DYN page | `F0 00 20 32 7F 12 22 7F 01 00 01 04 F7` | documented; code; measured 15 Dec 2026 |
| M7 | `menu.*` | FBD | `menu.fbd.*` | page 1 gives way to page 2 if no filter is AUTO or SNGL, with `NO PEQ IS SET TO FBD-MODE!` | `F0 00 20 32 7F 12 22 7F 01 00 01 06 F7` | documented; code; measured 15 Dec 2026 |
| M8 | `menu.*` | I/O | `menu.io.*` |  | `F0 00 20 32 7F 12 22 7F 01 00 01 05 F7` | documented; code; measured 15 Dec 2026 |
| M9 | `menu.*` | BYPASS | `menu.bypass` | one page only | `F0 00 20 32 7F 12 22 7F 01 00 01 07 F7` | documented; code; measured 15 Dec 2026 |
| M10 | `menu.*` | UTILITY | `menu.util.*` | page 3 if it was left at the password screen | `F0 00 20 32 7F 12 22 7F 01 00 01 08 F7` | documented; code; measured 15 Dec 2026 |
| M11 | `menu.*` | RTA | `menu.rta.*` |  | `F0 00 20 32 7F 12 22 7F 01 00 01 09 F7` | documented; code; measured 15 Dec 2026 |
| M12 | `menu.*` | MEMORY | `menu.memory.*` | page 1 after a name was being entered | `F0 00 20 32 7F 12 22 7F 01 00 01 0B F7` | documented; code; measured 15 Dec 2026 |
| M13 | `menu.*` | METER | `menu.meter.*` |  | `F0 00 20 32 7F 12 22 7F 01 00 01 0C F7` | documented; code; measured 15 Dec 2026 |
| M14 | `menu.peq.*`, `menu.deq.*`, `menu.width.*`, `menu.dyn.*`, `menu.fbd.*`, `menu.io.*`, `menu.util.*`, `menu.rta.*`, `menu.memory.*`, `menu.meter.*` | PAGE | next, wraps | the menu's own key does the same. PEQ and FBD skip page 1 as in M3 and M7 | a second select of the open menu (M3–M13) | documented; code; measured 15 Dec 2026 (remote) |
| M15 | `menu.dyn.timing` | B | `menu.limiter` | `LIMIT MENU` | none; or M32 | documented; code |
| M16 | `menu.limiter` | B | `menu.dyn.curve` | `DYN MENU`. PAGE and DYN do the same | none; or M30 | documented; code |
| M17 | `menu.rta.main` | B | `menu.aeq.target` | `AUTO EQ`. Takes a copy of the GEQ first | none; menu 13 opens the page **without that copy** (N9) | documented; code |
| M18 | `menu.aeq.target` | PAGE | `menu.aeq.measure` | **pink noise replaces the programme at once**, before A is pressed, and the analyser listens to the RTA/MIC input (H8) | none | documented; code |
| M19 | `menu.aeq.measure` | PAGE | `menu.aeq.limits` |  | none | documented; code |
| M20 | `menu.aeq.limits` | PAGE | `menu.aeq.measure` | the target page comes back only by leaving and starting again | none | documented; code |
| M21 | `menu.aeq.measure`, `menu.aeq.limits` | A | same | starts or stops the measurement (H8) | none | documented; code |
| M22 | `menu.aeq.limits` | B | `menu.rta.*` | `DONE`: the new GEQ curve stays. Leaving by any menu key puts the old GEQ back; hold METER does not (H17) | none | documented; code |
| M23 | `menu.peq.*` | remote: set page 1 | `menu.peq.curve` | by hand: PAGE until tab 1 is black; needs a filter in PARAM | `F0 00 20 32 7F 12 22 01 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M24 | `menu.peq.*` | remote: set page 2 | `menu.peq.list` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 01 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M25 | `menu.deq.*` | remote: set page 1 | `menu.deq.threshold` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 02 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M26 | `menu.deq.*` | remote: set page 2 | `menu.deq.timing` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 02 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M27 | `menu.deq.*` | remote: set page 3 | `menu.deq.filter` | by hand: PAGE until tab 3 is black | `F0 00 20 32 7F 12 22 02 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M28 | `menu.width.*` | remote: set page 1 | `menu.width.image` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 03 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M29 | `menu.width.*` | remote: set page 2 | `menu.width.shuffle` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 03 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M30 | `menu.dyn.*`, `menu.limiter` | remote: set page 1 | `menu.dyn.curve` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 04 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M31 | `menu.dyn.*`, `menu.limiter` | remote: set page 2 | `menu.dyn.timing` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 04 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M32 | `menu.dyn.*`, `menu.limiter` | remote: set page 3 | `menu.limiter` | by hand: PAGE to tab 2, B | `F0 00 20 32 7F 12 22 04 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M33 | `menu.fbd.*` | remote: set page 1 | `menu.fbd.curve` | by hand: PAGE until tab 1 is black. Needs a filter in AUTO or SNGL; without one, `NO PEQ IS SET TO FBD-MODE!` shows and page 2 opens | `F0 00 20 32 7F 12 22 06 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 (without one) |
| M34 | `menu.fbd.*` | remote: set page 2 | `menu.fbd.list` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 06 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M35 | `menu.fbd.*` | remote: set page 3 | `menu.fbd.detection` | by hand: PAGE until tab 3 is black | `F0 00 20 32 7F 12 22 06 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M36 | `menu.io.*` | remote: set page 1 | `menu.io.input` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 05 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M37 | `menu.io.*` | remote: set page 2 | `menu.io.aux-digital-out` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 05 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M38 | `menu.io.*` | remote: set page 3 | `menu.io.rta-input` | by hand: PAGE until tab 3 is black | `F0 00 20 32 7F 12 22 05 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M39 | `menu.io.*` | remote: set page 4 | `menu.io.delay` | by hand: PAGE until tab 4 is black | `F0 00 20 32 7F 12 22 05 01 00 01 04 F7` | documented (the value); code; measured 17 Dec 2026 |
| M40 | `menu.util.*` | remote: set page 1 | `menu.util.general` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 08 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M41 | `menu.util.*` | remote: set page 2 | `menu.util.midi` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 08 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M42 | `menu.util.*` | remote: set page 3 | `menu.util.module-lock` | by hand: PAGE until tab 3 is black | `F0 00 20 32 7F 12 22 08 01 00 01 03 F7` | code; measured 17 Dec 2026 |
| M43 | `menu.rta.*` | remote: set page 1 | `menu.rta.main` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 09 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M44 | `menu.rta.*` | remote: set page 2 | `menu.rta.rate-peak` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 09 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M45 | `menu.rta.*` | remote: set page 3 | `menu.rta.full-screen` | by hand: PAGE until the tabs are gone | `F0 00 20 32 7F 12 22 09 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M46 | `menu.memory.*` | remote: set page 1 | `menu.memory.presets` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 0B 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M47 | `menu.memory.*` | remote: set page 2 | `menu.memory.modules` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 0B 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M48 | `menu.meter.*` | remote: set page 1 | `menu.meter.level` | by hand: PAGE until tab 1 is black | `F0 00 20 32 7F 12 22 0C 01 00 01 01 F7` | documented (the value); code; measured 17 Dec 2026 |
| M49 | `menu.meter.*` | remote: set page 2 | `menu.meter.spl` | by hand: PAGE until tab 2 is black | `F0 00 20 32 7F 12 22 0C 01 00 01 02 F7` | documented (the value); code; measured 17 Dec 2026 |
| M50 | `menu.meter.*` | remote: set page 3 | `menu.meter.vu` | by hand: PAGE until tab 3 is black | `F0 00 20 32 7F 12 22 0C 01 00 01 03 F7` | documented (the value); code; measured 17 Dec 2026 |
| M51 | `menu.memory.presets` | A | `dialog.overwrite-preset` | the preset is in use. Preset 0 and protected ones refuse: `SORRY, PRESET PROTECTED!` | none | documented; code |
| M52 | `menu.memory.presets` | A | `entry.preset-name` | the preset is empty | none | documented; code |
| M53 | `dialog.overwrite-preset` | B | `entry.preset-name` | nothing is written yet | none | documented; code |
| M54 | `entry.preset-name` | B | `menu.memory.presets` | **writes the preset** | none | code; documented, but the manual names the keys both ways round (Q3) |
| M55 | `entry.preset-name` | A | `menu.memory.presets` | nothing is written | none | code; documented, as above |
| M56 | `menu.memory.presets` | B | `dialog.recall-preset` | or LARGE press. An empty one refuses: `SORRY, PRESET EMPTY!` | none; a program change recalls without asking | documented; code |
| M57 | `dialog.recall-preset` | B | `menu.memory.presets` | **replaces the live settings**; locked modules keep theirs | none | code; documented, as above |
| M58 | `menu.memory.presets` | hold LOWER | `dialog.unprotect-preset` | only if it is protected; protecting doesn't ask | none | documented; code |
| M59 | `dialog.unprotect-preset` | B | `menu.memory.presets` |  | none | code |
| M60 | `menu.memory.modules` | A | `dialog.store-module` | needs a preset in use and not protected; refused for a stereo preset in dual mono | none | documented; code |
| M61 | `dialog.store-module` | B | `menu.memory.modules` | **writes that module into the preset** | none | code |
| M62 | `menu.memory.modules` | B | `dialog.recall-module` | or LARGE press | none | documented; code |
| M63 | `dialog.recall-module` | B | `menu.*` | **replaces the live module** and jumps to that module's menu | none | code |
| M64 | `dialog.recall-preset`, `dialog.overwrite-preset`, `dialog.unprotect-preset` | A | `menu.memory.presets` | cancel. **Nothing but A, B and LARGE press works in a question** | none | documented (the overwrite question); code |
| M65 | `dialog.store-module`, `dialog.recall-module` | A | `menu.memory.modules` | cancel | none | code |
| M66 | `menu.util.module-lock` | A | `entry.password` | the first use after opening UTILITY, also by B or LARGE press. The key that brought you here is carried out when the password is accepted (H18) | none | code |
| M67 | `entry.password` | B | `menu.util.module-lock` | with nothing locked, **what you type becomes the password**, stored at once; otherwise it must match, or `WRONG PASSWORD! PLEASE TRY AGAIN` | none | code |
| M68 | `entry.password` | A | `menu.util.module-lock` | cancel | none | code |
| M69 | `entry.*` | GEQ | `menu.geq` | any other menu key opens its menu in the same way; what was typed is dropped. MEMORY in the name screen and UTILITY in the password screen act as PAGE: `OVR` or `INS` | `F0 00 20 32 7F 12 22 7F 01 00 01 00 F7` | code |
| M70 | `menu.geq`, `menu.peq.*`, `menu.deq.*`, `menu.width.*`, `menu.dyn.*`, `menu.limiter`, `menu.fbd.*`, `menu.io.*`, `menu.bypass`, `menu.util.*`, `menu.memory.*` | COMPARE | `compare` | this module only on GEQ, PEQ, DEQ, WIDTH, DYN, I/O and MEMORY page 2; the whole preset elsewhere. Refused by an empty preset or one of the other channel mode. Does nothing in RTA, METER or auto-EQ | menu 10: acts at once; not tried | documented; code |
| M71 | `compare` | COMPARE | back |  | as above | documented; code |
| M72 | `menu.*` | hold UTILITY | `panel-locked` | about 1 s | none | documented; code |
| M73 | `panel-locked` | hold UTILITY | back | `PANEL UNLOCKED!` | none | documented; code |
| M74 | `menu.*` | hold METER | `menu.util.general` | about 1 s; the cursor is on CONTRAST. Not from auto-EQ (H17) | none; or M40 | code |
| M75 | `menu.*` | hold GEQ (or PEQ, DEQ, WIDTH, DYN) | same | bypasses that module or brings it back; the page stays | module 7, see [midi-documented.md](midi-documented.md) | documented; code |
| M76 | `menu.*` | hold BYPASS | same | relay bypass of both sides, on or off | module 7, see [midi-documented.md](midi-documented.md) | documented; code |
| M77 | `off` | power-on: UTILITY | `firmware-update` |  | none | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)) |
| M78 | `off` | power-on: MEMORY | `menu.geq` | **erases the settings**, then starts | none | code; reported |
| M79 | `off` | power-on: COMPARE+MEMORY | `clear-presets` |  | none | code |
| M80 | `clear-presets` | A | `menu.*` | starts as usual; nothing erased | none | code |
| M81 | `clear-presets` | B | `menu.geq` | **erases all 64 presets and the settings**, then starts | none | code |
| M82 | `off` | power-on: PAGE | `logo-editor` |  | none | code; measured 15 Dec 2026 |
| M83 | `logo-editor` | hold MEMORY | `menu.*` | **saves the picture as the boot logo**, sends it over MIDI, then starts. Only this and switching off leave the editor | none | code |
| M84 | `logo-editor` | MEMORY | same | sends the picture over MIDI as an update file | none | code; measured 15 Dec 2026 |
| M85 | `off` | power-on: GEQ+PEQ+DEQ | `factory-test` | exactly these keys, as for every combination | none | code |
| M86 | `factory-test` | B | `audio-tests` | after every test has passed | none | code |
| M87 | `off` | power-on: WIDTH+FBD+DYN | `audio-tests` |  | none | code |
| M88 | `audio-tests` | B x9 | `clear-presets` | `DONE` at the ninth **leads straight to the question that erases everything**; answer A | none | code |
| M89 | `off` | power-on: METER | `menu.*` | a normal start with the front LED meter off until the next one | none | code; inferred (the effect) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set one band of the graphic EQ | `menu.geq` | UPPER to the band, LARGE for the gain. For a bandwidth or shelf: LOWER, then B at `ACCEPT VALUES` **before leaving the page** | documented; code |
| T2 | Flatten an EQ | `menu.geq`, or `menu.peq.list` | hold B about 1 s | documented; code |
| T3 | Add a parametric filter | `menu.peq.list` | LOWER to a row that is OFF, LARGE press on `MODE` for PARAM; then set it here or on `menu.peq.curve` | documented; code |
| T4 | Set the output ceiling | `menu.limiter` | LARGE: threshold | documented; code |
| T5 | Bypass one module | `menu.bypass` | LARGE to the module, B; or hold the module's own key. The limiter can be bypassed only here, and even then it still limits at 0 dB | documented; code |
| T6 | Bypass the whole unit | any page | hold BYPASS; again to come back | documented; code |
| T7 | Edit left and right apart | `menu.util.general` | CHANNEL MODE to dual mono, B (`ACCEPT MODE`); then A picks left or right on the GEQ, PEQ, DEQ, DYN and FBD pages (hold A on GEQ: both) | documented; code |
| T8 | Go back to one setting for both sides | `menu.util.general` | CHANNEL MODE: copy left or copy right, B. **The other side's settings are replaced** | documented; code |
| T9 | Choose the input and clock | `menu.io.input` | LARGE to the input, B; UPPER to the clock, B; without B the choice is dropped when you leave | documented; code |
| T10 | Store everything | `menu.memory.presets` | LARGE to a preset, A, B if it asks `OVERWRITE PRESET?`, type the name, B | documented; code |
| T11 | Recall one module from a preset | `menu.memory.modules` | LARGE: preset; LOWER: module; B, then B | documented; code |
| T12 | Correct a room automatically | `menu.aeq.target` | measurement mic on the RTA/MIC input; draw the target, PAGE, set the noise level, A; when it settles PAGE to the third page, B | documented; code |
| T13 | Let a script work the unit | `menu.util.midi` | MIDI on, RECEIVE SYSTEM EXCLUSIVE on; SEND SYSTEM EXCLUSIVE on as well to hear panel moves. By hand only | code; measured 15 Dec 2026 |
| T14 | Back up all presets | `menu.util.midi` | B (`DUMP ALL`) sends them one after another | documented; code |
| T15 | Read the screen again after the contrast was lost | any page | hold METER, turn LARGE | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M78 | MEMORY held at power-on erases the settings: the live sound, UTILITY, MIDI. Presets are kept | code; reported |
| H2 | M81 | erases all 64 presets and the settings, and puts Behringer's boot logo back | code |
| H3 | `factory-test` | any failed test stops it **for good: switch off**. It also drives test signals to every output; nothing should be connected | code; inferred (the advice) |
| H4 | `audio-tests` | test signals on every output. B steps through them, and after the ninth the same key answers **yes** to erasing all presets | code |
| H5 | M83 | overwrites the boot logo | code |
| H6 | M54, M61 | write to a preset, replacing what was there | documented; code |
| H7 | M57, M63 | replace the live settings, which are then saved over the old ones within seconds. Store first what you want to keep | documented; code |
| H8 | M18 | opening auto-EQ page 2 **puts pink noise through the outputs in place of the programme**, at the NOISE-GAIN level; A then rewrites the GEQ step by step, and pressing A again stops that but not the noise. A menu key, or a remote menu select, ends the noise and puts the old GEQ back; DONE ends it and keeps the new curve | documented (the noise while measuring); code |
| H9 | LEARN MODE, A on FBD page 3 | sends pulses and raises the gain until the room feeds back | documented; code |
| H10 | BYPASS held, or the upper and lower wheels pressed on the bypass page | the relays join input to output at once, and nothing limits the level. By the code the relays may stay put with pink noise or a digital input selected. On a unit the direct path was 0.2 dB louder than the processed one | documented; code; measured 15 Dec 2026 (the level, at power-off) |
| H11 | COMPARE, at the panel or as menu 10 | changes the sound at once, and the panel then refuses every other key. Press it again **on the same page**: if a remote menu select has moved the screen, switching off acts on the new page's module instead, and on RTA, METER or auto-EQ it does nothing at all, so the panel is stuck until another menu select | code |
| H12 | Input select over MIDI | acts at once: the panel's ACCEPT step isn't there. Pink noise is one of the inputs | code; measured 15 Dec 2026 |
| H13 | Channel mode over MIDI (module 11, offset 1) | copies one side's settings over the other at once, without ACCEPT | code; not tried |
| H14 | Phantom power on the third I/O page | puts +15 V on the RTA/MIC input | documented; code |
| H15 | The module lock | a locked module refuses the panel, page and value messages and preset recall (not its bypass by holding its key, nor a write to the edit buffer), and the password is kept through power-off. Without it, erasing the settings (H1) should clear it | code; inferred (the way out) |
| H16 | SysEx command 34 | **never send it.** It writes flash, and the running unit accepts it as readily as the boot loader does | code |
| H17 | Holding METER in auto-EQ | leaves auto-EQ **without ending it**: the noise stays on as the input, the old GEQ isn't put back and automatic saving stays off. Go back with a menu key first. From the GEQ page it also keeps an unaccepted bandwidth | code |
| H18 | Setting the module password with A | with nothing locked, A asks for a new password and then **locks all seven modules** in the same stroke; B or LARGE press locks only the selected one. The password is stored at once | code |
| H19 | A remote page message while a question is open | see N8: A and B then store or recall | code |

## Remote navigation

**Yes, to every menu page, the limiter included, but not to the auto-EQ, the questions or the typing screens.** It needs
MIDI and RECEIVE SYSTEM EXCLUSIVE on, which can only be set by hand.

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Message form**: `F0 00 20 32 <device> 12 22 <module> <mode> 00 01 <value> F7`. Device `7F` is every unit. **The mode byte must be the unit's own: `01` in stereo link, as in all the messages on this page, `00` in dual mono.** With the wrong one the message is ignored without a word | documented (the form); code; measured 15 Dec 2026 |
| N2 | **Stereo link or dual mono**: ask for the edit buffer, `F0 00 20 32 7F 12 60 00 F7`; byte 359 of the answer, counting `F0` as 0, is 1 in stereo link. The request also makes the unit save its settings | measured 15 Dec 2026; code (the save) |
| N3 | **Go to a page in two messages**: select the menu (M2–M13), then set its page (M23–M50). Selecting a menu that is already open turns a page, and the second message puts that right | code; measured 17 Dec 2026 (every page in M23–M50 but FBD page 1, which needs a filter set) |
| N4 | **Where am I**: `F0 00 20 32 7F 12 76 F7` returns the screen as a picture, 320 × 80. The black box top left names the menu, and the tab with a number in it is the page. No box at all is RTA page 3, the name or password screen (`OVR` or `INS` top left), or the logo editor, which doesn't listen. The edit buffer holds the page last used in PEQ, DEQ, WIDTH, DYN, I/O and FBD, but not which menu is open | measured 15 Dec 2026; code (the last) |
| N5 | **Wait about 2 s before reading**, 4 s after a long message: a message box covers the page for about 1.6 s, or 3.2 s with two lines. SHOW MESSAGEBOX in UTILITY turns the boxes off (remotely: module 8, offset 2), but not the questions | code; measured 15 Dec 2026 (a box in a screen dump) |
| N6 | **Hearing the panel**: with SEND SYSTEM EXCLUSIVE on, a key that opens a menu or turns a page sends the same message a script would | code; measured 15 Dec 2026 |
| N7 | **Nothing presses A, B or a wheel.** So no remote route to the questions, the name and password screens or the auto-EQ run. The MIDI setup page opens (M41), but its switches need hands; only the channel can be set, by command 24 ([midi-documented.md](midi-documented.md)). Values are written straight to their module instead ([midi-documented.md](midi-documented.md)). A preset is recalled by program change, with no question | code; documented (program change) |
| N8 | **A question on the screen isn't closed by a menu select.** The page changes, but the panel stays in the question: only A, B and LARGE press work, and they act on the page now showing. To clear it, send the MEMORY select (M12) **only**, no page message, and press A. With a page message after it, A stores a preset and B recalls one, over the live settings; B also confirms the old question though its text is gone | code |
| N9 | **Don't open auto-EQ by menu 13.** It shows the auto-EQ page last used, without the noise, but skips the copy of the GEQ that the softkey makes, and leaving then puts back whatever copy there was. It doesn't start a measurement | code; not tried |
| N10 | **Panel lock and COMPARE don't stop MIDI**: menus still open. In COMPARE that is a trap (see Take care) | code |
| N11 | **Locked modules** refuse their page message too, with `MIDI: MODULE IS LOCKED!`; the menu select still works | code |
| N12 | **When lost**: select GEQ (M2). It has one page, so one message always ends there, unless a question is open or the unit is in a power-on mode | code; measured 15 Dec 2026 (GEQ stays on a second select) |
| N13 | **No answer at all**: MIDI or RECEIVE SYSTEM EXCLUSIVE is off, the MIDI channel is above 15 (its replies are lost), or it is in a power-on mode. All need hands | code; measured 15 Dec 2026 (the replies follow the switches) |

### Traps for a script

States and conditions that a script can't leave by itself. Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `dialog.recall-preset`, `dialog.overwrite-preset`, `dialog.unprotect-preset`, `dialog.store-module`, `dialog.recall-module` | only A, B and LARGE press answer a question, and no message presses them; a menu select changes the page underneath and makes it worse (N8) | no: each is opened by a key | A on the panel, as N8 says | code |
| X2 | A locked module | it refuses its page and value messages, and unlocking needs the password typed on the panel | no: locking needs A or B | UTILITY page 3, the password | code |
| X3 | `menu.util.midi` with MIDI or RECEIVE SYSTEM EXCLUSIVE switched off | the unit stops listening, and over MIDI these switches can't be changed | no: the page opens, the switches don't | the switches, on the panel | code; measured 15 Dec 2026 |
| X4 | `logo-editor`, `factory-test`, `audio-tests`, `clear-presets`, `firmware-update` | the power-on modes don't read the page messages. `clear-presets` **erases everything on B** | no: keys held at power-on | switch off (`clear-presets`: A) | code; measured 15 Dec 2026 (the logo editor); inferred (the others) |

**Not a trap:** `compare`. It can be switched on by message and then seems to lock the panel on some pages, but another menu select
frees it (H11). [code]

## Open questions

| ID | Question |
|---|---|
| Q1 | Seen on a unit: every page of every menu except FBD 1 and auto-EQ, and the logo editor. **Not seen**: FBD 1, auto-EQ, every question, the name and password screens, COMPARE, the panel lock, the factory and audio tests. Those come from the code, most of them also from the manual |
| Q3 | Naming and recalling: the manual says in one place that A confirms and B cancels, and in another the reverse. In the code A is `CANCEL` and B is `OK` everywhere. Read the softkeys before pressing |
| Q4 | The manual and Behringer's SysEx document give UTILITY two pages. The unit shows three tabs, and the code has `MODULE LOCK` on the third. Its screen has been seen; locking a module has not been tried |
| Q5 | The manual says to use the upper and lower wheels for the relay bypass; in the code it is a press, not a turn |
| Q6 | Whether the panel lock survives power-off. It isn't among the saved settings the code was seen to write, so probably not |
| Q7 | How the factory test's screens look and whether a unit passes without its test adapters |
| Q8 | Other firmware versions: everything here is 2.5. V1 hardware (1.4) was not read for its menus |


# Behringer DEQ2496: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ultracurve Pro DEQ2496 user manual (English) | 2013 edition | Behringer's product page offers only some languages; a dealer's copy of the English one: [adorama.com](https://www.adorama.com/col/productManuals/BEDEQ2496.pdf) | the MIDI chart, the UTILITY pages, the menus |
| D2 | DEQ2496 MIDI SysEx Implementation | V1.4, January 2004 | no longer published by Behringer; a copy is in [Rsantct/deq2496](https://github.com/Rsantct/deq2496/blob/main/doc/DEQ2496_MIDI_Implementation_V1_4.pdf) | the frame, the commands, the module/offset parameter table |
| D3 | DEQ2496 quick start guide | 2024 | Behringer's product page | panel names |

## Firmware builds read

Neither file is on Behringer's site; both are the copies owners pass around (support supplies them on request).
Check your own copy against these. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 2.5 (V2 hardware) `.syx` | 423,776 bytes | `028fdf1fb87befe38eb57c0bf2c5bedb7ec7c16f5aaa06d032a54127507dda5a` | an owners' copy, published on an owner's web page |
| B2 | 2.5 application, decoded (flash from `0x04000`, all layers removed) | 356,352 bytes | `d3b0a67c022b6c67d78c4bd597d0c615317a257e8ee40401bf38f186e5157297` | decoded from B1 as in [boot-and-firmware.md](boot-and-firmware.md) |
| B3 | 1.4 (V1 hardware) `.syx` | 389,728 bytes | `d439cc63975e610e2275cfeff6fb84e8400853a6407baff7b576b47c71a9c949` | the same owner's page |
| B4 | 1.4 application, decoded (flash from `0x02000`) | 327,680 bytes | `c83b2a43371049f005e52ad86c8548832db3b1e5f16bb9ce9d0ff042daa59ab2` | decoded from B3 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 with the Blackfin processor module [sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin) | decompiling the 2.5 application (884 functions), loaded at the boot stream's own addresses |
| T2 | A short Python unpacker and boot-stream reader | the layers in [boot-and-firmware.md](boot-and-firmware.md) |
| T3 | A computer sending SysEx to the unit's DIN MIDI ports | the measurements; every write read back through the edit buffer and restored |

## Prior art

| ID | Project | What it has |
|---|---|---|
| P1 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) and its [DEQ2496 notes](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) | the hardware list and board photo, the V2 flash layout, all the firmware ciphers and the checksum, the boot loader's identity and the power-on reset keys, and the list of commands that answer with an unknown purpose |
| P2 | [Rsantct/deq2496](https://github.com/Rsantct/deq2496) | reads the RTA and meters as screen dumps; carries Behringer's SysEx document (D2) |
| P3 | [apristel/deq2496-control](https://github.com/apristel/deq2496-control) | a desktop control app with a simulator: presets, screen, boot logos and firmware over MIDI |
