# Effects chip: the DASP 24 in the Alesis QuadraVerb Plus

How Alesis's DASP 24 is programmed, and how the Plus firmware uses it. **The instruction set was decoded by [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)**, the open
QuadraVerb emulator, from firmware 1.07; the project calls it a hypothesis that has not been checked against a unit. The loader, the program
table and the sampler below are our reading of firmware 2.03, and the sampler gives independent support for part of that decode.
Nothing here has been tried on a unit.

## The chip

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | What is in it | an A/D sequencer (successive approximation, using the D/A as reference), a writable program store, an arithmetic unit and a DRAM controller | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| D2 | Clock | 24 MHz; the CPU runs at half of it | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| D3 | Program | 96 instructions of 4 bytes, run once per sample | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)); code (the 384-byte size) |
| D4 | Sample rate | 24 MHz / 576 = **41,666.67 Hz**, 6 clocks per instruction | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)); code (the sampler's arithmetic, S3 and S4 below) |
| D5 | Delay memory | five 64K × 4 DRAMs (U12–U16): 65,536 words of 20 bits, 1.573 s | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) (the parts); reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/research.md)) (the word) |
| D6 | Converter | one 16-bit PCM54 D/A (U10) does both output channels and the A/D's comparisons | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| D7 | Input | left and right are summed to mono before the A/D; only the direct signal stays stereo, through an analogue VCA | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |

## An instruction

Four bytes. Taken from [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md).

| ID | Byte | Bits | Meaning | Tag |
|---|---|---|---|---|
| W1 | 0, 1 | all | delay-memory offset, low byte first. It counts from a pointer that steps down by one each sample | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W2 | 2, 3 | 7–0, then 7–5 | coefficient size, 11 bits, divided by 2,048 | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W3 | 3 | 4 | negative coefficient | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W4 | 3 | 3 | write: the accumulator goes to memory, and is also what gets multiplied | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W5 | 3 | 2 | latch: the value read (or written) is also kept in register R0 or R1 | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W6 | 3 | 1–0 | what is added to the product: nothing, the accumulator, R0 or R1. With latch set, bit 0 picks the register and bit 1 adds the accumulator | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |

| ID | Special case | What | Tag |
|---|---|---|---|
| W7 | Instructions 0 and 95 | what they read from memory goes to the left and right output | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W8 | Instruction 94, writing | the A/D's sample is stored in place of the accumulator. **With its write bit off, nothing is recorded** | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)); code (the sampler sets and clears it, S1) |
| W9 | A write to `0x017F` | puts the changed program into use | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) |
| W10 | `0x0180` | written after `0x017F` by the timer interrupt and the sampler; purpose unknown | code |

## How the firmware loads a program

| ID | Step | Tag |
|---|---|---|
| P1 | The loader is at `0xA1E6`. It first runs a small program that clears the delay memory: 93 writes, 705 words apart (`0xA290`) | code |
| P2 | A table of pointers at `0xA309`, high byte first, gives the 384-byte program of each configuration | code |
| P3 | With the timer interrupt off, the program is copied to `0x0000`–`0x017F` (`0xA2EC`), the parameters are applied, and both are done once more | code |
| P4 | Parameters, LFOs and MIDI then change single bytes in place | code |

All rows: code.

| ID | Configuration | Program at |
|---|---|---|
| G1 | 1 | `0xA319` |
| G2 | 2 | `0xA499` |
| G3 | 3 | `0xA619` |
| G4 | 4 | `0xA799` |
| G5 | 5 | `0xA919` |
| G6 | 6, ring modulator | `0xAA99` |
| G7 | 7, resonators | `0xAC19` |
| G8 | 8, sampler | none: the pointer is 0 and the CPU writes the few instructions itself |


## The sampler

Configuration 8 uses only a handful of the 96 instructions. The sample fills the whole delay memory, and the CPU steers playback from its
timer interrupt (`0xC58B`).

| ID | Part | How it works | Tag |
|---|---|---|---|
| S1 | Record | instruction 94's write bit is set (`0x017B` = 08) and cleared again to stop, which leaves the sample frozen in memory | code |
| S2 | Playback | instructions 1 and 2 read two neighbouring words and mix them by the fraction of the play position: linear interpolation. A fixed offset plays at the recorded pitch, because the pointer moves by itself | code; inferred |
| S3 | Length | recording stops when the counter reaches 64,583 (`0xFC47`), which is 1.55 s at 41,666.67 Hz: the manual's figure | code |
| S4 | Keeping place | the interrupt comes every 252 CPU cycles, and every second one moves the write position on by 21 samples. 504 cycles is exactly 21 samples at 24 cycles each, so CPU and chip stay in step without any signal between them | code |
| S5 | Output | the mix is written at three places 21 words apart, in the gap the sample leaves free, and read back by instructions 0 and 95 one sample later | code; inferred (why there are three) |
| S6 | Transpose | a step added to the play position at each interrupt, from a table at `0xCADF`: 252 µs apart, so transposed playback moves in small jumps | code |
| S7 | Voices | one. Left and right carry the same sample | code |

The coefficient and add bits the sampler writes (`00`, `01`, `08`, `09`) do what [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md) says they do: this code only makes sense as an
interpolating player if they are read that way [inferred].

## What a program of your own would have to deal with

| ID | Point | Tag |
|---|---|---|
| O1 | SysEx command `04` writes these registers directly ([midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) N14), but the running firmware also writes them, and the next program load replaces everything | code |
| O2 | The CPU has no path to the delay memory. Data gets there from the A/D, or as a coefficient multiplied by something already in memory | inferred |
| O3 | A program that keeps a sample in memory must turn instruction 94's write off, and keep moving its own output words, or the sample is overwritten | inferred |
| O4 | The factory programs can be run on other hardware: a draft Octatrack module runs 89 of the 90 bit for bit on a model of the DSP, and 22 of the reverbs compiled to DSP56300 code, in an emulator only | reported ([repeat98/modwerk pull request #2203](https://github.com/repeat98/modwerk/pull/2203)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The accumulator's width, rounding and overflow, and the 20-bit memory word's format. [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md) assumes 24 bits, saturating, and plain fixed point |
| Q2 | What `0x0180` does, and whether `0x017F` or `0x0180` puts a change into use |
