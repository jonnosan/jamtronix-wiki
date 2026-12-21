# Behringer REV2496 V-Verb Pro

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer |
| I2 | Model(s) covered | the **REV2496 V-Verb Pro** (2003), a 1U two-engine reverb and effects unit. Behringer's own development name, on its schematics and on the I/O board, is "Ultraverb Pro" [documented; reported] |
| I3 | Firmware studied | the **1.2** update (a SysEx file) and the 512 KB flash image of a 1.2 unit. Only their container was read: how the update is packed and where it lands in flash. **No code has been disassembled.** Addresses in this folder are flash offsets |
| I4 | Units examined | none. Everything here comes from Behringer's documents and schematics, owners' reports, and the two files above |
| I5 | Findings as of | 18 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from Behringer's user manual (2003) and its separate MIDI implementation (Rev A, 2004): channels, bank and program change, every NRPN, the SysEx command set, a remote panel and a screen dump | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not yet studied (no code read). The documents already cover a remote panel and a screen read | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the chips, from Behringer's schematics and an owner's photos: ADSP-21161N SHARC, Triscend A7S (ARM7) controller, socketed 512 KB flash, CS4272 codec. The flash map is Behringer's; no runtime map yet | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update format decoded (it is the DEQ2496 V1's, with its own key); what it writes and what it never touches; the two known power-on keys | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | where presets, combinations and buffers live in flash; the preset records not decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | pages and moves from the manual; **a script can press every key, turn every encoder and read the screen back**, by Behringer's document (untried) | [menu-map.md](menu-map.md) |

## Main findings

1. **The front panel can be worked entirely over MIDI**: NRPNs 220–245 on the combination channel press each key and
   encoder and turn the five encoders, and SysEx command `76` returns the screen as a bitmap [documented]. Not tried on a
   unit.
2. **The firmware update is the DEQ2496 V1's format with the key `TZ'03REV2496`**: model byte `16`, 7/8 coding, the
   XOR key, a block number and checksum per 256 bytes, a 16-bit LFSR per 4 KB, and under all that the application still
   XOR'd with Behringer's 56-byte copyright text (2002 version). The checksum is the DEQ2496 V1's. Decoded, the 1.2
   update is byte-identical to the flash of a 1.2 unit where it writes [code].
3. **The update never writes the boot loader** (flash `0x00000`–`0x01FFF`, "REV2496 BOOTLOADER V1.1"), so a failed
   update can be sent again from it [code; inferred].
4. **The REV2496 and the DEQ2496 V1 share a controller and a firmware build, not a board**: both have a Triscend A7S
   (ARM7) and both applications open with the same ARM vector table, but the REV2496 has one ADSP-21161N where the
   DEQ2496 V1 has two ADSP-21065L [documented; reported; code].
5. **The whole unit has been emulated, real firmware and all**: [joelanders/reflecticon](https://github.com/joelanders/reflecticon)
   (`vverb/`) runs the 1.2 flash image on an ARM7 and a SHARC model, driven by program changes and NRPNs [reported].
6. **Two power-on keys are known**: STORE restores the factory presets, SETUP waits for an update [documented; reported].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Behringer REV2496: documented MIDI implementation

What Behringer documents, restated in our own words. Nothing here has been tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| S1 | User manual, English, version 1.0 (Nov 2003), chapter 6 and the chart | channels, bank and program change, the dump from the panel, the SETUP MIDI page |
| S2 | MIDI implementation, Rev A (version 1.0, Jan 2004): the "Control Change" and "SysEx" documentation the manual points to | every NRPN with its range, the remote panel, the SysEx command set, the flash map |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channels | three, each 1–16: **engine A**, **engine B** and **combination**, set on the SETUP MIDI page or by SysEx (`22`–`24`). A program change or NRPN on an engine's channel acts on that engine; setup, menu and remote-panel NRPNs go on the combination channel. No omni setting | documented |
| C2 | What is received and sent | SEND and RECEIVE are set apart on the SETUP MIDI page: off, program changes, controllers, SysEx, or a pair, or all | documented |
| C3 | Bank select | CC 0 then CC 32; bank 0 = ROM (factory, read-only), 1 = USER | documented |
| C4 | Program change | 1–100 within the bank. Engines share 200 memories (ROM 1–100, USER 101–200); combinations have their own 200 | documented |
| C5 | NRPN | CC 99 (number, high 7 bits), CC 98 (low 7 bits), then CC 6 and CC 38 (value, high and low 7 bits); CC 96 and 97 step the value up and down | documented |
| C6 | Running status | accepted, with a 2 s timeout | documented |
| C7 | Not used | notes, velocity, aftertouch, pitch bend, mode messages, system common, real time | documented |
| C8 | SysEx frame | `F0 00 20 32 <device> <model> <command> … F7`. Behringer's ID is `00 20 32`; the REV2496's model is `16`; model `7F` reaches any Behringer product, and `00` would start a longer model number | documented |
| C9 | SysEx device | the combination channel is the device number; `7F` reaches every unit | documented |

## Messages

### Program and bank

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `Bn 00 00`, `Bn 20 00`, `Cn pp` | load ROM memory pp (1–100) on the engine or combination whose channel is n | S1, S2 | documented |
| P2 | `Bn 00 00`, `Bn 20 01`, `Cn pp` | load USER memory pp (101–200 on the panel) | S1, S2 | documented |
| P3 | (program value 0) | not documented | S1 | documented (absent) |

### Effect parameters (NRPN, on the engine's channel)

The numbers are global: a parameter keeps its number in every algorithm that has it, and the others ignore it. "Raw"
is the 14-bit value sent, "Shown" the panel's value. Algorithms: 1 V-Verb, 2 Concert, 3 Cathedral, 4 Theater, 5 Gold
Plate, 6 Ambience, 7 Gated, 8 Reverse, 9 Delay, 10 XOver Delay, 11 Chorus/Flanger, 12 Phaser, 13 Tremolo, 14
Compressor. All rows documented (S2).

| ID | NRPN | Parameter | Raw | Shown | Algorithms |
|---|---|---|---|---|---|
| N1 | 0 | Dry | 0–71 | off, −60 to 0 dB (0.5 dB steps above −10) | 1–10 |
| N2 | 1 | FX level | 0–71 | as Dry | 1–10 |
| N3 | 2 | ER/REV balance | 0–100 | 0–100 % | 1–5 |
| N4 | 3 | ER predelay | 0–150 or 0–200 | ms | 1–4 |
| N5 | 4 | Reverb predelay | 0–150 or 0–200 | ms | 1–8 |
| N6 | 5, 6 | ER width, reverb width | 0–100 | % | 1 |
| N7 | 7 | ER type | 0–3 or 0–7 | the algorithm's room list | 1–4 |
| N8 | 8 | ER size | 0–99 | 1–100 | 1–4 |
| N9 | 9 | ER diffusion | 0–29 | 1–30 | 1–5 |
| N10 | 10–12 | ER or input low cut, high frequency, high gain | 0–200, 0–130, 0–40 | 10–500 Hz, 1–20 kHz, −30 to 0 dB | 1–8 |
| N11 | 13 | Mic distance | 0–4 | 1–5 | 1 |
| N12 | 14 | Material | 0–11 | twelve surfaces | 1 |
| N13 | 15 | Size | 0–99 | 1–100 | 1–8 |
| N14 | 16 | Decay | 0–100 | 0.1–20 s; the range depends on Size | 1–8 |
| N15 | 17 | Damping | 0–130 | 1–20 kHz | 2–5 |
| N16 | 18 | Diffusion | 0–29 | 1–30 | 1–8 |
| N17 | 19 | Spread | 0–49 | 1–50 | 2, 4, 6 |
| N18 | 20 | Attack | 0–29 or 0–50 | | 4, 7 |
| N19 | 21 | Density | 0–50 | | 7 |
| N20 | 22 | Rise | 0–50 | | 8 |
| N21 | 25, 26 | Bass multiplier, bass frequency | 0–100, 0–200 | ×0.25–×2, 10–500 Hz | 2–5, 7, 8 (frequency: 2, 3, 7, 8) |
| N22 | 27–29 | Modulation type (linear, random), depth, speed | 0–1, 0–49, 0–99 | | 1–5 (speed: 1) |
| N23 | 30–32 | Reverb low cut, high frequency, high gain | as N10 | | 1 |
| N24 | 33–35 | Low, mid, high decay multipliers | 0–100 | ×0.05–×10 | 1 |
| N25 | 36–38 | Low, mid, high crossovers | 0–400 | 20 Hz–20 kHz | 1 |
| N26 | 40–43 | Reflection gains 1–4 | 0–100 | % | 5 |
| N27 | 44–47 | Reflection balances 1–4 | 0–100 | 100 L to 100 R in steps of 2 | 5 |
| N28 | 48–51 | Reflection delays 1–4 | 0–500 | ms | 5 |
| N29 | 52–55 | Input EQ low frequency, low gain, high frequency, high gain | 0–200, 0–40, 0–130, 0–40 | 20–1000 Hz, dB, 1–20 kHz, dB | 9, 11 |
| N30 | 56–59 | Crossover low frequency, low slope, high frequency, high slope | 0–200, 0–2, 0–130, 0–2 | slopes 6, 12, 18 dB | 10 |
| N31 | 60–67 | Delay 1: predelay, delay, feedback, gain, low gain, mid gain, high gain, balance | | feedback −100 to +100 % | 9, 10 (band gains: 10) |
| N32 | 68–75 | Delay 2: the same eight | | | 9, 10 |
| N33 | 76–83 | Delay 3: the same eight | | | 10 |
| N34 | 84, 85 | Mix, output gain | 0–100, 0–24 | %, −6 to +6 dB | 11–13 |
| N35 | 86, 87 | Stereo spread; mode (stereo, quad, hexa, octa) | 0–100, 0–3 | | 11 |
| N36 | 88–94 | Stages (4–12), resonance, colour, low cut, high cut, resonance low cut, resonance high cut | | | 12 |
| N37 | 95 | Speed | 0–99 or 0–199 | | 11–13 |
| N38 | 96–100 | Mod delay, mod predelay, delay spread, pan mode (off, sync, random), pan speed | | | 11 |
| N39 | 101, 102 | Depth, range | | | 12 |
| N40 | 103 | Phase/spread (one control, two halves); phase on the Tremolo | 0–86; 0–72 | | 11–13 |
| N41 | 104 | LFO resonance modulation | 0–200 | −100 to +100 % | 12 |
| N42 | 105 | Wave | 0–50, 0–99 or 0–100 | | 11–13 |
| N43 | 106–108 | Feedback, LFO modulation by feedback, cross feed | | | 11 |
| N44 | 109–112 | Feedback EQ low frequency, low gain, high frequency, high gain | as N29 | | 9, 11 |
| N45 | 113–116 | Envelope: LFO modulation, attack, hold, release | | 10–1000 ms, 1–2000 ms, 10–1000 ms | 11–13 |
| N46 | 117–124 | Compressor threshold, ratio, knee, make-up gain, attack, hold, release, look-ahead | | | 14 |
| N47 | 125–132 | Compressor filter mode, frequency, gain, Q, transient, detector (peak, RMS 1–20 ms), crossover mode, crossover frequency | | | 14 |

### Combination and setup (NRPN, on the combination channel)

| ID | NRPN | Parameter | Raw | Source | Tag |
|---|---|---|---|---|---|
| N50 | 200 | Routing: parallel 1–6, serial 1–4 | 0–9 | S2 | documented |
| N51 | 201 | Master input: analog, digital | 0–1 | S2 | documented |
| N52 | 202 | Input mode: mono, stereo | 0–1 | S2 | documented |
| N53 | 203 | Wet/dry mix: internal, external | 0–1 | S2 | documented |
| N54 | 204 | LCD contrast | 0–15 | S2 | documented |
| N55 | 205 | Clock: 44.1, 48, 96 kHz, word clock, digital input | 0–4 | S2 | documented |
| N56 | 206 | Digital input: XLR, optical | 0–1 | S2 | documented |
| N57 | 207 | Dither: off, 24, 20, 16 bit, and the three with noise shaping | 0–6 | S2 | documented |
| N58 | 208 | Digital output format: S/PDIF, AES3 | 0–1 | S2 | documented |
| N59 | 209–212 | Gain trims: analog in, analog out, digital in, digital out | 0–24 (−6 to +6 dB) | S2 | documented |

### Remote panel (NRPN, on the combination channel; receive only)

Each acts as the panel control does. Keys and encoder pushes take the value 1; a turn's value is the number of steps.

| ID | NRPN | Control | Source | Tag |
|---|---|---|---|---|
| R1 | 220 | ENGINE A | S2 | documented |
| R2 | 221 | EDIT | S2 | documented |
| R3 | 222, 223 | PAGE ◄, PAGE ► | S2 | documented |
| R4 | 224 | ENGINE B | S2 | documented |
| R5 | 225 | GRAPH | S2 | documented |
| R6 | 226 | COMPARE: 0 off, 1 on. The only two remote rows not marked receive-only, so the unit probably sends them too | S2 | documented; inferred (sending) |
| R7 | 227 | BYPASS: 0 off, 1 on; as R6 | S2 | documented; inferred (sending) |
| R8 | 228 | COMBI. | S2 | documented |
| R9 | 229 | STORE | S2 | documented |
| R10 | 230 | SETUP | S2 | documented |
| R11 | 231 | OK/TAP | S2 | documented |
| R12 | 232–235 | push encoder A, B, C, D | S2 | documented |
| R13 | 236–240 | turn encoder A, B, C, D, PRESET to the left | S2 | documented |
| R14 | 241–245 | turn encoder A, B, C, D, PRESET to the right | S2 | documented |

### SysEx commands

| ID | Command | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `01` | identify: the answer is command `02` followed by ASCII text naming the product and its software version | S2 | documented |
| X2 | `20 <n hi> <n lo> <len> <data…>` | write an engine memory, accepted only for a USER memory; n = 0 writes the temporary edit buffer, which holds both engines and the combination | S2 | documented |
| X3 | `21 <n hi> <n lo> <len> <data…>` | write a combination, USER only | S2 | documented |
| X4 | `22`, `23`, `24` `<ch>` | set the channel (0–15) of engine A, engine B, combination | S2 | documented |
| X5 | `60 <n hi> <n lo>` | request an engine memory (0 = the edit buffer); the answer is `20` | S2 | documented |
| X6 | `61 <n hi> <n lo>` | request a combination; the answer is `21` | S2 | documented |
| X7 | `34 <block data>` | write a 256-byte flash block (the firmware update; [boot-and-firmware.md](boot-and-firmware.md)). After every 16 blocks the unit answers `35 <block hi> <block lo> <status>`: 0 written, 1 a block missing, 2 erase failed, 3 write failed | S2 | documented |
| X8 | `76` | request the screen: the answer is command `36` with 16 × 128 bytes (the 128 × 64 display, one bit a pixel) | S2 | documented |
| X9 | dump from the panel | SETUP MIDI page: EDIT D chooses ALL (every user memory) or EDIT (the current combination and both engines' settings); pressing EDIT D sends it | S1 | documented |
| X10 | receiving a dump | each memory is written back to the place it came from, at once, with no question; a whole dump replaces the USER bank | S1 | documented |

## Where the unit differs from the documents

| ID | Item | What was found | Tag |
|---|---|---|---|
| D1 | Effect NRPNs on 1.2 | an owner with two 1.2 units found that only COMPARE and BYPASS answered NRPNs; tap and the parameters did not ([Logic Users Group, 2013](https://logic-users-group.com/threads/midi-control-for-behringer-v-verb.7943/)). The emulator [joelanders/reflecticon](https://github.com/joelanders/reflecticon), running the 1.2 image, sets every parameter by NRPN and reports that the firmware passes each one to the running algorithm. Not settled | reported |
| D2 | Program numbering | [joelanders/reflecticon](https://github.com/joelanders/reflecticon) loads memory n with bank 0 or 1 by CC 0 alone and a program change of 1–100, as the chart says (not 0–99) | reported |
| D3 | Theater room types | the manual lists eight Theater ER types; a 2006 Cubase panel by Cubeast ([archive.org](https://archive.org/details/v-verb-panel)) lists seven; the MIDI implementation lists eight | documented; reported |


# Behringer REV2496: undocumented MIDI

Everything the firmware accepts or sends that no Behringer document describes.

## Summary

**Not yet studied.** No code has been read, so nothing undocumented has been found. The documented set is already
unusually wide: a remote panel (every key and encoder) and a screen dump are in Behringer's own MIDI implementation
([midi-documented.md](midi-documented.md)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | (none found yet) | | inferred (no code read) |

## How it was found

Nothing yet. The application is ARM7 code with the DSP's program inside it ([boot-and-firmware.md](boot-and-firmware.md)),
so a read would follow the controller's UART handler to its command table, as on the DEQ2496 [inferred].

## Open questions

- Does the running application accept `34` flash blocks, as the DEQ2496's does? That would make the update path a
  hazard for any script sending SysEx.
- What does `01` (identify) answer, word for word?
- Are there SysEx commands beyond the documented ones (the DEQ2496 has several more of the same family)?
- Do the effect NRPNs work on 1.2 ([midi-documented.md](midi-documented.md), D1)?
- Does the boot loader answer anything but `34`?


# Behringer REV2496: hardware

From Behringer's schematics (the "Ultraverb Pro" sets, revisions B and D, late 2003) and an owner's photos of a 1.2
unit. No unit examined here.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | one Analog Devices **ADSP-21161N** SHARC (32-bit floating point), 100 MHz grade, BGA | documented (schematic); reported (marking `ADSP-21161NKCA-100`, [owner's photos](https://sgerasimuk.blogspot.com/2022/11/behringer-v-verb-pro-rev2496-rev-12.html)) |
| H2 | Controller | **Triscend TA7S04** (the A7S family: an ARM7TDMI core with configurable logic), 208-pin QFP | documented (schematic); reported (marking `TA7S04-60QC`) |
| H3 | Program flash | SST **39SF040**, 512 KB, 5 V, in a DIP-32 socket; a 1.2 unit's carries a paper label "REV2496 Ver1.2" | documented; reported |
| H4 | RAM | three 1M × 16 SDRAMs: two as the DSP's 32-bit bank, one for the controller | documented |
| H5 | Converters | one Cirrus Logic **CS4272** stereo codec, 24-bit, up to 96 kHz | documented (schematic) |
| H6 | Digital I/O | Cirrus **CS8416** receiver (XLR or optical in) and **CS8406** transmitter (XLR and optical out); AES/EBU or S/PDIF chosen in SETUP; BNC word clock in, locked by a 74HCT4046 PLL | documented |
| H7 | Clocks | 24.576 and 22.5792 MHz audio crystals; one 25 MHz oscillator drives both the DSP and the controller | documented |
| H8 | Display | 128 × 64 graphic LCD, two controller halves (left and right); contrast from a 4-bit resistor DAC | documented; reported (controller type, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| H9 | Panel | 12 keys, four push encoders, one large encoder, 32 LEDs, read and driven over one serial chain (three 74HC165, four 74HC595) | documented |
| H10 | MIDI | DIN in (H11L1 opto), out and thru, on the controller's UART | documented; reported (UART, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| H11 | Power | internal switch-mode supply feeding the DSP board on a 7-pin header: ±15 V, +5 V, +3.3 V, and a raw feed for a 7805; LM317 regulators make the DSP and controller core rails | documented; inferred (the core voltages, from the resistor values) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Triscend TA7S04 | controller: panel chain, LCD, MIDI, flash, the DSP's boot and control | — | documented |
| C2 | ADSP-21161N | audio DSP; its boot pins are strapped for booting from the controller over SPI | — | documented (straps); inferred (SPI-slave boot from them); reported ([joelanders/reflecticon](https://github.com/joelanders/reflecticon): the controller boots the DSP over the host link) |
| C3 | SST 39SF040 | program, presets, combinations, settings | flash `0x00000`–`0x7FFFF` (map below) | documented |
| C4 | CS4272, CS8416, CS8406 | audio I/O | — | documented |
| C5 | MCP809 | reset supervisor | — | documented |

The DEQ2496 V1 has the same controller but **two ADSP-21065L** DSPs, so the two units share a firmware platform, not
a board ([deq2496/hardware.md](../deq2496/hardware.md)) [documented; reported].

## Memory map

Only the flash is mapped: Behringer's MIDI implementation numbers its 256-byte blocks [documented]; the update file
fills the application area up to `0x4DFFF` [code].

| ID | Flash range | Contents | Tag |
|---|---|---|---|
| M1 | `0x00000`–`0x01FFF` | boot loader | documented; code (its strings) |
| M2 | `0x02000`–`0x5BFFF` | application (1.2 fills `0x02000`–`0x4DFFF`), with the DSP's program inside it | documented; code; reported (the DSP program, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| M3 | `0x5C000`–`0x5FFFF` | combinations | documented |
| M4 | `0x60000`–`0x67FFF` | presets | documented |
| M5 | `0x68000`–`0x69FFF` | temporary buffers | documented; code (two units' reads differ only in `0x68000`–`0x693FF`) |
| M6 | `0x6A000`–`0x7FFFF` | hardware configuration | documented |

## Sources

Behringer's schematic sets "REV2496F Ultraverb Pro" rev B (analog I/O, digital I/O and MIDI, front panel) and
"REV2496 Ultraverb Pro" rev D (codec and clocks, DSP, controller and power), and an owner's teardown photos (details in
[sources.md](sources.md)). There is no service manual.


# Behringer REV2496: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Versions | **1.1** and **1.2**; 1.2 is the last. No release notes for either have been found. The start screen shows the version | reported; documented (the start screen) |
| F2 | Distribution | never on Behringer's site in any archived capture checked (2004, 2009); Behringer support sent the 1.2 update as a SysEx file and a raw 512 KB flash image to owners who asked (2013) | reported ([audiofanzine](https://en.audiofanzine.com/behringer/forums/t.8273,v-verb-pro-rev-2496-firmware-update-how-to.html)) |
| F3 | Where it lives | the socketed 512 KB flash ([hardware.md](hardware.md)); flash map in [hardware.md](hardware.md#memory-map) | documented |
| F4 | Update file | 1,218 SysEx messages `F0 00 20 32 7F 16 34 … F7` (device `7F`, model `16`, command `34`), 304 bytes each. The first and last carry display text instead of flash data (block number `FF00`): "FIRMWARE UPDATE" and "CYCLE POWER !" | code; documented (the `FF00` text block) |
| F5 | Layers, outermost first | **7/8 coding** (seven bytes, then one byte holding their top bits); **XOR with the 12-byte key `TZ'03REV2496`**, whose text shows through the zero padding of the text messages as `REV2496TZ'03…`; then a **block number** (16 bits), a **checksum** and **256 data bytes**; then a **16-bit LFSR XOR per 4 KB**, seeded by the 4 KB block's number. These are the layers of the DEQ2496 update ([deq2496/boot-and-firmware.md](../deq2496/boot-and-firmware.md)) with this unit's own key | code |
| F6 | Checksum | the DEQ2496's homebrew checksum over the 256 data bytes **without its final XOR with `0xBF`**: all 1,218 messages pass. Behringer's document calls it a CRC-8 over the block number and the data; that form does not match. The DEQ2496 V1 update uses the same form as this one | code |
| F7 | What reaches flash | the application, still XOR'd with Behringer's 56-byte text `- ORIGINAL BEHRINGER CODE - COPYRIGHT 2002 - BGER/TZ - ` and a NUL, the DEQ2496 V1's key. With that removed, it starts with a length word (`0x4BA1C`), a check word, then an **ARM exception vector table** (`ea00001b`, then `eafffffe` five times): byte for byte the opening of the DEQ2496 V1 1.4 application | code |
| F8 | Fidelity | the 76 decoded 4 KB blocks (`0x02000`–`0x4DFFF`) are **identical to the same range of the flash read from a 1.2 unit** | code |

## Boot sequence

The controller starts from the boot loader at the bottom of flash, which loads the application; the application
boots the DSP over its serial link ([joelanders/reflecticon](https://github.com/joelanders/reflecticon) reports that
order from running the image) [reported; inferred]. The boot loader's own texts name it and its states:
"REV2496 BOOTLOADER V1.1", "WAITING...", "UNSUPPORTED FLASH TYPE!", "WRITE MAY NOT WORK!", "FIRMWARE DATA NOT FOUND",
"PLEASE UPDATE!", "STACK FAULT, SYSTEM HALTED!" [code: strings only].

The start screen shows the model and software version, then the unit loads the memory last used [documented].

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | STORE | asks, then puts back the factory presets: **every user memory is overwritten** | documented |
| K2 | SETUP | update mode: the display waits for data; send the update file, then switch off and on | reported (owners' accounts; the boot loader's "WAITING..." fits) |
| K3 | anything else | no test mode, version screen or settings reset is documented or reported | — |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | hold SETUP at power-on, send the `.syx` (owners report about ten minutes), then power-cycle; the start screen then shows the new version. Owners warn against cheap USB MIDI cables | reported |
| U2 | Per 4 KB | after the sixteenth 256-byte block the unit erases and writes the 4 KB, and answers `35` with the block number and a status (0 written, 1 a block missing, 2 erase failed, 3 write failed) | documented |
| U3 | What it writes | `0x02000`–`0x4DFFF` only (76 × 4 KB). **The boot loader (`0x00000`–`0x01FFF`) is never written**, nor are the presets, combinations or settings | code |
| U4 | Recovery | since the boot loader survives, a failed update can be sent again from update mode | inferred (from U3); no failed-update reports found |
| U5 | Custom firmware | feasible in principle: every layer is known and the checksum holds, so a changed application can be packed the same way | inferred |

## Open questions

- Other power-on keys (a factory test, as on the DEQ2496).
- Whether the running application, not only the boot loader, accepts `34` blocks.
- What 1.1 and 1.2 changed.
- The boot loader's own update protocol (which commands it answers), and whether it can be rewritten at all.


# Behringer REV2496: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](boot-and-firmware.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | the 512 KB flash, `0x5C000`–`0x5FFFF` | combinations: ROM 1–100 (factory) and USER 101–200 | SysEx `21` / `61`; the panel's store | documented |
| S2 | the same flash, `0x60000`–`0x67FFF` | engine memories: ROM 1–100 and USER 101–200 | SysEx `20` / `60` | documented |
| S3 | the same flash, `0x68000`–`0x69FFF` | temporary buffers: the edit buffer (both engines and the combination); two units' reads differ only here | SysEx `20` / `60` with memory 0 | documented; code (the difference) |
| S4 | the same flash, `0x6A000`–`0x7FFFF` | hardware configuration | flash blocks only | documented |

There is no removable medium and no battery-backed RAM: everything the user stores is in the program flash
[documented].

## Formats

Not decoded. Behringer documents the dump frames (memory number, a length byte, then the data) but not the records
themselves ([midi-documented.md](midi-documented.md)). A memory stores its algorithm and that algorithm's
parameters, a 12-character name, and nothing else; a combination stores the routing, two memory numbers and each
engine's four quick parameters [documented]. The algorithm of a memory can't be changed: the 14 algorithms are ROM
memories 1–14 [documented].


# Behringer REV2496: menu map

Every page of the front panel and what moves between them, from Behringer's user manual (2003) and MIDI
implementation (2004), for firmware 1.0 to 1.2: the manual names no version, and none of this has been checked on a
unit. The map is complete for the levels, menus and power-on modes the manual describes; the EDIT tabs are the
same four page slots for every algorithm, with their names and contents in a table under States. By the MIDI
implementation, a script can press every key and turn every encoder, and read the screen back.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route rev2496 STATE` prints a
route.

## Panel

"Remote" is an NRPN number, sent on the **combination** channel: CC 99 = number ÷ 128, CC 98 = the rest, then CC 6
and CC 38 carry the value (1 for a key; for a turn, the number of steps) [documented].

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | ENGINE A | engine A's recall level: its memory and four quick parameters. Also leaves SETUP and STORE, and drops a memory number turned but not loaded | NRPN 220 | documented |
| C2 | ENGINE B | the same for engine B | NRPN 224 | documented |
| C3 | COMBI. | the combination's recall level; also leaves SETUP and STORE | NRPN 228 | documented |
| C4 | EDIT | all parameters of the engine shown, or the combination's routing and levels | NRPN 221 | documented |
| C5 | GRAPH | the graphic page that goes with the EDIT tab shown; again to go back | NRPN 225 | documented |
| C6 | PAGE ◄, PAGE ► | previous and next page (at most four) of EDIT, GRAPH or SETUP | NRPN 222, 223 | documented |
| C7 | COMPARE | the stored memory against the edit; while lit, editing is locked | NRPN 226 (0 off, 1 on) | documented |
| C8 | BYPASS | effects off (dry signal) with WET/DRY MIX internal; the outputs muted with it external | NRPN 227 (0 off, 1 on) | documented |
| C9 | STORE | opens the store page; on it, stores. Held at power-on: factory reset | NRPN 229 | documented |
| C10 | SETUP | the global settings, four pages | NRPN 230 | documented |
| C11 | OK/TAP | loads the memory number turned to; confirms; tapped, sets the tempo of parameters marked T (the average of four taps) | NRPN 231 | documented |
| C12 | A, B, C, D | push encoders under the screen: turn to change the value labelled above; push to switch between two stacked values, to apply a SETUP value, to mute in COMBI EDIT, and on the SETUP MIDI page to dump | turn: NRPN 236–239 (left), 241–244 (right); push: NRPN 232–235 | documented |
| C13 | PRESET | the large wheel: memory number, routing in COMBI EDIT, destination in STORE | NRPN 240 (left), 245 (right) | documented |
| C14 | POWER | mains switch | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> recall_a: power on
    off --> boot_update: SETUP held
    off --> boot_reset: STORE held
    boot_reset --> recall: OK/TAP
    recall_a --> recall_b: ENGINE B
    recall_a --> recall_combi: COMBI.
    recall_a --> edit: EDIT
    edit --> graph: GRAPH
    graph --> edit: GRAPH
    recall_combi --> combi_edit: EDIT
    recall_a --> store: STORE
    store --> recall: OK/TAP twice
    recall_a --> setup: SETUP
    setup --> recall_a: ENGINE A
```

## States

The unit starts on the memory last used [documented]; which level it shows is not said, so `recall.a` stands as home.
`edit.1`–`edit.4` are the EDIT tabs of the engine whose recall page you came from, and `graph.1`–`graph.4` their
graphic pages; an algorithm has two to four tabs (table E). The screen's left edge shows A, B or A+B for the engine or
combination in hand, and an E once something is edited [documented].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `recall.a` | a routing sketch, `BANK ROM` or `USER` and the number, the memory's name and algorithm; four parameters over A–D | (home) | PRESET then OK/TAP: memory. A–D: the quick parameters (D is always the output level) | documented |
| S2 | `recall.b` | as `recall.a`, for engine B | ENGINE B | as `recall.a` | documented |
| S3 | `recall.combi` | A+B; routing sketch; combination number and name; engine A's algorithm over A–B, engine B's over C–D | COMBI. | PRESET then OK/TAP: combination. A–D: two quick parameters per engine | documented |
| S4 | `edit.1` | the tab bar along the top (the open tab inverted), the algorithm's name, two rows of four values | EDIT | A–D: the four values of the row in hand; push: the other row | documented |
| S5 | `edit.2` | the second tab | EDIT, PAGE ► | as `edit.1` | documented |
| S6 | `edit.3` | the third tab (four-tab algorithms and the three-tab ones) | EDIT, PAGE ► x2 | as `edit.1` | documented |
| S7 | `edit.4` | the fourth tab (four-tab algorithms) | EDIT, PAGE ► x3 | as `edit.1` | documented |
| S8 | `graph.1` | the same tab bar over a graph of the tab's settings, up to four values on A–D | EDIT, GRAPH | A–D | documented (one is pictured; which tabs have a graph is not said) |
| S9 | `graph.2` | the second tab's graph | EDIT, PAGE ►, GRAPH | A–D | documented; inferred (that each tab has one) |
| S10 | `graph.3` | the third tab's graph | EDIT, PAGE ► x2, GRAPH | A–D | documented; inferred |
| S11 | `graph.4` | the fourth tab's graph | EDIT, PAGE ► x3, GRAPH | A–D | documented; inferred |
| S12 | `combi.edit` | `ROUTING` and its name; the combination's name; two level values per engine | COMBI., EDIT | PRESET then OK/TAP: routing (parallel 1–6, serial 1–4). A–D: dry and FX level of each engine; push: mute it until you leave | documented |
| S13 | `store.name` | `STORE ENGINE A`, `STORE ENGINE B` or `STORE COMBINATION`; a character table; the destination number and name | STORE | PRESET or A: destination; B: cursor; C, D: the character | documented |
| S14 | `store.confirm` | `OVERWRITE` and the destination's name, with a question mark | STORE, OK/TAP | — | documented |
| S15 | `setup.io` | tabs `I/O DIGI GAIN MIDI`, `SETUP`; the sample rate | SETUP | A: master input; B: input mode; C: wet/dry mix; D: LCD contrast. Some values apply only when their encoder is pushed | documented |
| S16 | `setup.digi` | the second SETUP tab | SETUP, PAGE ► | A: clock; B: digital input; C: dither; D: output format | documented |
| S17 | `setup.gain` | the third SETUP tab | SETUP, PAGE ► x2 | A–D: analog in, analog out, digital in, digital out (±6 dB) | documented |
| S18 | `setup.midi` | the fourth SETUP tab | SETUP, PAGE ► x3 | top row A–C: the engine A, engine B and combination channels; bottom row B: SEND, C: RECEIVE, D: dump ALL or EDIT; push D: dump | documented |
| S19 | `boot.reset` | a question: restore the factory presets? | power-on: STORE | — | documented |
| S20 | `boot.update` | the boot loader waiting for an update | power-on: SETUP | — | reported |

### Table E: EDIT tabs per algorithm

| ID | Algorithm | Tab 1 | Tab 2 | Tab 3 | Tab 4 | Tag |
|---|---|---|---|---|---|---|
| E1 | V-Verb | MIX | ER | RV1 | RV2 | documented |
| E2 | Concert, Cathedral, Theater | MIX | ER | REV | MOD | documented |
| E3 | Gold Plate | REV | EQ | ER1 | ER2 | documented |
| E4 | Ambience, Gated, Reverse | REV | EQ | — | — | documented |
| E5 | Delay | MIX | DL1 | DL2 | FDB | documented |
| E6 | XOver Delay | MIX | DL1 | DL2 | DL3 | documented |
| E7 | Chorus/Flanger | MIX | LFO | FDB | ENV | documented |
| E8 | Phaser | MIX | LFO | ENV | — | documented |
| E9 | Tremolo | LFO | ENV | — | — | documented |
| E10 | Compressor | DYN | FLT | — | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `recall.*` | the memory last used | none | documented |
| M2 | `off` | power-on: STORE | `boot.reset` | | none | documented |
| M3 | `off` | power-on: SETUP | `boot.update` | | none | reported |
| M4 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | ENGINE A | `recall.a` | leaves STORE without storing | `NRPN 220` | documented |
| M5 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | ENGINE B | `recall.b` | | `NRPN 224` | documented |
| M6 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*`, `setup.*` | COMBI. | `recall.combi` | | `NRPN 228` | documented |
| M7 | `recall.a`, `recall.b` | EDIT | `edit.1` | | `NRPN 221` | documented |
| M8 | `recall.combi` | EDIT | `combi.edit` | | `NRPN 221` | documented |
| M9 | `edit.*`, `setup.*` | PAGE ► | next | past the algorithm's last tab: not documented | `NRPN 223` | documented |
| M10 | `edit.*`, `setup.*` | PAGE ◄ | prev | | `NRPN 222` | documented |
| M11 | `edit.*` | GRAPH | `graph.=` | | `NRPN 225` | documented |
| M12 | `graph.*` | GRAPH | `edit.=` | | `NRPN 225` | documented |
| M13 | `recall.*`, `edit.*`, `graph.*`, `combi.edit` | STORE | `store.name` | | `NRPN 229` | documented |
| M14 | `store.name` | OK/TAP | `store.confirm` | STORE does the same | `NRPN 231` | documented |
| M15 | `store.confirm` | OK/TAP | `recall.*` | stores, over the destination | `NRPN 231` | documented |
| M16 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `store.*` | SETUP | `setup.io` | whether SETUP reopens its last page is not documented | `NRPN 230` | documented |
| M17 | `recall.*` | OK/TAP | same | after PRESET is turned: loads that memory; otherwise taps the tempo | `NRPN 231`; or bank select and program change | documented |
| M18 | `combi.edit` | OK/TAP | same | after PRESET is turned: the routing | `NRPN 231` | documented |
| M19 | `setup.midi` | D push | same | sends the dump chosen on D | `NRPN 235` | documented |
| M20 | `recall.*`, `edit.*`, `graph.*`, `combi.edit` | COMPARE | same | the stored memory sounds and editing locks; again to return | `NRPN 226` | documented |
| M21 | `recall.*`, `edit.*`, `graph.*`, `combi.edit`, `setup.*` | BYPASS | same | toggles | `NRPN 227` | documented |
| M22 | `boot.reset` | OK/TAP | `recall.*` | factory presets restored. How to decline is not documented | none | documented |
| M23 | `boot.update` | POWER | `off` | after the update has been sent, or to abandon waiting | none | reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a memory on one engine | `recall.a` or `recall.b` | PRESET, OK/TAP; or bank select and program change on that engine's channel | documented |
| T2 | Load an algorithm afresh | `recall.a` or `recall.b` | ROM memories 1–14 are the 14 algorithms in order | documented |
| T3 | Choose the routing | `combi.edit` | PRESET, OK/TAP; store the combination to keep it | documented |
| T4 | Store an edit | `store.name` | PRESET for the destination, B and C/D for the name, OK/TAP, OK/TAP | documented |
| T5 | Set the MIDI channels | `setup.midi` | A, B, C (top row); or SysEx `22`–`24` | documented |
| T6 | Let a script work the unit | `setup.midi` | RECEIVE to a setting that includes controllers and SysEx (ALL ON) | documented |
| T7 | Back up every user memory | `setup.midi` | SEND with SysEx, D to ALL, push D | documented |
| T8 | Use the digital input | `setup.io`, then `setup.digi` | A: master input digital; then the clock from the digital input and the connector | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `boot.reset`, M22 | every user memory is replaced by the factory set | documented |
| H2 | M15 | the destination memory is overwritten | documented |
| H3 | `boot.update` | waits for flash blocks; only a power cycle leaves it | reported |
| H4 | a dump received (SysEx 20 or 21) | written at once with no question; a whole dump replaces the USER bank | documented |
| H5 | SysEx 34 | writes flash. Never send it except as an update | documented |
| H6 | BYPASS with WET/DRY MIX external | mutes the outputs entirely | documented |

## Remote navigation

**Yes, by Behringer's document: every key and encoder can be worked by NRPN, and the screen can be read back** —
but none of it has been tried on a unit, and an owner reports that NRPNs other than COMPARE and BYPASS did nothing on
1.2 ([midi-documented.md](midi-documented.md), D1). It needs RECEIVE set to include controllers (and SysEx, for the
screen) by hand on `setup.midi`.

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Press**: NRPN 220–235 with the value 1, on the combination channel ([midi-documented.md](midi-documented.md), R1–R12). **Turn**: NRPN 236–245, the value being the number of steps | documented |
| N2 | **Where am I**: SysEx `F0 00 20 32 7F 16 76 F7`; the answer, command `36`, is the 128 × 64 screen, 16 × 128 bytes. The tab bar names the page; an inverted tab is the one open | documented (the message); inferred (reading the page from the picture) |
| N3 | **Lost**: ENGINE A (NRPN 220) leaves every menu, unstored edits stay in the edit buffer | documented |
| N4 | **Values without the panel**: every parameter has its own NRPN on the engine's channel, so a script need not walk the pages to set one | documented |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `boot.update` | waits for flash data | no: only by a key held at power-on | power cycle | reported |
| X2 | `boot.reset` | a question at power-on | no | OK/TAP (which resets); a way to decline is not documented | documented |

## Open questions

- Every page here comes from the manual; none has been seen on a unit.
- Whether PAGE stops at the last tab or goes round, and whether EDIT and SETUP reopen the page last used.
- Which EDIT tabs have a GRAPH page.
- How to decline the factory-reset question.
- Whether the remote-panel NRPNs work on 1.2.


# Behringer REV2496: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | REV2496 user manual (English) | version 1.0, November 2003 | Behringer's own copy, archived: [web.archive.org](https://web.archive.org/web/20091229164934/http://www.behringer.com:80/EN/downloads/pdf/REV2496_P0255_M_EN.pdf) | panel, pages, MIDI chart, dump, specifications, power-on STORE |
| D2 | REV2496 MIDI Implementation | Rev A (version 1.0, January 2004) | a dealer's copy, archived: [web.archive.org](https://web.archive.org/web/20170611050735/http://c3.zzounds.com:80/media/REV2496_MIDI_Implementation_Rev_A-3ac81c2c19f3efdc7bbecccc38a74560.pdf) | every NRPN, the remote panel, the SysEx commands, the flash map |
| D3 | REV2496 preset sheet | Rev A | [web.archive.org](https://web.archive.org/web/20170611050741/http://c3.zzounds.com:80/media/REV2496_PresetSheet_Rev_A-8fad0a9066adddce694ea3073f402d5d.pdf) | the factory memories |
| D4 | REV2496 specification sheet | Rev A | [web.archive.org](https://web.archive.org/web/20170611050311/http://c3.zzounds.com:80/media/REV2496_ENG_Rev_A_Specs-e2ded07a794c771e319b89d4fbe2274b.pdf) | specifications |
| D5 | Schematic "REV2496F Ultraverb Pro" (analog I/O; digital I/O and MIDI; front panel) | revision B, 22 Oct 2003 | Behringer's drawings, posted in a [GroupDIY thread](https://groupdiy.com/threads/behringer-v-verb-rev2496-schematics-needed.55083/) | panel hardware, MIDI, I/O |
| D6 | Schematic "REV2496 Ultraverb Pro" (codec, digital I/O, clocks; DSP; controller and power) | revision D, 24 Nov 2003 | the same thread | the chips, boot straps, flash, power |
| D7 | Owner's teardown photos of a 1.2 unit | November 2022 | [sgerasimuk.blogspot.com](https://sgerasimuk.blogspot.com/2022/11/behringer-v-verb-pro-rev2496-rev-12.html) | chip markings, the flash label, the start screen |
| D8 | Sound On Sound review, Paul White | August 2004 | [soundonsound.com](https://www.soundonsound.com/reviews/behringer-rev2496-v-verb-pro) | specifications |
| D9 | Owners' threads on the update | 2013 | [audiofanzine](https://en.audiofanzine.com/behringer/forums/t.8273,v-verb-pro-rev-2496-firmware-update-how-to.html); [Logic Users Group](https://logic-users-group.com/threads/midi-control-for-behringer-v-verb.7943/) | distribution, procedure, NRPN on 1.2 |
| D10 | Repair threads | 2011, 2017 | [GroupDIY 46228](https://groupdiy.com/threads/behringer-rev2496-repair.46228/), [GroupDIY 66438](https://groupdiy.com/threads/behringer-v-verb-pro-2496-not-passing-signal.66438/) | boards and faults |

## Firmware builds read

Neither file is on Behringer's site; Behringer support sent both to owners on request, and they are passed around in
firmware archives. Check your own copy against these. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.2 update, `.syx` | 370,272 bytes | `07283ecd849e1e67c1e35db881639e64607220c42281c5d9b15afe077c8f81c3` | the copy Behringer support sends, from a firmware archive |
| B2 | 1.2 flash image, 512 KB | 524,288 bytes | `51dc201ea23a9467524285261b3563e46421d54b42b448b0860be8f753eee8e3` | the same package |
| B3 | a second 1.2 unit's flash, read from the chip | 524,288 bytes | `1f504971042a01885d65c802ca0e5e22c85b9ca0e0d55db781608d588781c050` | an owner's read, shared in a firmware archive; differs from B2 only in the temporary buffers |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python unpacker (the DEQ2496's, with this unit's model byte and key) | the layers in [boot-and-firmware.md](boot-and-firmware.md) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [joelanders/reflecticon](https://github.com/joelanders/reflecticon) (folder `vverb/`) | an emulation of the whole unit that runs the 1.2 flash image (ARM7 and SHARC models), as a plugin driven by program changes and NRPNs; notes on the boot order, the panel chain, the LCD and NRPN handling |
| P2 | [Cubeast's V-Verb panel for Cubase](https://archive.org/details/v-verb-panel) (2006) | every parameter as an NRPN, the factory memory names |
| P3 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) | the same SysEx family on the DEQ2496 (nothing for this model) |
