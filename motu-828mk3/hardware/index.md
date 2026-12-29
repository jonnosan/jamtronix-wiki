# MOTU 828mk3: hardware

From MOTU's user guide, a published teardown, the Linux driver and a reading of the Hybrid's v1.01 firmware. No
schematic or service manual was found.

## I/O

The FireWire 828mk3's connectors, from MOTU's user guide (a third-party copy: [user guide, rear panel](https://www.manualslib.com/manual/454634/Motu-828mk3.html?page=10),
[front panel](https://www.manualslib.com/manual/454634/Motu-828mk3.html?page=12)); the Hybrid adds USB. MOTU's
announced list for the Hybrid, as [CDM](https://cdm.link/28-ins-30-outs-loads-of-features-as-motus-828-meets-firewire-and-usb2/)
reports it, agrees on the analogue and digital audio [documented; reported].

All rows: documented (the user guide); reported (CDM) for the Hybrid's list, unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO3 | Word clock in, out | in / out | BNC | word clock | |
| IO4 | S/PDIF coax | in / out | 2 × RCA | S/PDIF digital audio | |
| IO6 | Optical A, B | in / out | 2 optical sets, TOSLINK | ADAT or S/PDIF | |
| IO7 | FireWire | in / out | 2 × FireWire | audio, MIDI and control to a computer | |
| IO8 | USB | in / out | not stated | USB 2.0 to a computer | whether it can power the unit: not stated; Hybrid only |
| IO9 | Analogue inputs 1–8 | in | 8 × 1/4" TRS | line, balanced, +4 dBu | rear |
| IO11 | Analogue outputs 1–8 | out | 8 × 1/4" TRS | line, balanced, +4 dBu | rear |
| IO12 | Main outputs | out | 2 × XLR | analogue | level on the front panel |
| IO13 | Mic / guitar inputs | in | 2 × XLR / 1/4" combo | mic or instrument | front |
| IO14 | Mic / guitar sends | out | 2 × 1/4" TRS | analogue | rear |
| IO15 | SMPTE | in / out | 1/4" TRS | analogue time code | |
| IO16 | Phones | out | 2 jacks | stereo headphones | front, each with a level knob |
| IO17 | Foot switch | in | 1/4" | punch in/out pedal | |
| IO10 | Power | in | not stated | not stated | |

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

Chips are from a published [teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html); the
control links are read from the firmware. The audio wiring, analogue stages and converters are inferred.

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages: mic preamp gain PGA2500, volume CS3308"]:::ana <--> cv["converters, not identified"]:::conv <--> fpga["FPGA, XC3S500E"]:::dig
  d(["S/PDIF, optical, word clock"]):::ext <--> fpga
  fpga <--> dsp["DSP, TMS320C6722"]:::dig
  ram["external RAM, part not identified"]:::dig <--> dsp
  fpga <--> phy["FireWire PHY, TSB41AB2"]:::dig <--> fw(["FireWire"]):::ext
  fpga <--> u["USB 2.0 transceiver, not identified"]:::dig <--> usb(["USB"]):::ext
  midi(["MIDI IN, OUT"]):::ext <-.-> fpga
  cpu["ARM7, AT91SAM7S256"]:::dig -. "SPI registers" .-> fpga
  cpu -. "boot and parameters" .-> dsp
  fl["serial flash, AT45DB161"]:::dig -.-> cpu
  cpu -. "I2C" .-> an
  pan(["front panel and LCD"]):::ext <-.-> cpu
  hdr(["internal USB header"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the FPGA and DSP, stock firmware

The control program has been read; the DSP program and the FPGA design have not, so the order of blocks inside them
is inferred from the panel menus.

```mermaid
flowchart LR
  in["mic, line, S/PDIF, ADAT inputs"]:::dig --> strip["per input: EQ and dynamics"]:::dig --> mix["8 mixes: fader, pan, mute, solo"]:::dig
  pc["computer playback"]:::dig --> route["output assignment"]:::dig
  mix --> route --> out["analogue, digital and phones outputs"]:::dig
  mix <--> rev["reverb"]:::dig
  in --> toPC["streams to the computer"]:::dig
  c["front panel, computer"]:::dig -.-> mix & route
  midiin(["MIDI IN"]):::ext -. "thru: FPGA register 0x004 bit 7" .-> midiout(["MIDI OUT"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Our own, unreleased: a monitor for the ARM application (screen read, knob turns and control over DIN MIDI through an FPGA image of ours), and a DSP measuring patch; a public web panel for it is in progress. Nothing of it is published yet.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | none: it passes and mixes audio | — | inferred |
| BB2 | Mixer | eight mixes; the control processor sends their settings to the DSP as numbered parameters | digital, DSP | code (the link); inferred (the arithmetic) |
| BB3 | Effects | EQ with high and low pass, compressor, leveler, limiter, reverb | digital, DSP | code (menu names) |
| BB4 | Output assignment | chosen on the panel or computer | digital, FPGA | inferred |
| BB5 | Audio transport | FireWire or USB 2.0; the FPGA is loaded with a different design for each | digital, FPGA | code |
| BB6 | Clock | internal, FireWire, word clock, S/PDIF, ADAT or TosLink | digital | code (menu names) |
| BB7 | MIDI | DIN bytes pass through the FPGA | digital, FPGA | code |
| BB8 | Conversion | parts not identified | converter | inferred |
| BB9 | Input and output stages | digitally set mic gain and analogue volume | analogue | inferred (chip names in the firmware) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Versions | FireWire only (model ID `0x000015`) and Hybrid, FireWire or USB 2.0 (model ID `0x000035`); vendor OUI `0x0001F2` | reported (kernel source) |
| H2 | MIDI | one IN, one OUT (DIN) | documented (user guide) |
| H3 | Clock sources | internal, word clock (BNC), S/PDIF (coax), the two optical ports, and one the Linux driver names SPH. The driver's table, shared with other MOTU models, also has AES/EBU (XLR); the 828mk3 guide lists no AES/EBU connector and the firmware names none | reported (kernel source); documented (rear panel); code; inferred |
| H4 | Audio channels in the stream | to the computer 18, 18, 14 data chunks at the three rate bands; from the computer 14, 14, 10 (the Hybrid pads the last to 14) | reported (kernel source) |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Xilinx Spartan-3E XC3S500E | FPGA: audio interfaces, MIDI, registers for the control processor; one configuration for FireWire, one for USB | reported (teardown); code (the bitstream's ID); inferred (roles) |
| C2 | TI TMS320C6722 | floating-point DSP (mixer, effects), booted by the ARM with a TI boot script | reported (teardown); code (the boot) |
| C3 | Atmel AT91SAM7S256 | ARM7 microcontroller: panel, presets, boot of FPGA and DSP; 256 KB flash, the first 16 KB a boot loader | reported (teardown); code |
| C4 | Atmel AT45DB161 | 2 MB serial flash: FPGA and DSP images, saved settings | reported (teardown); code (page use) |
| C5 | TI TSB41AB2 | FireWire PHY | reported (teardown) |
| C6 | a USB header on the board | the ARM's own USB port: a HID device `07FD:0003` | reported (teardown); code |
| C7 | external RAM, not identified | DSP program and data (over 1 MB used) | inferred (load addresses) |
| C8 | Cirrus CS3308 | 8-channel analogue volume | code (driver name) |
| C9 | TI PGA2500 | mic preamp with digital gain | inferred (a menu title in the firmware) |

## Memory map

Internal areas, from the v1.01 firmware:

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | ARM flash, below `0x4000` | boot loader (not in the update file) | code; inferred (loader) |
| M2 | ARM flash from `0x4000` | application | code |
| M3 | ARM `0x200000` | RAM | code |
| M4 | DSP `0x10000000` | internal RAM | code |
| M5 | DSP `0x80000000`–`0x80128820` | external RAM (SDRAM) | code; inferred (type) |
| M6 | serial flash, pages `0x227` and `0x44D` | FPGA bitstreams for FireWire and USB (528-byte pages) | code |
| M7 | serial flash, page `0x673` | DSP program, compressed | code |

The device's FireWire register space, as far as the Linux driver uses it:

| ID | Offset | Contents | Tag |
|---|---|---|---|
| A1 | `0x0B14` | clock status: bits 8–15 the rate index, bits 0–7 the source | reported (kernel source) |
| A2 | `0x0C94` | optical ports: input and output enable for ports A and B, and ADAT or not | reported (kernel source) |

[snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) documents many more
registers and the command-DSP messages; they are not repeated here.

## Inside the v1.06 application (FireWire model)

Read from code; nothing here was tried on a unit.

| ID | Item | Value | Tag |
|---|---|---|---|
| AP1 | Kernel | a small pre-emptive kernel that looks like uC/OS-II. Tasks by priority: 4 FireWire, 5 USB, 6 time code, 8 audio, 11 the main task (panel, menus, mixer parameters, saving); the timer tick is 1.000 ms (measured 28 Dec 2026: 20,543 ticks in 20.546 s) | code; inferred (kernel name); measured 28 Dec 2026 (tick) |
| AP2 | Display | 2 × 16 characters, HD44780 commands, on its own SPI chip select with the register-select line on PIOA bit 25: not behind the FPGA. Eight custom characters, loaded in sets for the meters. The firmware keeps no copy of the screen | code |
| AP3 | LEDs and meters | 18 bytes written in one burst to FPGA registers `0x120`–`0x131`: `0x120`–`0x129` per-channel bars, `0x12A`–`0x12F` the mic and selectable meters, `0x130` and `0x131` flags | code; inferred (which flag is which) |
| AP4 | Knobs and switches | eight free-running 8-bit counters at FPGA `0x100`–`0x107` and a switch byte at `0x108`, polled by the main task about every 41 ms; there is no event queue | code |
| AP5 | Mixer parameters | one setter (block, item, parameter, element, value), called only from the main task. Block 2 is the eight mixes: item 0 holds the output assignment (0 MAIN, 1–4 the analogue pairs, 5 S/PDIF, 6 PHONES, 7–14 ADAT pairs, `FF` none; an output belongs to one mix), the mix mute and the master fader; items 2–29 are the 28 inputs (mute, solo, pan, fader). Faders are linear gain 0 to 1.0, pan −1 to +1 | code |
| AP6 | Defaults and saving | inputs start muted and mixes 2–8 have no output, so a route is three settings. A change is saved to the serial flash about 17 s after the last one. 16 presets | code |
| AP7 | Memory | data and zeroed data `0x200000`–`0x206124`, heap `0x206128`–`0x20FF27`, stacks above. Code ends at `0x32FA3`; `0x32FA4`–`0x3FFFB` is zero fill (53 KB); the word at `0x3FFFC` is the byte sum of the application, which the application itself never checks | code |

## FPGA register file (FireWire v1.06)

Read from the application and from the FPGA design decoded out of the update file, and seen in simulation of that
design; not on a unit. Pin numbers assume the PQ208 package.

| ID | Item | Value | Tag |
|---|---|---|---|
| FP1 | Link | SPI from the ARM, chip select 2 (PA10), 16-bit words, mode 0, MSB first | code |
| FP2 | Word | bit 15 = read, bits 14–8 = register (`7F` selects the page register), bits 7–0 = data. Address = page × 128 + register. A read is three words: page, read, the same read again; the data comes back with the third | code |
| FP3 | Pins | MISO P87, chip select P112, MOSI P102, SCK P103, reset P110 (active high), register clock P153; MIDI IN P132, MIDI OUT P133 (switched between MIDI IN, for thru, and the transmitter) | code (decoded design); inferred (package) |
| FP4 | Reads after reset | `0x001` = `A5`; `0x074` and `0x07B`–`0x07E` = `FF` (unmapped); `0x077` reads back what was written. 1,646 of the 2,048 addresses are unmapped | code (simulation of the decoded design) |
| FP5 | The ARM's other SPI buses | 0 the serial flash, 2 the display, 3 the FPGA; 1 and 4 share chip select 3 | code; inferred (2) |
| FP6 | Hardware MIDI thru | FPGA register `0x004` bit 7: set, the MIDI OUT pin follows MIDI IN (8 of 8 notes through, none with it clear). While it is on the ARM's own transmissions are cut off, and switching it mid-byte corrupts that byte; receiving is not affected. Reset clears it; MOTU's code keeps it as it finds it. The same bit also switches a second output pad, connector not identified | code; measured 28 Dec 2026 |

## Serial flash pages (FireWire v1.06)

| ID | Pages (528 bytes each) | Contents | Tag |
|---|---|---|---|
| SF1 | `0x000` | machine information | code |
| SF2 | `0x001`–`0x21a` | the boot loader's own FPGA configuration, with the same two-word header as SF3 (see [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#inside-the-boot-loader)); the application never refers to it. `0x21b`–`0x226` read erased | measured 28 Dec 2026; code |
| SF3 | `0x227`–`0x440` | FPGA configuration: length and byte sum (two words), then the bitstream | code |
| SF4 | `0x44d`–`0x582` | DSP program, compressed, with the same two-word header | code |
| SF5 | `0x60f`–`0x73e` | 16 presets of 19 pages each | code |
| SF6 | `0x74f`–`0xf8b` | saved settings, a ring of 111 slots of 19 pages | code |
| SF7 | `0x21b`–`0x226`, `0x441`–`0x44c`, `0x583`–`0x60e`, `0x73f`–`0x74e`, `0xf8c`–`0xfff` | not used by the application | code |

The chip's two RAM buffers are both in use: one by the settings store, the other by the preset store.

## DSP program (FireWire v1.06)

Read from a disassembly made with Ghidra and the C6000 module of
[aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare); not measured.

| ID | Item | Value | Tag |
|---|---|---|---|
| DS1 | Image | a TI boot script of 204,976 bytes once unpacked, 56 loads, entry `0x800e0800`. It sets the PLL and SDRAM first. It is not the Hybrid's DSP program: the structure is alike, the addresses differ | code |
| DS2 | Where it runs | internal RAM `0x10001000`–`0x1001dc9f` and SDRAM `0x80000000`–`0x801009a0`. Written in C++ (29 static constructors) | code |
| DS3 | Rate families | three overlays (1×, 2×, 4× rates), one of them copied to `0x1001dca0` at start. A change of rate restarts the whole DSP program | code |
| DS4 | Audio path | one interrupt, from the dMAX transfer engine, calls a block function: once per sample frame at 1×, and as a loop over several frames per interrupt in the 2× and 4× overlays. The chain is a single function of fixed calls, not a table of blocks; the 4× overlay leaves out the reverb, EQ and dynamics calls | code; inferred (which call is which) |
| DS5 | Messages from the ARM | first bytes `s b e i f I F`; replies `ML` and `XF`. A parameter id is block, item, parameter, element, one byte each, as on the ARM side; the parameters are 72 C++ objects, not a flat table. Blocks 0 to 4 exist; a message for block 5 or above finds no object and is dropped | code |
| DS6 | Reverb memory | the only large buffer: SDRAM `0x80200000`, 560 KB, run through dMAX with 28 write and 58 read taps a block. No code names the SDRAM above it | code; inferred (absence) |
| DS7 | Audio buffers | all audio is floats (±1.0 full scale) in a ring of 16 frame vectors of 96 words at `0x10007620`. A vector ages through the stages: input section, meters and EQ at 4 frames old; dynamics, mixer, reverb sends and output stage at 9; sent at 10. So the chain has a fixed latency of 10 frames | code |
| DS8 | One frame vector | words 0–15 the 8 stereo mix buses; 16–43 the 28 inputs; 44–73 the 15 output pairs (at 1× with both optical ports set to ADAT; the bases are variables that follow the optical modes) | code; inferred (order within the groups) |
| DS9 | Mixer | a matrix of 8 mixes × 28 inputs × left and right gains at `0x10017000`, always computed in full | code |
| DS10 | Link to the FPGA | one McASP through two dMAX transfers; 24-bit samples packed four to three words, one frame per transfer, channel after channel | code |
| DS11 | Clock | 245.76 MHz: the DSP's timer runs at 122.88 MHz, two cycles a tick (measured 28 Dec 2026 with a measuring patch of our own; the stock code's own constant is 245 MHz). The PLL multiplies the input clock by 5 | measured 28 Dec 2026; code |
| DS12 | Load | the program limits its own load: on a parameter change it hands out a cycle budget for the frame, 245e6 / (1.05 × the sample rate), less fixed costs for the base, the optical ports and the reverb; strips are served in order, inputs then output pairs, MAIN first, and the first strip that does not fit and every one after it lose EQ, compression and levelling | code |
| DS13 | Replies to the ARM | two kinds, both unasked: meters (60 floats: 2 extra, the 28 inputs, the 30 outputs) and the load report, a float and a word (DS12). No reply carries status or errors | code |
| DS14 | Memory and cache | internal RAM is 128 KB (`0x10000000`–`0x1001ffff`); the processor has a 32 KB program cache that also serves external memory, and the program turns it on. The SDRAM control code sits in pieces of 4 KB every 32 KB, so it never displaces the audio code in the cache | documented ([TI datasheet](https://www.ti.com/lit/gpn/tms320c6722b)); code |
| DS15 | Stored form | in the serial flash: a length and a byte sum, then the boot script packed with a nibble Huffman code (a table of counts, then bits). The application never compares the sum, and while loading checks only the boot ROM's ping reply, not the section data | code |
| DS16 | A DSP that does not start | a load the boot ROM refuses shows "Bad load DSP / Press PAGE to skip"; PAGE then lets the unit run without a DSP. The application does not check that the program started; with no answer its link stays down, parameter messages are dropped and the meters stay empty | code |
| DS17 | Load measured | at 44.1 kHz, most timer ticks of a 2,786-tick frame: as found about 31%; with every input routed to every mix, the same; with the reverb 39%; with 7-band EQ on 20 or more inputs 66%; with compressors and levellers 78% at most (measured with a measuring patch of our own) | measured 28 Dec 2026 |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md).
