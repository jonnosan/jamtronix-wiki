# Emax II: hardware

## I/O

From the operation manual's connection pages ([introduction](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/16_01-Intro.pdf)); the keyboard and rack have the same rear panel (documented).

All rows: documented (the operation manual's connection pages), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main Outs, Right/Mono and Left | out | 1/4" jack | mono unbalanced each | +4 dB into 600 Ω at most (documented) |
| IO2 | Mono Mix | out | 1/4" jack | mono unbalanced | |
| IO3 | Sub A, Sub B, Sub C | out and in | 1/4" TRS jack each | tip: a stereo submix send; ring: a return summed into the main outputs | so a Sub jack works as an effects send and return (documented) |
| IO4 | Headphones | out | 1/4" TRS jack | stereo | |
| IO5 | Sample In | in | 1/4" jack | mono unbalanced, mic to line level; with the stereo option a TRS plug carries left (tip) and right (ring) | early mono units sample one channel only (reported: [Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| IO6 | MIDI In; MIDI Out/Thru | in; out | 5-pin DIN | MIDI | Out/Thru is one socket, set by the user |
| IO7 | RS422 | in, out | not stated | serial | used by computer editors such as Sound Designer, and by CD-ROM drives (reported: [Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| IO8 | Clock In, Clock Out | in; out | 1/4" jack | pulses at 24, 48 or 96 a quarter note in | |
| IO9 | Footswitch 1, 2 | in | 1/4" jack | momentary, open or closed type (set in Recalibrate) | |
| IO10 | Footpedal | in | 1/4" jack | 0–9 V on the tip, or a 10 kΩ variable resistance | |
| IO11 | SCSI | in, out | not stated; a Mac-type cable fits (reported: [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) | SCSI | internal drive on ID 1; a 50-pin header and a drive power lead inside (reported: [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| IO12 | Power | in | IEC mains | 110 or 220 V by a rear switch; 45 W | |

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

All voice processing, filters included, is digital; the analogue parts are the input stage, the converters' outputs and the output amplifiers (documented; reported: [Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)). The sound chips are not identified.

```mermaid
flowchart LR
  panel([keyboard, panel, LCD]):::ext -.-> cpu["NS32CG16, 10 MHz; boot PROM"]:::dig
  disk([floppy, SCSI disk]):::ext -.-> cpu
  midi([MIDI, RS-422]):::ext -.-> cpu
  cpu -.-> eng["voice engine: custom chips LSI 1 and LSI 2"]:::dig
  inp([Sample In]):::ext --> pre["input stage"]:::ana --> adc["16-bit ADC"]:::conv --> ram["sample DRAM, 1 to 8 MB"]:::dig
  ram --> eng --> dac["18-bit DACs"]:::conv --> out["output amplifiers"]:::ana --> outs([Main, Sub A–C, Mono, Phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice engine, stock firmware

What the operation manual describes for each of the 16 voices; which chip does which part is not known.

```mermaid
flowchart LR
  subgraph ENG["voice engine, per voice (chips not identified)"]
    direction LR
    smp["sample playback, ±5 octaves"]:::dig --> vcf["digital low-pass filter, AHDSR"]:::dig --> vca["digital amplifier, AHDSR"]:::dig --> pan["pan, submix routing"]:::dig
    lfo["LFO: rate, delay, variation"]:::dig -.-> smp
    lfo -.-> vcf
    lfo -.-> vca
  end
  ctl([wheels, pedal, velocity, MIDI controllers]):::ext -.-> ENG
  pan --> dac["18-bit DACs"]:::conv
  class ENG box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Voices | 16; a stereo voice counts as one, and a stereo pair shares one set of envelopes | digital, chips not identified | documented; reported ([Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| K2 | Pitch | samples are replayed over ten octaves, five up and five down; sample rates 20, 22.05, 27.778, 31.25 and 39.0625 kHz | digital | documented; reported ([Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| K3 | Filter | a digital low-pass filter with Q and its own AHDSR envelope for each voice, made to sound like the first Emax's analogue ones | digital | documented; reported ([Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| K4 | Amplifier | digital, with an AHDSR envelope; velocity can change level, attack, cutoff, filter attack and Q | digital | documented |
| K5 | LFO | one a voice: rate, delay, variation | digital | documented |
| K6 | Chorus | doubles voices, without losing polyphony | digital | documented |
| K7 | Converters | 16-bit input (64 times oversampled), 18-bit output | converter | documented; reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| K8 | Headroom | 0 to 15 dB below clipping, 6 dB by default, kept when the power is off | digital | documented |
| K9 | Effects | none besides chorus | — | reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| K10 | Synthesis | Spectrum Synthesis (additive, up to 24 time slices) and Transform Multiplication, computed into samples | digital, on the CPU (inferred) | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | National NS32CG16V-10, 10 MHz (20 MHz crystal ÷ 2) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| P2 | Boot program | 16 KB in two 27C64 EPROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| P3 | Operating system | loaded from floppy or hard disk at power-on | documented |
| P4 | Sample memory | 1 MB (first mono models), 2 MB (stereo models), 4 MB then 8 MB (Turbo); 8 MB at most, added 2 MB at a time on a daughter board | documented; reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| P5 | Sample time | 26.9 s at 39 kHz with 2 MB; 107 s with 8 MB; half that in stereo | documented |
| P6 | Presets, sequences | 100 presets a bank; a 16-track sequencer sharing the sample memory | documented; reported ([Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| P7 | Display | 2 lines of 16 characters | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| P8 | Storage | 3.5" floppy; SCSI; Turbo: internal 40 MB, later 105 MB, disk | documented; reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| P9 | Response, noise | 20 Hz–19 kHz; over 90 dB signal to noise; THD+N under 0.05% | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NS32CG16V-10 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H2 | 2 × Am27C64 (IC19, IC20) | boot PROM, 16-bit wide | `0x000000`–`0x003FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H3 | NCR 5380 | SCSI | `0x1F8000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H4 | WD1772 | floppy controller | `0xAE2000`–`0xAE3C00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H5 | 2 × 6850 ACIA | serial: MIDI and RS-422; E-mu's service document says the two share one UART, so its RS-422 loop-back test also checks most of the MIDI circuit; the RS-422 clock is 500 kHz | `0x0A8018`, `0x0A8028` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); documented ([Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); the two accounts not reconciled |
| H6 | 8254 | timers | `0x3F8000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H7 | HD44780-type LCD controller | 2 × 16 display | `0x0B0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H8 | NMC93C06 (IC24) | 256-bit serial EEPROM: the enabled options (memory size, stereo sampling), restorable from the hidden Adjust Features test; probably also calibration, boot drive and headroom | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); options documented ([Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); the rest inferred |
| H9 | 64K, later 256K × 4 DRAMs (80 ns), in sockets | sample memory on the main board | — | reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| H10 | custom LSI 1 and LSI 2 | voice engine and sound-RAM access, surface-mounted; E-mu left their schematics out of its service document and swapped boards instead of repairing them. The power-on test checks that each can be written and read | — | documented ([Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); part numbers not given |
| H11 | panel scanner | reads the buttons; checked at power-on | — | documented ([Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)) |
| H12 | sound RAM (GRAM) layout | main board: IC46–IC63 when fitted with 256 K parts, IC64–IC99 with 64 K parts, four chips across the 16 bits of each row; expansion board IC1–IC48 the same way; a failing bit in the GRAM test points to its column of chips | — | documented ([Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)) |

## Memory map

From the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) skeleton driver, which does not run the unit; MAME notes that other peripherals remain unknown.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x003FFF` | boot PROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A2 | `0x008000`–`0x01FFFF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A3 | `0x0A8018`–`0x0A802E` | the two 6850s | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A4 | `0x0B0000`–`0x0B0006` | LCD | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A5 | `0x1F8000`–`0x1F800F` | SCSI | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A6 | `0x3F8000`–`0x3F8007` | timers | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A7 | `0x8E8000`–`0x8E82FF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A8 | `0xAE2000`–`0xAE3C00` | floppy controller, one register every 1 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |

How the sample memory and the voice chips are reached is not known.

## Sources

The Emax II operation manual (1989); [MAME's emax driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp); reviews and an owners' FAQ; E-mu's service document [Diagnostics and Trims](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf) (1990). No schematic was found. Full list in [sources.md](https://wiki.jamtronix.com/emax-ii/sources/index.md).
