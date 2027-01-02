# Behringer V-AMP PRO and BASS V-AMP PRO: hardware

No service manual, schematic or board photo was used. Connections and specifications are from the user's manuals
([A1, A2](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md#sources)); the parts are from [Edward d-tech](https://www.dtech.lv)'s notes beside the public images (reported) and
the code; the memory map is read from the code.

## I/O

All rows: documented (A1 for the V-AMP PRO, A2 for the BASS V-AMP PRO), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT (front) | in | 1/4" TS | mono unbalanced, high impedance | instrument |
| IO2 | LINE IN switch (front) | — | push switch | selects INPUT or the PRE DSP RETURN/LINE IN | |
| IO3 | PHONES (front) | out | 1/4" TRS | stereo | plugging in selects configuration S1 |
| IO4 | PRE DSP SEND/LINE OUT, RETURN/LINE IN | out; in | 1/4" | mono, before the DSP | a serial insert; the send is the dry signal |
| IO5 | POST DSP INSERT SEND L/R, RETURN L/R | out; in | 1/4" TRS, unbalanced | stereo pair, after the DSP | V-AMP PRO; with no return plugged, the line outputs carry the same signal |
| IO6 | ANALOG LINE OUTPUTS L/R | out | 1/4", balanced | stereo pair | |
| IO7 | DI OUT L/R, GROUND LIFT | out | XLR, balanced | stereo pair | for mic inputs |
| IO8 | Digital out | out | XLR (AES/EBU) and RCA (S/PDIF) | one transformer feeds both: use one at a time | 44.1, 48 or 96 kHz, or external word clock |
| IO9 | WORDCLOCK | in | BNC | word clock, not terminated | |
| IO10 | MIDI IN, OUT/THRU | in; out | 5-pin DIN | MIDI, opto-isolated | OUT/THRU set on the panel |
| IO11 | Mains | in | IEC socket, fuse holder as voltage selector | 100–240 V AC by setting | |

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

Analogue to the converters, digital between them. The converter parts and the DSP's program memory are not named in
any source; the serial memory is inferred.

```mermaid
flowchart LR
  inp([INPUT, LINE IN]):::ext --> pre["input stage, insert send/return"]:::ana --> adc["24-bit A/D"]:::conv
  adc --> dsp["DSP56364"]:::dig --> dac["24-bit D/A"]:::conv --> outs([line, DI, phones]):::ext
  dsp --> dig([AES/EBU, S/PDIF]):::ext
  wc([WORDCLOCK]):::ext -.-> dsp
  panel([knobs, keys, MIDI]):::ext -.-> mcu["80C32, OTP EPROM, RAM"]:::dig
  mcu -.->|"bit-banged serial, port 1"| dsp
  mem["DSP program memory, not found"]:::dig -.-> dsp
  mcu -.-> led["LED rings, 2-digit display"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56364, stock firmware

The chain as the manuals describe a preset (documented); the DSP's program itself was not read.

```mermaid
flowchart LR
  in["input"]:::conv --> pfx["pre effect: gate, compressor, wah"]:::dig --> amp["amp model, 32 types"]:::dig
  amp --> eq["3-band EQ, presence"]:::dig --> cab["cabinet model"]:::dig --> post["post effect: modulation, delay"]:::dig
  post --> rev["reverb"]:::dig --> out["outputs, by configuration"]:::conv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Amp models | 32 types, 16 per AMPS ring and TAP for the second 16; preamp bypass as an option | digital, DSP56364 | documented |
| K2 | Cabinets | 15 on the V-AMP PRO, 23 on the BASS, or none | digital, DSP56364 | documented |
| K3 | Effects | 16 effect presets on the EFFECTS selector; on the V-AMP PRO 9 reverb types besides | digital, DSP56364 | documented |
| K4 | Configurations | where each output's signal comes from (S1, S2, L1, L2, L3; the BASS adds S3) | digital | documented |
| K5 | Converters | 24-bit delta-sigma, 64/128× oversampling; 31.25 kHz processing rate; 44.1, 48 or 96 kHz at the digital out, or word clock 32–96 kHz through a rate converter | converter | documented (A1) |
| K6 | Analogue | input stage, inserts and outputs only; no analogue speaker simulation on the line outs of the V-AMP PRO | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | an 80C32 (8051 family, no on-chip ROM): Intel PLCC on the V-AMP PRO, Philips P80C32SBAA on the BASS; runs from the external chip | reported: notes with [Edward d-tech](https://www.dtech.lv)'s dumps; code |
| P2 | DSP | Motorola/Freescale DSP56364 (DSP56300 family): DSP56364FA100 on the V-AMP PRO, DSP56364AF100 on the BASS; "100 MIPS" in the specifications | reported: notes with [Edward d-tech](https://www.dtech.lv)'s dumps; documented (the MIPS) |
| P3 | Program memory | V-AMP PRO: a one-time-programmable 27C512, 64 KB. BASS: a Holtek HT27C010, 128 KB, used as two 64 KB banks | reported; code (the banks) |
| P4 | Display | two seven-segment digits with format, rate and amp-bank LEDs; LED rings of 9 (level knobs) or 16 (AMPS, EFFECTS) | documented |
| P5 | Size, weight | 2U: 89 × 482.6 × 135 mm, about 2.6 kg (V-AMP PRO) | documented (A1) |
| P6 | Power | about 15 W (V-AMP PRO) | documented (A1) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 80C32 | panel, MIDI, presets, driving the DSP | CODE `0x0000`–`0xFFFF`; external RAM | reported; code |
| H2 | OTP EPROM | the 80C32's program and the factory presets | CODE | reported; code |
| H3 | DSP56364 | the sound. The 80C32 talks to it bit by bit from port 1 (P1.0 data out, P1.1 data in, P1.2 clock, P1.3 select, P1.4 a ready line), in 24-bit words; its program is in neither dump, so most likely in a serial memory of its own | none: on the serial bus | code (the bus); inferred (the program's home) |
| H4 | A second serial device | a register set written at start-up over the same bus with P1.5 as select: the DSP's host interface or an audio codec, not settled | none | code; inferred |

## Memory map

From the code. CODE addresses are the V-AMP PRO 2.2.3's unless a row says BASS; external RAM rows are the V-AMP
PRO's unless they say BASS.

| ID | Space | Range | What | Tag |
|---|---|---|---|---|
| A1 | CODE | `0x0000`–`0x002D` | the 8051 vectors; reset jumps to `0xEF28` (BASS `0xEB21`), serial at `0x0023` | code |
| A2 | CODE | `0x5512`–`0x6C81` | the 125 factory presets, 48 bytes each ([R2](https://wiki.jamtronix.com/v-amp-pro/file-formats/index.md#R2)) | code |
| A3 | CODE | `0x6C82`–`0x6CA4` | tuner note names, configuration labels | code |
| A4 | CODE | `0xEBF5`–`0xECAA` | the credit strings ([IS1](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#IS1)) | code |
| A5 | CODE | `0xFF99` on | the table that fills external RAM with defaults at start-up | code |
| A6 | CODE (BASS) | file `0x10000`–`0x1FFFF` | the second bank: the factory presets at file `0x13C5F`–`0x157B6`, 125 × 56 bytes | code |
| A7 | external RAM | `0x0002`, `0x000B` | MIDI channel 0–15; MIDI THRU on/off | code |
| A8 | external RAM | `0x0010`–`0x001F` | the 16 characters a `25` message writes | code |
| A9 | external RAM | `0x0100`–`0x012F` | the edit buffer | code |
| A10 | external RAM | `0x0200`–`0x196F` | the 125 stored presets, 48 bytes each (BASS: `0x0200`–`0x1D57`, 56 bytes each) | code |
| A11 | external RAM | `0x1A76`, `0x1A77`; `0x1A7F` | the `7E` read address; the last program change received | code |
| A12 | external RAM | `0x1A80`–`0x1AFF`; `0x1B80`–`0x1BFF` | MIDI receive ring; send ring | code |
| A13 | external RAM | `0x1C80`–`0x1C83` | SysEx state, preset index, byte count, type (BASS: count and index at `0x206B`, `0x206C`) | code |

## Sources

The two user's manuals and [Edward d-tech](https://www.dtech.lv)'s notes; the 2.2.3 and 1.09 images for the map. Full list in
[sources.md](https://wiki.jamtronix.com/v-amp-pro/sources/index.md).
