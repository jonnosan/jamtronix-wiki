# Emulator III: hardware

For the 1987 EIII and its rack. From E-mu's 1988 *Emulator Three Technical Manual*, the service manual (theory of
operation, memory locations, parts list; the [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Service_Manual)'s
copy is a scan with no text layer, read here by OCR), unless marked; E-mu's
[diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics), the
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) skeleton driver and
[polynominal.com](https://www.polynominal.com/emu-emulator-iii/) where they add to it. The EIIIX is a different design (see S12).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Channel outputs 1–16 | out | 1/4" jacks | analogue audio, mono; balanced or not not stated | a voice sent to its own output leaves the stereo mix (reported: [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO2 | Stereo main, stereo 2; mono mix | out | 1/4" jacks | analogue audio | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)); mono mix documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO3 | Sample inputs, left and right | in | 1/4" jacks | analogue audio, stereo pair; about 40 dB of gain at the top of the slider | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO4 | MIDI | in, out, thru | 5-pin DIN | MIDI; the output is driven by a spare 74HCT240 line driver through a 1N914 diode, not an open-collector stage | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| IO5 | Computer port | in, out | 9-pin D | RS-422 with a 500 kHz clock on pin 7; a review calls it RS-232 | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)); reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO6 | SCSI | in, out | DB-25 | SCSI, for hard disks, CD-ROM, WORM drives and a Macintosh II; up to 8 devices | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| IO7 | SMPTE in, out | in, out | jacks | time code at 24, 25, 30 and 30 drop-frame; an LM311 comparator with a 100 mV threshold also takes clock sync | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| IO8 | Trigger inputs, two | in | not stated | pads to line audio, with software trims | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO9 | Footswitches, two; pedal | in | jacks | control | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO10 | Metronome | out | not stated | click | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| IO11 | Hard disk | — | internal | 40 MB | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| IO12 | Floppy | — | internal | 3.5-inch, 800 KB as formatted | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| IO13 | Mains | in | IEC with fuse | AC, 110 or 220 V by a selector; a switching supply giving +5, +12 and ±15 V; a fan inside | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)); reported (fan: [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |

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

Boards in a card cage: CPU board, microcontroller board (with the sound RAM), ADC board, two output boards of eight
channels, a mother board and two jack boards. Most logic is 74HCT; the custom parts are the F-chips and PALs.

```mermaid
flowchart LR
  panel([keys, buttons]):::ext -.-> scan["R6500/11 scanner"]:::dig -.-> cpu["NS32016, NS32201 TCU, NS32081"]:::dig
  panel -.->|"8 buttons, 74HCT244"| cpu
  boot["2 × 27128 boot, 4 × 4464 DRAM"]:::dig -.- cpu
  io([MIDI, RS-422, SMPTE]):::ext -.-> scc["82530 SCC, serial PAL"]:::dig -.-> cpu
  disk([SCSI, floppy]):::ext -.-> hdc["NCR 5380, WD1772"]:::dig -.-> cpu
  i([sample in L, R]):::ext --> vca["dbx 2155, anti-alias filters"]:::ana --> adc["Sony 20018 stereo ADC"]:::conv -.-> cpu
  cpu -.-> uc["microcontroller: PAL microcode, register file, adders"]:::dig
  uc --- ram["sound RAM, SIMMs, 4 or 8 MB"]:::dig
  uc --> f["16 × F-chip: pitch, 2× oversampling"]:::dig --> dac["16 × 16-bit DAC, sample-and-hold"]:::conv --> cem["16 × CEM3387"]:::ana --> out([16 outputs, mixes]):::ext
  cpu -.-> cv["12-bit CV DAC, 5 × SSM2300 per board"]:::conv -.-> cem
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

All parts documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)); the DAC is a PCM53 by [polynominal.com](https://www.polynominal.com/emu-emulator-iii/) (reported; the manual says only 16-bit).

### Logical: inside the NS32016, stock firmware

The code was not traced. E-mu's split of work ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)): the OS runs from 128 KB of DRAM in overlays loaded from disk as
modules are opened; the CPU makes the envelopes and writes control voltages; the microcontroller fetches samples.

```mermaid
flowchart LR
  os["EIII OS from disk, overlays"]:::dig -.-> tg["transient generator interrupt: envelopes, CVs"]:::dig
  os -.-> uc["microcontroller registers: start, size, loop per channel"]:::dig
  os -.-> fc["F-chip divisor: pitch per channel"]:::dig
  sq["sequencer, sync interrupt"]:::dig -.-> os
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit linear, mono or stereo; 44.053 and 33.333 kHz from software 1.21 (44.1 and 33.1 kHz before) | converter | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), 1.21 notes) |
| K2 | Input | per side a dbx 2155 VCA, an LF353, then two hybrid anti-alias filters (20 kHz and 14.2 kHz, chosen by the rate), a discrete sample-and-hold (74HCT4053, LF356) and a Sony 20018 stereo ADC whose serial output two 74HCT299s turn parallel. The wheels, pedal, sliders and VU envelope followers go through the left converter when the CPU sets POTSON | analogue, converter | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K3 | Scanner | a Rockwell R6500/11 (6502 core, 3 KB ROM, 192 bytes RAM), as in the Emax: velocity keyboard and most buttons through 4028 decoders; it raises an interrupt to hand data over and takes commands by NMI on two serial lines (SCNDATA, SCNCLK). Eight buttons the scanner can't take are polled by the CPU | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K4 | CPU and timers | NS32016 at 10 MHz with the NS32201 timing unit (10 and 20 MHz, reset, wait states set by a PAL from the address); a 16 MHz oscillator for 1–8 MHz clocks. The 8254 gives the transient-generator interrupt (envelope updates), a software timer and the SMPTE-derived clock, chosen by the serial PAL | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K5 | Serial | one 82530 SCC channel serves MIDI or RS-422, switched by the MIDIOF latch bit; SMPTE needs the SCC in other modes, so the diagnostics can't test it | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K6 | Microcontroller | E-mu's sound-memory processor, close to the EII's: four microcode steps per channel for 16 channels, its program in PALs; a 64-word by 25-bit register file (seven 2149H) holds each channel's current and initial address and size, with loop flags in the size; seven 74F283 adders step the address forwards or backwards; a 22V10 PAL shares the RAM between channels, CPU and refresh | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K7 | Sound RAM | SIMMs on the microcontroller board: up to 16 of 256 K × 8 (4 MB) or 8 of 1 M × 8 (8 MB), as 16-bit words | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [memory upgrade manual](https://archive.org/details/eiii-memory-upgrade)) |
| K8 | F-chip | E-mu custom chip, one per channel: channel timing (a pitch divisor from `0x0FFF` to `0x00A4`), data requests to the microcontroller, 2:1 upsampling with an FIR filter, sample-and-hold timing | digital | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K9 | Output channel | 16-bit DAC, discrete sample-and-hold, then a CEM3387: a three-pole elliptic reconstruction low-pass (the "extra" filter), a four-pole low-pass with Q, VCA and stereo pan; a 5532 turns its currents into voltages | analogue | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K10 | Control voltages | per output board a 12-bit DAC (0–5 V) and five SSM2300 eight-way sample-and-holds: extra filter cutoff, filter cutoff, Q, amplitude (fast attack, slow decay) and pan | converter, analogue | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K11 | Voices | 16; two sample layers per preset, crossfaded or switched by key, velocity or pressure | digital | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| K12 | Envelopes, LFO | three AHDSR envelopes per voice (amplifier, filter, assignable) and one LFO, made by the CPU | digital | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)); documented (made by the CPU: [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| K13 | Effects | none in the voice path | — | documented (by absence) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | CPU | National NS32016 at 10 MHz, with an NS32201 timing unit and an NS32081 floating-point unit ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) names the timing unit NS32001) | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S2 | Program memory | boot code and tables in two 27128 EPROMs (IC3, IC4), 16 K × 16, just below the DRAM; the OS loads from disk | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S3 | RAM | 128 KB for the program: four 4464, 64 K × 16, CAS-before-RAS refresh | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S4 | Sample memory | 4 MB, or 8 MB | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S5 | Sound engine | 16 voices of sample playback, analogue filters | reported |
| S6 | Display | backlit LCD, 4 lines of 20 characters | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S7 | Sequencer | 16 tracks, 96 steps to the quarter note, SMPTE and MIDI Time Code | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S8 | Keyboard | five octaves, velocity and aftertouch | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S9 | Built | about 1,200; the first run was recalled for faulty memory sockets and hard disks | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| S10 | Price | $12,695 (4 MB), $15,195 (8 MB) by one source, $15,000 by another; in the UK in 1988 £7,850 and £9,450 before VAT | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| S11 | Memory upgrade | 4 to 8 MB by service centres: the 256 KB SIMMs come out of the microcontroller board, eight 1 MB SIMMs go in at IC31–IC64, the RAS PAL (IP376) replaces IC50 and the address PAL (IP377) IC47; kit 6084, or 6085 with four SIMMs and only the RAS PAL; checked with the diagnostics' RAM test | documented ([E-mu memory upgrade, BS631 rev B](https://archive.org/details/eiii-memory-upgrade)) |
| S12 | EIIIX | all-digital rack; 32 voices (16 in stereo), 32 resonant 24 dB per octave filters; 8 MB standard, 32 MB on the Turbo; by E-mu's 1992 manual 16-bit in, 18-bit out, 44.1 kHz, eight balanced outputs, AES/EBU or S/PDIF, two SCSI connectors, 100–240 V under 50 W (documented: [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)). One user describes it as two Emax II engines with the EIII OS | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-emulator-iiix); [synth-diy.org Emax list](https://synth-diy.org/yg-archives2/group/emax/thread/4749/)) |

## Chips

From E-mu's [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual) (theory, parts list, memory locations); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) where marked.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NS32016-10 | main CPU, 24-bit address | — | documented |
| H2 | NS32201 | timing and control unit | — | documented ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) has NS32001) |
| H3 | NS32081 | floating-point unit | — | documented |
| H4 | R6500/11, mask ROM IM368 | scanner for the keyboard and panel; not dumped | via the misc latch `0xD70000` | documented; reported (mask number: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H5 | WD1772 | floppy controller; motor and side come from a latch | `0x50002`–`0x5000E` as the manual prints them; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) maps `0xF50000` | documented |
| H6 | NCR 5380 | SCSI, with pseudo-DMA logic in the interrupt/wait PAL | `0x300000`; DMA port `0x2C0000` | documented (part); reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H7 | 8254-2 | transient generator (envelopes), software timer, SMPTE clock | `0x390000` | documented (roles); reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H8 | 82530 SCC | MIDI or RS-422, and SMPTE | not given | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)); reported (as Z85C30: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H9 | LCD module | display, ASCII plus a few symbols | `0xEB0000`–`0xEB0006` | documented |
| H10 | 6850 ACIA, 1489 on the Debug/Extender board | terminal port for the boot EPROMs' monitor; parts not fitted by E-mu | `0xEF0000` | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| H11 | 16 × F-chip | channel timing, oversampling | `0xD30010` + 2 × channel | documented |
| H12 | 16 × 16-bit DAC | voice converters | — | documented; reported (PCM53: [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| H13 | 16 × CEM3387 | reconstruction filter, filter, VCA, pan | — | documented |
| H14 | 2 × 12-bit DAC, 10 × SSM2300 | control voltages | `0xDE0000`–`0xDE009E` | documented |
| H15 | 2 × dbx 2155, Sony 20018 | input gain, stereo ADC | — | documented |
| H16 | seven 2149H, seven 74F283, PALs | microcontroller register file, adders, microcode | `0x3E8000` | documented |
| H17 | PALs: CS (IC27), serial (IC32), DRAM (IC11), RAS (IC50), address (IC47) | decoding, serial routing, memory | — | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [memory upgrade](https://archive.org/details/eiii-memory-upgrade)) |

## Memory map

E-mu lists these locations for troubleshooters ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), "EIII memory locations"); the rest is from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x007FFF` | boot EPROMs, 16 K × 16 | documented |
| A2 | `0x008000`–`0x027FFF` | program RAM, 128 KB | documented (size); reported (range: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| A3 | `0x050002`–`0x05000E` | floppy controller: status `…08`, track write `…02` and read `…0A`, sector `…04`/`…0C`, data `…06`/`…0E` | documented |
| A4 | `0x2C0000`, `0x300000` | SCSI DMA and registers | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| A5 | `0x390000` | timers | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| A6 | `0x3E8000`–`0x3E80FF` | microcontroller register file, 16 bytes a channel: current size `+0`, initial size `+4`, current address `+8`, initial address `+C` | documented |
| A7 | `0x400000`–`0x7FFFFF` (4 MB), `0x400000`–`0xBFFFFF` (8 MB) | sound RAM; E-mu's table gives the SIMM socket for each range, two SIMMs per 16-bit word | documented |
| A8 | `0xC00000`, `0xC40000` | write to clear the sequencer/sync and the transient-generator interrupts | documented |
| A9 | `0xCC0000` | metronome | documented |
| A10 | `0xD30010`–`0xD3002E` | F-chip output frequency, one word per channel, write only | documented |
| A11 | `0xD70000` | misc latch: SYNCON, floppy motor and side, scanner clock and data, MIDIOF (MIDI or RS-422), POTSON | documented |
| A12 | `0xDB0000` | LED latch (writing `0xFFFF` lights them all) | documented |
| A13 | `0xDE0000`–`0xDE009E` | CV DAC, one word per channel in blocks of 16: extra (tracking) filter `0xDE0000`, four-pole filter `0xDE0020`, Q `0xDE0040`, VCA `0xDE0060`, pan `0xDE0080` | documented |
| A14 | `0xEB0000`–`0xEB0006` | LCD: instruction write and read, data write and read | documented |
| A15 | `0xEF0000` | debug board serial port | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| A16 | `0xFFFE00` | interrupt vector port, read only: scanner, SCC, floppy, timer, transient generator, SCSI | documented; reported (sources: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |

E-mu warns that reading back microcontroller registers can mislead, since its flags change them. The interrupt port
sits at the same address as on the Emax, by E-mu's [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) (documented there).

## Sources

E-mu's [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual), [MAME's emu3 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp), E-mu's [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics), [polynominal.com](https://www.polynominal.com/emu-emulator-iii/) and reviews; details in [sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md).
