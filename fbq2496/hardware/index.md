# Behringer FBQ2496: hardware

No unit was examined. The chips below were read off [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV that shows the top side of the main board with
the lid off; the underside is never shown. Part details come from the chip makers' documents.

## I/O

All rows: documented (the user manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT L, R (XLR) | in | 2 × XLR | mono balanced each | About 20 kΩ, max +20 dBu |
| IO2 | INPUT L, R (jack) | in | 2 × 1/4" TRS | mono balanced each | |
| IO3 | OUTPUT L, R (XLR) | out | 2 × XLR | mono balanced each | About 200 Ω, max +20 dBu |
| IO4 | OUTPUT L, R (jack) | out | 2 × 1/4" TRS | mono balanced each | |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO8 | Mains | in | IEC | mains power | 100–240 V |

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

Analogue only around the codec. No unit was examined: the DSP and relays were seen in a video, the codec is reported, and the paths between them are inferred. The boot memory was not seen.

```mermaid
flowchart LR
  i(["INPUT L, R"]):::ext --> pre["input buffers, level switch"]:::ana --> ad["codec A/D, CS4272"]:::conv --> dsp["DSP, ADSP-21261"]:::dig
  dsp --> da["codec D/A, CS4272"]:::conv --> out["output buffers"]:::ana --> rl["bypass relays"]:::ana --> o(["OUTPUT L, R"]):::ext
  i -->|"hard bypass"| rl
  ctl(["MIDI IN, buttons, wheel"]):::ext -.-> dsp
  mem["boot memory, not seen"]:::dig -.-> dsp
  dsp -.-> led["LEDs, numeric display"]:::dig
  dsp -.-> rl
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The program has not been read. This is what the user manual describes, one such chain a channel, the two linkable.

```mermaid
flowchart LR
  in["input"]:::dig --> f["20 filters: single-shot, automatic, parametric"]:::dig --> o["output"]:::dig
  in --> det["feedback detector"]:::dig
  det -.->|"sets notches"| f
  ui["panel and MIDI values"]:::dig -.-> f
  in --> mt["level meter"]:::dig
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
| BB1 | Sound source | none for the music path; test pulses in the automatic learn mode | digital, DSP | documented |
| BB2 | Filters | 20 a channel, shared between single-shot, automatic and parametric | digital, DSP | documented |
| BB3 | Feedback detector | finds ringing frequencies and sets narrow notches on them | digital, DSP | documented |
| BB4 | Bypass | relays join input to output, by BYPASS and on power failure | analogue | documented; inferred (the wiring) |
| BB5 | Conversion | 24-bit, 96 kHz stereo codec | converter | documented; reported (the chip) |
| BB6 | Processor | one SHARC, presumably also running panel and MIDI | digital | reported; inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | Analog Devices **ADSP-21261** SHARC, marked `ADSP-21261 SKSTZ150`: 150 MHz, 144-lead LQFP (20 × 20 mm), commercial temperature range, lead-free; third-generation SHARC, 32-bit floating point | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board: the marking); documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html): what the part number means) |
| H2 | Host processor | none seen on the top side: MIDI, panel and audio presumably all on the ADSP-21261 | inferred |
| H3 | On-chip memory | the ADSP-21261's own 1 Mbit of RAM, shared by program and data, and 3 Mbit of mask ROM programmed by Analog Devices (boot kernel and libraries), not writable in the field | documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html)) |
| H4 | Program memory | external, loaded at reset (see [boot-and-firmware.md](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md)); the chip was not seen | documented (the DSP's boot modes); inferred (that it is underneath the board) |
| H5 | Converters | 24-bit, 96 kHz; one stereo codec, reported to be a Cirrus Logic **CS4272** (24-bit ADC and DAC, up to 192 kHz, I²S audio, SPI or I²C control) | documented (24-bit / 96 kHz, user manual); reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22): the CS4272) |
| H6 | Audio I/O | two balanced inputs and two balanced outputs, each a combined XLR and ¼" TRS jack; input level switch −10 dBV / +4 dBu | documented |
| H7 | Bypass | relay hard bypass, by BYPASS and when the power fails | documented |
| H8 | Display | a three-digit numeric LED display, unit LEDs (Hz, kHz, min, 1/60, dB, MIDI), a status display of filter LEDs, eight-LED level meters per channel | documented |
| H9 | Controls | 12 buttons, one endless wheel, POWER | documented |
| H10 | MIDI | DIN in, out and thru, opto-isolated input | documented |
| H11 | Power | internal mains supply, 100–240 V, about 10 W | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | IC1: ADSP-21261 | DSP; presumably the only processor | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board); inferred (the only processor) |
| C2 | CS4272 | stereo codec (ADC and DAC) | — | reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22)); not visible on the top side |
| C3 | boot memory | the program store; an SPI serial flash or EEPROM, or a parallel EPROM | — | inferred (from the DSP's boot modes); not visible on the top side |
| C4 | Q1, Q2: two crystal cans | clocks: presumably the DSP's and the audio master clock | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board: two cans); inferred (which is which) |
| C5 | K1, K2: Bestar BT-5S | 5 V relays, one per channel: the hard bypass | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board); inferred (one per channel) |
| C6 | IC2 | a small SOT-23 part; unidentified (a reference, regulator or amplifier, by its size) | — | reported (the package); inferred |
| C7 | "R1" footprint by IC1 | an unpopulated 2 × 4 pad array beside the DSP: possibly the SHARC's JTAG emulator header, left off | — | reported (the pads); inferred (JTAG) |

Also on the top side: the combined XLR / ¼" jacks X3–X6, switches SW1 and SW2, inter-board headers X10–X13 [reported
([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board)].

The likely signal path: balanced input, input buffer, codec ADC, DSP, codec DAC, output buffer, balanced output,
with the relays able to join each input straight to its output [inferred].

Compared with the [DEQ2496](https://wiki.jamtronix.com/deq2496/hardware/index.md): that unit (V2) has a Blackfin host and two ADSP-21065L SHARCs,
and AKM converters; the [REV2496](https://wiki.jamtronix.com/rev2496/hardware/index.md) has an ARM controller, one ADSP-21161N and a CS4272. The
FBQ2496 shares the CS4272 (reported) with the REV2496 but uses a later SHARC than either.

## Memory map

No firmware has been read and no schematic found, so only the DSP's own map is known: it is fixed by the chip and
the same in every ADSP-2126x [documented: [ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)]. Where the board puts anything outside the chip is not known.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000000`–`0x0003FFFF` | the I/O processor's registers: serial ports, SPI, parallel port, DMA, the routing unit for the audio pins | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)) |
| A2 | from `0x00040000` | internal memory, block 0, by long-word (64-bit) addresses; the same cells again by normal-word addresses from `0x00080000` and short-word ones from `0x00100000`; block 1 follows each | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)) |
| A3 | `0x00080000` | the interrupt vector table after a boot from SPI flash, EPROM or a host: where a loaded program starts | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)) |
| A4 | `0x000A0000` | Analog Devices' internal ROM, run directly only in ROM boot mode (`BOOT_CFG` = 11, not on every model) | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)) |
| A5 | up to `0x001FFFFF` | the end of internal memory space | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)) |
| A6 | external | memory on the parallel port (16 multiplexed address and data pins with ALE), reached by DMA only; if the parallel port is off, the same pins are flags | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)); not known whether the board uses it |

The ADSP-21261 has 1 Mbit of RAM and 3 Mbit of ROM in these blocks (see H3). The boot memory, an SPI flash or an
8-bit EPROM, is not mapped: the DSP copies its program into internal RAM at reset [documented: [ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf); inferred: which
one this board has].

## Sources

[Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) (top side of the board), the [ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html),
the [gearspace thread](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22) for the
codec, and Behringer's user manual ([sources.md](https://wiki.jamtronix.com/fbq2496/sources/index.md)).
