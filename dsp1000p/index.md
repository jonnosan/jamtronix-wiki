# Behringer Virtualizer Pro DSP1000P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) |
| I2 | Model(s) covered | the DSP1000P Virtualizer Pro (dual-engine multi-effects, 1998). Its sibling the DSP2024P shares the data-line scramble and the 8051 + DSP design |
| I3 | Firmware studied | the program EPROM labelled **REV 1.0a** (the only build seen), read in full. All addresses in this folder are for that build |
| I4 | Units examined | one unit, over MIDI and audio (19 Dec 2026), running our [firmware 2.0](firmware-2.0.md), which handles the stock messages unchanged. Findings tagged **measured** were confirmed on it; the rest are read from the firmware. The program EPROM was dumped off the chip and read off line (18 Dec 2026) |
| I5 | Findings as of | 19 December 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manual's chart (program change + 11 CCs; it marks SysEx and clock ✕), restated and checked against the code | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | **an undocumented SysEx set** `F0 00 20 32 dd 07 cc F7` — identify, a live read of the two level meters, a state read, and a **whole-unit dump on request**, which the panel's receive mode loads back; read from the code, the four replies confirmed on a unit | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the 8051 family part, the **DSP (a TI TMS57002, identified from the code)**, its host port, **what each of its six programs does**, the **DSP address and value encoding behind every panel parameter** (ranges, EQ, mix, reverb times), the key codes, the display and the serial EEPROM, and ~1.9 KB of unused EPROM; from the code | [hardware.md](hardware.md) |
| S4 | Boot and firmware | the EPROM, the boot sequence and **two power-on key combinations** (a factory reset and an undocumented version display), a **power-on delay-RAM test with an undocumented "rr" fault display**; no in-field update, but a socketed EPROM: our **[firmware 2.0](firmware-2.0.md)** is built and running | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the 1 KB serial EEPROM holds all 100 presets and the settings; that is what the dump transmits | [file-formats.md](file-formats.md) |
| S6 | Menu map | the whole front panel from the code and the manual; stock firmware exposes no panel command, so **no script can drive a stock unit**; on 2.0 the monitor reads the display and presses keys | [menu-map.md](menu-map.md) |
| S7 | Custom firmware | **2.0**: tempo sync of every delay and LFO to MIDI clock, freeze, tap tempo, half / double time, a SysEx monitor (memory, EEPROM and DSP read/write, a remote panel) and a meter stream; source and a patcher for your own chip; tested on a unit | [firmware-2.0.md](firmware-2.0.md) |

## Main findings

1. **An undocumented SysEx command set** the manual's chart denies (it marks SysEx ✕ both ways): frame
   `F0 00 20 32 dd 07 cc F7`, model byte `07`, and four commands — `40` identify, `44` read the two level
   meters live, `45` read the state flags, `4F` **dump the whole unit on request** [code]. `dd` low nibble is
   the channel − 1, bit 5 = any channel, bit 6 = any model, so `7F` addresses any unit [code; the four replies measured].
   With the unit's MIDI channel set to `-`, it answers no SysEx at all [measured].
2. **`4F` is a whole-unit backup with no panel action**: it sends the 1 KB EEPROM (all 100 presets and the
   settings) as 147 blocks of 7 bytes packed into 8 (a continuous MSB-first bitstream), ending in the ASCII
   marker `AllOK` [code; measured: 1,184 bytes ending `AllOK`].
3. **`44` reads the two level meters** — the DSP words at 0xFA and 0xFB, the same two values that drive
   the front-panel L/R LED ladders [code]. Every DSP program meters its **inputs**, not
   its outputs [code].
4. **A `4F` dump loads back, but only from the panel**: no SysEx command writes anything, yet the manual's dump
   **receive** mode (MIDI page `d` = 1, then STORE) is a full receiver for exactly the `4F` stream. It unpacks
   it, writes the whole 1 KB EEPROM and restarts. It **ignores the device byte** (a dump from one unit loads into
   another) and checks no checksum or end marker [code]. A second way back in is **per-preset CCs**: the unit
   answers a received program change with that preset as CCs ending in CC 28 = its own slot, and with store
   enable on, playing them back stores each preset where it came from. The manual's own archive recipe (choose
   presets with the wheel) does not send the CCs in this build [code].
5. **No undocumented channel-voice messages**: only control change (CC 20–30 exactly) and program change
   (0–99 exactly) are acted on; real-time bytes, including clock, are dropped in the UART interrupt [code].
6. **Two power-on key combinations**: EFFECT + STORE held ~2 s is the documented factory reset; **EFFECT alone
   held at power-on shows "1.0"**, an **undocumented version display** the manual never mentions. Every
   power-on ends with a **delay-RAM test**; on a failure the unit stops showing **"rr"**, a fault display the
   manual doesn't mention. There is no user-reachable test or service mode [code].
7. **No remote panel in stock firmware** — no SysEx reads the panel or injects a key — but both halves exist in
   RAM: the full panel state (the 2½-digit number, both L/R ladders and the button LEDs) is a 16-byte buffer,
   and the key state is a 2-byte latch (every key code is in [hardware.md](hardware.md#keys)). Reaching them
   needs custom firmware [code; inferred]: on [firmware 2.0](firmware-2.0.md#a-remote-panel-through-the-monitor) the
   monitor reads the display and presses keys through them [measured].
8. **Every panel parameter's DSP address is in the firmware's tables**, for all 32 effects: one routine per
   effect and parameter writes known DSP parameter words. The delay time is decoded in full: a length in
   **samples at 46.875 kHz** (12 MHz / 256) at DSP addresses `0x4B` (left) / `0x4C` (right), with a short gain
   dip around each change [code; the sample rate measured: delays set from it time to within 0.5 ms on the unit].
   That is what [firmware 2.0](firmware-2.0.md)'s tempo sync writes.
9. **What the six DSP programs do, and every parameter's value** [code; reverb times also checked on an emulator]: 14-comb
   reverbs with a gate in every one; a delay family whose Delay/Echo difference is a straight vs crossed feedback
   matrix plus a filter; a 10-band vocoder; a hard-clip vocal distortion with a built-in noise gate; a three-line
   Doppler rotary. Reverb times are straight lines over Variation (Plate 1–8 s, not the manual's 0–9 s; Cathedral
   stalls near 10–10.5 s from Variation 25), EQ is one ~1 dB-a-step shelf everywhere, Mix is an equal-power
   crossfade, and **IN/OUT in External mode mutes** rather than bypasses ([hardware.md](hardware.md#what-the-dsp-programs-do)).
10. **The EPROM is not full**: 1,957 bytes at `0x6377`–`0x6B1B` are unused (filled with `0x00`, not `0xFF`) — room
   for a patch without removing anything [code].
11. **Custom firmware works**: [firmware 2.0](firmware-2.0.md) adds MIDI-clock sync of every delay time and LFO
   rate, freeze on CC 64, tempo by CC 31 and by tapping, half / double time, a SysEx monitor and a meter stream,
   in that free space and in zero words the DSP-program loaders can make instead of read. Burned and tested on a
   unit [measured].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer DSP1000P: documented MIDI implementation

What the manual documents, restated in our own words. The last section says where the firmware differs from the
chart.

## Sources

The user manual's MIDI implementation chart and controller table, and its "MIDI control" section (details in
[sources.md](sources.md)). There is no separate SysEx document for the DSP1000P.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channel | one MIDI channel, set on the MIDI menu's first page (a small `c`); `0` (shown as `-`) switches MIDI off | documented |
| C2 | Omni | the second MIDI page (`O`): receive/transmit on all channels | documented |
| C3 | Controller mode | the third page (`C`): 0 off, 1 receive only, 2 transmit only, 3 both | documented |
| C4 | Program-change mode | the fourth page (`P`): 0 off, 1 receive only, 2 transmit only, 3 both | documented |
| C5 | Store enable | the fifth page (`S`): 1 lets CC 28 overwrite a preset over MIDI; off at power-on | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change 0–99 | recall a preset (1–100) | chart | documented; code (clamped to < 100) |
| M2 | CC 20 | effect (algorithm) 0–31; loads that effect's default parameters | controller table | documented; code |
| M3 | CC 21 | variation 0–31 | controller table | documented; code |
| M4 | CC 22 | engine: 0 couple, 1 left, 2 right (which side CC 23–27 change) | controller table | documented; code |
| M5 | CC 23 / CC 24 | Edit A / Edit B (algorithm-dependent; on the delay presets, the delay time and the feedback) | controller table | documented; code |
| M6 | CC 25 / CC 26 / CC 27 | EQ low, EQ high (0–32 = −16 to +16), mix 0–100 | controller table | documented; code |
| M7 | CC 28 | store the current settings to preset *value* + 1 (only when store-enable is on) | manual | documented; code |
| M8 | CC 29 | the IN/OUT (bypass) state | controller table | documented; code |
| M9 | CC 30 | the Mix-mode state | controller table | documented; code |
| M10 | Clock, transport, SPP, notes, bend, pressure | not used | chart | documented; code (real-time bytes dropped in the UART ISR) |
| M11 | SysEx | the chart marks it ✕ both ways | chart | documented; **but the firmware has an undocumented set — see [midi-undocumented.md](midi-undocumented.md)** |

Exactly CC 20 through CC 30 are acted on (eleven controllers); the firmware's control-change handler rejects any
other controller number [code]. Bit 0 of the controller and program-change modes is receive and bit 1 is send: the
receive filter drops CCs unless the controller mode is 1 or 3, and program changes unless the program-change mode
is 1 or 3 [code].

## Backing up and restoring presets as CCs

The manual describes archiving presets by recording the CCs the unit sends for a preset, and restoring them by
playing those CCs back, then storing on the panel or letting CC 28 store them [documented]. The firmware has this
path, one preset at a time. (A whole-unit dump can also be loaded back, through the panel's receive mode: see
[midi-undocumented.md](midi-undocumented.md#loading-a-dump-back).) All read from the code, untested on a unit.

| ID | Step | Settings | What happens | Tag |
|---|---|---|---|---|
| B1 | back up | program-change mode 1 (receive only), controller mode 2 or 3 (send) | send program change *n* (0–99): the unit loads preset *n* + 1 and answers with that preset as CCs: CC 20 effect, CC 21 variation, CC 22 = 1, CC 23–27 for the left engine, CC 22 = 2, CC 23–27 for the right engine, CC 22 = the active side (then 0 if coupled), and last **CC 28 = *n***. Program changes 0–99 in turn back up all 100 presets with no panel action | code |
| B2 | restore to the same slots | controller mode 1 or 3, store enable (`S`) = 1 on the panel | play the recorded CCs back: each set rebuilds the current settings and its closing CC 28 stores them to the slot they came from | code |
| B3 | restore by hand | controller mode 1 or 3, store enable 0 | play one preset's CCs (CC 28 is then ignored), then STORE, choose a slot, STORE | documented; code |

- Values round-trip exactly: the unit keeps mix (and Edit A on four of the effects) at half resolution, sends it
  doubled and halves it again on receipt [code].
- The CCs can follow each other at full MIDI speed: CC 20 loads the effect's defaults at once, and the algorithm
  is loaded into the DSP about 80 ms later from the settings as they stand then, so CC 21–27 sent straight after
  CC 20 are kept [code].
- Store enable is off after every power-on, so B2 needs that one panel step each session [documented; code].

## Where the unit differs from the documents

| ID | The document | The firmware | Tag |
|---|---|---|---|
| D1 | the chart marks SysEx ✕ sent and received | the firmware answers four undocumented SysEx commands and can transmit a whole-unit dump ([midi-undocumented.md](midi-undocumented.md)) | code |
| D2 | the "MIDI menu" has five pages | there are **six**: the manual itself describes a sixth page `d` for the SysEx dump after saying there are five | documented (the sixth page is described); code |
| D3 | page `d` = 1 receives a SysEx dump | it does, and more than the manual says: it accepts a dump made on **any** unit (the device byte is not checked), writes all 1 KB (every preset and the MIDI settings), checks no checksum, and restarts the unit when done ([midi-undocumented.md](midi-undocumented.md#loading-a-dump-back)) | code |
| D4 | to archive presets, set program-change mode 0 and controller mode 3, then choose each preset with the wheel: it sends its parameters as CCs | choosing a preset on the panel sends at most a program change, and changing the effect on the panel a lone CC 20; the full CC set is sent **only in reply to a received program change**, with program-change mode 1 and controller mode 2 or 3 (B1). With program-change mode 0 a program change is never received, so the manual's recipe sends no CCs | code |
| D5 | pitch semitones (CC 24) run 0–24 | CC 24 accepts **25** (the panel stops at 24): +13 semitones, and with positive cents it reads past the end of the semitone table, giving a garbage pitch | code |


# Behringer DSP1000P: undocumented MIDI

Everything the firmware accepts or sends that the manual's chart does not describe (it marks SysEx ✕ both ways).
Read from the code; the four SysEx replies were then **confirmed on a unit** (19 Dec 2026). The dump's load-back
has not been tried.

## Summary

- An undocumented **SysEx command set** — `F0 00 20 32 dd 07 cc F7`, five bytes from `F0` to `F7`, no arguments
  — with four commands: `40` identify, `44` read the two level meters, `45` read the state, `4F` dump the whole
  unit [code].
- `4F` is a **whole-unit backup on request**, needing no panel action [code].
- `44` reads the **two level meters live** (the values behind the front-panel L/R ladders). Every DSP program meters its **inputs**, not its outputs ([hardware.md](hardware.md#what-the-dsp-programs-do)) [code].
- Every SysEx **command** is a query the unit answers; none writes a setting, presses a key or reads the panel
  [code]. Our [firmware 2.0](firmware-2.0.md) adds a command `48`, a monitor that does all three. But a `4F` dump **can be loaded back**: the panel's dump-receive mode (MIDI page `d` = 1, then STORE)
  takes exactly that stream, from any unit ([below](#loading-a-dump-back)). Presets can also be restored one at a
  time as CCs ([midi-documented.md](midi-documented.md#backing-up-and-restoring-presets-as-ccs)).

## Messages

Frame: `F0 00 20 32 dd 07 cc F7`. `00 20 32` is Behringer; **`07` is the DSP1000P's model byte** (the DSP2024P's
is `10`). `dd` is the device byte: low nibble = MIDI channel − 1, **bit 5 set = any channel**, **bit 6 set = any
model**, so `7F` reaches any unit. Replies carry the unit's own channel − 1 as `dd` and the same model byte `07`
[code]. The reply's multi-byte payloads are packed 7 data bytes into 8 (a continuous MSB-first bitstream) [code].

| ID | Send | Reply | Function | Tag |
|---|---|---|---|---|
| X1 | `F0 00 20 32 7F 07 40 F7` | `F0 00 20 32 dd 07 00 01 01 F7` | **identify**: subcommand `00`, then `01 01` — likely a version/revision (the power-on display shows "1.0", the label says REV 1.0a) | code; measured (reply `00 01 01`); the meaning inferred |
| X2 | `F0 00 20 32 7F 07 45 F7` | `F0 00 20 32 dd 07 05 aa bb F7` | **read the state** (fields below) | code; measured |
| X3 | `F0 00 20 32 7F 07 44 F7` | `F0 00 20 32 dd 07 04` + 8 bytes `F7` | **read the two level meters** (input level, see above): the DSP words at 0xFA and 0xFB, packed, then three zero pad bytes. These are the same two values that drive the front-panel L/R LED ladders (the panel meter update reads the same two addresses) | code; measured |
| X4 | `F0 00 20 32 7F 07 4F F7` | `F0 00 20 32 dd 07 0F` + 1,176 bytes `F7` (1,184 in all) | **dump the whole unit**: the 1 KB serial EEPROM (all 100 presets and the settings) as **147 blocks of 7 bytes packed into 8**, the last block ending with the ASCII marker `AllOK`. The panel's MIDI page `d` = 2 sends the same thing, and page `d` = 1 loads it back | code; measured (1,184 bytes, unpacking to 1,029 bytes ending `AllOK`) |

### The `45` state reply fields

`aa` and `bb` are two bytes read from the firmware's flags [code]:

| ID | Field | Meaning | Tag |
|---|---|---|---|
| F1 | `aa` bit 0 | IN/OUT (bypass) active (the flag inverted) | code |
| F2 | `aa` bit 1 | Mix mode (the flag inverted) | code |
| F3 | `bb` bit 5 | store enable (MIDI page `S`: CC 28 may store; off at power-on) | code |
| F4 | `bb` bit 4 | Omni on | code |
| F5 | `bb` bits 3–2 | program-change mode (0 off, 1 rx, 2 tx, 3 both) | code |
| F6 | `bb` bits 1–0 | controller mode (0 off, 1 rx, 2 tx, 3 both) | code |

## Loading a dump back

The receive half is not a SysEx command: it is started on the panel, MIDI page `d` = 1 then STORE (the manual's
"receive" mode). Read from the code, untested on a unit:

| ID | Step | What the firmware does | Tag |
|---|---|---|---|
| R1 | arm | mutes the audio, lights both level ladders and animates the display while it waits; a key press now restarts the unit and writes nothing | code |
| R2 | header | waits for `F0 00 20 32 dd 07 0F` — the `4F` reply's header. **`dd` is not checked**, so a dump made on another unit (or on another channel) is accepted | code |
| R3 | data | takes the 147 packed blocks, unpacks each 8 bytes back into 7 and parks the data in the DSP's memory (the CPU has only 256 bytes of RAM; the DSP is given a small buffer program for the purpose) | code |
| R4 | errors | a status byte inside a block: `F0` starts the receive again, anything else shows an error and waits for a new dump | code |
| R5 | end | on `F7`, writes all 1 KB to the EEPROM and restarts the unit. **No checksum** is checked, and the `AllOK` marker is not looked at | code |

So the pair is: `4F` (or page `d` = 2) to back up, page `d` = 1 + STORE then play the dump back to restore.

## How it was found

The 32 KB program EPROM was dumped and the **data lines D3 and D4 un-crossed** (the board swaps those two bits
between the EPROM and the CPU; swapping them back gives plain 8051 code — see [hardware.md](hardware.md)), then
decompiled in Ghidra with its 8051 processor. The MIDI input runs through a UART interrupt into a 16-byte ring;
the main loop dispatches by status nibble, and the `Fn` branch is the SysEx parser. That parser compares the
command byte against exactly `40`, `45`, `44` and `4F` and builds each reply; `44`'s DSP reads and `4F`'s EEPROM
read and packing were followed, and the device-byte wildcard bits read off the receive state machine. The dump
receive is not reached from the SysEx parser at all: it is the panel handler for page `d` (found through the
panel's state × key table), and its unpacker is reached by a jump rather than a call, so a search for callers of
a 7→8 unpacker finds nothing — a pitfall worth knowing on this firmware.

The four requests were then sent to a unit (19 Dec 2026): each reply came back as the code says. The unit runs
our [firmware 2.0](firmware-2.0.md), whose parser hook passes these five-byte frames to the stock code unchanged.

**Practical**: the unit answers SysEx only while its MIDI channel (menu page `c`) is a number. With channel `-`
(MIDI off) it answers nothing, not even `7F` [measured].

## Open questions

- Whether the `44` meters are pre- or post-processing, and their scaling (not measured).
- The exact meaning of the `01 01` in the identify reply.


# Behringer DSP1000P: hardware

From the code (the REV 1.0a program EPROM) and the board. There is no schematic; chip roles come from how the
firmware drives them.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor | an 8051-family MCU, **8032-class** (256 bytes on-chip RAM, runs from the external program EPROM; it has the 8032's Timer2, which stock leaves unused) | code (the SFR use, the 256-byte RAM use, external code fetch); measured (Timer2 counts, 19 Dec 2026) |
| H2 | Clock | 12 MHz (Timer 1 reload `0xFF` gives the 31250-baud MIDI rate; Timer 0 ≈ a 1 ms tick) | code |
| H3 | Program memory | a 32 KB EPROM, socketed, 28-pin DIP, labelled "DSP1000P REV 1.0a" | code (the image); the socket observed |
| H4 | CPU RAM | 256 bytes on-chip; **no external RAM** (every `MOVX` is memory-mapped I/O, never a RAM) | code |
| H5 | Non-volatile store | a 1 KB I²C serial EEPROM, bit-banged, holding all 100 presets and the settings (0x000–0x3FF) | code |
| H6 | Audio engine | a **TI TMS57002** audio DSP, driven over a host port on the CPU's external bus; identified from the code (the tests under [DSP programs](#dsp-programs)), not read off the chip. The sibling DSP2024P's chip is a TMS57002 too | code (the part identified from the code, not seen) |
| H7 | Display | a 2½-digit 7-segment LED readout plus two 8-LED L/R level ladders and per-button LEDs, all multiplexed from one segment buffer | code |
| H8 | Panel input | a 10-button key matrix on port P1 and a quadrature data wheel on the two external-interrupt pins | code |
| H9 | MIDI | DIN in/out/thru on a small opto-isolated interface board, on the CPU's UART | code; the board observed |

## The data-line scramble

The EPROM's **data lines D3 and D4 are crossed** between the chip and the CPU, so every byte read straight off
the chip has bits 3 and 4 exchanged; swapping them back gives plain 8051 code (the reset vector then lands on
`MOV SP,#0xD0` and `LCALL` becomes the commonest opcode). The address lines are not crossed. The sibling
DSP2024P has the same scramble [code].

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | 8051-family MCU (8032-class) | the host: panel, MIDI, DSP and EEPROM control | — | code |
| C2 | 32 KB EPROM ("REV 1.0a") | the program | code space `0x0000`–`0x7FFF` | code |
| C3 | TI TMS57002 audio DSP | all audio processing; 1M words of DRAM delay memory | external bus, host port at XDATA `0x00`/`0x10`/`0x20` | code (identified from the code, not seen) |
| C4 | 1 KB I²C serial EEPROM | presets and settings | two bit-banged GPIO lines | code |
| C5 | a display latch | segment and strobe outputs | XDATA `0x30` (digit strobe) / `0x31` (segments) | code |

## Memory map

| ID | Space | Range / address | Contents | Tag |
|---|---|---|---|---|
| M1 | code | `0x0000`–`0x7FFF` | the 32 KB program: 8051 code `0x0000`–`0x6376` (the per-effect parameter routines take most of `0x3300` up), **unused `0x6377`–`0x6B1B`** (1,957 bytes, filled with `0x00` rather than `0xFF`, reached by no code), then the DSP programs `0x6B1C`–`0x7FFF` | code |
| M2 | internal RAM | `0x00`–`0xFF` | the only CPU RAM: a 16-byte MIDI receive ring at `0x80`–`0x8F`, working and preset buffers up to `0xB2`–`0xFF`, the stack at `0xD0+`, the display segment buffer at `0x44`–`0x4B` with a blink overlay at `0x4C`–`0x53`, the key latch at `0x12`/`0x13` | code |
| M3 | external (MOVX) | XDATA `0x00` / `0x10` / `0x20` | the DSP host port: `0x00` status (bit 0 read-busy, bit 1 write-ready), `0x10` data, `0x20` command: `0xFE` read a word, `0xEA` write parameter words, `0x62` load coefficients, `0x66` load a program, `0x6F` / `0xEF` end a load | code |
| M4 | external (MOVX) | XDATA `0x30` / `0x31` | the display latch: `0x30` the one-hot digit strobe, `0x31` the segment byte | code |
| M5 | I²C | device at a fixed address | the 1 KB EEPROM: 100 presets and the settings, `0x000`–`0x3FF` | code |

The CPU's A15 line (port P2 bit 7) is used to select the external peripherals (the firmware sets `P2 = 0x80`); it
is not an address line into the 32 KB EPROM [code; inferred].

## Keys

The ten keys are a matrix: a key's code is its row bit (high nibble) plus its column bit (low nibble), latched in
internal RAM `0x12` (current) / `0x13` (new press). Two keys in one row read as the OR of their codes, which is
how the combinations arise [code]:

| ID | Code | Key | ID | Code | Key or combination |
|---|---|---|---|---|---|
| K1 | `0x28` | EFFECT | K8 | `0x41` | ENGINE R |
| K2 | `0x24` | VARIATION | K9 | `0x22` | IN/OUT |
| K3 | `0x18` | EDIT A | K10 | `0x21` | STORE |
| K4 | `0x14` | EDIT B | K11 | `0x43` | ENGINE L + R (couple) |
| K5 | `0x12` | EQ LO | K12 | `0x13` | EQ LO + EQ HI (Mix; held longer, toggles the Mix mode) |
| K6 | `0x11` | EQ HI | K13 | `0x23` | IN/OUT + STORE (held: the MIDI menu) |
| K7 | `0x42` | ENGINE L | K14 | `0x29` | EFFECT + STORE (at power-on: factory reset) |

The keys were named from what each one's handler changes (the effect number, the variation, each Edit and EQ
value, the engine side) and from the combinations the manual documents [code].

## DSP programs

The DSP is loaded over the host port: a coefficient table (256 words of 4 bytes, stored sparse as runs of
`[index, count, data]`, the rest zero) and a program (258 words of 3 bytes). Six effect programs fill the end of
the EPROM [code]:

| ID | Program at | Effects |
|---|---|---|
| D1 | `0x7CFA` | the reverbs (1–9, 12 gated, 13 reverse) |
| D2 | `0x79F4` | 10 delay, 11 echo, 17 pitch, 18 flanger, 19 chorus, 20 tremolo & delay, 30–32 (pitch, flanger or chorus / echo) |
| D3 | `0x76EE` | 16 vocoder |
| D4 | `0x73E8` | 21–29 (an effect with a reverb, in series or split L/R) |
| D5 | `0x70E2` | 14 vocal distortion |
| D6 | `0x6DDC` | 15 rotary speaker |

Three short 64-word programs sit below them [code]:

| ID | Program at | Does | Tag |
|---|---|---|---|
| D7 | `0x6D1C` (boot) | a small diagnostic program the CPU drives through coefficients: a countdown, a **delay-memory test** (write a value into delay memory, wait, read it back) and a test output on all four serial outputs (the second output pair is used by no effect program) | code |
| D8 | `0x6C1C` (between effects) | mutes and **clears the delay memory**, so no old echo leaks into the next effect; the CPU waits ~370 ms before loading it | code |
| D9 | `0x6B1C` (dump receive) | mutes and serves host reads: the incoming 1 KB is parked in the DSP's coefficient memory and read back from there | code |

### Which DSP

The chip was not read by eye. The programs and the traffic identify it as a **TI TMS57002**, tested against
[MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002):

| ID | Test | Result | Tag |
|---|---|---|---|
| W1 | host protocol | the TMS57002's exactly: a program load is 3-byte words whose first two are the status registers ST0/ST1 (hence 258 = 2 + 256), a coefficient load is 4-byte words, and a live update is an address byte then 4 bytes (the parameter write) | code |
| W2 | timing | the TMS57002 runs its 256 instructions once per sample: 12 MHz / 256 = 46.875 kHz, the same rate the delay-time arithmetic gives on its own | code |
| W3 | setup | every program block starts with the same ST0/ST1, decoding to a coherent setup: 1 MB of DRAM delay memory as 512K 16-bit words, room for both 5.1 s delay lines (2 × 239K samples) | code |
| W4 | decoding | all 1,536 words of the six effect programs decode as TMS57002 instructions, none unknown | code |
| W5 | cross-check | 148 of the 151 coefficient slots the CPU writes as parameters are read by the matching program (the other three sit behind a computed coefficient pointer), each by the expected instruction: the delay times by `rde` (read delay memory at that address), the feedback amounts by `mac` (multiply-accumulate) | code |

So the parameter addresses below are TMS57002 coefficient-memory slots.

## What the DSP programs do

Each program was read step by step against [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002)'s instruction semantics, then QA'd: three
independent re-derivations of 104 key claims from the code (75 held as stated, 18 needed a correction, 11 were
wrong and are not here), including runs of the reverb programs on a small emulator written from MAME's code.
Everything in this section is **[code]** unless tagged otherwise; none of it has been heard on a unit.

Common to all six: the two audio inputs, the outputs, a peak meter per side in coefficients `0xFA`/`0xFB` (held
peak × a release factor each sample, replaced by any larger sample: a meter with release, all in the DSP), which
**meters the inputs, not the outputs**; a master fade coefficient `0xCC` the CPU ramps around effect changes; and a
host-read service that hands the CPU any coefficient on request. Routing (series or split L/R) and the choice
between related effects are never branches in a program: each effect's load routine writes a setup table of
address/value records, and the panel routines write the rest.

| ID | Program | Signal flow | Spare steps |
|---|---|---|---|
| G1 | D1 reverbs | L + R → an input filter (Wall Damp) → a pre-delay line → **14 parallel feedback combs**, each damped by a low-pass in its loop → combs 0–6 through two series allpasses for the left tail, combs 7–13 through two more for the right (combs 25.9–48.5 ms, allpasses 16.6–24.0 ms). Early reflections are taps on the pre-delay line, set per effect at load (14–108 ms). **A gate runs in every reverb**; only Gated and Reverse set it to close, keyed on the pre-delayed input, and Reverse adds a squared swell restarted each time the gate opens | 0 |
| G2 | D2 delay family | two delay lines, each with up to three interpolated voices swept by three LFOs (each with a second phase 180° behind), plus one plain tap per side. A **2×2 feedback matrix**: Delay feeds back straight (L→L, R→R), Echo crossed (the ping-pong), through a 1 kHz low-pass that Delay's setup switches off (why Echo's repeats darken). Pitch is a sawtooth-swept pair of windowed voices; Tremolo acts on the delay-line input, never the dry path | 10 |
| G3 | D3 vocoder | a **10-band channel vocoder** using no delay memory: the right input through 10 two-pole band-passes (peaks 320, 550, 850, 1150, 1500, 1800, 1975, 2600, 5100, 7600 Hz; Q about 7–8, 4 in the top three), peak followers serviced one band per sample (instant attack), smoothed gains applied to the left input through the same 10 bands, alternate bands inverted | 32 |
| G4 | D4 effect & reverb | one swept delay line with two interpolated voices and one LFO (saw, triangle and sine half a cycle apart) makes all five first effects (pitch, flanger, chorus, delay, tremolo), then a 12-comb version of D1's reverb in the second half of delay memory | 1 |
| G5 | D5 vocal distortion | L + R → a DC blocker → a pre-filter crossfade → a **hard clip** (drive up to +25 dB, by the saturating store) multiplied by an **input-envelope noise gate** → a post-filter crossfade → two taps swept in antiphase by one 0.265 Hz oscillator (a flanger at Variation 1–22; from 23 the first tap feeds back, which the manual calls a notch) → a second delay line, its right tap at ⅔ of the left | 86 |
| G6 | D6 rotary | (L + R)/2 → a Butterworth crossover at about 395 Hz. Rotor: a one-sided clip, amplitude modulation 0.25–1 by a triangle LFO, a modulated delay line. Horn: a resonant low-pass, the same clip, two 8-stage modulated allpass chains in antiphase, two more modulated lines. Three 10.9 ms lines read ±8 (rotor) / ±16 (horn) samples around centre, interpolated: the Doppler. No speed ramp or slow/fast switch in the DSP | 33 |

**One assumption under the LFOs** [inferred]: MAME applies the overflow-mode switches (`raom`/`saom`) after the
rest of their instruction word; under that timing every LFO phase accumulator in D2, D4, D5 and D6 would saturate
and stop. The programs plainly intend running LFOs, so the chip must apply them within their own word. No
published TMS57002 document covers this.

Found on the way [code]:

| ID | Finding | Tag |
|---|---|---|
| O1 | In D4's reverb, comb 12's read is stored and never used, and the stage after it reads comb 11 three samples late: comb 11 is heard on both sides, comb 12 nowhere (moving it changes none of 12,000 emulated output samples). D1 has the expected store at that step: likely a slip | code; checked on an emulator |
| O2 | Chorus/Echo (32) leaves one of its three chorus voices at zero gain: silent | code |
| O3 | Effect 21 Delay & Reverb mixes half the dry right input into the wet signal | code |
| O4 | D3's "distortion" bit operations are no smooth waveshaper: with MAME's timing they reduce to the input's lowest set bit (input-gated noise, about −27 dBFS rms), and Edit A blends in at most 20 % of it | code; inferred |

## DSP parameters

Each effect has a routine per panel parameter (variation, Edit A, Edit B, EQ low, EQ high and mix, for the left
and the right engine), found through three per-effect tables in the firmware; each writes fixed DSP parameter
addresses. A parameter word is 4 bytes, most significant first, written after the `0xEA` command and the address
[code]. Decoded so far:

| ID | Effects | Parameter | DSP address | Value | Tag |
|---|---|---|---|---|---|
| DP1 | 10 delay, 11 echo | delay time, left / right (variation + Edit A) | `0x4B` / `0x4C` | the delay length **in samples at 46.875 kHz**: a per-variation base (0 to 210,000 samples) plus Edit A × 234.375 (5 ms), doubled for variations 11–32 (10 ms). The right value also carries `0x40000` | code; the sample rate inferred (12 MHz / 256, which makes every step and range in the manual exact) |
| DP2 | 10 delay, 11 echo | a gain dip around a time change | `0xD2` / `0xD3` | eight steps down and back up, so a change doesn't click | code |
| DP3 | 10 delay / 11 echo | feedback (Edit B), left and right | `0x04`, `0x08` / `0x05`, `0x07` | 0.01508 × Edit B (0.95 at 63) | code |
| DP4 | the D2 effects and 15 rotary | EQ low / high, left and right | `0xB4`–`0xB6` / `0xB7`–`0xB9`, `0xBC`–`0xBE` / `0xBF`–`0xC1` | three words each (P1) | code |
| DP5 | the D2 effects and 15 rotary | mix, left / right | `0xC8`–`0xC9` / `0xCA`–`0xCB` | wet and dry words (P2) | code |
| DP6 | D2 LFOs | rate | `0x0A`, `0x0C`, `0x0E` | 24-bit phase: f = ⌊c / 256⌋ × 46875 / 2²⁴ Hz, steps of 2.79 mHz | code |

A parameter write may carry several words after one address: the chip queues them and stores them into the
coefficients the program reads next, in program order (as MAME models it; untested on the chip). The CPU does this
in 28 places, e.g. four words per reverb comb from one Variation write.

One beat of delay at a given tempo is therefore 46875 × 60 / BPM samples, written to `0x4B`, and the same plus
`0x40000` to `0x4C`; an LFO synced to the tempo takes 256 × round(f × 2²⁴ / 46875). An LFO's phase can't be reset
from the CPU (it lives in data memory), so phase-locking to a beat would need DSP code [inferred].

## Parameter ranges and values

From the clamp code and the value routines [code; reverb times also checked on an emulator]:

| ID | Parameter | Range | Value | Tag |
|---|---|---|---|---|
| P1 | EQ low / high | −16…+16 | the same first-order shelf in every program, about 1 dB a step: boost keeps the pole at 150 Hz (low) / 8.33 kHz (high), cut keeps the zero there; ±16 gives about ±15–16 dB | code |
| P2 | Mix | 0–100, even only | an **equal-power crossfade** (−3.1 dB each way at 50, total power within 0.07 dB); changes fade in steps. IN/OUT in Internal mode leaves the dry signal; **in External mode IN/OUT mutes** (wet and dry both 0) | code |
| P3 | Edit A, Edit B | 0–63 | every delay-time Edit A is 10 ms a step: 0–630 ms | code |
| P4 | pitch cents (Edit A) | shown −50…+50 | a whole semitone in 25 steps: about ±100 cents, 4 cents a step | code; inferred |
| P5 | Pre Delay | 0–63 | 0–110 ms in 1.74 ms steps; a change dips the reverb input by 12 dB | code; checked on an emulator |
| P6 | effect change | — | resets Variation and Edit A/B only: **EQ and Mix are kept** | code |

Each reverb's Variation sets a reverb time on a straight line, and every comb is set to decay in that time (the
high-frequency time is a fraction of it):

| ID | Effect | Reverb time, Variation 1 → 32 | High-frequency time | Tag |
|---|---|---|---|---|
| T1 | 1 Cathedral | 4.5 → 12 s nominally, but from Variation 25 a gain table falls back and it **stays near 10–10.5 s** | Edit B: 0.10–0.90 × | code |
| T2 | 2 Plate | **1.0 → 8.0 s** | Edit B: 0.10–1.00 × | code; checked on an emulator |
| T3 | 3 Small Hall, 4 Room, 5 Studio | 0.8 → 5.0, 0.2 → 0.8, 0.5 → 3.5 s | fixed | code |
| T4 | 6 Concert, 7 Stage, 8 Vocal | 0.5 → 3.0, 0.4 → 4.0, 1.5 → 5.0 s | fixed; Vocal: Edit B 0.50–1.00 × | code |
| T5 | 9 Percussion | 0.5 → 6.0 s | Edit B moves the damping corner (about 140 Hz to past 10 kHz) | code |
| T6 | 12 Gated, 13 Reverse | 2.0 → 3.0, 3.0 → 4.5 s; Variation also sets the gate hold, 83–1083 ms, **not monotonic** (15 holds 628 ms, 16 holds 477 ms), and Reverse's swell, 83–1072 ms | fixed | code |
| T7 | 21–29 (reverb Edit A) | 0.5 → 5.0 s over Edit A | 21–24 fixed; 25–29 Edit B 0.20–1.00 × | code |

Where this differs from the manual [code]: Plate is 1–8 s, not 0–9 s; Vocal Distortion's delay is 0–630 ms, not
0–200 ms; one of the manual's two Tremolo & Delay descriptions says 0–340 ms, the code gives 0–630 ms; the
Vocoder's Variation barely changes the sound (its follower times move by a couple of milliseconds); Vocal
Distortion's drive peaks at Variation 11 (+25 dB) and the rest of its range walks a filter path (telephone band
at 11, presence peak at 22, swept comb from 23); Rotary's "fewer highs" covers only 9–24, and its distortion
starts at 25, not 30.

## Interrupts

| ID | Vector | Handler | Tag |
|---|---|---|---|
| I1 | reset | sets up the stack, timers, UART and the DSP, then runs the main loop | code |
| I2 | external 0 | the data wheel: a quadrature decode (step on one pin, direction on the other) | code |
| I3 | timer 0 (~1 ms) | multiplexes the 8 display banks and scans the key matrix every ~8 ms | code |
| I4 | serial (UART) | MIDI: transmit from a 4-byte ring, receive with status parsing, channel/message filtering and real-time drop, into the 16-byte ring | code |

## Sources

No schematic or service manual was used; everything here is from the firmware and the board (details in
[sources.md](sources.md)).


# Behringer DSP1000P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 28-pin EPROM on the front-panel board, labelled "DSP1000P REV 1.0a"; 32 KB | code; the socket observed |
| F2 | Distribution | **none** — there is no in-field update: no flash, no loader, no update file. A new program means burning a chip | code; inferred |
| F3 | Read as | the chip reads as a 27C256 (32 KB); read on a programmer as a 27C512 it gives two identical halves (the extra address line has nothing to drive) | code |
| F4 | On-chip format | plain 8051 code, **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](hardware.md)); no checksum, header or compression | code |
| F5 | Layout | 8051 code `0x0000`–`0x6376`; **unused `0x6377`–`0x6B1B`** (1,957 bytes of `0x00`); DSP programs `0x6B1C`–`0x7FFF` | code |
| F6 | DSP programs | six effect programs of 258 three-byte words (774 bytes each), back to back up to `0x7FFF`, one per effect family, each loaded with its own coefficient table when the effect changes; plus three 64-word programs (at boot, between effects, and as a buffer during a dump receive). See [hardware.md](hardware.md#dsp-programs) | code |

## Boot sequence

From power-on the reset handler sets the stack, clears RAM, starts the ~1 ms timer tick and the UART, boots the
DSP over the host port, then reads the front-panel keys **once** and acts on the exact code held [code]:

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | EFFECT + STORE (~2 s) | **factory reset**: rewrites all 100 presets from a default table in the EPROM, counting the numbers up on the display. Documented | documented; code |
| K2 | EFFECT alone | **shows "1.0"** on the display and holds it until the key is released — an **undocumented version display**; the manual describes no such thing. On our [firmware 2.0](firmware-2.0.md) it shows "2.0" | code; measured (2.0) |

The last step of the reset sequence is a **delay-memory test** [code]: the CPU loads the DSP's boot program, has
it write a test pattern into its delay RAM and read it back, and checks the result. If it doesn't match, the unit
stops for good showing **"rr"** on the two full digits — a fault display the manual does not mention. There is no
user-reachable test or service mode: the only other fixed display patterns are the version string and the
Mix-mode two-dash display. Normal running shows the current preset number [code].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the code cannot rewrite its own program (no flash, no writable program memory) | code; inferred |
| U2 | Settings vs program | the 1 KB I²C EEPROM holds presets and settings and is written in normal use; the **program** EPROM is read-only to the CPU | code |
| U3 | Custom firmware | by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 exchanged) before burning; a 27C512 with the image in both 32 KB halves stands in for the 27C256. **Done**: [firmware 2.0](firmware-2.0.md), built in the 1,957 unused bytes (F5) and in zero words at the ends of the DSP programs, burned and running on a unit. **Native downloaded code is not possible** without added hardware — the CPU fetches code only from the EPROM, the serial EEPROM is not in the code space, the 256-byte RAM is not executable and there is no external RAM; a download-and-run scheme would have to be a bytecode interpreter built into a replacement image | code; measured (2.0, 19 Dec 2026) |

## Open questions

- Whether the DSP applies its overflow-mode switches within their own instruction word, as the programs' LFOs
  need ([hardware.md](hardware.md#what-the-dsp-programs-do)): to settle on a unit.


# DSP1000P: file and filesystem formats

What the DSP1000P stores for the user, read from the REV 1.0a firmware. It has no removable media. The program is
in the EPROM ([boot-and-firmware.md](boot-and-firmware.md)); everything the user can change lives in one small
serial EEPROM.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | 1 KB I²C serial EEPROM | the **100 user presets** and the **global/MIDI settings**, `0x000`–`0x3FF` | code |

The CPU reads and writes it over two bit-banged GPIO lines (I²C), seven bytes at a time; there is no file system,
just a flat 1 KB array.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **whole-unit dump** (`4F` reply / panel page `d` = 2) | the entire 1 KB EEPROM, sent as **147 blocks of 7 bytes packed into 8** (a continuous MSB-first bitstream), the last block ending with the ASCII marker `AllOK`. Unpacking the stream gives the raw 1 KB back. The panel's receive mode (page `d` = 1) loads such a dump back whole, from any unit ([midi-undocumented.md](midi-undocumented.md#loading-a-dump-back)) | code |
| C2 | a **preset** | one of 100 slots in that 1 KB (so on the order of ten bytes each): the algorithm number, its variation, the two Edit parameters, the two EQ values and the engine/mix flags. The per-slot byte layout was not separately decoded | code; inferred |
| C3 | the **settings** | the MIDI channel, Omni, and the controller and program-change modes; the `45` state reply exposes these and the store-enable flag (which is off at every power-on) ([midi-undocumented.md](midi-undocumented.md)) | code |
| C4 | unused bytes | `0x3EC`–`0x3EF` and `0x3F2`–`0x3FD` are never read or written by the stock program. On the unit we have, bytes never written read `0x66`, not `0xFF`. [Firmware 2.0](firmware-2.0.md) keeps its MIDI-menu page t at `0x3EC` and the tempo at `0x3ED`–`0x3EE` (the beat in 32 µs units, little-endian) | code; measured (`0x66`, 19 Dec 2026) |

Note the marker is `AllOK` as five ASCII bytes at the very end of the dump; it is the one printable string in the
whole image, and a way to tell a complete dump from a truncated one. The unit's own receiver does not check it,
so check it before loading a dump back.


# Behringer DSP1000P: menu map

The whole front panel of the DSP1000P, for software **REV 1.0a**. The states, the key handling and the power-on
modes are read from the code and checked against the user manual; **nothing was tried on a unit**, so every row
is tagged `code`, `documented` or `inferred`, never `measured`. The panel is a 2½-digit LED number with two L/R
level ladders and per-button LEDs; there is no text screen.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route dsp1000p STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | WHEEL | in `preset`, scrolls the preset 1–100; in a menu page, sets that page's value | program change | documented; code |
| P2 | EFFECT | selects the effect algorithm; also "any other key" that leaves the MIDI or Mix menu | CC 20 | documented; code |
| P3 | EDIT A | sets the first editable parameter of the preset (the delay time on the delay presets) | CC 23 | documented; code |
| P4 | EDIT B | sets the second editable parameter (feedback on the delay presets) | CC 24 | documented; code |
| P5 | EQ LO / EQ HI | set the low / high EQ of the preset; **pressed together, enter Mix mode** (the mix itself is CC 27) | CC 25 / CC 26 | documented; code |
| P6 | ENGINE L / ENGINE R | pick which channel EDIT A/B change; both together = COUPLE | CC 22 | documented; code |
| P7 | IN/OUT | bypass or mute; steps the pages inside the MIDI menu | CC 29 | documented; code |
| P8 | STORE | save to a preset (press, pick a location with the wheel, press again); starts a dump send or receive on the MIDI `d` page | CC 28 (store-enable on) | documented; code |
| P10 | VARIATION | picks a variation of the effect (1–32; on the delays, the range the delay time sits in) | CC 21 | documented; code |
| P9 | POWER | on/off; held key combinations at power-on select the modes below | none | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> preset
    off --> version
    off --> factory_reset
    preset --> store
    preset --> mix
    preset --> midi
    store --> preset
    mix --> preset
    midi --> preset
    midi --> receive
    receive --> off
    midi --> sending
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number 1–100 (a dot while a new one loads) | (home) | the preset (wheel); the algorithm (EFFECT); EDIT A/B, EQ LO/HI values; the engine side (ENGINE L/R/both); IN/OUT bypass | documented; code |
| S2 | `store` | the memory location to store to | `STORE` | the destination slot (wheel) | documented; code |
| S3 | `mix` | two dashes (External Mix) or a number 0–100 (Internal Mix) | `EQ LO+EQ HI` | the effect intensity (wheel, Internal Mix); hold both EQ keys ~2 s to toggle External/Internal | documented; code |
| S4 | `midi.channel` | a small `c` and the channel 1–16 (`-` = MIDI off) | `IN/OUT+STORE` | the MIDI channel (wheel) | documented; code |
| S5 | `midi.omni` | `O` and 0/1 | `IN/OUT+STORE, IN/OUT` | Omni on/off (wheel) | documented; code |
| S6 | `midi.controller` | `C` and 0–3 | `IN/OUT+STORE, IN/OUT x2` | controller mode (wheel) | documented; code |
| S7 | `midi.program` | `P` and 0–3 | `IN/OUT+STORE, IN/OUT x3` | program-change mode (wheel) | documented; code |
| S8 | `midi.store-enable` | `S` and 0/1 | `IN/OUT+STORE, IN/OUT x4` | whether CC 28 may overwrite a preset (wheel) | documented; code |
| S9 | `midi.dump` | `d` and 0/1/2 | `IN/OUT+STORE, IN/OUT x5` | the SysEx mode: 0 off, 1 receive, 2 send (wheel) | documented; code |
| S10 | `receive` | flashing dots, both level ladders lit | `IN/OUT+STORE, IN/OUT x5, STORE` | — (waits for a whole-unit dump; on its end the unit writes it and restarts) | documented; code |
| S11 | `sending` | audio muted while it transmits | `IN/OUT+STORE, IN/OUT x5, STORE` | — (sends the whole-unit dump) | documented; code |
| S12 | `version` | `1.0` | `power-on: EFFECT` | — (held until the key is released) | code |
| S13 | `factory-reset` | the preset numbers counting up | `power-on: EFFECT+STORE` | — (rewrites all 100 presets to defaults) | documented; code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| MV1 | `preset` | STORE | `store` | | none | documented; code |
| MV2 | `store` | STORE | `preset` | a location is shown | CC 28 (store-enable on) stores without the panel | documented; code |
| MV3 | `preset` | EQ LO+EQ HI | `mix` | | none | documented; code |
| MV4 | `mix` | EFFECT | `preset` | any other key leaves Mix mode | none | documented; inferred (the exact leave key) |
| MV5 | `preset` | IN/OUT+STORE | `midi.channel` | held ~2 s | none | documented; code |
| MV6 | `midi.*` | IN/OUT | next | steps to the next page | none | documented; code |
| MV7 | `midi.*` | EFFECT | `preset` | any other key leaves the MIDI menu | none | documented; code |
| MV8 | `midi.dump` | STORE | `receive` | the page shows 1 | none | documented; code |
| MV12 | `receive` | any key | off | while waiting: the unit restarts, nothing written | none | code |
| MV13 | `receive` | (a complete dump arrives) | off | the unit writes the dump and restarts | the dump itself | code |
| MV9 | `midi.dump` | STORE | `sending` | the page shows 2 | SysEx `4F` sends the same dump without the panel | documented; code |
| MV10 | off | power-on: EFFECT | `version` | held at switch-on | none | code |
| MV11 | off | power-on: EFFECT+STORE | `factory-reset` | held ~2 s at switch-on | none | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | back up the whole unit over MIDI | `midi.dump` | set the value to 2 and press STORE, or just send `4F` by SysEx | documented; code |
| T2 | reset all presets to factory defaults | `factory-reset` | hold EFFECT + STORE while switching on, ~2 s | documented; code |
| T3 | see the firmware version | `version` | hold EFFECT while switching on | code |
| T6 | restore a whole-unit dump | `receive` | set `midi.dump` to 1, press STORE, then play the dump in; a dump from any unit is accepted | code |
| T4 | let a sequencer overwrite presets by CC 28 | `midi.store-enable` | set it to 1 (it turns itself off at power-off) | documented; code |
| T5 | back up or restore presets as CCs | `midi.program`, `midi.controller`, `midi.store-enable` | back up: `P` = 1, `C` = 2 or 3, then send program changes; restore: `C` = 1 or 3, `S` = 1, then play the CCs back ([midi-documented.md](midi-documented.md#backing-up-and-restoring-presets-as-ccs)) | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `factory-reset` | rewrites all 100 user presets with the factory defaults — every stored preset is lost | documented; code |
| TC2 | `receive` | a completed dump overwrites **all** presets and the MIDI settings, with no checksum and no device check: a dump from another unit, or a damaged one that still ends in `F7`, is written as it stands | code |
| TC3 | `sending` | audio is muted for the whole transmission | documented |

Setting the `midi.store-enable` page to 1 is a further hazard that is not a navigation state: with it on, any CC 28
on the MIDI channel overwrites the preset at that controller value, so a stray controller can destroy presets
[documented]. It turns itself off at power-off. Visiting the page is harmless; only the value 1 is the risk.

## Remote navigation

**No.** Stock REV 1.0a firmware exposes no way for a script to drive the panel: there is no SysEx (or CC) that
presses a key, turns the wheel or opens a menu page, and none that reads the display. The only remote actions are
program change and CC 20–30 (which set values, not navigation) and the four query SysEx commands
([midi-undocumented.md](midi-undocumented.md)), none of which moves between the states above. A script therefore
cannot tell which state the unit is in, and cannot recover one that is lost at the panel. The ingredients for a
remote panel (a readable segment buffer, a writable key latch) exist in RAM but are reachable only from custom
firmware ([hardware.md](hardware.md)).

## Open questions

- How Mix mode is left (MV4 assumes "any other key", as the MIDI menu documents for itself).
- The manual calls the MIDI menu five pages in one place and then describes the sixth (`d`); the code has all
  six.


# Behringer DSP1000P: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer Pro DSP1000P User's Manual (English) | Version 1.0, October 1998 | Behringer's product page lists it as legacy with no download; an archived copy at [archive.org](https://archive.org/download/manualzilla-id-7351810/7351810.pdf) | the MIDI chart and controller table, the key combinations, the MIDI menu pages, the effect algorithms |

## Firmware builds read

The program EPROM is not published by anyone; it was dumped from the chip on the bench. Images are never in this
repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | REV 1.0a, as read (a 27C256 read as a 27C512, two identical 32 KB halves) | 65,536 bytes | `574af63105dc22ba25d8feb7f3d77ab1df6ea5cf3eb0263e30471687863330d4` | dumped off the chip |
| B2 | REV 1.0a, the real 32 KB, D3/D4 un-crossed (the one read here) | 32,768 bytes | `5d110c465c5845a90e4f76900cb6d9c8007db6078e375a9329470c9910058715` | B1's first half with data bits 3 and 4 swapped back |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | An EPROM programmer | reading the socketed chip |
| T2 | A short Python filter | swapping data bits 3 and 4 back (the board's scramble) |
| T3 | Ghidra 12.2 with its built-in 8051 processor | decompiling the 32 KB image |
| T4 | [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) (its instruction list and host interface), with a short Python disassembler built on its instruction table | identifying the DSP and reading its programs |
| T5 | [SDCC](https://sdcc.sourceforge.net/)'s `sdas8051` assembler and `sdld` linker | building [firmware 2.0](firmware-2.0.md) |
| T6 | A Python emulator of the board (8051 core, the DSP's host port, the EEPROM, display, keys and UART) | testing 2.0 off line before burning: every DSP program load compared word for word with stock |
| T7 | An EPROM programmer, a MIDI interface and a 48 kHz audio interface | burning 2.0, and the on-unit tests (19 Dec 2026) |
| T8 | [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) | the host side of 2.0's monitor, and the patcher |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | no public reverse-engineering of the DSP1000P firmware or its SysEx was located; its sibling the DSP2024P appears in Behringer EPROM-dump collections such as [dbwbp.com](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps), which confirmed the shared data-line scramble |
