# BOSS VF-1: hardware

No schematic, service manual or board photograph was available. The specifications below are BOSS's; the rest follows
from them, from owners' reports and from a reading of the 1.13 update's program code.

## I/O

All rows: documented (BOSS's specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | GUITAR (front) | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ, -20 dBm; has priority over INPUT L |
| IO2 | INPUT L (MONO), R | in | 2 × 1/4" | mono (balanced/unbalanced not stated) each | 20 kΩ, -20 or +4 dBm |
| IO3 | OUTPUT L (MONO), R | out | 2 × 1/4" | mono (balanced/unbalanced not stated) each | 1 kΩ, -20 or +4 dBm |
| IO4 | DIGITAL OUTPUT | out | coaxial (connector type not stated) | digital stereo (S/PDIF) | 44.1 kHz |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | EXP PEDAL/CTL 1,2 | in | 1/4" | expression pedal or footswitch | |
| IO8 | AC adaptor | in | not stated | 14 V AC power | BOSS BRC adaptor |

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

The sound path is analogue at both ends and digital in the DSP. The control side is read from the program code; the
sound side comes from BOSS's description and is inferred, as no schematic or board was seen.

```mermaid
flowchart LR
  in(["GUITAR, INPUT L and R"]):::ext --> pre["input stage"]:::ana --> ad["A/D, 24-bit"]:::conv --> dsp["ESP effects DSP"]:::dig --> da["D/A, 24-bit"]:::conv --> post["output stage"]:::ana --> out(["OUTPUT L and R"]):::ext
  dsp --> dout(["DIGITAL OUTPUT"]):::ext
  dsp --- dram["delay DRAM"]:::dig
  cpu["H8/300H CPU, 20 MHz"]:::dig -.-> dsp
  mem["flash 1 MB, SRAM, EEPROM"]:::dig -.- cpu
  ui(["keys, LCD, pedals, MIDI"]):::ext -.- cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the ESP, stock firmware

The CPU loads the DSP's two program banks; the DSP programs themselves have not been disassembled. A patch is one
algorithm, a chain of blocks; this is GUITAR MULTI 1 in the order the [MIDI address map](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) lists it.
Some blocks can be moved.

```mermaid
flowchart LR
  in["input"]:::dig --> a["compressor, wah"]:::dig --> b["preamp (COSM), EQ"]:::dig --> c["noise suppressor"]:::dig --> d["modulation"]:::dig --> e["delay, chorus, reverb"]:::dig --> m["master level"]:::dig --> o["D/A, digital out"]:::conv
  cpu["CPU: programs, settings, assigns"]:::dig -.-> a & d & e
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
| BB1 | Sound source | none: it processes its inputs | — | documented |
| BB2 | Algorithms | one a patch, 37 since Speaker Modeling was added; each a chain of switchable blocks | digital, ESP | documented |
| BB3 | Amp and speaker modelling | COSM preamp and speaker simulator blocks | digital, ESP | documented; inferred (the chip) |
| BB4 | Filters, delay, reverb, modulation | blocks of the algorithm; delay memory is DRAM on the DSP | digital, ESP and DRAM | documented; inferred (the DRAM's wiring, from the self-test) |
| BB5 | DSP programs | two banks of 768 32-bit words, built in SRAM by the CPU and copied to the DSP by DMA | digital, CPU and ESP | code |
| BB6 | Control | panel, expression pedal, footswitches and MIDI through four assigns | digital, H8/300H CPU | documented (the assigns); code (the CPU) |
| BB7 | Conversion | 24-bit A/D and D/A at 44.1 kHz; S/PDIF output only | converter; digital | documented |
| BB8 | Input and output stages | level switch for input and output; muted for a few seconds at power-on | analogue | documented; inferred (the circuit) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Type | 24-bit multiple effects processor with COSM modelling; half-rack (a rack adaptor was an option); made in Japan | documented |
| H2 | Processing | Roland's ESP effects DSP (a high-speed custom DSP in BOSS's words; no part number given anywhere). BOSS's marketing gives 30-bit internal processing | documented; code (its test is named "ESP Check"); inferred (the chip) |
| H3 | Program | system software in 8 Mbit (1 MiB) 16-bit flash, rewritable over MIDI (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)); an update carries 15 pieces of 64 KiB | documented (MIDI update); code |
| H4 | A/D | 24-bit, 64 times oversampling, delta-sigma | documented |
| H5 | D/A | 24-bit, 128 times oversampling, delta-sigma | documented |
| H6 | Sample rate | 44.1 kHz | documented |
| H7 | Memory | 404 patches since 1.10: 202 user (UA, UB) and 202 preset (PA, PB), 101 a bank; 400 (100 a bank) in 1.00 | documented |
| H8 | Algorithms | 36 in 1.00; Speaker Modeling added as the 37th | documented |
| H9 | Inputs | front GUITAR (Hi-Z), 1 MΩ, −20 dBm; rear INPUT L (MONO) and R, 20 kΩ, −20 or +4 dBm. A plug in the front jack cuts off the rear L input; R stays live | documented; reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |
| H10 | Outputs | OUTPUT L (MONO) and R, 1 kΩ, −20 or +4 dBm; one rear LEVEL switch sets the input and output level together | documented |
| H11 | Digital output | coaxial (RCA), S/PDIF to EIAJ CP-1201, 75 Ω; output only, no digital input | documented |
| H12 | Dynamic range | 97 dB or more (IHF-A) | documented |
| H13 | Display | backlit graphic LCD with a level meter; no LEDs | documented |
| H14 | Controls | six buttons, one push-turn encoder (NUMBER/VALUE with EFFECTS/ENTER), and a concentric input-level knob whose push is the power switch (see [menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md)) | documented |
| H15 | MIDI | IN and OUT (no THRU) | documented |
| H16 | Pedal jacks | EXP PEDAL/CTL 1,2: an expression pedal, or one or two footswitches (two with a split cable) | documented |
| H17 | Power | 14 V AC adaptor (BRC-120 / 230 / 240), 800 mA; the same adaptor as the GT-6 and GR-33. After switch-on a protection circuit keeps the output muted for a few seconds | documented; reported ([owners' group thread 977](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/977/)) |
| H18 | Size, weight | 218 × 248 × 44 mm (W × D × H), 1.4 kg | documented |
| H19 | Backup battery | inside, keeping the SRAM; its type is quoted from a BOSS FAQ as CR3232, probably a slip for CR2032 | reported ([owners' group thread 1013](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1013/)); inferred |
| H20 | Construction | one large board with the jacks mounted on it | reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |

## Chips

No part number appears in any BOSS document or owners' post, and no board or schematic was seen. These come from the
program code.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | ESP (Roland effects DSP); part number not known | all sound processing | `0x400000`–`0x402FFF` | code (its test is named "ESP Check"); inferred (that it is this chip) |
| C2 | Hitachi/Renesas H8/300H-family CPU in advanced (24-bit) mode, without on-chip ROM, H8/306x-style peripherals; part number not known. The reachable code uses no H8S-only instruction | control, MIDI, loads the DSP | — | code; inferred (no on-chip ROM, from the reset vector into external flash) |
| C3 | 8 Mbit 16-bit flash: Fujitsu MBM29F800BA or a Sharp equivalent (ID `B0`/`0050`); a bottom boot-sector part (16, 8, 8 and 32 KB sectors, then 64 KB ones), erased and programmed in place by the update (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader)) | program and DSP data | `0x000000`–`0x0FFFFF`, and again at `0x100000`–`0x1FFFFF` | code (the IDs accepted, the sector layout) |
| C4 | SRAM, probably 128 KB | working memory and patches | `0x200000` up | code; inferred (size, battery backing) |
| C5 | serial EEPROM, 64 × 16 bit (93C46 type) | small non-volatile settings | port pins | code; inferred (type) |
| C6 | DRAM, size not known | delay memory | on the DSP | inferred (from the self-test) |

## Memory map

CPU addresses, from the 1.13 program code. SysEx addresses are a separate space: the user-data map is in
[midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) and the update window in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x000000`–`0x00FFFF` | vectors, loader and flash routine (the update's last file) | code |
| M2 | `0x010000`–`0x0EFFFF` | application and data (update files 1–14) | code |
| M3 | `0x0F0000`–`0x0FFFFF` | not sent by the update | code |
| M4 | `0x100000`–`0x1FFFFF` | the flash again: the flash driver, run from SRAM, erases and programs block n at `0x100000` + n × 64 KiB, and reads the chip's ID at `0x100002`; the Hard Check sums `0x100000`–`0x1EFFFF` | code; inferred (one chip seen at two ranges) |
| M5 | `0x200000` up | SRAM: work memory, a copy of the screen (read by the screen reply, [midi-undocumented.md](https://wiki.jamtronix.com/vf-1/midi-undocumented/index.md#U6)), the two DSP program images, and the flash driver while an update runs (`0x20E700`) | code |
| M6 | `0x400000`–`0x401FFF` | DSP program banks | code |
| M7 | `0x402000` up | DSP registers | code |
| M8 | `0xFEE000` up, `0xFFF720`–`0xFFFFFF` | on-chip registers and RAM | code |

Owners' reports bear on the hardware: Roland service treated a failed update (a flash checksum error that no longer
let the unit start its update mode) as a main-board replacement [reported ([owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/))].

## Sources

The owner's manual's specifications and the Speaker Modeling leaflet; BOSS's product page; owners' reports; the 1.13
update's program code. Details in
[sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md).
