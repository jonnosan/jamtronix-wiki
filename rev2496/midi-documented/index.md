# Behringer REV2496: documented MIDI implementation

What Behringer documents, restated in our own words. Nothing here has been tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| S1 | User manual, English, version 1.0 (Nov 2003), chapter 6 and the chart | channels, bank and program change, the dump from the panel, the SETUP MIDI page |
| S2 | MIDI implementation, Rev A (version 1.0, Jan 2004): the "Control Change" and "SysEx" documentation the manual points to | every NRPN with its range, the remote panel, the SysEx command set, the flash map |

Details and links in [sources.md](https://wiki.jamtronix.com/rev2496/sources/index.md).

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

All rows: documented (S2).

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
| X7 | `34 <block data>` | write a 256-byte flash block (the firmware update; [boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md)). After every 16 blocks the unit answers `35 <block hi> <block lo> <status>`: 0 written, 1 a block missing, 2 erase failed, 3 write failed | S2 | documented |
| X8 | `76` | request the screen: the answer is command `36` with 16 × 128 bytes (the 128 × 64 display, one bit a pixel) | S2 | documented |
| X9 | dump from the panel | SETUP MIDI page: EDIT D chooses ALL (every user memory) or EDIT (the current combination and both engines' settings); pressing EDIT D sends it | S1 | documented |
| X10 | receiving a dump | each memory is written back to the place it came from, at once, with no question; a whole dump replaces the USER bank | S1 | documented |

## Where the unit differs from the documents

| ID | Item | What was found | Tag |
|---|---|---|---|
| D1 | Effect NRPNs on 1.2 | an owner with two 1.2 units found that only COMPARE and BYPASS answered NRPNs; tap and the parameters did not ([Logic Users Group, 2013](https://logic-users-group.com/threads/midi-control-for-behringer-v-verb.7943/)). The emulator [joelanders/reflecticon](https://github.com/joelanders/reflecticon), running the 1.2 image, sets every parameter by NRPN and reports that the firmware passes each one to the running algorithm. Not settled | reported |
| D2 | Program numbering | [joelanders/reflecticon](https://github.com/joelanders/reflecticon) loads memory n with bank 0 or 1 by CC 0 alone and a program change of 1–100, as the chart says (not 0–99) | reported |
| D3 | Theater room types | the manual lists eight Theater ER types; a 2006 Cubase panel by Cubeast ([archive.org](https://archive.org/details/v-verb-panel)) lists seven; the MIDI implementation lists eight | documented; reported |
