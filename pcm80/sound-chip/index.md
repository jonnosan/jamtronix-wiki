# Sound chips: the DSP side of the Lexicon PCM 80

What runs on the Motorola DSP56002, how the host loads it, and how the three sound chips share the work. Read from host ROM 1.10 and the
service manual. Nothing here has been tried on a unit. The LexiChip-2's microcode has not been read.

## Who does what

| ID | Chip | Job | Tag |
|---|---|---|---|
| D1 | LexiChip-2 (U19) | takes the A/D's sound and feeds the D/A; has its own 256K × 18 delay DRAM. The Z80 loads and changes its microcode | documented: service manual (DRAM, Z80, its place on the converter clocks); inferred (that the analogue sound passes through it) |
| D2 | DSP56002 (U13) | digital audio in and out (S/PDIF), and part of the effects; has its own delay DRAM | documented: service manual; code |
| D3 | Tacochip (U12) | a two-bank memory between the two: the banks swap at the start of each sample | documented: service manual |
| D4 | V40 host | loads the DSP56002's programs and the Z80's RAM from ROM, and sends parameters | documented: service manual; code |

## The DSP56002

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Clock | 40 MHz: the PLL is set to × 5 from what must be the V40's 8 MHz. That is 20 million instructions a second, about 453 per sample at 44.1 kHz and 416 at 48 kHz | documented: service manual (40 MHz); code (× 5); inferred (the source, the budget) |
| P2 | Delay DRAM | 256K × 18 on the board, or 1M, 4M or 16M × 18 in the SIMM sockets, chosen by jumper W1. SIMMs replace the on-board memory, they don't add to it | documented: service manual |
| P3 | Where it is | external Y memory, seen 64K words at a time. The bank goes in the top byte of X:`$CFFF`; the start-up code finds the size by trying 4, 16, 64 and 256 banks | code |
| P4 | Memory speed | two wait states on every external access | code |
| P5 | Tacochip | X:`$2020`–`$2027`, cleared by the kernel; sound is read and written there each sample | code; inferred (that these addresses are the Tacochip) |
| P6 | S/PDIF | the synchronous serial port, 24-bit, through a four-word buffer at X:`$0008` | code |
| P7 | Program memory | the kernel and an effect fit the chip's internal 512 words. The highest address used is P:`$01FB` | code |

## Loading

| ID | Step | Tag |
|---|---|---|
| L1 | The V40 resets the DSP and writes 406 words through the host port at `$90000`, high byte first: the kernel, for P:`$0000`–`$0195` (ROM offset `0x11C40`; length at `0x12102`) | code |
| L2 | The kernel sizes and clears the delay memory, then reports a two-word greeting: `$020000`, then the number of 64K banks. The V40 stops with error `0588` if the first word is wrong | code |
| L3 | After that everything goes as **blocks**, sent by DMA, while sound is running | code |
| L4 | An effect is a chain of blocks: tables into X and Y memory, its code to P:`$00D9` up, then two jumps patched into the kernel to start it | code |

### A block

Three-byte words, high byte first.

| ID | Word | Contents | Tag |
|---|---|---|---|
| K1 | 1 | top byte: operation; low 16 bits: number of data words | code |
| K2 | 2 | address | code |
| K3 | 3 on | data | code |

| ID | Operation | What | Tag |
|---|---|---|---|
| K4 | `00`, `01` | write, read program memory | code |
| K5 | `02`, `03` | write, read X memory | code |
| K6 | `04`, `05` | write, read Y memory: also how the host could fill the delay DRAM | code; inferred (the DRAM) |
| K7 | `06` and up | jumps to small routines in the kernel, not read in detail | code |

### The effect programs

Five chains in the ROM. The ten algorithms share them; which uses which has not been worked out.

| ID | ROM offset (1.10) | Blocks | Effect code | Tag |
|---|---|---|---|---|
| E1 | `0x1211C`–`0x125FB` | 21, with changes to the first 60 kernel words | 273 words | code |
| E2 | `0x12678`–`0x12A79` | 28 | 230 words | code |
| E3 | `0x12AB0`–`0x12D61` | 22 | 154 words | code |
| E4 | `0x12DA0`–`0x13231` | 30 | 283 words | code |
| E5 | `0x13280`–`0x1370B` | 28 | 291 words | code |

E2 to E5 are byte for byte the same in ROM 1.00, `0x30` lower; E1 differs [code].

## How a delay voice is made

E4 has six of these in a row, each ten instructions long [code]:

All rows: code.

| ID | Step |
|---|---|
| V1 | multiply the voice's delay time, which gives a whole number of samples and a fraction |
| V2 | read two neighbouring words from the delay DRAM |
| V3 | mix them by the fraction: **linear interpolation**, so delay times can glide without clicks |

The bank register is changed part-way through the voices, so they need not share one 64K stretch of memory [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | The LexiChip-2's instruction format: it runs the rest of the effects, the reverbs very likely |
| Q2 | Which of the ten algorithms uses which DSP56002 program |
| Q3 | Which Tacochip word is which channel, in and out |
