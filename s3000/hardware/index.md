# Akai S3000 family: hardware

## I/O

For the S3000 unless noted, from the reviews; the S2800 and CD3000 differences are in Notes.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and jack | mono balanced each | the S2800 has jacks only; the CD3000 has no sampling inputs by [Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709), but inputs are in the specification table of [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420) (reported) |
| IO2 | Main outputs L, R | out | XLR and jack | XLR balanced, jacks mono unbalanced | the S2800 has the jacks only; on the XLRs pin 3 is hot (reported: [Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| IO3 | Assignable outputs | out | jack | mono unbalanced | eight; two on the S2800 (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| IO4 | Headphones | out | stereo jack | stereo (two channels on one jack) | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| IO5 | Foot switch | in | jack | switch | two foot switch inputs are read by the program (reported: [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| IO6 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| IO7 | SCSI | in/out | 50-pin | SCSI | an IB-301S card on the S2800 and S3000; standard on the S3200 and CD3000 (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)); 50-pin Centronics on the S2800 (reported: [Sound On Sound](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems)) |
| IO8 | Digital audio | in/out | not stated | AES/EBU | an IB-302D card; standard on the S3200 (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| IO9 | SMPTE | in | not stated | time code | an IB-303T card on the S3000; standard on the S3200; none for the S2800 (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| IO10 | Floppy, CD-ROM | — | 3.5 inch; CD drive on the CD3000 | DD and HD | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| IO11 | Mains | in | not stated | AC | not stated (reported: the reviews don't state it) |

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

Digital from the converters inwards. From [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and the reviews.

```mermaid
flowchart LR
  inp([inputs]):::ext --> pre["input stage"]:::ana --> adc["16-bit ADC"]:::conv --> cpu["NEC V53 CPU, DMA"]:::dig
  panel([keys, cursor keys, data knob, LCD, floppy, SCSI, MIDI]):::ext -.-> cpu
  cpu -.-> v["L7A1045 (L6028) voices"]:::dig
  cpu --> v
  wave["wave memory, 2 to 32 MB"]:::dig --> v
  v --> dfl["L7A0906 second filter (S3200)"]:::dig
  v --> dfx["L7A1414 effects (S3200)"]:::dig
  v --> dac["DACs: 20-bit main, 18-bit individual"]:::conv
  dfl --> dac
  dfx --> dac
  dac --> outa["output stages"]:::ana --> outs([main, 1-8]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The order of the S3200's companion chips after the voice chip is our inference from [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp), which calls the filter chip a second stage.

### Logical: inside the L7A1045, stock firmware

```mermaid
flowchart LR
  subgraph CHIP["L7A1045, 32 voices"]
    direction LR
    rd["sample read, loops"]:::dig --> ip["pitch: 8-point windowed sinc"]:::dig --> f["low-pass, 12 dB per octave, resonance"]:::dig --> a["amplifier"]:::dig --> m["8 individual outputs, stereo pair"]:::dig
    e1["envelope 1"]:::dig -.-> a
    e2["envelope 2, multi-stage"]:::dig -.-> f
    dl["delay line, taps"]:::dig
    m --> dl --> m
  end
  cpu([CPU: registers, DMA]):::ext -.-> rd
  m --> o([outputs]):::ext
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The delay line is reported on the S2000's L7A1045 by [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS); that the S3000's standard effects use it is our inference.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit, 44.1 or 22.05 kHz; 64 times oversampling ADC | converter | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| K2 | Voices | 32; 28-bit internal processing | digital, L7A1045 | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| K3 | Pitch | 8-point windowed sinc interpolation | digital, L7A1045 | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| K4 | Filter | low-pass, 12 dB per octave, resonant. The S3200 adds a second filter (low, band or high pass, one-band EQ) | digital; L7A0906 on the S3200 | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420), [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K5 | Envelopes | two, one multi-stage; three on the S3200 | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| K6 | LFOs | two | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| K7 | Effects | echo, chorus, pitch shift, delay on all models; reverb only on the S3200. Chorus or pitch shift leaves 27 voices, delay 30 | digital; L7A1414 on the S3200 | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420), [Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| K8 | Output DACs | 20-bit, 8 times oversampling, on the main pair (18-bit on the S2800); 18-bit on the individual outputs | converter | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V53 (V53A), 32 MHz crystal | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P2 | Program memory | 256 KB of OS in two 128 KB EPROMs, even and odd bytes | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P3 | CPU RAM | 1 MB less what the ROM window covers | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P4 | Sound engine | Akai L7A1045 (marked L6028), 33.8688 MHz | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P5 | Wave memory | 2 MB (8 MB on the S3200), to 32 MB (16 MB on the S2800 and the CD3000) on Akai's own EXM-3002 (2 MB) and EXM-3008 (8 MB) boards. [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) finds the S3000 OS 2.0 sizing up to 16 MB only | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420), [Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709), [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P6 | Items | 254 programs, 255 samples | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| P7 | Display | 240 × 64 backlit graphic LCD, LC7981 controller | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| P8 | Size | S2800 2U, 7.7 kg; S3000, S3200 and CD3000 3U | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| P9 | Hard disk | an internal 105 MB option (HD-108) for the S3000 and S3200; a magneto-optical option for the S3200 | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V53 (V53A) | CPU, with its own DMA, timers, interrupt and serial (MIDI) units | — | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H2 | Akai L7A1045 (L6028) | voices, 32; eight individual outputs and a stereo pair | I/O `0x80` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| H3 | Akai L7A0906 (L6029) DFL | second filter, S3200 | — | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| H4 | Akai L7A1414 (L6038) DFX | effects, S3200 | — | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| H5 | Fujitsu MB89352 | SCSI controller | I/O `0x00` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H6 | NEC µPD72069 | floppy controller | I/O `0x20` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H7 | LC7981 | LCD controller | I/O `0x48` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H8 | MB89255B (8255 type) | key matrix, LEDs, data knob | I/O `0x50` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H9 | 2 × HM658512 | CPU RAM, 1 MB | — | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H10 | 4 × HM514400 | wave memory, 2 MB as standard | on the voice chip's bus | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H11 | (S3200 board) | MAME says the S3200 uses the XL hardware, not the S3000's; the chips above are the S3000's | — | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Memory map

From [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), for the S3000 and CD3000i; not checked here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x0BFFFF` | CPU RAM | reported |
| A2 | `0x0C0000`–`0x0FFFFF` | the OS ROM at reset; bit 4 of the control port at I/O `0x68` swaps RAM in its place | reported |
| A3 | I/O `0x00`, `0x20`, `0x48`, `0x50` | SCSI, floppy, LCD, keys | reported |
| A4 | I/O `0x60`–`0x67` | memory board identity: the OS writes a number and reads back a value that names the board type (DRAM or SRAM, 2, 8 or 32 MB); the bits also carry the two foot switches | reported |
| A5 | I/O `0x68` | control port: input select, left and right input DMA, input strobe, ROM or RAM at A2 | reported |
| A6 | I/O `0x80`–`0x8F` | the voice chip | reported |
| A7 | I/O `0xA0` | the effects chip, where fitted | reported |

## Sources

[MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) and the reviews listed in [sources.md](https://wiki.jamtronix.com/s3000/sources/index.md). No service manual was read.
