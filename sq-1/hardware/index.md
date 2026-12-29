# Korg SQ-1: hardware

## I/O

All rows: documented (Korg's documents D1–D4), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | CV A OUT | out | 3.5 mm TS | CV (pitch) | 1, 2 or 5 V (V/oct) or 8 V (Hz/V) |
| IO2 | GATE A OUT | out | 3.5 mm TS | gate, about 10 V | polarity + or − |
| IO3 | CV B OUT | out | 3.5 mm TS | CV (pitch) | as IO1 |
| IO4 | GATE B OUT | out | 3.5 mm TS | gate, about 10 V | |
| IO5 | SYNC IN | in | 3.5 mm TS | clock pulses | up to 20 V |
| IO6 | SYNC OUT | out | 3.5 mm TS | clock pulses, 5 V, 15 ms | |
| IO7 | littleBits OUT | out | 3.5 mm TS | signal for littleBits modules | |
| IO8 | MIDI OUT | out | 3.5 mm TRS | MIDI | DIN adapter included |
| IO9 | USB | in, out | USB (type not stated) | USB-MIDI, bus power, OS update | **powers the whole unit: runs on USB alone** (or 2 × AA) |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry data (MIDI, files, CV and gate levels), dotted arrows control.

### Physical: chips and sockets

The sequencer is in the microcontroller; CV and gate are analogue levels. No schematic: the processor family is from a teardown, and how the knobs, CV and jacks reach it is inferred.

```mermaid
flowchart LR
  usb(["USB"]):::ext <--> cpu["FM3 microcontroller"]:::dig
  knob(["16 knobs, SPEED, DUTY"]):::ext --> adc["knob reading"]:::conv --> cpu
  btn(["buttons, mode selector"]):::ext -.-> cpu
  cpu -.-> led["LEDs"]:::dig
  si(["SYNC IN"]):::ext -.-> cpu
  cpu --> so(["SYNC OUT, MIDI OUT"]):::ext
  cpu --> cvc["CV circuit, not known"]:::conv --> cv(["CV A, B OUT"]):::ext
  cpu --> gc["gate drivers, boost supply"]:::ana --> g(["GATE A, B OUT, littleBits"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the FM3 microcontroller, stock firmware

No firmware has been read: this is the behaviour Korg's documents describe.

```mermaid
flowchart LR
  clk["clock: SYNC IN, else USB, else SPEED"]:::dig -.-> seq["2 x 8 step sequencer, 8 modes"]:::dig
  knob(["step knobs"]):::ext --> sc["range and scale"]:::dig
  btn(["step buttons: gate, active, slide"]):::ext -.-> seq
  seq -.-> sc --> cv(["CV A, B"]):::ext
  seq -.-> gate["gate length"]:::dig --> g(["GATE A, B"]):::ext
  seq --> midi["MIDI notes, clock, start, stop"]:::dig --> mo(["MIDI OUT, USB"]):::ext
  usb(["USB in: notes"]):::ext --> m2c["MIDI to CV, while stopped"]:::dig --> cv
  m2c --> g
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sequencer | two rows of 8 steps, run in one of 8 modes | digital, FM3 | documented |
| K2 | CV | 1, 2 or 5 V (V/oct) or 8 V (Hz/V), with optional scale quantising | digital, then a converter | documented; inferred (the converter) |
| K3 | Gate | about 10 V, polarity selectable | analogue | documented |
| K4 | Clock | SYNC IN wins over USB clock; otherwise the SPEED knob | digital | documented |
| K5 | MIDI | sent only while it is the clock master; received notes drive CV and gate | digital | documented |
| K6 | Sound source | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Sequencer | 2 channels (A, B) × 8 steps, a knob and a lit button per step; 8 sequencer modes on a rotary selector; SPEED and DUTY knobs | documented |
| H2 | CV OUT A, B | 3.5 mm mono; range 1 V, 2 V, 5 V (V/oct) or 8 V (Hz/V, three octaves), set per channel | documented |
| H3 | GATE OUT A, B | 3.5 mm mono; about 10 V; polarity + or −, set globally | documented |
| H4 | SYNC IN, SYNC OUT | 3.5 mm mono. In: up to 20 V, advances the steps on each pulse (clock only, no start/stop). Out: a 5 V pulse, 15 ms, at the start of each step. Polarity (rise or fall) set globally | documented |
| H5 | littleBits OUT | 3.5 mm mono, for littleBits modules; works with either gate polarity | documented |
| H6 | MIDI OUT | 3.5 mm stereo (TRS); adapter to DIN included | documented |
| H7 | USB | USB-MIDI device (class compliant on macOS; Korg offers a Windows driver), bus power, and the documented OS update path | documented |
| H8 | Power | 2 × AA (about 5 hours on alkalines) or USB bus power; auto power-off after about 4 hours not running (can be disabled). The FUNCTION button blinks when the batteries are low | documented |
| H9 | Size, weight | 193 × 84 × 63 mm, 641 g without batteries | documented |

## Chips

| ID | Part | What it does | Tag |
|---|---|---|---|
| C1 | Cypress/Spansion **FM3**, 32-bit ARM Cortex-M3; part number not published | the whole sequencer, MIDI and USB; the firmware is in its own flash | reported ([Auxren](https://www.auxren.com/2015/08/inside-korg-sq1.html)) |
| C2 | Main board **KLM-3441**, panel board **KLM-3442A** | silkscreen names | reported ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md), read off Auxren's photo) |
| C3 | An **unpopulated 6-pad header** beside the microcontroller's crystal | possibly the SWD debug port; not traced | reported ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)); inferred (its purpose) |
| C4 | How the CV is made (the microcontroller's DAC, PWM or an external DAC) | not known | — |
| C5 | Supply | an inductor near the microcontroller suggests a boost converter for the 10 V gate and 8 V CV from two AA cells | inferred ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)) |

The [Auxren](https://www.auxren.com/2015/08/inside-korg-sq1.html) write-up notes that nearly all the sequencing is done in
the microcontroller, so mods that change sequencing need the firmware, not the board (reported). Board-level mods
that leave the firmware alone are known, such as an external start/stop input made by pulsing the START/STOP button
from a one-shot timer ([Audiostry](https://www.audiostry.com/post/korg-sq-1-mod-start-stop-control)) (reported).

Opening the case, as [Auxren's later mod write-up](http://www.auxren.com/2017/12/how-to-bananafy-korg-sq-1.html)
describes it: pull off the mode selector knob, remove four cross-head screws on the sides and four hex screws on the
top; two battery wires join the halves, and six screws hold the main board (reported; not tried by us).

## Memory map

Not known: no firmware has been read, and the part number (which sets the flash and RAM sizes) is not
published.

## Sources

[sources.md](https://wiki.jamtronix.com/sq-1/sources/index.md): Korg's documents D1–D4 for the specifications; [Auxren's teardown](https://www.auxren.com/2015/08/inside-korg-sq1.html) and
[betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) for the chips; Infineon's FM3 documents D5–D6 for the family.
