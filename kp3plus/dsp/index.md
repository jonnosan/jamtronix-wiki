# KP3+: inside the DSP

How the effects run: the kernel, the five effect slots, how the pad reaches them, and the delay memory. For firmware
**1.04**. Read from the program the H8S loads into the TMS320VC5501 and from the H8S code that feeds it; what was
checked on a unit is tagged measured. Addresses are **DSP word addresses** unless marked H8S.

## Programs in the flash

All DSP code is in the H8S's flash, in Korg's own compressed blocks (magic `PZ55`): 226 of them, each with its unpacked
size, packed size and a 16-bit sum of the unpacked bytes. [code]

| ID | Program | Runs | Loaded at | Entry (byte) | Tag |
|---|---|---|---|---|---|
| PG1 | kernel | in normal use | word `0x80`, `0x7F00` bytes | `0x5764` | code |
| PG2 | "thru" | power-on with PROGRAM MEMORY 2 | word `0x80`, `0x7F00` bytes | `0x46C0` | code |
| PG3 | memory test | power-on with PROGRAM MEMORY 1 | word `0x80`, `0xFF00` bytes | `0x4158` | code |
| PG4 | effect overlays | loaded into the slots as programs change | see the slots | | code |
| PG5 | 150 program records, 256 bytes each | not code: which effects, levels and pad mapping | H8S RAM `0xFFBB80` | | code |

## Audio

| ID | Fact | Tag |
|---|---|---|
| AU1 | 48,000 Hz, in blocks of 4 stereo frames | code |
| AU2 | a sample is a 32-bit signed word, most significant half at the even address | code |
| AU3 | input left and right at `0x1C52` and `0x1C54`, a second copy at `0x1C56` and `0x1C58`; output at `0x1C72` and `0x1C74` | code |
| AU4 | the input peak is at `0x06DB`, copied to H8S `0xFFE478`. The input a slot sees is **half** the level this word shows | code; measured 26 Dec 2026 |

## The five effect slots

An effect program is a chain of up to five small programs. Each frame the kernel calls the code of every slot whose flag is not zero. [code]

| ID | Slot | Code | Data (XAR2) | Work RAM (XAR3) | Output bus | Flag | Tag |
|---|---|---|---|---|---|---|---|
| SL0 | 0 | `0x3800` | `0x0C00` | `0x1100` | `0x1C92` | `0x1D34` | code |
| SL1 | 1 | `0x3000` | `0x0800` | `0x1200` | `0x1CB2` | `0x1D35` | code; measured 26 Dec 2026 |
| SL2 | 2 | `0x3200` | `0x0900` | `0x1300` | `0x1CD2` | `0x1D36` | code |
| SL3 | 3 | `0x3400` | `0x0A00` | `0x1400` | `0x1CF2` | `0x1D37` | code |
| SL4 | 4 | `0x3600` | `0x0B00` | `0x1500` | `0x1D12` | `0x1D38` | code |

Code is `0x200` words, data and work RAM `0x100` each. Types `0x40` and up are double size and take the next slot too.

**The head of a data block**, the same for most types:

| ID | Word | What | Tag |
|---|---|---|---|
| DH1 | 0–2 | address of the first source, then the steps to the second and third | code |
| DH2 | 3–5 | gains in use | code |
| DH3 | 6, 7 | smoothing of the gains | code |
| DH4 | 8, 9 | target gains, 0 to `0x7FFF` | code |
| DH5 | `0x0A` | address of the slot's output bus: left at +0, right at +2 | code |

**A slot runs any code written into it.** With SysEx `0x59` ([midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md#messages), U1) writing the words, on a
unit running 1.04: a 7-word pass-through in slot 1 gave the input at its output and ignored the pad, and a 17-word hard
clipper with its limit taken from pad X gave the calculated level and third harmonic within 0.1 dB at three pad positions. A
program change puts the stock effect back. [measured 26 Dec 2026] A 135-word beat repeat put in the looper's place under program 104 (Slice Loop) recorded continuously and, with the pad down, repeated the last half beat at the period the code sets [measured 26 Dec 2026, left channel].

[kpand0ra](https://kpand0ra.jamtronix.com) builds on this: it loads whole effects into slot 1, and has a kit for writing them ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#an-unofficial-firmware-kpand0ra)).

## Effect types

A slot's type number picks its overlay, through the H8S table of start routines at `0x27994`. The names are inferred from the programs that use each type.

| ID | Type | Words | Programs using it | What | Tag |
|---|---|---|---|---|---|
| TY1 | `0x01` | 505 | 26 | compressor | code; inferred (name) |
| TY2 | `0x02` | 844 | 86 | filter | code; inferred (name) |
| TY3 | `0x03`, `0x19` | 583, 433 | 33, 21 | band split and isolator | code; inferred (name) |
| TY4 | `0x04`, `0x06` | 340, 643 | 4, 2 | in the distortion programs | code; inferred (name) |
| TY5 | `0x05`, `0x45` | 418, 418 | 1, 1 | 4-band and 8-band EQ | code; inferred (name) |
| TY6 | `0x07` | 435 | 9 | decimator | code; inferred (name) |
| TY7 | `0x08`, `0x10` | 750 | 17, 0 | delay | code; inferred (name) |
| TY8 | `0x09`, `0x0A` | 533 | 1, 26 | delay with more taps | code; inferred (name) |
| TY9 | `0x0D` | 633 | 6 | tape-style echo | code; inferred (name) |
| TY10 | `0x0F` | 696 | 12 | flanger | code; inferred (name) |
| TY11 | `0x11` | 392 | 7 | phaser | code; inferred (name) |
| TY12 | `0x12` | 263 | 8 | auto pan and slicer | code; inferred (name) |
| TY13 | `0x13` | 342 | 2 | ring modulator | code; inferred (name) |
| TY14 | `0x14`, `0x15` | 709, 562 | 4, 6 | pitch shifter; grain shifter | code; inferred (name) |
| TY15 | `0x16` | 296 | 18 | oscillator and noise | code; inferred (name) |
| TY16 | `0x18` | 531 | 7 | shuttle, vinyl and rewind loops | code; inferred (name) |
| TY17 | `0x1A` | 337 | 2 | gate | code; inferred (name) |
| TY18 | `0x1B`, `0x1C`, `0x1D` | 113 | 4, 2, 5 | sample playing | code; inferred (name) |
| TY19 | `0x1E` | 344 | 12 | not settled | code |
| TY20 | `0x23` | 988 | 1 | ducking compressor | code; inferred (name) |
| TY21 | `0x25` | 836 | 4 | vinyl brake | code; inferred (name) |
| TY22 | `0x40`, `0x41` | 559, 438 | 11, 3 | reverb; gate reverb | code; inferred (name) |
| TY23 | `0x42` | 842 | 3 | reverse delay | code; inferred (name) |
| TY24 | `0x43` | 28 | 5 | vocoder | code; inferred (name) |
| TY25 | `0x44` | 1,363 | 6 | drum patterns | code; inferred (name) |
| TY26 | `0x47` | 1,444 | 16 | looper | code; inferred (name) |
| TY27 | `0x0E` | 747 | 1 | used by Yoi Yoi | code |
| TY28 | `0x0B`, `0x0C`, `0x17`, `0x27` | 718, 747, 425, 812 | 0 | **complete effects that no stock program uses** | code |
| TY29 | `0x1F`–`0x22`, `0x24`, `0x26`, `0x46` | none | 0 | empty numbers | code |

The heaviest stock program by instruction count is VowelFilt, about 1,360 instructions a frame in its slots; Compressor runs
about 210. [code]

## Pad and knobs

A program record holds a **controller matrix** of 16 rows. A controller's value, 0 to 127, is scaled between the row's low
and high value and given to the type's parameter routine, which writes a word into the slot's data block. The effect just
reads that word. [code]

| ID | Record bytes | What | Tag |
|---|---|---|---|
| PR1 | `0x00`–`0x0B` | the long name, up to ten characters, then `0A 00` | code |
| PR2 | `0x0C`–`0x28` | levels, output and LFOs, partly understood | code |
| PR3 | `0x29`–`0x2D` | effect type of slots 0 to 4; 0 = empty | code |
| PR4 | `0x2E`–`0x4B` | three sources with a gain, per slot | code |
| PR5 | `0x4C`–`0xAF` | 20 parameters per slot | code |
| PR6 | `0xB0`–`0xFF` | the matrix: controller, group, parameter, low and high | code |

Controllers: 1 LEVEL, 2 FX DEPTH, 3 touch, 4 pad X, 5 pad Y, 6 and 7 X above and below the centre, 8 and 9 the same for Y, 10 the mean
of X and Y. [code]

## Tempo

The tempo times 10 is the H8S word `0xFFE4B6` (1453 read on a unit showing 145.3 BPM). The H8S turns it into periods and writes
those into the DSP, again at each change. No beat position reaches the DSP, so an effect's phase starts at the touch.
[code; the word measured 26 Dec 2026]

## Delay memory

A 16-bit SDRAM on the DSP's external bus, from word `0x8000`. Each slot has its own region of `0x44000` words, 2.90 seconds of
16-bit stereo. [code]

| ID | Slot | Region starts at word | Tag |
|---|---|---|---|
| DM1 | 0 | `0x118000` | code; measured 26 Dec 2026 |
| DM2 | 1 | `0x8000` | code; measured 26 Dec 2026 |
| DM3 | 2 | `0x4C000` | code |
| DM4 | 3 | `0x90000` | code |
| DM5 | 4 | `0xD4000` | code |

The kernel sets the external bus up for a memory of `0x800000` words. [code]

The delay regions end at word `0x15C000`. Five equal areas of `0x148000` words follow, to `0x7C3FFF` (table at H8S `0x253EA`): the first four, up to `0x67BFFF`, are sample banks A to D; what the fifth is for isn't settled. [code]
Above them:

| ID | Words | What | Tag |
|---|---|---|---|
| DM6 | `0x7C4000`–`0x7E7FFF` | the kernel's own echo ring for FX RELEASE (below), 1.536 seconds. It is written every frame under every program | code; measured 27 Dec 2026 |
| DM7 | `0x7E8000`–`0x7FFFFF` | no use found. 8,192 words written from `0x7E8000` were unchanged after three programs had run for 8 seconds each. [kpand0ra](https://kpand0ra.jamtronix.com) keeps its effects here | inferred; measured 27 Dec 2026 |

**Two ways in.** The delays, the looper, the vinyl brake and the pitch and grain shifters point a register straight at the SDRAM and move one 32-bit
stereo frame at a time. The reverb has no such pointers and uses **transfer lists** that the kernel runs by DMA once per block. [code]

| ID | List entries | Direction | On-chip side (byte addresses) | Tag |
|---|---|---|---|---|
| TL1 | 0–29, 6 per slot | on-chip to SDRAM | `0x33A4`–`0x348C`; second list `0x3624`–`0x370C` | code; measured 26 Dec 2026 |
| TL2 | 30–79, 10 per slot | SDRAM to on-chip | `0x3494`–`0x361C`; second list `0x3714`–`0x389C` | code; measured 26 Dec 2026 |

The lists are at `0x0D00` and `0x0E40`; one is filled while the other runs. An entry is a 32-bit source and a 32-bit destination, both
byte addresses, and a zero SDRAM address skips it. The kernel strings the entries in use together at `0x1930` (byte `0x5266`) and runs them on DMA channel 2, its interrupt (byte `0x533A`) starting each next one. [code] With the Reverb program 9 writes and 17 reads were in use in each list; with the Delay program, none.

**What the delay and the looper keep in their data blocks** (seen in slot 1 at 145.3 BPM):

| ID | Effect | Word | What | Tag |
|---|---|---|---|---|
| LW1 | Delay | `0x0826` | delay time in frames, 16.16 fixed point: 619.1 idle (1/32 of a beat), 825.4 with the pad held at the middle (1/24) | code; measured 26 Dec 2026 |
| LW2 | Delay | `0x082C`, `0x082E`, `0x0830` | ring length, write place, region base | code; measured 26 Dec 2026 |
| LW3 | Slice Loop | `0x0834` | loop length in frames times 1024, written by the H8S from tempo and pad: 9,908 frames with the pad held, half a beat | code; measured 26 Dec 2026 |
| LW4 | Slice Loop | `0x081A`, `0x081E` | length and base: it takes the regions of slots 1 and 2 as two halves | code; measured 26 Dec 2026 |
| LW5 | Slice Loop | `0x082E` | the touch: 1 while the pad is touched, 0 when let go | code; measured 26 Dec 2026 |
| LW6 | Slice Loop | `0x083E` | high word of the slice's offset, set by the pad's height: loop length times floor(Y / (128 / r)), where r is the number of loops in a bar; always 0 for a one-bar loop | code; measured 26 Dec 2026 (half a beat) |
| LW7 | Slice Loop | `0x1C52` | slot 1's input; it carries the sound while the pad is untouched too, with CONNECTION on SEND | measured 26 Dec 2026 |

## FX RELEASE

The echo you hear after letting go of the pad isn't made by the effect but by the kernel, behind the slots: it records the effects' output into its
ring all the time, and at the release the H8S mutes the effect and turns the ring's feedback up.

| ID | What | Tag |
|---|---|---|
| FR1 | each program has two bytes, on or off and depth 0–127, in H8S RAM from `0xFFBC80` (program number times 2). They come from the settings memory at power-on, and WRITE saves them. In the factory settings (flash `0x2CF32`) it is on for 102 programs and off for 48 | code; the switch measured 27 Dec 2026 |
| FR2 | **time**: half a beat, `7,200,000 // (BPM × 10) × 2` frames, halved again until it is under 73,727. Measured at 145.3 BPM: 9,911 frames | code; measured 27 Dec 2026 |
| FR3 | **level of each repeat**: (depth / 127)² of the one before. Depth 50 should give −16.2 dB; measured −16.4 dB | code; measured 27 Dec 2026 |
| FR4 | DSP words: `0x1D94` the feedback, `0x1D9A` the effect's level into the ring (`0x7FFF` open, 0 shut), `0x1D90` the time | code (the writes); inferred (what the first two do) |
| FR5 | when it is off, `0x1D94` is 0 and `0x1D9A` stays open, so an echo or reverb fades by itself. With the switch turned from on to off in RAM, an echo written into slot 1 went from being cut to ringing out | code; measured 27 Dec 2026 |

## Reading and writing DSP memory

The H8S talks to the kernel through a mailbox at `0x100`; the kernel looks at it between blocks. [code]

| ID | H8S routine | What | Tag |
|---|---|---|---|
| MB1 | `0x2776` | writes a word at a DSP address; also what SysEx `0x59` reaches | code; measured 26 Dec 2026 |
| MB2 | `0x26E8` | reads the word at an address below `0x4000` over the host port. No MIDI message reaches it | code; measured 26 Dec 2026 |

**Whole blocks of SDRAM** go through the sample transfer, which borrows slot 1; the sound stops meanwhile. A block of `0x100` words written this way read back right. [code; measured 27 Dec 2026]

| ID | H8S routine | What | Tag |
|---|---|---|---|
| ST1 | `0xBEE6`, `0xBEEE` | lend slot 1 for writing, for reading | code; measured 27 Dec 2026 |
| ST2 | `0x2D72` | writes a block | code; measured 27 Dec 2026 |
| ST3 | `0x2CE0`, `0x2D0A` | asks for a block, then takes it | code; measured 27 Dec 2026 |
| ST4 | `0x2D50` | is it done? `0x2D0A` waits without a limit, so this comes first | code; measured 27 Dec 2026 |
| ST5 | `0xBFC4` | gives slot 1 back. It can leave the current program's settings changed until the next program change | code; measured 27 Dec 2026 (the giving back) |

MB2 gives back its own argument when the host port is shut, so a value equal to the address proves nothing. [code]

## Open questions

- How many DSP cycles are free: the clock into the DSP isn't known.
- What type `0x1E` does, and what the unused types sound like.
- What the bytes of the record's levels and LFO page mean, one by one.

## Sources

The code of 1.04 and TI's public documents for the TMS320VC5501, among them the [C55x instruction set guide](https://www.ti.com/lit/ug/spru374g/spru374g.pdf). [sources.md](https://wiki.jamtronix.com/kp3plus/sources/index.md) has the rest.
