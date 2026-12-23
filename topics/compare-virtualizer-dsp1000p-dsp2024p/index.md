# The Behringer Virtualizer Pro: DSP1000P and DSP2024P firmware compared

Two Behringer effects units share a name, a processor family and a circuit idea: an 8051-family microcontroller that runs
the panel and loads programs into a Texas Instruments TMS57002 audio DSP.

| ID | Unit | Program read | What it is |
|---|---|---|---|
| M1 | [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) | REV 1.0a, 32 KB | 32 effects, a numeric display, one data wheel |
| M2 | [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) | version 1.01, 128 KB | 71 effects, a four-letter display, six encoders |

Both programs were read from EPROM images, routine by routine and DSP program by DSP program. The result: **the
DSP2024P keeps the DSP1000P's bottom layer and replaces almost everything the user meets.** About 15 % of the DSP1000P's
8051 code has a direct counterpart in the DSP2024P, where it makes up about 5 % of a program three times the size. Of the
DSP2024P's 25 effect programs, two are clearly reworked DSP1000P programs. [code]

Everything here is read from the code; none of it was tried on a unit.

## How much 8051 code is shared

The measure is runs of equal instructions, with RAM addresses, code addresses and table addresses left out, so a routine
that only moved still counts. The control is an unrelated 8051 program, the [QuadraVerb Plus](https://wiki.jamtronix.com/quadraverb/index.md)'s.

| ID | Runs of at least | Share of DSP1000P code | Share of DSP2024P code | DSP1000P against the control |
|---|---|---|---|---|
| B1 | 12 instructions | 15.3 % | 5.0 % | 0.5 % |
| B2 | 16 instructions | 13.5 % | 4.4 % | 0 |

The DSP1000P has about 15.3 KB of 8051 code, the DSP2024P about 46 KB. The longest stretch of identical bytes is 153, in
the floating-point library. [code]

## What was carried over

| ID | Routine | DSP1000P | DSP2024P | How close | Tag |
|---|---|---|---|---|---|
| R1 | 8-to-7-bit packing for SysEx, and back | `0x1B7A`, `0x1B91` | `0x1862`, `0x1879` | identical bytes | code |
| R2 | integer arithmetic and table look-up | `0x1BB0`–`0x1C5E` | `0x1E97`–`0x1FC9` | every instruction | code |
| R3 | floating point: compare, add, subtract, multiply, divide | `0x2882`–`0x2C1A` | `0x2239`–`0x25E3` | 502 of 529 instructions | code |
| R4 | DSP host port: load a program, load coefficients, write a parameter | `0x1E0A`, `0x2864`, `0x1E4D` | `0x2029`, `0x221B`, `0x20A7` | every instruction | code |
| R5 | DSP host port: read a word | `0x1E9F` | `0x20F3` | 91 %: the ready signal moved from the bus to a port pin | code |
| R6 | serial EEPROM driver | `0x2D3F` | `0x270D` | 95 %, on the same two pins | code |
| R7 | SysEx reply sender | `0x1533` | `0x142A` | every instruction | code |
| R8 | whole-unit dump, send and receive | `0x1726`, `0x1619` | `0x1449`, `0x150E` | 87 % each, with the same `AllOK` end marker | code |
| R9 | MIDI interrupt | `0x19CD` | `0x01EF` | 87 %; the receive buffer grew from 16 to 32 bytes | code |
| R10 | level-meter thresholds | `0x1D98` | `0x168B` | identical bytes | code |
| R11 | power-on test of the DSP's delay memory | `0x193A` | `0x175F` | the same test and pattern (`A5 5A`); only the message differs | code |

## What was rewritten

The timer interrupt that runs the display and keys aligns in only 16 % of its instructions. The panel, the controller
handling, the preset store and the code for each effect's parameters have no counterpart to speak of. [code]

| ID | Point | DSP1000P | DSP2024P | Tag |
|---|---|---|---|---|
| D1 | Program memory | 32 KB, one bank | two 64 KB banks: code in bank 0, only data in bank 1 | code |
| D2 | Effects, and the DSP programs behind them | 32, on 6 programs | 71, on 25 programs | code |
| D3 | Parameters of an effect | a variation number, two edits, two EQ bands and mix | four to six edits, two EQ bands and mix; no variation | code |
| D4 | Two engines | set for each effect, left and right | one global setting: series, series reversed or parallel | code |
| D5 | Display | digits | four letters | code |
| D6 | Wheel and encoders | one wheel, by interrupt | six encoders, polled | code |
| D7 | Factory presets | only written by a factory reset | 100 fixed ones in the EPROM, plus 100 defaults for the user bank | code |
| D8 | Preset record | 10 bytes, bit-packed and kept in two places | 10 plain bytes together | code |
| D9 | Preset memory | 1 KB serial EEPROM | the same | code |
| D10 | Controllers | CC 20–30 | CC 0 and 102–116 | code |
| D11 | SysEx commands | `40`, `44`, `45`, `4F`, model byte `07` | the same four, model byte `10` | code |
| D12 | Reply to `40` | `00 01 01` | `00 00 00` | code |
| D13 | Version display at power-on | hold EFFECT: `1.0` | hold STORE + COMPARE: `V 1.0` | code; inferred (the DSP2024P's key names) |
| D14 | Factory reset at power-on | hold EFFECT + STORE | hold PRESET + STORE: `INIT` | code; inferred (the DSP2024P's key names) |
| D15 | Delay-memory test fails | `rr`, and stops | `ERR9`, and stops | code |

**A DSP1000P dump will not load into a DSP2024P.** The model byte is refused, and the two store a preset differently (D8).
[code]

## The DSP programs

Both units run the TMS57002 at 46.875 kHz with the same host protocol and the same coefficient format. Two of the three
short utility programs are word for word the same: the one that clears the delay memory between effects and the one that
holds an incoming dump. The third, the power-on test, matches in 26 of 33 words. [code]

The effect programs were compared by their operations, addresses left out. That needs care, because any two effect
programs for this chip look somewhat alike: unrelated pairs align in up to about 60 %. Only pairs that also share long runs
and the same constants are called related here.

| ID | DSP2024P program | Comes from | Kept | Changed | Tag |
|---|---|---|---|---|---|
| E1 | Vocoder | the DSP1000P's vocoder | the design and its ten band centres, within about 1 % | 16 bands instead of 10: added at about 410, 680, 970, 1270, 1560 and 2240 Hz | code |
| E2 | Vocal and Tube Distortion | the DSP1000P's Vocal Distortion | a dozen filter and sweep constants, the envelope gate | two full chains, left and right, where the DSP1000P sums to mono; a new wave shaper | code |
| E3 | Stage and Spring reverbs | in part, the DSP1000P's reverb | the four output allpasses, equal in length to the sample (1124, 794, 1099 and 776 samples) | 6 long combs (55.9–110.6 ms) instead of 14 short ones (25.9–48.5 ms) | code |
| E4 | Gold Plate, Ambience, Gated and Reverse | only the gate | the gate's structure | a different reverb around it, without parallel combs | code |
| E5 | Early Reflections, Gate and three others | only the gate | the gate with the same three constants | everything else | code |

No copied code was found from the DSP1000P's delay, rotary or effect-and-reverb programs. That those effects were written
afresh is likely but [inferred].

Three habits changed across the board [code]:

| ID | Habit | DSP1000P | DSP2024P |
|---|---|---|---|
| H1 | Smoothing a turned parameter | no smoother in any DSP program; the 8051 ramps some values | a smoother inside 24 of the 25 programs |
| H2 | Rounding of products | never | in 23 of the 25 |
| H3 | Delay memory word | 16 bits throughout | 24 bits in ten programs, among them the choruses, flangers and pitch shifter |

The effect names are the DSP2024P's own four-letter labels, read out as the full names in the FX2000 manual, whose list
has the same order. [code; inferred (the full names)]

### Slips, old and new

| ID | Where | What | Tag |
|---|---|---|---|
| S1 | DSP1000P, effect-and-reverb program | one of its reverb combs is worked out and never heard | code |
| S2 | DSP2024P | S1 is gone with the comb bank it was in | code |
| S3 | DSP2024P, Stage and Spring | three of the six right-channel comb taps are fetched and never used; the right side reads the left side's taps in their place | code; inferred (that it is a slip) |
| S4 | DSP2024P, Room | the sixth parameter starts at 50, though its highest setting is 19 | code |

How any of these sounds has not been checked.

## What this says about the lineage

- The DSP2024P's source holds lines that only make sense in the DSP1000P's design. It still sets up an interrupt input that
  the DSP1000P uses for its wheel, though the DSP2024P uses that pin to switch EPROM banks. It also still jumps over an
  EEPROM check that is no longer there, so the jump goes to the next instruction. [code]
- That makes the DSP2024P's program a descendant of the DSP1000P's, or of a common ancestor. [inferred]
- The DSP1000P carries, unused, the decibel conversion that the DSP2024P uses, without the table it needs. So the shared
  layer may be a library older than both, or code may have travelled back; the images don't tell. [code; inferred]
- Custom 8051 code for one unit can't be moved to the other as it is: the addresses, the panel and the memory layout all
  differ. DSP programs are a better prospect, since the chip, the sample rate and the loading protocol are the same.
  [inferred]

## Method

The two images were descrambled (both boards cross data lines D3 and D4), split into code and data by following every
jump, call and jump table from the reset and interrupt vectors, and compared after removing addresses. The DSP programs
were found through the 8051 code that loads them, and disassembled with the instruction table from
[MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002); every word decodes. The
figures and the matches above were worked out a second time from the bytes, by a separate method, and only what both agree on is given. No
image is redistributed here; sizes and hashes are in each unit's `sources.md`.

Per-unit detail: [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) · [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md).
