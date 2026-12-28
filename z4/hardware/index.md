# Akai Z4 and Z8: hardware

From the Z4/Z8 User Guide version 1.0 ([Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN)), the
[Sound On Sound review](https://www.soundonsound.com/reviews/akai-z8) and Akai's [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html). The Z4/Z8 service manual was not
found. The MPC4000's CPU board is Akai's part "PC CPU BLK Z8", and its service manual tests that board fitted in a
Z4/Z8, which then boots whichever product's OS is in its flash [documented: [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)]; the chips below are that board's,
and that the Z4 uses the same board as the Z8 is inferred from their shared OS.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | REC IN L, R | in | two 1/4-inch TRS | mono balanced each | documented |
| IO2 | STEREO OUT L, R | out | two 1/4-inch TRS | mono balanced each, +6 dBm | documented |
| IO3 | Assignable outs 1–8 | out | eight 1/4-inch TRS | mono balanced each | the IB-48P board (documented) |
| IO4 | Headphones | out | 1/4-inch TRS | stereo | 60 mW into 32 ohms (documented) |
| IO5 | DIGITAL I/O IN, OUT | in, out | phono | S/PDIF; the output carries MAIN OUT | an option on the Z4 (IB-4D) (documented) |
| IO6 | WORDCLOCK IN | in | BNC | word clock, with a terminator switch | an option on the Z4 (documented) |
| IO7 | ADAT IN, OUT | in, out | optical | 2 in, 8 out | the IB-4ADT board; not with the IB-48P (documented) |
| IO8 | MIDI IN A, B | in | 5-pin DIN | MIDI, 32 channels | documented |
| IO9 | MIDI OUT/THRU A, B | out | 5-pin DIN | MIDI out or thru | documented |
| IO10 | SCSI | both | 50-pin high-density | SCSI; the sampler's ID is 6 by default | documented |
| IO11 | USB host (front) | both | USB A | USB 1.1: floppy, hard disk, CD-ROM, removable drives, a keyboard | documented |
| IO12 | USB slave (rear) | both | USB B | USB 1.1 to a computer running ak.Sys; it does not power the unit (inferred: mains powered) | documented |
| IO13 | Removable panel (Z8) | both | panel contacts; a cable of about five feet | the detachable front panel | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), the cable) |
| IO14 | AC inlet | in | IEC | 100–240 V AC, 50/60 Hz | documented |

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

Digital from converter to converter. The CPU board's chips are from the MPC4000 service manual (the board it shares with the Z8); [MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) on the MPC4000 list the MB87L185 for DSP and MIDI; that it is the voice LSI is inferred.

```mermaid
flowchart LR
  in([REC IN]):::ext --> adc["A/D, 24-bit 96 kHz"]:::conv --> eng["voice LSI (MB87L185?, inferred)"]:::dig
  dig([S/PDIF, ADAT in]):::ext --> src["rate converter"]:::dig --> eng
  cpu["CPU: Intel SA-1110, 177 MHz"]:::dig -.-> eng
  fl["4 MB flash, IC7"]:::dig -.-> cpu
  fpga["FPGA: IDE, DMA, MIDI"]:::dig -.-> cpu
  ram["16 to 512 MB, DIMMs"]:::dig --> eng
  eng --> fx["EB4JS effects board"]:::dig --> dac["D/A, 24-bit"]:::conv --> out([stereo and assignable outs]):::ext
  eng --> dac
  ctl([panel, SCSI, USB]):::ext -.-> cpu
  mi([MIDI, IDE]):::ext -.-> fpga
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sampling engine, stock firmware

The voice as the user guide presents it; the chip's own structure is not known.

```mermaid
flowchart LR
  subgraph V["one voice"]
    direction LR
    z["zones of a keygroup"]:::dig --> f["filter: three 2-pole stages with resonance"]:::dig --> a["amplifier"]:::dig
    l["2 LFOs, can follow MIDI clock"]:::dig -.-> f
    e["3 envelopes: amp, filter, aux"]:::dig -.-> f
    e -.-> a
  end
  a --> fx["4 effects processors"]:::dig
  class V box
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
| K1 | Voices | 64; 32 with the system clock at 96 kHz | digital, Akai's engine | documented |
| K2 | Filter | digital multistage: three 2-pole stages with resonance | digital | documented |
| K3 | Envelopes | three, two of them multistage | digital | documented |
| K4 | LFOs | two, several waveforms, can follow MIDI clock | digital | documented |
| K5 | Effects | four multi-effects processors, 24-bit 96 kHz, 40-odd types; standard on the Z8, the EB4JS option on the Z4 | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), the type count) |
| K6 | Rate converters | on the digital inputs and outputs | digital | documented |
| K7 | Converters | 24-bit 96 kHz A/D (64 times oversampled) and D/A | converter | documented |
| K8 | Oscillators | none: sample playback only | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel **SA-1110** StrongARM (a 206 MHz part, IC1), run at 176.9 MHz from a 3.686 MHz crystal; ARMv4 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): the shared CPU board); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8): StrongARM) |
| P2 | Program memory | flash ROM holding the OS (documented: user guide): a Fujitsu **MBM29DL322TE**, 32 Mbit (4 MB, 2M × 16), IC7, the CPU's boot ROM; a ROM card in socket J7 boots instead | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| P3 | Memory | 16 MB, up to 512 MB in 168-pin PC100 or PC133 CL2 DIMMs (256 MB a module); split into wave and CPU memory | documented |
| P4 | Sampling | 16 or 24-bit linear; 44.1, 48 and 96 kHz | documented |
| P5 | Display | backlit graphic LCD, 248 × 60 dots | documented |
| P6 | Polyphony, parts | 64 voices (32 at 96 kHz), 128 parts | documented |
| P7 | Storage | SCSI, USB host, internal 3.5-inch IDE bay; reviewed with a 20 GB disk fitted | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| P8 | Options | EB4JS effects (Z4), IB-4D S/PDIF and word clock (Z4), IB-4ADT ADAT, IB-48P eight outputs | documented |
| P9 | Power | 60 W; without options 24 W (Z8), 19 W (Z4) | documented |
| P10 | Size, weight | 2U rack; Z8 6.4 kg, Z4 6.1 kg | documented |
| P11 | Battery | a lithium battery keeps settings | documented |
| P12 | CPU work RAM | 32 MB: two 128 Mbit SDRAMs (IC5, IC6) at half the CPU clock, on the SA-1110's DRAM bank 0 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| P13 | Wave RAM on the board | 16 MB: two 64 Mbit SDRAMs (IC3, IC4) on the voice chip's bus, clocked at 768 or 384 × the sample rate; at the bottom of wave memory without DIMMs, after them with | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)); inferred (that this is the Z4/Z8's standard 16 MB) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel SA-1110B StrongARM, IC1 | CPU; also the LCD and panel controller on the MPC4000 | — | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)); reported ([MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp): LCD, panel) |
| H2 | Akai voice LSI (custom); perhaps the MB87L185 | voices, with DMA to wave RAM; MAME's notes list it for DSP and MIDI, the service manual puts MIDI in the FPGA | — | reported ([MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp); [Sonicstate](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/) calls it the "Z-96" LSI); documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): a voice LSI with its own DMA and wave SDRAM, no part number); inferred (that the MB87L185 is the voice LSI) |
| H3 | Fujitsu MBM29DL322TE90TN, IC7 | 4 MB flash, boot ROM and OS | static bank 0 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H4 | Xilinx XC95144XL CPLD, IC8 | address decoding, expansion latch, RTC interface | — | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H5 | Xilinx XC2S100 FPGA, IC9 | IDE controller, DMA between the voice LSI and IDE/SCSI, MIDI interface; loaded by the CPU at start-up | — | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H6 | Cypress SL811HST, IC10 | USB host (front USB A) | static bank 5 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H7 | NetChip NET2890 | USB function controller (rear USB B to ak.Sys) | — | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): an interrupt source); reported ([MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp): the part) |
| H8 | FAS236U, IC11 | SCSI controller | static bank 5 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)); reported ([MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp): an NCR 53CF96 equivalent) |
| H9 | 2 × Hitachi HM5264165, IC3, IC4 | wave RAM, 16 MB | voice LSI bus | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H10 | 2 × Hynix HY57V281620, IC5, IC6 | CPU work RAM, 32 MB | DRAM bank 0 | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |
| H11 | Mitsubishi M51957B, IC20 | reset | — | documented ([MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html)) |

Makers are read from the part-number prefixes [inferred]. Akai's launch text, as Sonicstate reports it, calls the engine the "Z-96" LSI with an Intel CPU. The Z4 and Z8 run one
OS, so the Z4 is taken to have the same CPU board [inferred].

## Memory map

The CPU's own map is the SA-1110's, fixed by the chip [documented: [Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf)]; what sits in each bank is from the
CPLD's decoding equations in the [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html). The OS 1.45 image was read: it runs from `0x0` in the boot bank, and row A7 is how it lays out the flash [code]; the bank map itself was not checked against the code.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000000`–`0x07FFFFFF` | static bank 0, the boot bank: the 4 MB flash at 0, or, with a ROM card in J7, the card at 0 and the flash above it (the CPLD swaps them on CPU line A24); 16-bit wide | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf): boot from bank 0; [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): the swap, 16-bit boot ROM) |
| A2 | `0x08000000`–`0x3FFFFFFF` | static banks 1–3 and the two PCMCIA spaces; the board uses PCMCIA I/O strobes for a ROM emulator | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf); [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): the ROM-emulator strobes) |
| A3 | `0x40000000`–`0x4FFFFFFF` | static banks 4 and 5; bank 5 holds the SCSI controller (A24 low) and a USB controller (A24 high); the effects DSP, ADAT FPGA and SMPTE board have their own selects | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf); [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): the CPLD's equations) |
| A4 | `0x80000000`–`0xBFFFFFFF` | the SA-1110's own registers | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf)) |
| A5 | `0xC0000000`–`0xC7FFFFFF` | DRAM bank 0: the 32 MB CPU work RAM | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf); [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html): SDCS0) |
| A6 | `0xE0000000`–`0xE7FFFFFF` | the SA-1110's zeros bank, for cache flushing | documented ([Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf)) |
| A7 | `0x0`–`0x3E0000`, `0x3E0000`–`0x400000` | within the flash at the bottom of bank 0: the OS below `0x3E0000`, where its updater erases and writes; the top 128 KB, never written by the updater, taken to hold the boot block ([L1, L2](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md#L1)) | code; inferred (that the boot block is there) |

The sample memory (16 MB on the board, up to 512 MB with DIMMs) is reached through the voice LSI, not mapped as above
[documented: [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html), wave SDRAM on the voice LSI's bus; inferred: how the CPU reaches it].

## Sources

The Z4/Z8 User Guide's specifications, the review, the [MPC4000 service manual](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html) for the shared CPU board and the [Intel SA-1110 Developer's Manual](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf) for the CPU's map; details in [sources.md](https://wiki.jamtronix.com/z4/sources/index.md).
