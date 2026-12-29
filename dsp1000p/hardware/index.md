# Behringer DSP1000P: hardware

From the code (the REV 1.0a program EPROM) and the board. There is no schematic; chip roles come from how the
firmware drives them.

## I/O

All rows: documented (the DSP1000P user's manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R (XLR) | in | 2 × XLR | mono balanced each | 60 kΩ, max +16 dBu; unbalanced use allowed |
| IO2 | Inputs L, R (jack) | in | 2 × 1/4" TRS | mono balanced each | Wired parallel with the XLRs |
| IO3 | Outputs L, R (XLR) | out | 2 × XLR | mono balanced each | 60 Ω, max +16 dBu |
| IO4 | Outputs L, R (jack) | out | 2 × 1/4" TRS | mono balanced each | Wired parallel with the XLRs |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO8 | Mains | in | IEC | mains power | Fuse holder selects voltage |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

One DSP makes all of the sound; the CPU only loads and steers it. The analogue circuits have not been traced.

```mermaid
flowchart LR
  i([Inputs L, R]):::ext --> pre["input stage"]:::ana --> ad["A/D, 20-bit"]:::conv --> dsp["DSP, TMS57002"]:::dig
  dsp <--> mem["delay DRAM, 512K x 16 bits"]:::dig
  dsp --> da["D/A, 20-bit"]:::conv --> out["output stage"]:::ana --> o([Outputs L, R]):::ext
  ctl([MIDI, keys, wheel]):::ext -.-> cpu["CPU, 8032 class"]:::dig
  rom["program EPROM, 32 KB"]:::dig -.-> cpu
  ee["EEPROM, 1 KB"]:::dig -.-> cpu
  cpu -.->|"program, coefficients"| dsp
  dsp -.->|"meters"| cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

One of six programs at a time ([details](#what-the-dsp-programs-do)). Around each: EQ, a dry and wet mix, and meters on the inputs.

```mermaid
flowchart LR
  subgraph DSP["TMS57002, one program loaded"]
    direction LR
    in["input"]:::dig --> r["reverbs: 14 combs, 4 allpasses, gate"]:::dig --> eq["EQ, mix"]:::dig
    in --> dl["delay, pitch, flanger, chorus, tremolo: 2 delay lines"]:::dig --> eq
    in --> er["effect with a 12-comb reverb"]:::dig --> eq
    in --> vo["vocoder: 10 bands"]:::dig --> eq
    in --> vd["vocal distortion: gate, clip, 2 delay lines"]:::dig --> eq
    in --> ro["rotary: crossover, rotor, horn"]:::dig --> eq
  end
  eq --> da["D/A"]:::conv
  class DSP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

**[Firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md)** loads the stock DSP programs unchanged, so both diagrams above still hold. It adds control: tempo sync, freeze, tap tempo.

**[VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md)** ([virtualizer-303](https://github.com/jonnosan/virtualizer-303)) replaces everything: the DSP becomes a sound source. The physical diagram stays the same. This is its full bass voice; other programs put a shorter one beside a drum kit.

```mermaid
flowchart LR
  o1["oscillator: saw or square"]:::dig --> f["resonant low-pass"]:::dig --> a["amplifier"]:::dig --> dr["drive"]:::dig --> de["delay"]:::dig --> l["OUT L"]:::conv
  o2["second oscillator"]:::dig --> f
  o2 --> r["OUT R"]:::conv
  li["live input"]:::dig --> f
  e["envelope, accent"]:::dig -.-> f & a
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Its drums are computed, with no samples:

```mermaid
flowchart LR
  n["606 or 808 kit: oscillators, noise"]:::dig --> v["level of each drum"]:::dig --> p["pan, or one output"]:::dig --> o["D/A"]:::conv
  e["decay envelopes"]:::dig -.-> v
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | Stock and 2.0 | virtualizer-303 | Made in | Tag |
|---|---|---|---|---|---|
| BB1 | Sound source | none: it processes its inputs | oscillators and noise, or the live input | digital, DSP | code |
| BB2 | Filter | low and high shelving EQ; band-passes in the vocoder; a crossover in the rotary | resonant low-pass, the 303's | digital, DSP | code |
| BB3 | Delay memory | reverbs, delays and modulation effects | the bass voice's delay | digital, DRAM on the DSP | code |
| BB4 | LFOs | in the DSP programs, up to three | in the CPU | digital | code |
| BB5 | Envelopes | only the gate, the reverse swell and the followers | filter, amplifier, accent, one for each drum | digital | code |
| BB6 | Distortion | hard clip in vocal distortion, one-sided clip in the rotary | drive | digital, DSP | code |
| BB7 | Conversion | 20-bit, 46.875 kHz, stereo in and out | the same | converter | documented; measured 21 Dec 2026 (the rate) |
| BB8 | Input and output stages | not traced | the same | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor | an 8051-family MCU, **8032-class** (256 bytes on-chip RAM, runs from the external program EPROM; it has the 8032's Timer2, which stock leaves unused) | code (the SFR use, the 256-byte RAM use, external code fetch); measured 19 Dec 2026 (Timer2 counts); measured 21 Dec 2026 (the RAM above `0x7F` is there up to `0xFF`) |
| H2 | Clock | 12 MHz (Timer 1 reload `0xFF` gives the 31250-baud MIDI rate; Timer 0 ≈ a 1 ms tick) | code |
| H3 | Program memory | a 32 KB EPROM, socketed, 28-pin DIP, labelled "DSP1000P REV 1.0a" | code (the image); the socket observed |
| H4 | CPU RAM | 256 bytes on-chip; **no external RAM** (every `MOVX` is memory-mapped I/O, never a RAM) | code |
| H5 | Non-volatile store | a 1 KB I²C serial EEPROM, bit-banged, holding all 100 presets and the settings (0x000–0x3FF) | code |
| H6 | Audio engine | a **TI TMS57002** audio DSP, driven over a host port on the CPU's external bus; identified from the code (the tests under [DSP programs](#dsp-programs)), not read off the chip; it runs TMS57002 programs of our own ([on the chip](#the-dsp-chip-measured)). The sibling DSP2024P's chip is a TMS57002 too | code (the part identified from the code, not seen); measured 21 Dec 2026 (runs new TMS57002 programs) |
| H7 | Display | a 2½-digit 7-segment LED readout plus two 8-LED L/R level ladders and per-button LEDs, all multiplexed from one segment buffer ([which bit is which LED](#leds)) | code; measured 22 Dec 2026 |
| H8 | Panel input | a 10-button key matrix on port P1 and a quadrature data wheel on the two external-interrupt pins | code; measured 22 Dec 2026 |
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
| C3 | TI TMS57002 audio DSP | all audio processing; 1 MB of DRAM delay memory (512K 16-bit words) | external bus, host port at XDATA `0x00`/`0x10`/`0x20` | code (identified from the code, not seen) |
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
how the combinations arise [code]. The ten single-key codes K1–K10 were each read on a unit as the key was pressed
[measured 22 Dec 2026]:

All rows: measured 22 Dec 2026 (the single keys K1–K10); the combinations code, unless a row says otherwise.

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

Where they sit, to the right of the wheel [documented]:

All rows: documented (the user's manual), unless a row says otherwise.

| ID | Row | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| R1 | top | EFFECT | ENGINE L | EDIT A | EQ HI | IN/OUT |
| R2 | bottom | VARIATION | ENGINE R | EDIT B | EQ LO | STORE |

Turning the wheel clockwise reads as P3.3 (external interrupt 1's pin) high at the step on P3.2, and counts up
[measured 21 Dec 2026].

## LEDs

Every key has an LED. The display buffer in internal RAM is one byte per strobe, and **a 0 bit lights**. Found by
lighting one bit at a time on a unit:

| ID | Byte | Bits | Lights | Tag |
|---|---|---|---|---|
| L1 | `0x45`, `0x46` | 0–6 = segments a–g, 7 = the point | the left and right digit; `0x44` is the half digit (1 and the minus) | code; measured 21 Dec 2026 (the digits and letters come out right) |
| L2 | `0x47` | — | no key LED | measured 22 Dec 2026 |
| L3 | `0x48` | 0, 1, 2, 3 | EQ HI, EQ LO, EDIT B, EDIT A | measured 22 Dec 2026 |
| L4 | `0x49` | 0, 1, 2, 3, 4, 5 | STORE, IN/OUT, VARIATION, EFFECT, ENGINE R, ENGINE L | measured 22 Dec 2026 |
| L5 | `0x4A` | 0 (bottom) to 7 (top) | the **right** level ladder | measured 22 Dec 2026 |
| L6 | `0x4B` | 0 (bottom) to 7 (top) | the **left** level ladder | measured 22 Dec 2026 |

`0x49` bit 1, the IN/OUT LED, is the one the firmware blinks when MIDI arrives [code].

## DSP programs

The DSP is loaded over the host port: a coefficient table (256 words of 4 bytes, stored sparse as runs of
`[index, count, data]`, the rest zero) and a program (258 words of 3 bytes). Six effect programs fill the end of
the EPROM [code]:

All rows: code (REV 1.0a), unless a row says otherwise.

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

### The DSP chip, measured

From small TMS57002 programs of our own, assembled from the instruction table in
[MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) and run on a unit through
replacement firmware:

| ID | Finding | Tag |
|---|---|---|
| Q1 | one pass per sample at **46,875 samples a second** | measured 21 Dec 2026 |
| Q2 | a taken `bioz` is a real branch: with no host read waiting it jumps to its target, which has to be the program's `idle`. Aimed at an earlier word, the program loops there and runs many passes per sample. The stock programs all aim it at `idle` | measured 21 Dec 2026 |
| Q3 | the delay memory needs **about 14 instruction slots** between a `wre` and a `rde`, and between the `rde` and the `srbd`; with 2–4, the read returns all ones. Other instructions can run in those slots. Stock's boot test waits 14 | measured 21 Dec 2026 |
| Q4 | the delay memory keeps 16 bits of a word, and read addresses up to 234,375 samples (5 s) work | measured 21 Dec 2026 |
| Q5 | a 32-bit coefficient-memory `add` wraps in the overflow mode stock sets at the start of a program | measured 21 Dec 2026 |
| Q6 | a parameter write (`0xEA`) is stored **when the running program reads that address**. A write to an address the program never reads stays stuck, and **the next write is stored with its data, wholly or in part**. So write only addresses that the running program reads, or read the address back over the host port after such a write: that clears it (60 of 60 following writes right). The stuck value itself is lost: the address keeps its old one. A program load (command `0x66`) leaves the parameters as they are | measured 22–23 Dec 2026 |
| Q7 | for programs built from saturating stores, multiply-accumulates over the rotating data memory, `lirk`, `abs`, `smhc` and `sfmo` shifts, MAME's instruction semantics give the chip's output: average level within 1 dB and the same spectrum | measured 22 Dec 2026 |
| Q8 | with the rear switch at +4 dBu, an input reads about 5.3 dB above the same unit's output: a full-scale output clips the input | measured 21 Dec 2026 |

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

All rows: code (REV 1.0a's DSP programs), unless a row says otherwise.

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

## Related models

The **DSP1200P Modulizer Pro is the same machine with a different program EPROM**, according to people who have opened and
modified both. No DSP1200P was examined for this page.

| ID | Model | How it relates to the DSP1000P | Tag |
|---|---|---|---|
| V1 | DSP1200P (Modulizer Pro) | identical inside apart from the program EPROM. A modification kit puts both programs on one EPROM of twice the size, with a switch, and runs either in either unit; the switch may only be moved with the power off | reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html), [their kit](https://www.circuitbenders.co.uk/forsale/behringulizer/B2000.html)) |
| V2 | DSP1200P (Modulizer Pro) | the two manuals' specification tables agree on every item: 20-bit converters, 46.875 kHz, inputs and outputs, display, 10 W, size and weight | documented ([DSP1200P manual](https://www.deepsonic.ch/deep/docs_manuals/behringer_dsp1200p_rev_d_manual.pdf), November 1998, against the DSP1000P's, October 1998) |
| V3 | DSP1000 (without the P) | not quite the same: it runs the DSP1000P's and DSP1200P's programs, but the reverbs crackle | reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html)) |
| V4 | DSP1024P and DSP1224P | the later pair, related to each other in the same way; their programs differ from the DSP1000P's and DSP1200P's, and the kit for them is a separate one | reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html), [their kit](https://www.circuitbenders.co.uk/forsale/behringulizer/B2000.html)) |
| V5 | [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) | a later design with about 15 % of the DSP1000P's 8051 code ([compared](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md)) | code |

If V1 holds, a DSP1200P's EPROM has the same crossed data lines, and custom firmware for the DSP1000P, such as
[virtualizer-303](https://github.com/jonnosan/virtualizer-303), would run in a DSP1200P [inferred; not tried].

## Sources

No schematic or service manual was used; everything here is from the firmware and the board (details in
[sources.md](https://wiki.jamtronix.com/dsp1000p/sources/index.md)).
