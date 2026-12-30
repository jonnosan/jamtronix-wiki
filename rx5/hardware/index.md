# Yamaha RX5: hardware

From Yamaha's RX5 overall circuit diagram, one A1 sheet with the parts list and the address map
([Polynominal's copy](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf)), and the
[owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf) for the sockets and
specifications, unless a row says otherwise. Rows tagged code come from an off-line read of both program EPROMs
([boot-and-firmware.md](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md)); nothing was tried on a unit.

## I/O

All rows: documented (the owner's manual's sockets and specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | L/MONO, R | out | 1/4" jack | mono unbalanced each | the stereo mix |
| IO2 | Individual outputs, 12 | out | 1/4" jack | mono unbalanced each | one per output channel, each with its own volume slider; each pad pair has a fixed channel unless reassigned |
| IO3 | PHONES | out | stereo jack | stereo (two channels on one jack) | |
| IO4 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | |
| IO5 | CASSETTE/TAPE SYNC IN, OUT | in; out | jack | tape data, and tape sync | |
| IO6 | EXT. CLOCK IN, OUT | in; out | jack | clock pulses for non-MIDI gear | |
| IO7 | Click out | out | jack | metronome click | reported ([Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html)) |
| IO8 | FOOT SWITCH | in | jack | start and stop | |
| IO9 | WAVEFORM DATA CARTRIDGE | — | cartridge slot | wave ROM cartridge, inserted with the power off | |
| IO10 | DATA CARTRIDGE | — | cartridge slot | RAM4 data cartridge | |
| IO11 | DC 12V IN | in | socket | 12 V DC from the PA-1210 adaptor; polarity not stated | |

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

Digital to twelve DACs, one per output channel; after them, the twelve channel sliders, filters and the mixer are
analogue.

```mermaid
flowchart LR
  panel([pads, keys, sliders, LCD]):::ext -.-> cpu["HD63B09E CPU; 2 × 32 KB EPROM; 24 KB RAM"]:::dig
  midi([MIDI, tape, clock]):::ext -.-> mcs["YM3802 MIDI (MCS)"]:::dig -.-> cpu
  cpu -.-> adg["2 × YM3907 (ADG)"]:::dig
  rom["2 × 1-Mbit wave ROM"]:::dig --> wdp["YM3908 (WDP)"]:::dig
  cart([wave cartridge]):::ext --> wdp
  adg -.-> wdp
  wdp --> dac["12 × YM3014 DAC"]:::conv
  dac --> op["op-amps (M5218L), channel sliders"]:::ana --> mix["mixer"]:::ana --> out([L/mono, R, 12 outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The split of work between the two YM3907s and the YM3908 is inferred from their names on the parts list (ADG,
WDP) and the wiring; no datasheet was found.

### Logical: inside the YM3907 and YM3908, stock firmware

No datasheet or program has been read, so the sound chips are one box.

```mermaid
flowchart LR
  subgraph SND["YM3907 ×2 and YM3908: not documented"]
    direction LR
    v["16 voices (reported): start, loop, end, envelope, pitch, bend, reverse"]:::dig
  end
  cpu(["CPU writes per voice"]):::ext -.-> v
  v --> dac(["12 DACs"]):::ext
  class SND box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Owners' hardware replaces the wave cartridge ([gligli/rx5usb](https://github.com/gligli/rx5usb)) or the
RAM chips ([MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg)); the program is untouched (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 16 at once | digital | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/yamaha/rx5), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_RX-5)) |
| K2 | Samples | 12-bit (internal and RAM copies, per Yamaha); cartridge voices may be 8- or 12-bit; 25 kHz | digital | documented (12-bit); format and rate reported ([jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom)) |
| K3 | Envelope | attack, decay 1 to a level, decay 2, release; a gate time | digital | documented; reported ([jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom)) |
| K4 | Pitch | per voice and per note; a bend envelope (rate and range) | digital | documented |
| K5 | Reverse, damp, loop | reverse playback with its own attack; damp; loop on or off | digital | documented |
| K6 | Converters | twelve YM3014, one per output channel | converter | documented |
| K7 | Mix | twelve channel sliders and a master, summed to stereo | analogue | documented |
| K8 | Filter, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi HD63B09EP (6809 family) | documented |
| P2 | Program memory | two EPROMs (512AV100, 512BV100), 32 KB each, banked into `0x8000`–`0xFFFF` | documented |
| P3 | RAM | three TC5564 static RAMs, 8 KB each; a lithium battery keeps memory | documented; the battery type reported ([Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html)) |
| P4 | Sound engine | 2 × YM3907, YM3908, 2 × M5M23C100 wave ROMs, 12 × YM3014 | documented |
| P5 | Voices available | 24 internal, 12 RAM copies, 28 on the cartridge supplied | documented |
| P6 | Sequencer | 100 patterns of up to 99 bars, 20 songs of up to 999 parts, 3 chains; quantize 1/2 to 1/48 | documented |
| P7 | Display | LCD, 2 lines of 16 characters | documented |
| P8 | Clocks | an 8 MHz ceramic resonator and a 6.4 MHz crystal; which drives which is not stated | documented |
| P9 | Size, weight | 439 × 340 × 88 mm, 3.8 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63B09EP (IC17) | CPU | — | documented |
| H2 | 512AV100 (IC21), 512BV100 (IC77) | program EPROMs, ROM #1 and #2, picked by the ROMS line from the YM3802's P6 pin | `0x8000`–`0xFFFF`, one at a time | documented |
| H3 | TC5564PL (IC22–24) | RAM #1–#3 | `0x2000`–`0x7FFF` | documented |
| H4 | YM3802 (IC25) | MIDI communication (MCS): the MIDI serial port, MIDI clock, timers and an 8-bit port (P0–P7) that carries the key-row select, the ROMS line, the foot switch, SYNC FLG, TONE and CLICK | `0x0000`–`0x001F` | documented; how the firmware uses it below (code) |
| H5 | YM3907 (IC47, IC48) | sound, "ADG" | `0x0020`–`0x003F`, `0x0040`–`0x005F`, write only | documented |
| H6 | YM3908 (IC49) | sound, "WDP" | not on the CPU bus | documented |
| H7 | M5M23C100 (IC45, IC46) | wave mask ROMs, 1 Mbit each | not on the CPU bus | documented; size inferred from the part |
| H8 | YM3014 (IC50–61) | DACs | — | documented |
| H9 | M58990P-1 (IC12) | ADC, for the sliders (inferred) and the battery level (inferred) | `0x0080` read, `0x00A0` start | documented |
| H12 | LCD module | 2 × 16 characters; the code polls a busy flag in bit 7 of its command register and writes text through its data register, as on an HD44780-type controller | `0x0060` command, `0x0061` data | documented (address); controller type inferred from the code |
| H10 | PST518B-2 (IC6) | reset | — | documented |
| H11 | TLP552 | MIDI-in optocoupler | — | documented |

## Memory map

From the address map printed on the circuit diagram (documented:
[circuit diagram](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf)).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x00FF` | I/O (below) | documented |
| A2 | `0x0100`–`0x0FFF` | images of the I/O page | documented |
| A3 | `0x1000`–`0x1FFF` | data cartridge, 4 KB window, with a stretched E cycle; its high address bits set at `0x00C4` | documented |
| A4 | `0x2000`–`0x3FFF`, `0x4000`–`0x5FFF`, `0x6000`–`0x7FFF` | RAM #1, #2, #3 | documented |
| A5 | `0x8000`–`0xFFFF` | ROM #1 when the ROMS line is 1 or at reset, ROM #2 when it is 0 | documented |

Inside the RAM, from the code (IC21 and IC77 agree):

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A6 | `0x2C00`–`0x2CFF` | MIDI transmit ring buffer | code |
| A7 | `0x2D00`–`0x2DFF` | MIDI receive ring buffer, filled by the interrupt handler; the running status is put back into it, and the main loop parses it | code |
| A8 | `0x3384`–`0x33A3` | the LCD's text as shown (32 characters) | code |
| A9 | `0x33A4`–`0x33C3` | the text to show; a refresh copies what differs to the LCD | code |
| A10 | `0x33C4` | copy of the YM3802 P0–P7 output | code |
| A11 | `0x33C5`–`0x33D4` | key scan image, two bytes per row | code |
| A12 | `0x37FF` | initial stack | code |
| A13 | `0x4000` onwards | bulk dump receive buffer | code |

| ID | Port | Write | Read | Tag |
|---|---|---|---|---|
| O1 | `0x00`–`0x1F` | YM3802 | YM3802 | documented |
| O2 | `0x20`–`0x3F` | YM3907 #1 | — | documented |
| O3 | `0x40`–`0x5F` | YM3907 #2 | — | documented |
| O4 | `0x60`–`0x7F` | LCD (stretched E) | LCD | documented |
| O5 | `0x80`–`0x9F` | — | ADC output | documented |
| O6 | `0xA0`–`0xBF` | ADC address latch and start | — | documented |
| O7 | `0xC0` | — | wave ROM data (WROM) | documented |
| O8 | `0xC4` | cartridge address, high bits | — | documented |
| O9 | `0xC8` | — | cartridge status | documented |
| O10 | `0xCC` | — | switch data | documented; read for the row the YM3802's P0–P2 select ([key matrix](#key-matrix), code) |
| O11 | `0xD0` | clear the FIRQ counter | — | documented |
| O12 | `0xD4` | — | external clock sync | documented |
| O13 | `0xD8`, `0xDC` | LEDs #1, #2 | — | documented |
| O14 | `0xE0`–`0xFF` | not used | — | documented; the firmware reads `0xE0`–`0xE3` at power-on for the factory-test values ([K3](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#K3), code) |

The CPU's read of wave ROM data at `0xC0` is presumably how it checks a newly inserted cartridge's voice table
(inferred).

### The YM3802 as the firmware uses it

The YM3802 has four fixed registers and four banked ones: the firmware writes a group number 0–9 to register 1, then
reads or writes registers 4–7 of that group (code: 51 such selects in IC77, 33 in IC21). The register names are
those of [MAME's YM3802 model](https://github.com/mamedev/mame/blob/master/src/devices/machine/ym3802.h) (reported);
each use matches the code.

| ID | Register | Use in the code | Tag |
|---|---|---|---|
| Y1 | `0x01` | group select, written before every banked access | code |
| Y2 | `0x02` | interrupt status, read by the IRQ handlers, which dispatch on its bits: `0x20` MIDI byte received, `0x40` transmit buffer empty, `0x01` real-time message (Start, Continue, Stop), `0x80` general timer; others to their own handlers | code; bit names reported (MAME) |
| Y3 | `0x03` | interrupt clear: each handler writes its bit back | code |
| Y4 | group 3, `0x04` and `0x06` | receive status (bit 7 data ready, bits 4–5 errors) and the received MIDI byte | code |
| Y5 | group 5, `0x04` and `0x06` | transmit status (bit 6 ready) and the byte to send | code |
| Y6 | group 1, `0x06` | the real-time message byte read on interrupt bit `0x01` | code |
| Y7 | groups 7 and 8, `0x06`/`0x07` | written as 16-bit pairs; in the YM3802 these are the sequencer counters and the general and MIDI clock timers | code; purpose reported (MAME) |
| Y8 | group 9, `0x05` | the P0–P7 output, kept in RAM at `0x33C4`: bits 0–2 select the key row, bit 6 is the ROMS line | code; the wiring documented |
| Y9 | group 9, `0x06` | the P0–P7 input; bit 7 (P7) is the foot switch | code; the wiring documented |

### Key matrix

The key scan (IC77 `0x808B`) puts each of 8 rows on P0–P2 and reads the switch port `0xCC`, keeping two bytes per
row at `0x33C5`–`0x33D4` (code). Which key sits on which row and bit was not traced.

## Sources

Yamaha's overall circuit diagram (parts list, address map, clocks, the YM3802's port wiring), owner's manual
(sockets, specifications) and an off-line read of the two program EPROMs (V1.12). Details in [sources.md](https://wiki.jamtronix.com/rx5/sources/index.md).
