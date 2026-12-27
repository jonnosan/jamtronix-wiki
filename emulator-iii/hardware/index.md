# Emulator III: hardware

For the 1987 EIII and its rack. The digital side is from the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)
driver, a work-in-progress skeleton that makes no sound; the analogue side from E-mu's
[diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics) and [polynominal.com](https://www.polynominal.com/emu-emulator-iii/).
E-mu's service manual is on the [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Service_Manual) and was not read. The EIIIX is a different design (see S12).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Channel outputs 1–16 | out | 1/4" jacks | analogue audio, mono; balanced or not not stated | a voice sent to its own output leaves the stereo mix (reported: [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO2 | Stereo main, stereo 2; mono mix | out | 1/4" jacks | analogue audio | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)); mono mix documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO3 | Sample inputs, left and right | in | 1/4" jacks | analogue audio, stereo pair; about 40 dB of gain at the top of the slider | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO4 | MIDI | in, out, thru | 5-pin DIN | MIDI | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO5 | Computer port | in, out | 9-pin D | RS-422 with a 500 kHz clock on pin 7; a review calls it RS-232 | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)); reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO6 | SCSI | in, out | not stated | SCSI, for hard disks and editing computers | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO7 | SMPTE in, out | in, out | not stated | time code | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO8 | Trigger inputs, two | in | not stated | pads to line audio, with software trims | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO9 | Footswitches, two; pedal | in | jacks | control | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO10 | Metronome | out | not stated | click | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO11 | Hard disk | — | internal | 40 MB | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| IO12 | Floppy | — | internal | 3.5-inch, 800 KB as formatted | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO13 | Mains | in | not stated | AC; a fan inside | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |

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

Digital between the input converter and the sixteen output converters; each voice then has its own analogue filter and amplifier.

```mermaid
flowchart LR
  panel([keys, sliders, buttons]):::ext -.-> scan["R6500/11 scanner"]:::dig -.-> cpu["NS32016, NS32081"]:::dig
  io([MIDI, RS-422, SMPTE]):::ext -.-> scc["Z85C30"]:::dig -.-> cpu
  disk([SCSI, floppy]):::ext -.-> hdc["NCR 5380, WD1772"]:::dig -.-> cpu
  i([sample in, stereo]):::ext --> vca["dbx 2155 gain"]:::ana --> adc["stereo ADC"]:::conv --> ram["sample RAM, 4 or 8 MB"]:::dig
  cpu -.-> ram
  ram --> snd["sound board: voice playback"]:::dig --> dac["16 × PCM53"]:::conv --> cem["16 × CEM3387 filter, VCA, pan"]:::ana --> out([16 outputs, mixes]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

What plays the samples out of RAM is not identified: E-mu's diagnostics manual speaks of a complex microcontroller board, and MAME does not model it. The converter and filter parts are from [polynominal.com](https://www.polynominal.com/emu-emulator-iii/) and the diagnostics manual.

### Logical: inside the NS32016, stock firmware

Not read. The operating system runs from 128 KB of DRAM in overlays loaded from disk (reported: [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)).

```mermaid
flowchart LR
  os["EIII OS from disk: not read"]:::dig -.-> v["16 voices: pitch, three envelopes, LFO, filter, pan"]:::dig
  sq["sequencer, 96 per quarter note"]:::dig -.-> v
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit linear, mono or stereo, at 33.3 or 44.1 kHz | converter | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| K2 | Input | dbx 2155 voltage-controlled amplifier; converter offset, slope and second-harmonic trimmers | analogue, converter | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| K3 | Voices | 16; two sample layers per preset, crossfaded or switched by key, velocity or pressure | digital | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| K4 | Filter and amplifier | one CEM3387 per voice: low-pass filter with resonance, amplifier and pan. Volume, cutoff and resonance are trimmed per channel from the panel (0–99) | analogue | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)); reported (pan, filter poles: [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| K5 | Envelopes | three per voice, attack-decay-hold-sustain-release: amplifier, filter, and one assignable to pitch, pan or the LFO | digital | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| K6 | LFO | one per voice, four waves, with delay | digital | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| K7 | Effects | none in the voice path | — | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | CPU | National NS32016 at 10 MHz (20 MHz ÷ 2), with an NS32001 timing unit; an NS32081 floating-point unit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| S2 | Program memory | boot code in two 27128 PROMs, 32 KB; the OS loads from disk | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| S3 | RAM | 128 KB for the program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| S4 | Sample memory | 4 MB, or 8 MB | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S5 | Sound engine | 16 voices of sample playback, analogue filters | reported |
| S6 | Display | backlit LCD, 4 lines of 20 characters | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S7 | Sequencer | 16 tracks, 96 steps to the quarter note, SMPTE and MIDI Time Code | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S8 | Keyboard | five octaves, velocity and aftertouch | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S9 | Built | about 1,200; the first run was recalled for faulty memory sockets and hard disks | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| S10 | Price | $12,695 (4 MB), $15,195 (8 MB) by one source, $15,000 by another; in the UK in 1988 £7,850 and £9,450 before VAT | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S11 | Memory upgrade | 4 to 8 MB; E-mu's upgrade manual is on the Internet Archive | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)); [Internet Archive](https://archive.org/details/eiii-memory-upgrade) |
| S12 | EIIIX | all-digital rack; 32 voices (16 in stereo), 32 resonant 24 dB per octave filters; 8 MB standard, 32 MB on the Turbo. One user describes it as two Emax II engines with the EIII OS | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-emulator-iiix); [synth-diy.org Emax list](https://synth-diy.org/yg-archives2/group/emax/thread/4749/)) |

## Chips

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp), with addresses as it maps them.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NS32016-10 | main CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H2 | NS32001-10 | timing and control unit | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H3 | NS32081 | floating-point unit (not yet emulated by MAME) | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| H4 | R6500/11, mask ROM IM368 | scanner for the panel; not dumped | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H5 | WD1772 | floppy controller | `0xF50000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H6 | NCR 5380 | SCSI | `0x300000`; DMA port `0x2C0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H7 | 8254-2 | timers: transient generator (envelopes), software timer, sample clock | `0x390000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H8 | Z85C30 (SCC) | MIDI, RS-422 and SMPTE | not mapped by MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)); documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| H9 | HD44780-type LCD controller | display | `0xEB0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H10 | 6850 ACIA on a debug board | a serial port for a terminal | `0xEF0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H11 | 16 × PCM53 | voice converters | — | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| H12 | 16 × CEM3387 | filter and amplifier | — | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| H13 | dbx 2155 | sample input gain | — | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| H14 | Sony ADC (listed as 20018) | stereo input converter | — | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |

## Memory map

From the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) driver, which its author marks as work in progress.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x007FFF` | boot PROMs, 32 KB, 16 bits wide | reported |
| A2 | `0x008000`–`0x027FFF` | program RAM, 128 KB | reported |
| A3 | `0x2C0000`, `0x300000` | SCSI DMA and registers | reported |
| A4 | `0x390000` | timers | reported |
| A5 | `0x400000`–`0xBFFFFF` | sample RAM, up to 8 MB | reported |
| A6 | `0xC00000`, `0xC40000` | acknowledge the software-timer and transient-generator interrupts | reported |
| A7 | `0xD70000` | latch: metronome, MIDI or RS-422, scanner data and clock, floppy side and motor, external sync, the Erase LED | reported |
| A8 | `0xDB0000` | 16 panel LEDs | reported |
| A9 | `0xEB0000`, `0xEF0000`, `0xF50000` | display, debug serial port, floppy | reported |
| A10 | `0xFFFE00` | interrupt status, read to find the source: scanner, SCC, floppy, timer, transient generator, SCSI | reported |

All rows: reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)). The interrupt port sits at the same address as on the Emax, by E-mu's [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) (documented there).

## Sources

[MAME's emu3 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp), E-mu's [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics), [polynominal.com](https://www.polynominal.com/emu-emulator-iii/) and reviews; details in [sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md).
