# Behringer Virtualizer 3D FX2000: hardware

From the user manual, and from one unit opened unpowered on 24 Dec 2026, a late-production one (board date code 1610,
so 2016). The chips were read from photographs of its board; a few pins were checked with a meter, and on 30 Dec 2026
the controller's flash was read over SWD and decompiled off line (the image in [sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)). There
is no schematic or service manual. **This unit is not built like the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)**: it has an ST
ARM controller and a Freescale DSP56300-family DSP, where the DSP2024P has an 8051 and a TI TMS57002, and nothing on
it is socketed. Whether earlier FX2000 production used another design is not known.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUTS 1, 2 | in | XLR and 1/4" TRS for each | mono balanced each (servo-balanced, RF filtered), 80 kΩ | max +15 dBu at +4 dBu, +1 dBV at −10 dBV (documented). INPUT = MONO uses input 1 only (documented) |
| IO2 | OUTPUTS 1, 2 | out | XLR and 1/4" TRS for each | mono balanced each (servo-balanced), 80 Ω | max +15 dBu at +4 dBu, +1 dBV at −10 dBV (documented) |
| IO3 | OPERATING LEVEL | — | rear switch | −10 dBV or +4 dBu; the input meters follow the setting | documented |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI, opto-isolated | the MIDI IN LED by the MIX/BYPASS knob flickers on data (documented) |
| IO5 | MIDI OUT | out | 5-pin DIN | MIDI | documented |
| IO6 | MIDI THRU | thru | 5-pin DIN | MIDI | documented |
| IO7 | Mains | in | IEC socket with fuse holder | mains AC; the fuse holder turned 180° selects 120 V or 230 V (not on 120 V-only export models) | 15 W max; T 100 mA L 250 V fuse at 230 V, T 200 mA H 250 V at 120 V (documented; measured 24 Dec 2026: a 230 V unit's rear label) |

The servo-balanced stages sense an unbalanced plug and make up the 6 dB difference [documented].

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

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

The input and output stages are analogue; everything between the converters is digital. Chips from the photographs of
one opened unit (measured 24 Dec 2026); the controller-to-DSP link is from the code, the other connections are
inferred from the parts' roles, not traced.

```mermaid
flowchart LR
  i(["inputs 1, 2"]):::ext --> pre["input stages, IC2-IC7 area"]:::ana --> cod["codec, CoolAudio V4220M"]:::conv
  cod --> dsp["DSP, DSPB56364"]:::dig
  dsp <--> mem["DRAM, 2 MB"]:::dig
  dsp --> cod
  cod --> post["output stages"]:::ana --> o(["outputs 1, 2"]):::ext
  ctl(["MIDI board, keys, knobs"]):::ext -.-> cpu["controller, STM32F10x"]:::dig
  cpu -.-> dp["4-character LED display"]:::dig
  cpu -.->|"SPI2 to SHI: program, parameters"| dsp
  x25(["X25, SWD header"]):::ext -.- cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSPB56364, stock firmware

The DSP's program is in the controller's flash, as a resident kernel and about 29 overlays [code]. The DSP56300
code has since been disassembled with a dedicated DSP56300 toolchain (Ghidra has no module for it): the resident
kernel does the boot and host-interface setup, then runs a per-sample-block loop that **calls the current
algorithm as a subroutine**, around the codec I/O and a shared EQ/mix stage ([the DSP and its load
path](#the-dsp-and-its-load-path)). What the manual describes is two effect engines: one effect at a time for
algorithms 1–60, and two for the combinations 61–71, which SETUP → CONFIG puts in series either way round or in
parallel, before a shared EQ [documented]. How the two engines share the one DSP within that per-block call is not
yet pinned down.

```mermaid
flowchart LR
  in["input: stereo, or input 1 only"]:::dig --> e1["effect 1: modulation or delay"]:::dig
  in --> e2["effect 2: reverb or delay"]:::dig
  e1 -.->|"SER1, SER2: in series"| e2
  e1 --> mix["mix, EQ low and high"]:::dig
  e2 --> mix
  mix --> o["output: 100% wet, or mixed with dry"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The kernel loads each algorithm's compute as a replaceable per-block subroutine ([E9](#E9)), and the controller's
host-load routine will load a supplied image to the DSP the same way a preset change does ([E10](#E10)) — so
custom DSP code can be run on the unit in place of a stock algorithm, without touching the controller's flash.
This was confirmed by host-loading a minimal pass-through overlay and seeing the DSP's output change, then
restoring the stock algorithm by recalling the preset (measured 31 Dec 2026). A full custom effect or instrument
would still need the kernel's per-call register setup (what the pointer registers address at the call), which is
not yet mapped.

The controller runs custom code too: a modified application flashed through the MIDI update loader
([U9](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U9)) runs on the STM32 — the loader checks only the CRC32, which is computed over the
new image, so no signature stands in the way. Such a modified application is what drove the DSP reads and the live
overlay above (measured 31 Dec 2026). So both processors will run code of one's own: the controller through the
loader, the DSP through the controller's host-load path.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | none: it processes its inputs, apart from the sampler effect (up to 5 s) | digital, DSP | documented |
| BB2 | Effects | 71 algorithms in eight groups: reverbs, delays, modulation, pitch, dynamics, EQ and filters, amp and lo-fi, vocoder and sampler, combinations | digital, DSP | documented |
| BB3 | Delay memory | a 1M × 16 DRAM beside the DSP, presumably its delay and reverb memory | digital | measured 24 Dec 2026 (the part); inferred (the role) |
| BB4 | Parameters | up to seven per preset: Edit A–F and the mix, plus EQ low and high, each also a controller | digital | documented |
| BB5 | Routing | combinations 61–71 in series (two orders) or parallel, a setting for the whole unit | digital | documented |
| BB6 | Conversion | 24-bit sigma-delta, 64/128 times oversampling, at 46.875 kHz: the same rate as the DSP1000P, DSP2024P and DSP1424P; the codec is a CoolAudio V4220M | converter | documented; measured 24 Dec 2026 (the part) |
| BB7 | Input and output stages | servo-balanced, RF-filtered inputs; servo-balanced outputs; not traced | analogue | documented |
| BB8 | Clock and tempo | none: no MIDI clock, no tap, no BPM parameter; delay times are set in seconds | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controller | an **ST STM32F103RC** (ARM Cortex-M3) in a 64-pin LQFP, silkscreen IC13 or IC15; the marking reads STM32F10?, second line R?T6; over SWD it reports ID code `0x10036414`, a high-density STM32F1, with 256 KB of flash | measured 24 Dec 2026 (the marking); measured 30 Dec 2026 (the ID code and flash size); inferred (the 3 of F103: the marking's digit is not legible, and the ID code is shared by the high-density F1 lines) |
| H2 | Audio DSP | a **Freescale DSPB56364AF100**, a 24-bit DSP56300-family audio DSP (100 MHz grade) | measured 24 Dec 2026 (the marking, slightly blurred in the photo) |
| H3 | Delay / work RAM | an **ISSI IS41LV16105C-50TLI**, 1M × 16 (2 MB) DRAM | measured 24 Dec 2026 |
| H4 | Converters | a **CoolAudio V4220M** codec, under the crystal | measured 24 Dec 2026 (blurred); inferred (the role) |
| H5 | Program memory | the controller's on-chip flash, which holds the loader, the application, the DSP's program and the user presets ([memory map](#memory-map)); no EPROM, socket or parallel flash on the board | code; measured 24 Dec 2026 (the board) |
| H6 | Display | 4-character, 14-segment alphanumeric LED display; two 8-segment LED input meters; status and group LED chains. The code drives a 4-character field from an ASCII-indexed 14-segment font (`0x0802974E`) | documented; code |
| H7 | Panel | six keys (PRESET, EFFECT, EDIT, STORE, COMPARE, SETUP), four EDIT knobs, the MIX/BYPASS knob (push to bypass), a jog wheel, the POWER switch. The knobs step 1, 2, 5 or 10 by speed | documented |
| H8 | Sample rate | 46.875 kHz | documented |
| H9 | Audio specification | 20 Hz–20 kHz ±3 dB; 91 dB SNR unweighted; THD 0.018% typical; crosstalk below −76 dB | documented |
| H10 | Power | 15 W max; 230 V 50/60 Hz on the unit seen | documented; measured 24 Dec 2026 (the label) |
| H11 | Size and weight | 1U: 44 × 482.6 × 204.4 mm (height, width, depth), about 2 kg | documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | STM32F103RC, the 3 inferred (IC13 or IC15) | the controller: panel, display, MIDI, presets, and it loads the DSP | measured 24 and 30 Dec 2026 (the part); code (the roles) |
| C2 | Freescale DSPB56364AF100 | the audio DSP | measured 24 Dec 2026 |
| C3 | ISSI IS41LV16105C-50TLI | 2 MB DRAM, beside the controller | measured 24 Dec 2026 |
| C4 | CoolAudio V4220M | the codec | measured 24 Dec 2026 (blurred); inferred (the role) |
| C5 | IC14, 8 pins, marking unreadable | unknown. Not the presets' or the DSP program's home: both are in the controller's flash. Perhaps part of the supply | measured 24 Dec 2026; code (where presets and DSP program are); inferred (the candidate) |
| C6 | IC11, IC12, not fitted | empty footprints wired in parallel with the DRAM side | measured 24 Dec 2026 |
| C7 | IC2–IC7, 8 pins, not read | in the analogue input and output area: presumably op-amps | measured 24 Dec 2026; inferred (the role) |
| C8 | IC16, a 7805-type regulator bolted to the case | +5 V | measured 24 Dec 2026 (blurred) |
| C9 | Boards | the main board, marked `P0A3P PCB013051REVB_01`; a separate MIDI board with the opto-isolator; the front-panel board (its chips not read, so a memory there is not ruled out) | measured 24 Dec 2026 |
| C10 | X25, an unfitted 2 × 5 header beside the controller (R86–R88 next to it) | the controller's SWD port (below) | measured 24 and 30 Dec 2026 |

`P0A3P` is also in the file name of Behringer's 2010 quick start guide, so it looks like Behringer's code for this
design [inferred].

### The X25 header

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Grounds | rows 1 and 3 of its left column (seen from inside the case) are ground | measured 24 Dec 2026 (meter, unpowered) |
| X2 | The controller's debug pins | SWDIO PA13 = pin 46, SWCLK PA14 = 49, JTDI PA15 = 50, JTDO PB3 = 55, NJTRST PB4 = 56, NRST = 7, BOOT0 = 60; ground 18, 31, 47, 63; supply 19, 32, 48, 64. The same on the F101RC, F103RC, F105RC and F107RC | documented (ST data sheets, Table 5) |
| X3 | Orientation | pin 63 rings to ground, as the data sheet has it. Seen from the rear panel with the board upright, pin 49 is the bottom leg of the side facing X25, and pin 46 the third from the right along the bottom edge | measured 24 Dec 2026 |
| X4 | X25 to the debug pins | in the row with the square pad, call the holes A (far end) to E (the square pad): E and C are ground; A is SWCLK and B is SWDIO, traced from the holes to pins 49 and 46 in a photo and then used, with ground on C, for the flash read over SWD at 200 kHz | measured 30 Dec 2026 |
| X5 | Against the usual headers | 2.54 mm pitch, not the 1.27 mm of the standard 10-pin ARM Cortex debug header, and its grounds sit elsewhere; the DSP563xx's usual debug (OnCE/JTAG) header has 14 pins | measured 30 Dec 2026 (the pitch, scaled from a photo); documented (the DSP56303EVM manual, Table 3-6) |
| X6 | Reset state | in the controller's reset state SWDIO and JTDI are pulled up and SWCLK pulled down, which tells the lines apart on a powered unit | documented (ST) |
| X7 | Read protection | off on the unit read (option byte RDP = `A5`), so the whole flash could be read; the loader's pages are write-protected (WRP0 = `FC`) | measured 30 Dec 2026 |

## Memory map

The STM32F103RC's own map is ST's [documented]; how the FX2000's program uses its flash and RAM is from the image read
here [code]. Nothing outside the chip is memory-mapped: the DSP, DRAM and codec are reached over SPI or not at all.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x08000000`–`0x08001FFF` | the **update loader** (8 KB, four pages), write-protected by option byte WRP0; reset at `0x0800027D`. At `0x080000E0`, a credit string naming the program `FX2000`, as a joint development of Behringer's software teams in China and globally, with the programmers' initials `TZ, JW, LRN, ZTZ` and the date `2009.Sept` | code; measured 30 Dec 2026 (WRP0) |
| M2 | `0x08002000`–`0x08029FFF` | the **application**: 80 pages of 2 KB, vector table at `0x08002000`, reset at `0x0800319D`. A header holds the page count at `0x080020E0` (80) and the CRC32 at `0x080020E4` (`0x6F1ABC53`) that the loader checks | code |
| M3 | about `0x0801EDAC`–`0x08028169` | inside the application: the **DSP56364's program**, about 36 KB, plain ([E3](#E3)) | code |
| M4 | from `0x0802840C` | inside the application: the 4-character display texts: SETUP options from `0x0802840C`, per-effect parameter names `0x080285A8`–`0x080289CC`, effect names from `0x080295A8`; the display font at `0x0802974E` | code |
| M5 | `0x0802A000`–`0x0803C7FF` | erased (all `FF`): about 73 KB not used, and not covered by the application's CRC | code |
| M6 | `0x0803C800`–`0x0803FFFF` | the **user presets and settings**, seven 2 KB pages: two preset slots at `0x0803C800` and `0x0803D000`, the settings at `0x0803F000`, a table of 16-bit values at `0x0803F800`. A completed firmware update erases them; the factory restore and the end of the test mode erase and rewrite them ([U6](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U6), [B1, B2](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#B1)) | code |
| M7 | `0x1FFFF000`– | system memory: ST's factory boot loader, run when BOOT0 is high at reset | documented (ST data sheet, AN2606) |
| M8 | `0x1FFFF800`– | the option bytes, read protection among them | documented (PM0075) |
| M9 | `0x20000000`– | on-chip SRAM (48 KB on an STM32F103RC). The program's: key events `0x20000446` (raw `0x2000044A`), display shadow `0x20000456`, knob and wheel turns `0x2000046E`, the working preset (1,000 bytes) `0x20001610`, the panel's screen number (1–8) `0x20001D64` | documented (the SRAM); code (the variables) |
| M10 | `0x40000000`– | the peripherals; the program's link to the DSP is SPI2 at `0x40003800` | documented (ST data sheet); code (SPI2's use) |
| M11 | `0x4002201C` | `FLASH_OBR`: bit 1 set means the flash is read-protected | documented (PM0075) |

## The DSP and its load path

| ID | Item | Value | Tag |
|---|---|---|---|
| E1 | Link | the controller's **SPI2** (`0x40003800`), as master, into the DSP56364's host interface (SHI) in SPI slave mode. PB12 is a software chip select, PC7 a ready handshake from the DSP, PC6 and PC13 pulse the DSP's reset and mode pins at boot | code (SPI2, the pins, the protocol); inferred (the SHI in SPI mode, from the DSP's pins and the protocol) |
| E2 | Transfer | 3-byte groups, each a 24-bit big-endian word, each waiting on the PC7 handshake: `80 hi lo` sets a 15-bit auto-incrementing load address, `01 00 hi` then `12 mid lo` write one data word. The link reads back too | code |
| E3 | The DSP's program | in the controller's flash, about `0x0801EDAC`–`0x08028169` (36 KB), not encrypted: a 544-byte boot preamble for the host interface, a 412-word resident kernel, then about 29 overlay images, one per algorithm or group of algorithms. Each block is framed `[address high, bit 7 = last][address low][word count × 2]`, then its words; the blocks follow each other with no gap | code |
| E4 | Boot | at power-on the controller resets the DSP, clocks in the preamble, host-loads the kernel and starts it, then loads one algorithm's overlay (`0x080027CC`, `0x0800268C`) | code; inferred (that each effect change loads its overlay the same way) |
| E5 | Parameters | each parameter change is a 9-byte write into the kernel's control block in the DSP's X memory (`0x08002614`): either a direct slot (DSP addresses `0x2181`–`0x2184`) or an index and value (`0x2176`, `0x2177`) | code; inferred (what the DSP addresses mean); measured 31 Dec 2026 (both write paths seen to change the DSP's state on a running unit) |
| E6 | DRAM and codec | the ISSI DRAM is the DSP's delay memory and the codec is clocked from the DSP: neither is on the controller's link | code (absent from the link); inferred (their wiring to the DSP) |
| E7 | DSP memory map | from a read of the running DSP across its P, X and Y spaces: the kernel's control block and parameter slots are in X around `0x2176`–`0x2184` ([E5](#E5)); the per-algorithm code is in P memory; Y memory holds the audio working buffers ([E8](#E8)). The kernel's own code lives from program address `P:0x00c0`, disassembled and read as boot/host-interface setup followed by the per-block command loop | measured 31 Dec 2026; code |
| E8 | Audio I/O inside the DSP | the staged audio input is at X `0x2004` (left) and `0x2005` (right); the stereo output bus is the pair Y `0x40f2` and `0x40ea` (their left/right roles swap from one algorithm to another), inside the kernel's audio block `0x40e6`–`0x40f4`. The left channel's short delay/filter state is on-chip (Y `0x4100`–`0x4149`); the right channel's processing memory is in the external DRAM, so it does not appear in an on-chip read. (These are the host-load addresses the controller uses; in the DSP's own code the same words are Y addresses `$00f2`, `$00ea` and so on) | measured 31 Dec 2026; code (the DSP-side addressing) |
| E9 | The per-block effect call | the kernel runs the current algorithm as a subroutine: each sample block it calls the overlay's entry at program address `P:0x021f`, so an overlay **ends in a return** (`rts`). The stock "pass nothing through" overlay at that entry is a single `nop; rts`; the kernel does the codec I/O and the EQ/mix around the call. A real algorithm overlay is a block of DSP56300 code loaded at that entry, reaching its working memory through pointer registers the kernel sets up | code |
| E10 | Loading an overlay live | the controller's host-load routine (`0x080023f8`) takes a framed image from its RAM and loads it into the DSP — the same path a preset or effect change uses to swap the active overlay. A supplied overlay placed at `P:0x021f` runs in place of the stock algorithm. Confirmed by host-loading a minimal pass-through overlay and seeing the output bus change, then recalling the preset to restore the stock algorithm (measured 31 Dec 2026) | code; measured 31 Dec 2026 |

## Sources

No schematic or service manual. The user manual for the specifications and panel; ST's data sheets and PM0075 for
the controller; the chips from photographs of one opened unit; the memory map and the DSP's load path from the
controller's flash image, read from a unit (details in [sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md)).
