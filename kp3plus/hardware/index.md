# KP3+: hardware

## I/O

All rows: documented (KP3+ owner's manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LINE IN | in | 2 × RCA | stereo pair, mono each (balanced/unbalanced not stated) | |
| IO2 | LINE OUT | out | 2 × RCA | stereo pair, mono each (balanced/unbalanced not stated) | |
| IO3 | MIC | in | 1/4" | mono unbalanced | 6.3 mm, with MIC TRIM |
| IO4 | PHONES | out | 1/4" TRS | stereo (balanced/unbalanced not stated) | 6.3 mm |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | USB | in, out | USB-B | USB MIDI and SD card access | does not power the unit (the documents list other power sources only); No USB audio |
| IO8 | SD card slot | in, out | SD | SD card | |
| IO9 | Power | in | DC barrel (9 V) | DC power | centre positive; Supplied AC adapter |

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

Analogue up to the A/D and after the D/A; every effect is digital. No KP3+ schematic was found: the converter, memory and analogue stages are from the block diagram in the older KP3's [KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html), on the report that the two share a main board. Their power inputs differ (12 V on the KP3), so they are not identical.

```mermaid
flowchart LR
  li(["LINE IN"]):::ext --> la["line amps"]:::ana --> sel["INPUT SELECT, INPUT VOLUME"]:::ana --> ad["A/D, AK5381"]:::conv --> dsp["DSP, TMS320VC5501"]:::dig --> da["D/A, AK4384"]:::conv --> lo(["LINE OUT"]):::ext
  mic(["MIC"]):::ext --> ma["mic amp, TRIM"]:::ana --> sel
  da --> hp["phones volume and amp"]:::ana --> ph(["PHONES"]):::ext
  dsp <--> ram["SDRAM"]:::dig
  ctl(["pad, knobs, buttons, MIDI, USB, SD card"]):::ext -.-> cpu["H8S/2215"]:::dig
  cpu -.->|"host port: program, parameters"| dsp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

An effect program is a chain of up to five slots, from the code; [dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md) has the detail. The paths around it are from the manual.

```mermaid
flowchart LR
  in["input, MUTE"]:::dig --> fx["effect program: up to 5 slots"]:::dig --> mix["output mix"]:::dig --> o["D/A"]:::conv
  in -->|"dry, CONNECTION at DIRECT"| mix
  in --> smp["sampler: 4 banks"]:::dig --> mix
  mix -->|"resampling"| smp
  pad["pad X and Y, FX DEPTH, HOLD, BPM"]:::dig -.-> fx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[kpand0ra](https://kpand0ra.jamtronix.com) ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#an-unofficial-firmware-kpand0ra)) lends slot 1 to effects of the owner's. The rest of the sound path is the stock one.

```mermaid
flowchart LR
  card(["SD card: 00.syx"]):::ext --> add["kpand0ra addition"]:::dig
  host(["computer: SysEx"]):::ext <--> add
  add --> store["spare SDRAM: up to 8 effects"]:::dig -->|"when its program is chosen"| slot["effect slot 1"]:::dig
  in["input"]:::dig --> slot --> mix["output mix"]:::dig
  pad["pad X and Y, tempo"]:::dig -.-> slot
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | the inputs, and samples recorded from them or from the output | converter; digital | documented |
| BB2 | Effects | one program at a time, a chain of up to five small ones ([dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md)), played on the pad; SEND outputs the effect only, DIRECT adds the input | digital, DSP | documented; code; reported (the chip) |
| BB3 | Filters, LFOs, envelopes, drive | effect types of their own, and two LFOs that follow the tempo ([dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md#effect-types)) | digital, DSP | code; inferred (names) |
| BB4 | Sampler | four banks, loop or one-shot, with resampling | digital, DSP and SDRAM | documented; inferred (where it runs) |
| BB5 | Control | panel, pad, MIDI, USB and SD card | digital, H8S | code |
| BB6 | Conversion | 24-bit, 48 kHz | converter | reported (KP3 service manual) |
| BB7 | Input and output stages | op-amp input stages, analogue input and phones volumes, output mute | analogue | reported (KP3 service manual) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Control CPU | Renesas H8S/2215 (`HD64F2215`), big-endian, running in advanced (24-bit) mode | code (behaviour); part reported |
| H2 | On-chip flash | 256 KB — the whole of this image | code |
| H3 | On-chip RAM | 16 KB (`0xFFB000`–`0xFFEFC0`, cleared at reset) | code |
| H4 | DSP | TI TMS320VC5501, the audio engine, reached over a host-port window in the H8S address space | reported (part); code (the interface) |
| H5 | Display | an 8×8 grid of pad LEDs, driven from a RAM framebuffer by a scan routine writing external latches | code |
| H6 | Storage | an SD/SDHC card over a FAT filesystem | code |
| H7 | Ports | 5-pin DIN MIDI IN/OUT and a USB-B port carrying the same MIDI, plus SD-card mass storage in USB mode | documented |
| H8 | Against the KP3 | a 9 V supply instead of 12 V with power switched digitally, some LEDs moved, and a jumper that tells the board from the KAOSSILATOR PRO+'s; a patched KP3+ image runs on a KP3 | reported ([PaoloEstorm/KP3toKP3Plus](https://github.com/PaoloEstorm/KP3toKP3Plus)) |

The division of labour: the H8S is the **control** processor (panel, MIDI, SD, USB); the audio runs on the DSP,
whose program the H8S loads over the host port (see [boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md)).

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | `HD64F2215` (H8S/2215) | control CPU; this firmware is its on-chip flash | `0x000000`+ | reported (part); code (behaviour) |
| C2 | TMS320VC5501 | audio DSP | host port at external `0x200000` | reported / inferred |

## Memory map

The H8S in advanced mode divides its 24-bit space into eight 2 MB bus areas. Addresses are read from the code
(the reset/startup routine and the access helpers); the external devices' identities are inferred from how the
code drives them.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x000000`–`0x03FFFF` | on-chip flash, 256 KB (vector table at 0, reset entry `0x210`; a shared default handler at `0x1a8`) | code |
| M2 | a 16-byte window at `0x200000` | **DSP host port** — 16-bit register pairs: control, data (with autoincrement at `0x200002`), address (`0x200004`/`0x200006`), and a read-back/status pair at `0x20000A`/`0x20000E` | code (writes/reads); DSP identity inferred |
| M3 | `0x400000` and `0x600000` | the front-panel LED/button matrix — a data latch and a select strobe, cycled by the scan routine | inferred |
| M4 | `0xC00000`+ | a USB device controller (64-byte FIFOs and control/status registers around `0xC00080`) | inferred |
| M5 | `0xFFB000`–`0xFFEFC0` | on-chip RAM, 16 KB, zeroed at reset | code |
| M6 | `0xFFFDxx`–`0xFFFFxx` | on-chip I/O registers (reached by the `:16`/`:8` absolute modes); the bus controller's wait-control register is at `0xFFFED2` | code |

The **settings memory** is a separate serial chip on Port 3 (`0xFFFF02`: select bit 2, data out bit 3, clock bit 5; data in `0xFFFFB2` bit 4), read by `0x3908` and
written by `0x3844`. The code can also drive a two-wire chip at address `0xA0` instead; a bit at `0xFFDF86` says which. By word address: `0x000` FX RELEASE per program,
`0x096` the program memories (`0x15F` words each), `0xB8E` the global settings, `0xFF8` the pad calibration, `0xFFC` auto power-off. [code]

The SD card is reached through none of the parallel bus areas (there is no absolute access to the unused areas),
so it is most likely on a serial interface — not yet pinned.

## The panel in RAM

What the H8S keeps of its own panel, read from RAM while a unit ran:

| ID | Address | What | Tag |
|---|---|---|---|
| RP1 | `0xFFE22A`, 32 bytes | the pad's 64 lights: 4 bits each (0–7), top row first, left cell in the high half | measured 26 Dec 2026 |
| RP2 | `0xFFE418`, 4 bytes | the display: 7 segments and the dot (bit 7), left digit first | measured 26 Dec 2026 |
| RP3 | `0xFFE41C`, 4 bytes | the button lights, one bit each; a blinking one is also set 4 bytes on, at `0xFFE420` | code; HOLD and PROGRAM MEMORY 4 measured 26 Dec 2026 |
| RP4 | `0xFFDF69`, 3 bytes | the buttons held, 0 = pressed | code |
| RP5 | `0xFFFFCE` | bit 1 HOLD, bit 3 CONNECTION at SEND, bit 4 effect on | measured 26 Dec 2026 |
| RP6 | `0xFFE209`, `0xFFE20A` | pad X and Y, 0–127; `0xFF` when not touched | measured 26 Dec 2026 |
| RP7 | `0xFFE4B6` | tempo times 10 | measured 26 Dec 2026 |
| RP8 | `0xFFE096` | program number, from 0 | measured 26 Dec 2026 |
| RP9 | `0xFFBB80`, 256 bytes | the record of the program in use, unpacked at a program change, a recall and power-on ([dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md#pad-and-knobs)) | code |
| RP10 | `0xFFBDAC` | the memory last recalled: program, then HOLD (`0xFFBDAD`, bit 0), pad X and Y (`0xFFBDAE`, `0xFFBDB0`), FX DEPTH (`0xFFBDB2`). Power-on recalls it (`0x76B2`, `0x76D8`) | code |
| RP11 | `0xFFC095`, bit 0 | the option that runs the program's name over the pad | code |

Each button has a number, and the routine at `0x5B22` acts on it through the table of the current mode (pointer at `0xFFE07A`): 0–7 SHIFT, WRITE,
TAP/RANGE, AUTO BPM, one not named, power, CONNECTION, knob; 8–15 HOLD, PAD MOTION, MUTE, SAMPLING, SAMPLE BANK D, C, B, A; 16–23 PROGRAM MEMORY 1–8.
Calling it with HOLD's number switched HOLD on and off. No MIDI message reaches it. [code; HOLD measured 26 Dec 2026]

**The program's two names.** The display takes its word from a table at `0x267D2`, five bytes a program: four characters, then flags, of which bits 0–3 put a dot after a character. `0xA95C` draws it through the
segment table at `0x26D5F`; a character without a pattern there leaves its digit as it was. The longer name that runs over the pad is the start of the program's record, up to ten characters, drawn by `0x98F4`. [code]

## Sources

No schematic or service manual for the KP3+ was found; the memory map is from the firmware. The H8S/2215 and TMS320VC5501 part names are **reported** (the KP3+ is reported to share the mainboard of the closely related KP3, whose parts these are); the firmware's behaviour is consistent with them.
