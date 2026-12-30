# DMX: hardware

From Oberheim's DMX service manual of March 1982 ([polynominal.com](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) unless a row
says otherwise. [MAME's DMX driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) was written from the same manual, the 1983 schematics and
[Electrongate's voice card notes](https://www.electrongate.com/dmxfiles/dmxcards.html), and emulates the early, non-MIDI hardware.

## I/O

All rows: documented (DMX service manual, March 1982), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left, Right | out | 1/4" jack | mono unbalanced each | the stereo mix; each voice has a fixed pan set by two resistors |
| IO2 | Mono | out | 1/4" jack | mono unbalanced | passive sum of left and right |
| IO3 | Voice outputs, eight | out | 1/4" jack | mono unbalanced | each voice card, before its fader |
| IO4 | Metronome (Click out) | out | 1/4" jack | 1 ms pulse, +10 V after ECO 304 | can trigger other gear; some need a longer pulse |
| IO5 | External clock in, out | in; out | 1/4" jack; out is TRS | 96 a quarter note on early software; 24/48/96 on Revision 4 | the ring of Clock Out is an open-collector output (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| IO6 | Sync to tape in, out | in; out | 1/4" jack | 2,400/4,800 Hz tone | a plug in Sync In shows as a switch to the program |
| IO7 | Cassette to tape, from tape | out; in | jack | data, 2,400/4,800 Hz | both cables must be connected (ECO 302) |
| IO8 | Trigger inputs, eight | in | 1/4" jack | 1–5 V positive | |
| IO9 | CV inputs, eight | in | 1/4" jack | 0 to about 5 V; pitch or volume | the jack also supplies a voltage, so a pot alone works |
| IO10 | Footswitches: Start/Stop, Next | in | 1/4" jack | contact closure | |
| IO11 | Cassette Enable, Memory Protect | — | rear toggle switches | | read by the program |
| IO12 | MIDI In, Out | in; out | 5-pin DIN | MIDI | Revision 4 units and retrofits only (documented: [addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)); a Thru connector on [Electrongate's board](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html) (reported) |
| IO13 | Mains | in | cable | 95–130 or 190–260 V AC, 50–60 Hz, 30 W | |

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

Each voice card is its own small sample player; the Z80 only sends two trigger bits per card. After the converters everything is analogue.

```mermaid
flowchart LR
  panel([buttons, triggers, footswitches, tape]):::ext -.-> cpu["Z80, 2.46 MHz; 8 KB EPROM, 8 KB RAM"]:::dig
  cpu -.-> disp["display: 16 characters"]:::dig
  cpu -.-> tr["trigger latches: 2 bits a card"]:::dig
  tr -.-> clk["each card: 555 clock and counter"]:::ana
  clk -.-> rom["sample EPROM, 4 KB (cymbal: 8 x 4 KB)"]:::dig
  rom --> dac["AM6070 companding converter"]:::conv
  eg["release envelope (some cards)"]:::ana -.-> dac
  dac --> flt["six-pole low-pass filter"]:::ana --> mix["faders, pan resistors, stereo mixer"]:::ana --> out([left, right, mono]):::ext
  cv([CV in, pitch trimmer]):::ext -.-> clk
  click["metronome one-shot"]:::ana --> mix
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The voice outputs leave before the faders, one socket each.

### Logical: inside the Z80, stock firmware

The program makes no sound of its own except the metronome click and beeps.

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    seq["sequences and songs; 1/192-note grid on Revision 4"]:::dig -.-> trg["trigger mode 1, 2 or 3 for each card"]:::dig
    rec["recording, quantize, swing, flams"]:::dig -.-> seq
    tape["cassette, sync to tape; MIDI on Revision 4"]:::dig -.-> seq
  end
  tim(["40103 timer, or clock in, or tape sync"]):::ext -.-> seq
  trg -.-> cards["voice cards"]:::ana
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known as firmware. The retrofits replace hardware: Oberheim's and [Electrongate's](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html) MIDI boards take the place of the memory expansion board, and
[Electrongate's MRAM board](https://www.electrongate.com/dmxfiles/mram.html) replaces the battery RAM and takes the Z80 onto itself (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voice cards | three kinds: normal (three variations of one sound, by pitch or by volume), split (one EPROM holding two sounds; both trigger bits play the second) and the two-slot cymbal | digital, converter, analogue | documented |
| K2 | Sample clock | a 555 per card; the pitch trimmer and the CV input set its rate; the trigger mode changes it for pitch-variation cards | analogue | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| K3 | Sample playback | a 12-bit counter steps the EPROM from its start when triggered | digital (discrete) | documented |
| K4 | Converter | AM6070 8-bit companding converter on each card; its reference current sets the loudness | converter | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| K5 | Sample coding | A-law ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) or μ-law ([Wikipedia](https://en.wikipedia.org/wiki/Oberheim_DMX)); the sources differ. About 16 to 32 kHz depending on the voice | digital | reported |
| K6 | Envelope | a release envelope on some cards drives the converter's reference (the hi-hat's decay set by C3, 2–10 µF) | analogue | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| K7 | Filter | three op-amp sections, a six-pole elliptic low-pass, set above each sound's band; two settings, about 10 and 16 kHz | analogue | documented; the two cut-offs reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| K8 | Who cuts whom | each card plays one of its three sounds at a time, so eight voices at once | digital | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| K9 | Mixer | faders, fixed pan resistors, two summing amplifiers, a stereo master volume; mono by a passive sum | analogue | documented |
| K10 | Metronome | a one-shot on port `40`; mixed in only while recording; two loudness levels | analogue | documented |
| K11 | Oscillators, LFO, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80, 2.456 MHz: a crystal divided by two. The text says 4.912 MHz, the parts list 4.9152 MHz | documented; the discrepancy reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| P2 | Program memory | 8 KB: two 2732 EPROMs, U18 (0) and U17 (1) | documented |
| P3 | RAM | 8 KB: four 6116, battery-backed; 24 KB on expanded-memory and MIDI units | documented; the 24 KB reported ([Electrongate, DMX and DX compared](https://www.electrongate.com/dmxfiles/comparison.html)) |
| P4 | Sound engine | eight voice cards, sample EPROMs, one AM6070 each; no sound chip | documented |
| P5 | Sounds | 24: three bass, three snare, three hi-hat (closed, accent, open), six toms, two ride, crash, two tambourine, rim shot, two shaker, clap | documented |
| P6 | Memory capacity | 2,000 events, 100 sequences, 50 songs (1982); 5,000 notes on Revision 3; 7,000 events and 200 sequences on Revision 4 | documented; 200 sequences reported ([Electrongate, DMX and DX compared](https://www.electrongate.com/dmxfiles/comparison.html)) |
| P7 | Tempo | 25–250 beats a minute | documented |
| P8 | Frequency response, dynamic range | 10 Hz to 16 kHz, varying by voice; 80 dB | documented |
| P9 | Battery | 3.6 V NiCd, charged from +12 V; about a month without power, 14 hours to charge | documented; reported ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) |
| P10 | Size, weight | 457 × 300 × 127 mm; 5.4 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 | CPU | — | documented |
| H2 | 2 × 2732 | program, U18 and U17 | `0x0000`–`0x1FFF` | documented |
| H3 | 4 × 6116, low standby current | RAM, U16–U13 | `0x2000`–`0x3FFF` | documented |
| H4 | 74LS42 (U2) | memory decode from address bits 11–13 | — | documented |
| H5 | 74LS42 (U7), and U2, U9 on the switch board | I/O decode from address bits 0–6 | — | documented |
| H6 | 40103 (U11), 4013 (U23) | tempo timer and the interrupt flip-flop; Clock In or tape sync takes over the flip-flop | port `30` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| H7 | 74LS244 (U8, U9) | trigger latches, GEN0 and GEN1 | ports `10`, `20` | documented |
| H8 | four intelligent display chips (U3–U6) | 16 characters; DL1416 in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) | ports `00`–`0F` | documented; part reported |
| H9 | per card: 555, 4040, 2732, AM6070, op-amps | voice | not on the CPU's bus | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| H10 | U29, Q5 | power-up circuit: RAM writes blocked unless mains is on | — | documented |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | program EPROMs | documented |
| A2 | `0x2000`–`0x3FFF` | RAM | documented |
| A3 | everything | address lines 14 and 15 are not decoded, so the map repeats every 16 KB | documented |
| A4 | where expansion RAM sits | not found | — |
| A5 | `0x2080` | RAM-valid byte, `0x55` when memory is good; the stack starts here | code |
| A6 | `0x20AB`–`0x20F1` | the sequencer's timing counters, stepped by the tempo tick | code |

I/O ports, low seven address bits only (documented, with the names from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp), reported). Every port below is used by an `IN` or `OUT` in the 2.21 code (code), and no other port is:

| ID | Port | Write | Read | Tag |
|---|---|---|---|---|
| O1 | `00`–`0F` | display characters | `00`–`05`: button rows | documented; reported |
| O2 | `06` | — | external triggers | reported |
| O3 | `07` | — | cassette, footswitches, Sync In plug, Cassette Enable, Memory Protect | documented; reported |
| O4 | `10`, `20` | voice triggers (GEN0, GEN1) | — | documented; reported |
| O5 | `30` | tempo timer preset | — | documented; reported |
| O6 | `40` | metronome click | — | documented |
| O7 | `50` | cassette latch; bit 4 sets the click's loudness; the tempo tick toggles bit 5 | — | documented; bit 5 code |
| O8 | `60` | click into the mix on or off; start-up sets it on | — | documented; start-up code |

## Sources

Oberheim's DMX service manual (March 1982: specifications, software history, theory of operation, diagnostic test
procedure, connectors, ECOs); [MAME's DMX driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp); the schematics on [Electrongate](https://www.electrongate.com/obfiles/index.html). Full list in [sources.md](https://wiki.jamtronix.com/dmx/sources/index.md).
