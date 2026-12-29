# E6400: hardware

The E6400 Classic's main board is **AP524** (schematic drawing **SK524 "680x", rev C, 1 Oct 1997**), shared with
the E4XT and E-Synth Rack [documented: E-mu parts list and schematic]. Addresses come from the EOS 4.62 code: the
address decoding is inside programmed PLDs, so the schematic names each chip select but not its address.

## I/O

| ID | Port | Dir | Connector | Signal | Notes | Tag |
|---|---|---|---|---|---|---|
| IO1 | Main L, R | out | 2 × 1/4" TRS | analogue audio, mono balanced each | tip +, ring −; about 1.15 kΩ per leg | documented (schematic, EOS technical documents) |
| IO2 | Sub 1, 2, 3 L, R | out | 6 × 1/4" TRS | analogue audio, mono balanced each | a plug takes that bus off Main and out of the effects | documented (EOS 4.0 manual; balancing from the schematic) |
| IO3 | Headphones | out | jack, size not stated | analogue audio, stereo, from Main L/R only; balanced or not: not stated | | documented (EOS technical documents); fed from Main only: inferred |
| IO4 | Sample L, R | in | 2 × 1/4" TRS | analogue audio, mono balanced each | | documented (the rear panel's legend) |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | | documented (EOS technical documents, schematic) |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | | documented (EOS technical documents, schematic) |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | hardware copy of IN | documented (EOS technical documents, schematic) |
| IO8 | SCSI | in, out | Centronics 50 | SCSI | | documented (EOS 4.0 manual; EOS technical documents) |
| IO9 | Floppy drive | in, out | 3.5" HD slot | floppy disk | | documented (EOS 4.0 manual) |
| IO10 | Power | in | IEC | mains, 100–250 V | | documented (EOS technical documents, parts list: 100–250 V supply) |
| IO11 | AES/EBU in, out | in, out | XLR | digital audio (AES/EBU) | option: breakaway board | documented (EOS technical documents: AES/ASCII board) |
| IO12 | ASCII keyboard | in | not stated | PC (AT) keyboard | option: breakaway board | documented (EOS technical documents: AES/ASCII board) |
| IO13 | Option ports 1–3 | — | not stated | MIDI B (32 channels), 8 more outputs or ADAT | option cards | documented (EOS technical documents: option cards; EOS 4.0 manual: ADAT) |

IO11–IO13 are absent on a unit without the breakaway board or option cards. Balancing of the outputs is from
the schematic; of the sample inputs, from the rear panel's legend.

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

Analogue only before the ADC and after the DACs. Our simplified reading of the schematic (sheets 2–24). The links on the sound side aren't all traced; the arrows show signal order. Where the address decoding sits and the parts themselves are under [Chips](#chips).

**Sound side** (the effects chip is bypassed when not fitted):

```mermaid
flowchart LR
  in(["Sample L, R"]):::ext --> adc["16-bit sigma-delta ADC"]:::conv --> pld["sample PLD, 1K FIFO"]:::dig
  aes(["AES/EBU in, option"]):::ext --> pld
  pld --> cpu["68020, 25 MHz"]:::dig --> g["G-chip, 64 or 128 voices"]:::dig
  g <--> ram["sample RAM, 4 SIMMs"]:::dig
  g --> h["H-chip filters"]:::dig --> fx["EMU8000 effects"]:::dig --> dac["8 x AD1860 DAC"]:::conv
  dac --> op["8 x TL072, mute"]:::ana --> out(["Main, Sub 1–3, phones"]):::ext
  cpu -.-> g
  cpu -.-> h
  cpu -.-> fx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The internal resample tap takes the DAC data back to the sample PLD (not drawn).

**CPU side** (every arrow is control or data):

```mermaid
flowchart LR
  cpu["68020, MemPAL"]:::dig
  rom["flash SIMM: boot block, EOS"]:::dig -.-> cpu
  ram["CPU DRAM, 1 or 4 MB"]:::dig -.- cpu
  cpu -.- bus["buffered bus"]:::dig
  bus -.- mfp["68901 MFP: interrupts, timers"]:::dig
  bus -.- scc["85C80: SCSI and SCC"]:::dig
  scc -.- midi(["MIDI, SCSI"]):::ext
  bus -.- fdc["82078"]:::dig -.- fd(["floppy"]):::ext
  panel(["buttons, wheel, volume"]):::ext -.-> k["K-chip"]:::dig -.- bus
  bus -.-> lcd["LCD controller"]:::dig
  bus -.- ee["93C46 EEPROM"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the G-chip and H-chip, as EOS drives them

Both are E-mu custom chips with no program of their own that we know of; EOS writes their registers ([Sound chips](#sound-chips-what-the-code-shows)).

```mermaid
flowchart LR
  s["sample from RAM, loop"]:::dig --> p["playback rate, G-chip"]:::dig --> a["level with hardware ramp, G-chip"]:::dig --> f["per-voice filter, H-chip"]:::dig --> o["output buses, effect sends"]:::dig
  sw["68020: cords, 3 envelopes, 2 LFOs, glide"]:::dig -.-> p
  sw -.-> a
  sw -.-> f
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The order of level and filter inside the two chips is inferred.

### Logical: inside the EMU8000, stock firmware

Used for effects only, when fitted. What EOS loads into it was not traced further.

```mermaid
flowchart LR
  s["effect sends"]:::dig --> fx["EMU8000 effects, delay DRAM"]:::dig --> o["to the DACs"]:::dig
  c["EOS effect settings"]:::dig -.-> fx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known for this model.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Sound source | sample playback from sample RAM | digital, G-chip | documented; code |
| BD2 | Pitch | playback-rate increment, 0x1000 = original pitch | digital, G-chip | code |
| BD3 | Envelopes and LFOs | 3 envelopes and 2 LFOs per voice, worked out in software each control tick | digital, 68020 | code |
| BD4 | Filter | 22 filter types per voice | digital, H-chip | code |
| BD5 | Amplifier | target level and ramp rate; the ramp is in hardware | digital, G-chip | code |
| BD6 | Effects | on the optional card, or on the main board where fitted | digital, EMU8000 | documented; code |
| BD7 | Sampling | stereo ADC, AES/EBU option or resample tap, through a FIFO to the CPU, which writes sample RAM | converter, digital | documented (schematic) |
| BD8 | Output | 18-bit DACs, TL072 filter and inverter stages, balanced, muted at power on | converter, analogue | documented (schematic) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Motorola 68020 (68C020), 25 MHz, no FPU (EOS uses GCC's soft-float) | documented (parts list); code |
| H2 | Program memory | flash ROM SIMM in socket CN14 ("1M × 32 ROM module", room for 4 MB); **2 MB fitted**, AMD-style 29F parts. Boot block and OS run in place from it | documented (schematic, technical notes); code; measured 11 Dec 2026 (Config page: CPU flash 2 MB) |
| H3 | CPU RAM | two DRAMs at U58/U59: 256K×16 (40-pin) = **1 MB** on the E6400, or 1M×16 (42-pin) = 4 MB (as on the E4X), chosen by jumpers W1/W2 | documented (schematic sheet 7); measured 11 Dec 2026 (Config page: CPU RAM 1 MB) |
| H4 | Sample RAM | four 72-pin SIMMs, 4–128 MB, on the sound chip's own bus; plus Sound ROM / Sound Flash SIMM sockets | documented |
| H5 | Voices | 64 per G-chip; a second chip on the polyphony connector gives 128 | documented; code |
| H6 | Settings memory | 93C46 serial EEPROM, 128 bytes (master settings) | documented (schematic); code |
| H7 | Display | 240×64 monochrome LCD, Toshiba T6963C-style controller, CCFL backlight | code; documented |
| H8 | Outputs | 8 balanced TRS: Main L/R and Sub 1–3 L/R; headphones from Main only. 8 × AD1860 18-bit DACs | documented |
| H9 | Sampling | stereo sample inputs → 16-bit sigma-delta ADC; AES/EBU in on the optional breakaway board; an internal resample tap | documented |
| H10 | MIDI | IN, OUT, THRU (THRU is a hardware copy of IN); a second MIDI port on the MIDI option card (channels 17–32) | documented; code |
| H11 | Storage | SCSI (Centronics 50), 3.5" HD floppy | documented |
| H12 | Effects | EMU8000 on the optional G-0.5 effects card (SK507) or on the main board where stuffed (E4X) | documented; code |
| H13 | Options | four 34-pin expansion headers: MIDI B / 32 channels, 8 outputs, ADAT; polyphony connector; board ID jumpers read by EOS | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | 68C020 | CPU | | documented |
| C2 | MemPAL (Altera EPM7032) | DRAM timing, ROM selects | | documented |
| C3 | 68901 MFP | interrupt controller and timers (its own UART is unused) | 0x5A0000–0x5A002E | documented; code |
| C4 | 85C80 | SCSI controller + Z8530-type SCC; **the SCC is the MIDI UART** | SCSI 0x480000–0x48000E, SCSI data 0x4A0000; SCC 0x4C0000 | documented; code |
| C5 | Intel 82078 | floppy controller | 0x560000–0x560007 | documented; code |
| C6 | K-chip (E-mu IT433, U76) | keyboard / button scanner: buttons, data wheel (quadrature), volume knob (RC timing, not an ADC) | 0x500000–0x50000E | documented (sheet 11); code |
| C7 | LCD controller (T6963C-style) | 240×64 display | 0x580000 | code |
| C8 | 93C46 | 128-byte EEPROM, bit-banged through a control latch | latch 0x400000 bits 4–6 | documented; code |
| C9 | G-chip "Sound Engine 2.0" (E-mu custom) | sample playback, 64 voices; owns sample RAM | 0x440000 (64 voices) / 0x43F000 + 0x440000 (128) | documented; code |
| C10 | H-chip "Digital Filter 1.5" (E-mu custom), × 2 per 64 voices | per-voice filters | 0x460000–0x46FFFF | documented; code |
| C11 | EMU8000 (E-mu, 1994; the AWE32's chip) with 256K×4 delay DRAM | effects, when fitted | 0x520000 (main board) / 0x530000 (effects card) | documented; code |
| C12 | AD1860 × 8, each with a TL072 | output DACs and filter/inverter stages | | documented |
| C13 | 16-bit stereo sigma-delta ADC; sample PLD; 1K FIFO | sampling path into the CPU bus | | documented |
| C14 | AV9170 PLL; digital audio transmitter and receiver | clocks, sample-rate select, AES/EBU (breakaway board) | | documented |

## Memory map

From a sweep of every absolute address in EOS 4.62, labelled by what the surrounding code does, and the boot block
[code].

| ID | Address | Contents | Confidence |
|---|---|---|---|
| A1 | 0x000000–0x00FFFF | flash: boot block (v2.0a), the three small bottom sectors | high |
| A2 | 0x010000–0x13FFFF | flash: the OS (4.62's payload runs 0x10400–0x140000, with a few KB of zeros near the end) | high |
| A3 | 0x140000–0x1FFFFF | flash: **Resident Flash** (768 KB, three 256 KB blocks): flash presets and sequences, managed from Master → Bank → Flash | high |
| A4 | 0x400000, 0x404000, 0x408000, 0x40C000 | write-only control latches, each with a RAM shadow. 0x400000: bits 4–6 the EEPROM (0x40 chip select, 0x20 data, 0x10 clock), bit 8 the LCD's command/data select. 0x40C000: front-panel LEDs; bit 8 the MIDI LED | high |
| A5 | 0x43F000–0x43FFFF, 0x440000–0x440FFF | G-chip register windows, 4 KB per chip. One chip at 0x440000 on 64-voice units; both from 0x43F000 with 128 voices ("128 Channel Card Installed" when the second answers) | high |
| A6 | 0x460000–0x46FFFF | H-chip per-voice filter blocks: base 0x464000 with 64 voices, 0x460000 with 128 | high |
| A7 | 0x480000–0x48000E | SCSI controller (8 byte registers) | high |
| A8 | 0x4A0000 | SCSI data port (probably pseudo-DMA) | medium |
| A9 | 0x4C0000 | SCC: the MIDI UART (MFP GP7 interrupt) | high |
| A10 | 0x500000–0x50000E | K-chip: reg 0 key code, reg 2 key data, reg 4 status (bit 7 event waiting, bit 6 new wheel/volume value), regs 6/8 value, reg 0xE control | high |
| A11 | 0x520000 / 0x530000 | EMU8000: main board / effects card (chosen by the board ID). Index/data pair, registers = (register << 5) \| channel; EOS probes for ID 0x50 | high |
| A12 | 0x540000–0x54FFFF | expansion bus; 0x54FF00 serviced on MFP GP6 when an option is fitted (probably the MIDI option card's SCC). The boot block's debug monitor expects an SCC here too | medium |
| A13 | 0x560000–0x560007 | 82078 floppy controller (DOR 2, MSR 4, FIFO 5, DIR/CCR 7) | high |
| A14 | 0x580000 | LCD controller | high |
| A15 | 0x5A0000–0x5A002E | 68901 MFP (24 registers on even addresses) | high |
| A16 | 0x5E0000 | jack-detect read latch (Sub 1–3 plugs) | high |
| A17 | 0x41C000 | keyboard models: the wheels and sliders ADC | medium |
| A18 | 0x414004/6, 0x4E0000, 0x5C0000 | unknown (few references; 0x414004 is probed by a dropped boot self-test) | — |
| A19 | 0xF00000–0xFFFFFF | CPU RAM (1 MB; 3 and 4 MB units start lower: boot probes 0xC4428A, 0xD4428A, 0xE4428A, 0xF4428A). Stack top 0xFFBFFE | high |

**CPU RAM at run time** (1 MB unit) [code]:

All rows: code (EOS 4.62, a 1 MB unit), unless a row says otherwise.

| ID | Range | Contents |
|---|---|---|
| B1 | 0xF00400–0xF083FF | initialised data (32 KB), copied from flash 0x138000 at reset |
| B2 | 0xF08400–0xF7B50F | other statics (~460 KB), including an 80 KB core heap at 0xF3027E |
| B3 | 0xF7B510–0xFD109F | **preset heap** (~350 KB; "Preset 341k" free with an empty bank): presets and sequences. Its start is an initialised-data value at 0xF06664 |
| B4 | 0xFD10A0–0xFE109F | 64 KB temporary handle pool (512 KB on 3/4 MB units) |
| B5 | 0xFE10A0–0xFF77FF | sample header table: 1,000 × 92 bytes |
| B6 | 0xFF7800–0xFF9FFF | 10 KB buffer |
| B7 | up to 0xFFBFFE | stack |
| B8 | 0xFFC000 | vector table (copied there by the boot block) |

### Interrupts and timing

**MFP vectors** (base 0x40) [code]:

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | Vector | Source | Handler |
|---|---|---|---|
| I1 | 0x40 | GP0 floppy | 0x12E558 |
| I2 | 0x41 | GP1 write-to-ROM fault | 0x102FCE |
| I3 | 0x42 | GP2 sampling FIFO half-full | 0x12E5C8 |
| I4 | 0x43 | GP3 SCSI | 0x12E588 |
| I5 | 0x45 | Timer C (acknowledged only) | 0x12E458 |
| I6 | 0x46 | GP4 K-chip | 0x12E528 |
| I7 | 0x47 | GP5 expansion 2 | 0x12E678 |
| I8 | 0x48 | **Timer B: the system tick** | 0x12E468 |
| I9 | 0x4E | GP6 expansion 1 | 0x12E618 |
| I10 | 0x4F | GP7 SCC (MIDI) | 0x12E4E8 |

Timer B runs at 500 µs (4 MHz ÷ 10 × 200); the handler works on every second interrupt, so **EOS ticks at 1 ms**.
Each tick advances the tempo and millisecond clocks, then runs a scheduler of due tasks with interrupts re-enabled.
Sequencer events are therefore timed to 1 ms, and all events on one tick go out back to back. On external clock,
each F8 jumps the song position by PPQ/24 with no interpolation and no flywheel [code].

### Sound chips (what the code shows)

| ID | Item | Detail | Tag |
|---|---|---|---|
| G1 | G-chip voice block | 0x40 bytes per voice, 64 per chip (the 4 KB window) | code |
| G2 | +0x00 | control/flags; bits 31–20 read back the current level | code |
| G3 | +0x04 | pitch: playback-rate increment, 0x1000 = original pitch | code |
| G4 | +0x0C | loop end, stored inverted | code |
| G5 | +0x10 | high word pitch target; low word target level (bits 15–4) + ramp rate (bits 7–0): **levels ramp in hardware** | code |
| G6 | +0x14 / +0x18 | loop start (flag bit 26) / sample address | code |
| G7 | +0x20–0x2E | 8 words cleared at voice start, probably per-output levels | inferred |
| G8 | base block +0x30/+0x34, +0x1C/+0x1E | host sample-RAM address (word address) and host data ports: the CPU streams sample RAM through these | code |
| G9 | H-chip block | 0x80 bytes per voice, 16 per page, voices interleaved over pages; mode byte at +0x7B from a table `37 01 13 25` at 0x9CF6A, the same table and layout as the Ultra's | code |
| G10 | Filter types | 22 records × 0x1E bytes at 0xE253E: type ID (same IDs as the Ultra), name, coefficient function, pole variant, display formatter. Displayed frequency = 20000 Hz × (1002/1024)^(255 − value) | code |
| G11 | Modulation | done in software: per voice, a control tick applies the 24 patch cords incrementally, runs 3 envelopes, 2 LFOs and glide, and rewrites chip registers | code (0xFD8C0) |

No register documentation for the G-chip or H-chip has been published by E-mu [reported: none found in searches].
The [EOS 4.71 beta project](https://github.com/rfidmusic/EOS-4.71-beta) has decoded the H-chip's coefficient format
on the Ultra; the Classic uses the same chip and block layout at different addresses.

### Analogue outputs (traced from the schematic, sheets 20–21)

| ID | Stage | Detail | Tag |
|---|---|---|---|
| O1 | DAC | AD1860 voltage output → three-capacitor low-pass around one half of a TL072 (in-phase leg) | documented (schematic) |
| O2 | Inverter | the other half of the TL072, unity gain (ring leg) | documented |
| O3 | Output | **truly balanced**: tip in-phase, ring inverted, each through 1 kΩ + 150 Ω, about 1.15 kΩ source impedance per leg (not the 50 Ω the earlier EIV manual quotes) | documented; inferred (impedance) |
| O4 | Mute | a 2N3904 per leg shorts it to ground while the power-rail sensor holds MUTE | documented |
| O5 | TS plug | the ring leg is shorted to sleeve through 1.15 kΩ: harmless, 6 dB less, no common-mode rejection | inferred |
| O6 | Sub jacks | plug detection (lines JKDET0/1): a plug in a Sub output takes that bus off the Mains and out of the effects | documented; code |
| O7 | Headphones | Main L/R only, TL072 + discrete 2N3904/2N3906 buffer + 22 Ω, own mute | documented |

### Settings EEPROM

128 bytes (64 words), a packed image of about 40 master settings (MIDI basic channel, device ID, sequencer preferences
including MIDI Clock Out…) with a checksum in the last byte. The multimode map is not kept there: it travels with the
bank. Diagnostics (Master → Utils → Tests, E-mu's documented code 1358) include Initialize EEPROM, which restores the
defaults [code; documented].

### Diagnostics

Master → Utils → Tests (code 1358): Panel, RAM, Jacks, Auto and Serial tests, then under More▲ floppy tests, hard-disk tests, FX RAM,
Sound SIMM and Initialize EEPROM [measured 17 Dec 2026 (the menus); documented]. **Several destroy data**: the RAM test clears the
RAM bank, and asks first only if the bank holds something; the floppy write test overwrites the floppy after `Insert Test Floppy`;
HDwrite erases the hard disk after two questions [code; documented]. While a test runs the unit reads no SysEx, so a remote can start
one but not stop it [code; measured 12 Dec 2026 for the RAM test]. One full RAM cycle over 72 MB took over 10 minutes [measured 12 Dec 2026].
After it, Output Boost (+12 dB) was off again, its factory setting, and every output was 14 dB quieter until it was
turned back on (Setup > Output, or parameter 186) [measured 12 Dec 2026].
The Serial Test checks a MIDI OUT to MIDI IN loop [measured 17 Dec 2026]; E-mu's service notes say its RS-232 part tests an
interface used only in development [documented]: very probably the debug port the boot block's monitor expects
([boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md)) [inferred]. Every key is in [menu-map.md](https://wiki.jamtronix.com/e6400/menu-map/index.md).

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | E-mu technical documents: schematic SK524 "680x" rev C (sheets 2–24; sheet 6 control registers, 7 CPU ROM and RAM, 11 keyboard/button scanner, 20–21 outputs) | block diagram, chips, outputs, RAM options |
| Z2 | E-mu technical documents: "E4XT, E-Synth Rack, e6400 Parts List" | chips and counts |
| Z3 | E-mu technical documents: service notes (boot ROM and flash requirements, diagnostics) | flash size, diagnostics |
| Z4 | EOS 4.62 and boot v2.0a, read in Ghidra | every address |

Details in [sources.md](https://wiki.jamtronix.com/e6400/sources/index.md).
