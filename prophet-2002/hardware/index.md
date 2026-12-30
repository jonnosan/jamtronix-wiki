# Sequential Prophet 2002: hardware

The computer and voice circuits are from Sequential's [technical manual TM2000A](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf) (December 1985, for the Prophet 2000 with the 877/878 memory
expansions), which has a functional description, parts lists with each chip's role, diagnostics and schematics. It describes
the keyboard model; the 2002 runs the same program (documented: [operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) and has no keyboard. The rest is
from reviews, owners' sites and [p2000floppy](https://sourceforge.net/projects/p2000floppy/). Addresses are from our reading of three program images (code;
[sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md#firmware-builds-read)), given for the rack's 4.3B unless a row says otherwise; nothing was tried on a unit.

## I/O

All rows: reported ([polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out | out | jack (not stated; inferred) | mono unbalanced each (not stated; inferred) | |
| IO2 | Eight single outputs, one per voice | out | jack (not stated; inferred) | mono each (not stated; inferred) | on Plus units, as a factory expander |
| IO3 | Sample input, with an impedance switch | in | jack (not stated; inferred) | mic or line, mono | |
| IO4 | Footswitches, two | in | jack (not stated; inferred) | switches | |
| IO5 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | THRU can be set to work as a second OUT |
| IO6 | Disk drive | in, out | built in | 3.5-inch double density, own format | now often a USB floppy emulator |
| IO7 | Mains | in | not stated | AC | internal supply, so no DC polarity applies |

The Prophet 2000 also has a 61-note velocity keyboard
(reported: [Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000)).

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

Digital up to each voice's converter, analogue after: every one of the eight voices has its own filter and amplifier chip.

```mermaid
flowchart LR
  in([sample input]):::ext --> adc["12-bit A/D"]:::conv --> ram["sample RAM, 256 K or 512 K words"]:::dig
  cpu["68B09 CPU, 32 KB EPROM, scratchpad RAM"]:::dig -.-> cust["4 × custom chip: sample addressing, 2 voices each"]:::dig -.-> ram
  ctl([panel, keys via 68B01, MIDI via 68B50, disk via 1770]):::ext -.-> cpu
  ram --> dac["8 × 12-bit D/A"]:::conv --> vcf["8 × CEM3379: filter, amplifier"]:::ana --> mix["mixer"]:::ana --> out([stereo out]):::ext
  vcf --> sgl([single outs]):::ext
  cv["12-bit CV DAC and sample-and-holds"]:::conv -.-> vcf
  cpu -.-> cv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The CPU computes the envelopes and writes each voice's cutoff, resonance and level through one CV DAC; each voice's
CEM3379 needs only those three voltages. Voices 1–4 sum to the left output, 5–8 to the right, both to mono (documented: [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)).

### Logical: inside the CPU, stock firmware

The program's structure, as read from the images: the FIRQ handler moves MIDI bytes between the ACIA and ring buffers, the
IRQ handler (through a vector kept in RAM) takes key data from `$4000`, and a main loop parses MIDI and runs the panel (code).
The CPU makes no sound itself: four custom chips read sample memory for the
eight voices, and the CPU tells them what to play (pitch, direction, voice) and computes the control voltages (documented: [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)).

```mermaid
flowchart LR
  subgraph CPU["CPU program (read from the images)"]
    direction LR
    m["MIDI, keys, arpeggiator"]:::dig -.-> v["voice allocation, sounds, maps, presets"]:::dig -.-> e["envelopes, LFO"]:::dig
  end
  v -.-> p["custom chips: sample playback, 8 voices"]:::dig --> a["analogue voice"]:::ana --> o([outputs]):::ext
  e -.-> a
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Sequential's later versions (up to 4.3B) and the code on floppies change features, not the sound path.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Samples | 12-bit linear words in dynamic RAM, read at 15.625, 31.25 or 41.67 kHz (8 MHz ÷ 512, 256, 192) by the custom chips, which cycle at about 92 kHz; each voice's DAC is double-latched to remove jitter; a sample stays in one half of memory | digital | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)); reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K2 | Transposition | 43 semitones about the sampled pitch, a range that depends on the rate | digital | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K3 | Loops | a sustain loop and a release loop per sound, forwards, backwards or both ways; playback reversible; loop points step between zero crossings | digital | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| K4 | Filter | four-pole resonant low-pass, one per voice, with key tracking and an envelope | analogue, CEM3379 | reported ([polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002), [Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |
| K5 | Amplifier | in the same chip | analogue, CEM3379 | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |
| K6 | Envelopes | ADSR for amplitude and filter per voice, with a second release rate and velocity amounts; computed by the CPU and sent as control voltages | digital, applied in the analogue voice | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)); reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K7 | LFO | one per preset, to pitch, filter or level | digital (inferred) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K8 | Effects | none | — | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68B09, 8-bit, clocked from 8 MHz (so a 2 MHz bus, inferred from the 6809's divide-by-four clock) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| P2 | Program memory | one 27256 EPROM, 32 KB (see [boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md)) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| P8 | Scratchpad RAM | 6116-type static RAM (U212/13); calculations, arpeggiator, stack and key data; the preset parameters copied in from ROM at power-on; it holds the program when a diagnostic disk runs | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| P3 | Sample memory | 256 K words on early Prophet 2000s, 512 K words on the 2002 and expanded 2000s, 1 M words with a later expansion | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| P4 | Voices | 8 | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000)) |
| P5 | Memories | 16 sounds, 16 maps, 12 presets, half of each tied to each half of sample memory | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| P6 | Display | three-digit LED | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| P9 | Display drive | the refresh writes a segment byte to `$2000` and a digit strobe to `$2040`, from a display word in RAM | code |
| P7 | Master clock | 16 MHz crystal divided to 8 MHz (and 997 Hz); later units clock the custom chips from an added 6 MHz circuit | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | CEM3379, eight | voice filter and amplifier | — | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html), [polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)) |
| H2 | 68B09 (U215) | CPU; IRQ from the keyboard processor, FIRQ from the MIDI UART and the sample A/D, a third interrupt from the clock divider (NMI, inferred) | vectors at `$FFF0`–`$FFFF` (code) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H3 | 27256 (U214) | operating ROM, selected when A15 is high | `$8000`–`$FFFF` (code) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H4 | 6116-type RAM (U212/13) | scratchpad | the program clears `$5000`–`$7FFF` at a cold start (code); how the chips fill that range is open ([Q1](#open-questions)) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H5 | 68B50 ACIA (U211) | MIDI; clocked at 500 kHz from the timer, which it divides by 16 for 31.25 kbaud; the faster rates of the baud-rate command presumably change the timer's divider (inferred) | `$3000` status and control, `$3001` data; set up with `$95` (code) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H6 | 8254 timer (U216) | sample and tune clocks (the tune clock through a 564 phase-locked loop, for pitch bend, LFO and master tune), the 500 kHz MIDI clock and A-440, and timing the panel knobs' one-shot pulses | lower 32 KB (inferred) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H7 | WD 1770 (U205) | floppy controller | lower 32 KB (inferred) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H8 | 68B01 (U206) | keyboard processor: scans the 5-octave, two-switch-per-key matrix with a 4022 counter and reports notes with velocity (Prophet 2000) | — | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H9 | Custom chip ×4 (U233–U236, Sequential I-624) | sample-memory addressing and playback, two voices each, chained by a sync signal; one also reads, one writes, sample data for the CPU | — | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H10 | 12-bit successive-approximation A/D | sampling; two 8-bit registers read by the CPU on each conversion interrupt | — | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H11 | 8 voice DACs, one CV DAC | 12-bit playback and control voltages | the CV DAC: `$21C0` channel and strobe, `$21C8` low byte, `$21D0` high byte (code) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| H12 | 74HC138 decoders (U218, U225, U226, U229) | chip selects: U218 decodes A12–A14, the others lower lines | — | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |

## Memory map

From the code: the reset handler, the interrupt handlers and every load and store to a fixed address, the same in all three
images unless a row says otherwise. It fits the [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)'s
decoding: ROM with A15 high, and the peripherals in 4 KB blocks of the lower half chosen by A12–A14 (documented). Sample
memory is not in the CPU's address space: the custom chips address it (documented), and as the program and the disks see it,
it is described in [file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md#sample-memory).

| ID | Range | Use | Tag |
|---|---|---|---|
| A1 | `$2000`–`$21FF` | output latches, written and never read; decoded every `$40`, and every 8 bytes from `$21C0` ([latches](#output-latches)) | code |
| A2 | `$3000`, `$3001` | MIDI ACIA (68B50): status and control, data | code |
| A3 | `$4000`–`$4006` | input ports ([inputs](#input-ports)) | code |
| A4 | `$5000`–`$7FFF` | work RAM, cleared at a cold start; the IRQ vector at `$5000`, ring buffers for MIDI and key data `$5006`–`$51FF`, the direct page at `$5200` | code |
| A5 | `$6000` | a warm-start word: `$55AA` here at reset sends the CPU to `$6002` ([B5](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#B5)) | code |
| A6 | `$8000`–`$FFFF` | the program EPROM; the 6809 vectors at `$FFF0`–`$FFFF` | code |
| A7 | the floppy controller | not found among the addresses the code uses; it may be one of `$4000`–`$4006` ([Q2](#open-questions)) | code (not found) |

### Output latches

| ID | Address | Use | Tag |
|---|---|---|---|
| O1 | `$2000` | display segment data | code (writes); inferred (role) |
| O2 | `$2040` | display digit strobe, written with every `$2000` write; also the panel and key scan column | code (writes); inferred (role) |
| O3 | `$2080` | voice or sample-engine mode: `$30` at reset, `$20` while a voice is set up | code (values); inferred (role) |
| O4 | `$20C0`, `$2100` | control latches written from tables during voice and parameter set-up | code (writes); inferred (role) |
| O5 | `$2140` | a control latch written beside the tests of `$4001` | code (writes); inferred (role) |
| O6 | `$2180` | a bit-serial output: a word shifted out one bit at a time | code (writes); inferred (role) |
| O7 | `$21C0` | CV DAC channel and write strobe: the channel bits, then the strobe bits set (`OR $38`) | code |
| O8 | `$21C8`, `$21D0` | CV DAC data, low and high byte; one DAC whose output goes to each voice's sample-and-hold ([H11](#H11)) | code (addresses); documented (one CV DAC) |
| O9 | `$21E0`, `$21E8`, `$21F0`, `$21F8` | gate or trigger latches: `$02` at reset; `$21E0` gets `$04` on key events | code (values); inferred (role) |
| O10 | `$21D8` | not used by any of the three images | code |

### Input ports

| ID | Address | Use | Tag |
|---|---|---|---|
| N1 | `$4000` | key data from the keyboard processor, read by the IRQ handler into a ring buffer until it reads 0 | code (reads); documented (IRQ from the keyboard processor) |
| N2 | `$4001` | status bits tested before a voice is gated | code (reads); inferred (role) |
| N3 | `$4002` | the 12-bit sample A/D, signed (±2048), shown on the display while sampling | code (reads); inferred (role) |
| N4 | `$4004`, `$4005` | a 12-bit read: sample data in the sample-dump send loop, and a control reading elsewhere | code (reads); inferred (role) |
| N5 | `$4006` | the panel buttons, one byte, inverted | code (reads); inferred (role) |

Nothing in the program writes to `$4000`–`$4006`, and nothing reads `$2000`–`$21FF` (code): the panel can be read and lit,
but no address takes a button press from outside.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the two 6116-type RAMs of the technical manual sit in `$5000`–`$7FFF`, which the program clears as one 12 KB block |
| Q2 | Where the WD 1770 floppy controller and the 8254 timer are in the map |
| Q3 | The exact role of each latch in `$2080`–`$2180` and of the gate latches |
| Q4 | How the sample RAM is reached for the sample dump, beyond the 12-bit read at `$4004`/`$4005` |

## Sources

Sequential's [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf) and operation manual, reviews and owners' pages, and the [p2000floppy](https://sourceforge.net/projects/p2000floppy/) definitions. Details in [sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md).
