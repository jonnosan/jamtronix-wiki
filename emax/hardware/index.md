# Emax: hardware

From E-mu's [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) (1987, the
theory of operation and parts list) unless marked; addresses beyond what the manual gives are from the
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) skeleton driver, which makes no sound.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left/stereo, right/mono | out | 1/4" jacks | analogue audio; right alone carries a mono mix, and a stereo plug in left drives headphones | documented |
| IO2 | Channel outputs 1–8 | out | 1/4" jacks | analogue audio, mono, one per voice; the stereo outputs are a sum of these | documented |
| IO3 | Sample in | in | 1/4" jack | analogue audio, mono, microphone to line level | documented |
| IO4 | MIDI in, out | in, out | 5-pin DIN | MIDI; out can be switched to act as thru | documented |
| IO5 | RS-422 | in, out | 9-pin D | differential serial, 500 kbaud, clock on pin 7 | documented |
| IO6 | Clock in, out | in, out | jacks | pulses: in at 24, 48 or 96 to the quarter note, out at 24 | documented |
| IO7 | Footswitch 1, 2 | in | jacks | momentary, open or closed type chosen in Recalibrate | documented |
| IO8 | Pedal | in | jack | 0–10 V, or a 10 kΩ variable resistance | documented |
| IO9 | Floppy | in, out | built in | 3.5-inch DS/DD | documented |
| IO10 | Hard disk (HD models) | — | internal | 20 MB, shock-mounted | reported ([Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| IO11 | SCSI (Emax Plus, or retrofitted) | in, out | DB-25, on a plate in the keyboard's case or the rack's bottom panel | SCSI; E-mu recommended a Data Technology 20 MB floppy-type (removable) drive, and the Rodime RO-652 also works | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |
| IO12 | Mains | in | IEC with fuse drawer | AC, 110 or 220 V by a switch; a switching supply inside | documented |

All "documented" rows: [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable).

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

Digital from the input converter through the E-chip to one shared 12-bit output converter; analogue after it, a filter and amplifier for each of the eight voices.

```mermaid
flowchart LR
  panel([keys, sliders, wheels]):::ext -.-> scan["R6500/11 scanner"]:::dig -.-> cpu["NS32008, NS32201"]:::dig
  io([MIDI, RS-422]):::ext -.-> acia["6850"]:::dig -.-> cpu
  fd([floppy]):::ext -.-> fdc["WD1772"]:::dig -.-> cpu
  i([sample in]):::ext --> vca["dbx 2155, anti-alias filter"]:::ana --> sar["12-bit SAR converter"]:::conv -.-> cpu
  cpu -.-> e["E-chip"]:::dig
  e --> ram["512 KB sound RAM"]:::dig --> e
  e --> dac["12-bit DAC, shared"]:::conv --> sh["8 sample-and-holds"]:::ana --> ssm["8 × SSM2047 filter, VCA"]:::ana --> out([8 outputs, stereo]):::ext
  cpu -.-> cv["8-bit CV DAC, SSM2300s"]:::conv -.-> ssm
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The sample RAM hangs off the E-chip only; the CPU reaches it through a special E-chip mode (documented). How the output converter's samples are shared out to the eight channels is from the output-board description, simplified (documented; inferred for the drawing).

### Logical: inside the E-chip, stock firmware

The E-chip has no program of its own; E-mu describes three functions.

```mermaid
flowchart LR
  ram["sound RAM, compressed"]:::dig --> x["data expansion"]:::dig --> p["pitch shifting, low distortion"]:::dig --> v["volume contour"]:::dig --> d["to the 12-bit DAC"]:::conv
  cpu["NS32008: envelopes, LFO, control voltages"]:::dig -.-> v
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
```

The main CPU computes the envelopes and sends the control voltages, and has the speed to process sample data (the DSP functions) itself (documented).

### Logical: modified firmware

One unofficial OS, [EMAX 4.4 Loop Bar Seq](https://www.matrixsynth.com/2026/10/new-os-with-loop-bar-sequencer-for-emax.html), replaces the SE software's linear sequencer with a looping bar sequencer on an Emax I with the SE software (reported; not tried here). The SE software adds sound-making functions that run on the CPU: transform multiplication and a 24-oscillator spectrum synthesiser that writes samples (reported: [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Data format | 16-bit inside the E-chip, stored compressed about 2 to 1 to an average of 8 bits; not plain companding. With 12-bit converters it is a 12-bit system | digital, E-chip | documented |
| K2 | Pitch | the E-chip shifts pitch with computation rather than plain address stepping; E-mu contrasts it with Ensoniq's Q-chip | digital, E-chip | documented |
| K3 | Voices | eight; dual mode gives each note two voices, for four notes | digital, E-chip | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)); reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| K4 | Output converter | one 6012 12-bit linear DAC, multiplexed, feeding the channels' sample-and-holds | converter | documented |
| K5 | Filter, amplifier | SSM2047, a filter and VCA in one, per channel; cutoff and resonance trimmed from the panel and stored in EEPROM | analogue | documented |
| K6 | Control voltages | an 8-bit DAC shared out by SSM2300 eight-channel sample-and-holds, updated only as needed | converter, analogue | documented |
| K7 | Envelopes | amplifier and filter, each attack-hold-decay-sustain-release, made by the CPU | digital, CPU | documented; reported (stages: [Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| K8 | Sample input | dbx 2155 gain, a switched-capacitor 7-pole elliptic anti-alias filter whose cutoff a timer sets, then a successive-approximation converter built from a 12-bit DAC and an LM311 | analogue, converter | documented |
| K9 | Chorus | detunes the extra oscillators against each other; amount fixed | digital | reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| K10 | Effects | none beyond the chorus | — | reported |
| K11 | E-chip clock | trimmed for duty cycle at IC54 pin 12: find the two settings where a busy sequence starts to distort and set the midpoint; a bad clock gives missing or wrong notes, crackle and false sound-RAM test failures | digital | documented ([service notes](https://archive.org/details/E-mu_Emax_service_notes); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |

Rows tagged documented without a link: [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable).

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | National NS32008 (32-bit inside, 8-bit bus), 8 MHz from a 16 MHz crystal, with an NS32201 timing unit | documented; reported (clock: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| P2 | Program memory | 2732 boot EPROM, 4 KB: loader and self-tests; the OS loads from floppy into 64 KB of DRAM, in overlays | documented |
| P3 | Sample memory | 512 KB, 16 × 41256 DRAM, refreshed by the E-chip and a PAL | documented |
| P4 | Sound engine | E-chip, a 50,000-transistor custom chip drawn with a silicon compiler; it handles 16 channels | documented |
| P5 | Sample rates | six, from 10 kHz (about 52 s) to 42 kHz (about 12 s); 27.778 kHz is the default and standard rate (about 17 s) | reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226); [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| P6 | Display | LCD, 2 lines of 16 characters, backlit (a DC-DC converter makes about 200 V for it) | documented ([service manual parts list](https://archive.org/details/e-mu_systems_emax_service_manual_searchable); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| P7 | Keyboard | five octaves, velocity and pressure | documented |
| P8 | Sequencer | 16 tracks, one preset each | documented |
| P9 | Power | KEC switching supply, swapped rather than repaired by E-mu | documented ([diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| P10 | Price | $2,995, rack $2,695; $3,000 by another source; UK £2,599 with VAT (1987); SE £2,399, SE HD £3,149 (1988) | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226); [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |

Rows tagged documented without a link: [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable).

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NS32008 | main CPU | — | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp): NS32008D-8) |
| H2 | NS32201 (MAME: NS32C201D-10) | timing control: 8 and 16 MHz clocks, reset, wait states | — | documented; reported (MAME's part: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H3 | E-chip (MAME: IM374) | sample playback, expansion, volume; owns the sound RAM | MAME comments `0xAA2000` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H4 | 2732 EPROM | boot loader and self-tests; the v2 image is a 2 KB program stored twice ([boot ROM read](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#boot-rom-read)) | from `0x000000` | documented; code (image) |
| H5 | 2 × 4464 DRAM | program RAM, 64 KB, refreshed by a CPU interrupt | from `0x008000` | documented |
| H6 | 16 × 41256 DRAM | sound RAM, 512 KB | E-chip only | documented |
| H7 | NS 9306 EEPROM | calibration: filter trims, controller ranges | — | documented |
| H8 | 8254 | timers: interrupts that refresh DRAM and update two channels each, the sync input, the sample clock | MAME `0x2C0000` | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H9 | WD1772 | floppy controller | MAME `0x822000`–`0x823C00` | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H10 | 6850 | MIDI and RS-422; the boot ROM only resets it (code) | MAME `0x818048` (`0x818028` on the SCSI version) | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H11 | R6500/11 (6502 core, 3 KB ROM, 192 B RAM), mask ROM IM368 | scanner: keys, buttons, and sliders read by timing a capacitor | — | documented; reported (ROM part: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H12 | 6012 | 12-bit output DAC | — | documented |
| H13 | SSM2047 × 8, SSM2300 | filter and VCA; control-voltage sample-and-holds | — | documented |
| H14 | dbx 2155, LM311 | sample-input gain; converter comparator | — | documented |
| H15 | NCR 5380 (SCSI version, at IC6) | SCSI, with an 8 KB boot ROM, part IP424A in MAME | MAME `0x0F8000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H16 | HD44780-type controller | LCD; the boot ROM writes its texts to it (code) | MAME `0x890000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H17 | PAL16R4 (IP345C; IP379A on SCSI units) | chip selects; timing | — | documented (chip-select PAL); reported (parts: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| H18 | IP355 boot EPROM (28-pin, IC13), IP356 HD timing PAL (IC49) | the SCSI retrofit's boot ROM and PAL | — | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |

Rows tagged documented without a link: [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable).

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x000FFF` | boot EPROM, selected when A15 and A16 are low; MAME maps 4 KB, and the v2 image holds one 2 KB program twice | documented (select); reported (range: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); code (contents) |
| A2 | `0x008000`–`0x017FFF` | program DRAM, 64 KB; the boot test writes the top byte, `0x17FFF`, and a page at `0x8001`–`0x8100` | documented ([service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| A3 | `0x2C0000` | timer | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A4 | `0x818048`–`0x81804E` | the 6850: `0x818048` control (write), `0x81804A` status (read), `0x81804C` data (write), `0x81804E` data (read). The boot ROM writes `0x03` (master reset) to control | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); code (the reset) |
| A5 | `0x822000`–`0x823C00` | the WD1772, one register per 1 KB step, write and read at separate addresses: command `0x822000`, status `0x822400`, track `0x822800`, sector `0x823000`, data `0x823800` (writes; the reads 1 KB above each). The boot ROM loads the OS through it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); code (the load) |
| A6 | `0x824004`, `0x824006` | multiplexer and control-voltage DAC | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| A7 | `0x890000`–`0x890006` | the HD44780 LCD: control at `0x890000`, data at `0x890004` (writes; reads 2 bytes above each). The boot ROM writes its status texts here | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); code (the texts) |
| A8 | `0xFFFE00` | interrupt vector port: the state of every interrupt source, used as an index into the CPU's table | documented ([service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| A9 | `0x008100`–`0x0081FF`, `0x010000`–`0x017FFF` | the RAM in MAME's map, parts of A2; the boot ROM's stack starts at `0x18000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); code (stack) |

The service manual's chip selects come from a PAL, a '42 and a '139 decoder; wait states follow address lines A18 and A19 (documented). MAME's addresses are its author's reading of the boards and may be incomplete.

## Sources

E-mu's [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) and [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp); the boot ROM's own accesses from the [boot ROM read](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#boot-rom-read). Details in [sources.md](https://wiki.jamtronix.com/emax/sources/index.md).
