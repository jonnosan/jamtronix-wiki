# Yamaha TX16W: hardware

Most of this page comes from "TX16W Technical Information" by Oskar Enoksson and Magnus Lidström, worked out from Yamaha's circuit diagram and
test programs of their own ([archived copy](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec);
[another copy](http://www.youngmonkey.ca/nose/audio_tech/synth/Yamaha-TX16W.html)). Its authors mark some items as unverified; so do we.

## I/O

All rows: documented (TX16W owner's manual, D1: front and rear panels, specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIXED OUTPUT I, II | out | not stated | mono unbalanced each (not stated; inferred) | the stereo mix; any voice can go to either or both |
| IO2 | INDIVIDUAL OUTPUT 1–8 | out | not stated | mono unbalanced each (not stated; inferred) | voices 1–8; with them on, one of the two filter chips is bypassed (reported, [Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| IO3 | PHONES | out | not stated | stereo | the same signal as the mixed outputs |
| IO4 | SAMPLE, with MIC/LINE switch and GAIN | in | stereo phone jack | mono at 16.7, 33.3 or 50 kHz, or stereo at 33.3 kHz | front panel; LINE/MIC is a 30 dB pad |
| IO5 | EXT TRIG | in | not stated | audio or footswitch | plays a set note, or starts sampling |
| IO6 | FOOT SW | in | not stated | switch | starts sampling |
| IO7 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO8 | EXT. PORT | in, out | not stated | RS-422 (reported, Enoksson and Lidström) | reserved by Yamaha for later high-speed transfer; used by Typhoon (reported, [NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| IO9 | Disk drive | in, out | built in | 3.5-inch, 720 KB double density | the controller cannot drive a 1.44 MB disk (reported, Enoksson and Lidström) |
| IO10 | Mains | in | not stated | 120 V, or 220/240 V; 25 W | internal supply, so no DC polarity applies |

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

All digital from the wave memory to the converters: the voice chip reads 12-bit words, two Yamaha filter chips work on them, and analogue
filters follow the converters.

```mermaid
flowchart LR
  in([SAMPLE in]):::ext --> adc["12-bit A/D"]:::conv --> cpu["68000, 8 MHz"]:::dig
  cpu --> wram["wave RAM, 12-bit, 1.5–6 MB"]:::dig
  fd([floppy, MIDI, RS-422, panel]):::ext -.-> cpu
  wram --> gew["YM2409 GEW: voices"]:::dig --> adf["2 × YM2412 ADF: filters"]:::dig
  sub["63B09E, 2 MHz"]:::dig -.-> adf
  cpu -.-> sub
  adf --> dac["D/A, stereo and 8 single"]:::conv --> lpf["low-pass filters"]:::ana --> out([mixed and single outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The two processors share nothing but the filter controller's 64 KB RAM, which the 68000 can write (reported: [Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)).

### Logical: inside the GEW and ADF chips, stock firmware

The programs that drive the voice and filter chips are part of the OS loaded from floppy; how the chips work inside is not published.

```mermaid
flowchart LR
  subgraph OS["OS on the 68000 and 6809"]
    direction LR
    m["MIDI, performance, voice, timbre"]:::dig -.-> g["GEW commands: wave, pitch, amplitude EG, LFO"]:::dig
    m -.-> f["filter tables, filter EG and LFO, on the 6809"]:::dig
  end
  w["wave RAM"]:::dig --> v["GEW: 16 voices"]:::dig --> a["ADF: filter tables"]:::dig --> o([outputs]):::ext
  g -.-> v
  f -.-> a
  class OS box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Typhoon replaces the OS but not the chips: the same sound path with dynamic voice allocation, two LFOs and two four-stage envelopes per
channel and eight modulation routings, and new filter tables (reported: [NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)).
NuEdge also gave away a low-pass and a phaser filter table that work with both OSes (reported: [TX16W Homepage, archived](https://web.archive.org/web/20250609223653/http://www.dompselaar.org/Yamaha/TX16W/MP/)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sample playback | 16 voices read 12-bit words from wave RAM shared with the 68000 through a bus arbiter | digital, YM2409 GEW | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| K2 | Filter | digital, 17 types in the Yamaha OS, built from filter tables of 10 × 10 shapes; one filter per voice | digital, 2 × YM2412 ADF run by a 63B09E | documented; reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_TX16W)) |
| K3 | Envelopes, LFOs | per timbre in the Yamaha OS: amplitude and pitch EG, LFO; filter EG and LFO per filter | digital | documented |
| K4 | Output converters | fixed rate, said to be about 400 kHz | converter | reported ([Cyclone FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all)) |
| K5 | Output filters | analogue low-pass after the stereo and single-output converters | analogue | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| K6 | Sampling | 12-bit, through switchable 16 kHz, 33 kHz stereo and 50 kHz low-pass filters | converter | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| K7 | Effects | none | — | reported ([polynominal.com](https://www.polynominal.com/yamaha-tx16w/)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000, 8 MHz; a 63B09E (6809 family), 2 MHz, runs the filters | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [Cyclone FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all)) |
| P2 | Program memory | 16 KB boot EPROM only; the OS runs from 128 KB system RAM | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| P3 | Wave memory | 1.5 MB, to 6 MB with three EMM15 modules; 12-bit words | documented |
| P4 | Sampling | 12-bit; mono at 16.7, 33.3 and 50 kHz, stereo at 33.3 kHz. Typhoon adds 25 kHz | documented; reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| P5 | Voices | 16; a performance has up to 16 voices, each on its own MIDI channel | documented |
| P6 | Memories (Yamaha OS) | 32 performances, 32 voices, 64 timbres, 32 filters, 64 waves, 16 filter tables, all volatile | documented |
| P7 | Display | 2 lines of 40 characters, lit | documented |
| P8 | Longest sample | 262,144 words (about 8 s at 33 kHz), a hardware limit | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68000 | main CPU, 8 MHz | — | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H2 | 63B09E | filter controller, 2 MHz | its RAM at `0x080000`–`0x09FFFF` (even bytes) | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H3 | YM2409 (GEW) | voice generator | write registers `0x0A0000`, `0x0A0002` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H4 | 2 × YM2412 (ADF) | digital filters | on the 6809's bus | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H5 | WD1772 | floppy controller | `0x100020`–`0x100026` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H6 | 2 × HD63B50 (6850 type) | MIDI UART, RS-422 UART | `0x100080`, `0x1000A0` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H7 | DMC40267 LCD | 2 × 40 display | `0x100000`, `0x100002` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H8 | 27128 (16 KB EPROM) | boot ROM | `0x040000` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H9 | HM65256 pseudo-static RAM | 128 KB system RAM | `0x000000` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| H10 | TC511000 (1M × 1 DRAM) | wave memory | `0x800000` up | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |

## Memory map

From the 68000's side, as Enoksson and Lidström read the circuit diagram ([TX16W Technical Information](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x01FFFF` | system RAM, 128 KB; the boot ROM is mapped here at reset until the boot code switches it out | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| A2 | `0x040000`–`0x043FFF` | boot ROM, mirrored up to `0x07FFFF` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| A3 | `0x080000`–`0x0BFFFF` | tone generator board: filter RAM, GEW registers, filter-controller halt (`0x0A4000`), wave-memory and output switch (`0x0AC000`) | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| A4 | `0x0C0000`–`0x0FFFFF` | sampling A/D (`0x0C0000`), panel keys and LEDs (`0x0D0000`–`0x0D0010`), foot switch and disk-change (`0x0E0000`), output levels, sampling and RS-422 rate (`0x0F0000`–`0x0F0006`) | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| A4a | `0x0D0001` | in OS 2.06 a status register: before the sampling loop the code waits until it reads `0x7F` (at `0x625A`), and other routines test single bits of it; whether this is the panel controller's handshake or a separate one is not settled | code; inferred (its role) |
| A5 | `0x100000`–`0x17FFFF` | slow bus: LCD, floppy controller, drive select, timer acknowledge (`0x100060`), the two UARTs | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| A6 | `0x800000`–`0xFFFFFF` | wave memory (in OS 2.06 its base is loaded at `0x7A4E` and kept in the variable `0x13E92`: code); 12 bits in the top of each 16-bit word, so no byte writes | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |

| ID | Level | Interrupt | Tag |
|---|---|---|---|
| Q1 | 1 | timer, every 2.56 ms, from the voice chip's clock | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| Q2 | 2 | MIDI UART | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| Q3 | 3 | RS-422 UART | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |

## Sources

The owner's manual (specifications, panel, memories) and the [TX16W Technical Information](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec);
the circuit diagram is also on GitHub as [bhamadicharef/Yamaha-TX16W-Schematics](https://github.com/bhamadicharef/Yamaha-TX16W-Schematics). Details in [sources.md](https://wiki.jamtronix.com/tx16w/sources/index.md).
