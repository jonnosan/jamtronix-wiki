# Korg opsix: hardware

No schematic or service manual was available. Everything here comes from Korg's update files and manuals.

## I/O

All rows: documented (Korg's two manuals), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT L/MONO, R | out | 2 × 1/4" TRS | analogue audio, mono balanced each (impedance-balanced) | stereo pair |
| IO2 | Headphones | out | 1/4" TRS | analogue audio, stereo; balanced or not: not stated | same signal as OUTPUT L/R |
| IO3 | DAMPER | in | 1/4" jack | footswitch (damper pedal) | no half-damper; polarity auto-sensed |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO5 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO6 | USB B | in, out | USB-B | USB MIDI and data (network) | does not power the unit (the documents list other power sources only); no USB audio |
| IO7 | DC 12V | in | DC barrel (12 V) | power | centre positive; 5 W; supplied adaptor |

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

Everything that makes sound is software on the Compute Module; only the output stages are analogue. There is no schematic: the audio converter is not identified.

```mermaid
flowchart LR
  midi(["MIDI, USB"]):::ext -.-> cm["Compute Module 3, BCM2837"]:::dig
  keys(["keys, panel, DAMPER"]):::ext -.-> stm["three STM32F0 controllers"]:::dig -.->|"SPI (panels), UART (keys)"| cm
  emmc["eMMC storage"]:::dig -.-> cm
  cm --> da["D/A, part not identified"]:::conv --> out["output stages"]:::ana --> aout(["OUTPUT L, R, headphones"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The D/A is inferred: the program plays through Linux's ALSA. Which controller is on which bus, and which reads the DAMPER jack, has not been mapped. Whether VOLUME works on the analogue side or in software is not known.

### Logical: inside the BCM2837, stock firmware

The synth program `Operator6`, drawn from the manual's block diagram and pages; its code for the sound itself has not been traced. One voice:

```mermaid
flowchart LR
  ctl(["notes, arpeggiator, sequencer"]):::ext -.-> ops["6 operators, joined by an algorithm"]:::dig
  mod["3 EGs, 3 LFOs, V.Patch"]:::dig -.-> ops & flt
  ops --> flt["filter"]:::dig --> fx1["FX 1"]:::dig --> fx2["FX 2"]:::dig --> fx3["FX 3"]:::dig --> o(["to Master Volume and the D/A"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The three STM32F0 controllers scan the keys and panel and make no sound.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Operators | six, each FM, ring mod, filter, filter FM, wave folder, effect, bypass or mute; each with its own envelope | digital, BCM2837 | documented |
| K2 | Algorithm | how the operators feed each other and which are heard; user algorithms can be drawn | digital, BCM2837 | documented |
| K3 | Filter | one after the operators, several types including Polysix and MS-20 models | digital, BCM2837 | documented |
| K4 | Modulation | EGs, LFOs and virtual patches | digital, BCM2837 | documented |
| K5 | Effects | three in series, 30 types each | digital, BCM2837 | documented |
| K6 | Conversion and output | converter, then balanced outputs and headphones | converter (part not identified), analogue | inferred (the converter); documented (the outputs) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main processor | Raspberry Pi Compute Module 3 (Broadcom BCM2837, 64-bit ARM); Korg's updater lists the opsix as `cm3`, and the recovery tool installs a "BCM2710 Boot" driver | documented; code |
| H2 | Operating system | Linux 4.14 (kernel modules 4.14.112), built with Yocto/poky | code |
| H3 | Synth program | `/Korg/Operator6/Operator6`, C++, AArch64, stripped (19,236,240 bytes in OS 3.1.2). Korg's names: product **Operator6**, framework **Inspiration**, platform **Spark** | code |
| H4 | Storage | eMMC: `mmcblk0p1` boot (`config.txt`), `p2` root file system, `p3` mounted at `/Korg` (sounds, settings, the update staging folder `/Korg/Updater`, also mounted at `/Updater`) | code (start-up script) |
| H5 | Panel controllers | three STM32F0 microcontrollers: a key scanner and two panel boards | code; part family inferred (below) |
| H6 | USB | device port: composite gadget, vendor `0x0944` (KORG Inc.), product `0x0F0A` "opsix", serial number = the CPU's OTP serial; functions USB-MIDI (one in, one out) and a network (NCM by default, RNDIS selectable in GLOBAL → SYS → USB Network). the owner's manual says RNDIS for Windows and NCM for macOS 11.0 or later | code (gadget scripts); documented (the setting and which to choose) |
| H7 | Network | `usb0` asks for an address by DHCP; host-side MAC `00:<4 bytes of the CPU serial>:01`, so stable across boots; Bonjour via avahi | code |
| H8 | Panel switches and LEDs | the program creates 63 switch objects and 56 of a second kind (LEDs, inferred) | code (`0x004ecb80`) |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | BCM2837 (Compute Module 3) | everything: synth engine, UI, USB, storage | — | documented; code |
| C2 | STM32F0, 64 KB flash / 8 KB RAM class | **panel 0**: scans a key matrix, decides the start-up mode (see [boot-and-firmware.md](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md)); uses TIM1/3/15/16/17, DMA | flash `0x08000000`, RAM `0x20000000`–`0x20002000` | code; part family inferred from the peripheral map (GPIO at `0x48000000`, TIM14–17) |
| C3 | STM32F0 class | **panel 1** (same peripheral set as panel 0) | as C2 | code; inferred |
| C4 | STM32F0 class | **key scanner**: USART1, ADC, IWDG, TIM14 | as C2 | code; inferred |

The program reaches the hardware through two UARTs (`/dev/ttyAMA0`, `/dev/ttyS0`), SPI (`/dev/spidev0.*`), GPIO,
`/dev/mem` and ALSA, with a messaging layer named `korgPiBoard::messaging` for the panels [code]. Which controller
sits on which bus: the two panel controllers are on SPI, one chip-select each (`/dev/spidev0.<cs>`, mode 3, 800 kHz, full-duplex transfers), and the key scanner is on a UART [code]. The bytes inside each transfer are not decoded.

## Memory map

The Pi side is ordinary Linux user space; the useful map is of the program and the panel controllers.

| ID | Range or address | Contents | Tag |
|---|---|---|---|
| A1 | `0x004e8b40` | `Operator6` `main`: options `--version`, `--flash-firmware`, `--no-flash-firmware`, `--no-reset-mcus`; arguments MIDI port and API port (default 50000) | code |
| A2 | `0x00758060` | the API server set-up | code |
| A3 | `0x0098a050` | Bonjour registration | code |
| A4 | `0x00807f20` / `0x005ead90` | the two SysEx handlers (main output; factory test page) | code |
| A5 | `0x004f79e0` | page set-up by start-up mode | code |
| A6 | `0x08000000`–`0x0800f347` | panel 0 flash image (62,280 bytes), vector table first | code |
| A7 | `0x0800f314` → `0x20000000`–`0x20000030` | panel 0 initialised data, copied at reset | code |
| A8 | `0x0800acc4` | panel 0 power-on key sets | code |

Program addresses are as Ghidra shows them for the OS 3.1.2 `Operator6` (its default image base); MCU addresses
are runtime addresses.

## Sources

No schematic or service manual. The update file and the two Korg manuals in [sources.md](https://wiki.jamtronix.com/opsix/sources/index.md).
