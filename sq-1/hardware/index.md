# Korg SQ-1: hardware

## I/O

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

## Memory map

Not known: no firmware has been read, and the part number (which sets the flash and RAM sizes) is not
published.

## Sources

[sources.md](https://wiki.jamtronix.com/sq-1/sources/index.md): Korg's documents D1–D4 for the specifications; [Auxren's teardown](https://www.auxren.com/2015/08/inside-korg-sq1.html) and
[betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) for the chips; Infineon's FM3 documents D5–D6 for the family.
