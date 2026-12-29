# MOTU 828es: hardware

From an initial off-line read of the MOTU AVB 1.3.4+157 firmware (828ES/8PreES). The chips are identified from
kernel and root-filesystem strings and driver class names; the flash and memory map from the embedded U-Boot
environment. No schematic, service manual or teardown was found, and no unit was examined. The audio connectors are
MOTU's published figures, reported.

## I/O

All rows: reported ([MOTU's specifications](https://motu.com/products/proaudio/828es/specs.html)), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO3 | AVB / network | in / out | RJ45 (Gigabit) | AVB/TSN audio networking and web control | the generation's defining port |
| IO4 | Thunderbolt | in / out | Thunderbolt | audio and control to a computer | reported; not covered by the firmware read |
| IO5 | USB | in / out | USB 2.0 | audio and control to a computer | the SoC's MUSB controller; a class-compliant mode of 24 channels each way and a vendor mode (64/32/24 by rate), chosen through the datastore's `host/mode`, reported for the AVB series ([Drumfix/motu-avb-usb](https://github.com/Drumfix/motu-avb-usb)) |
| IO6 | Mic / guitar inputs | in | 2 × XLR / 1/4" combo | mic or instrument | front |
| IO7 | Analogue line inputs | in | 1/4" TRS | line, balanced | rear |
| IO8 | Analogue line outputs | out | 1/4" TRS | line, balanced | rear |
| IO9 | Main outputs | out | 2 × XLR | analogue | |
| IO10 | Phones | out | jack | stereo headphones | front |
| IO11 | S/PDIF coax | in / out | 2 × RCA | S/PDIF digital audio | |
| IO12 | Optical A, B | in / out | 2 optical sets, TOSLINK | ADAT or S/PDIF | |
| IO13 | Word clock | in / out | BNC | word clock | |
| IO14 | Power | in | not stated | not stated | polarity not stated |

MOTU's figure for the 828es is 28 in / 32 out, up to 192 kHz, with Gigabit AVB networking and Wi-Fi/web control
[reported: [KVR](https://www.kvraudio.com/news/38634), [MOTU specs](https://motu.com/products/proaudio/828es/specs.html)].
The connector details were not confirmed against a MOTU user guide for this write-up.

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

The chips are read from the firmware (driver class names, kernel board file, the U-Boot environment). The analogue
stages and the audio wiring are inferred; the Thunderbolt controller is not in this Linux image.

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages: preamps, volume"]:::ana <--> cv["converters: Cirrus CS4265, CS5368, CS5381, CS5346"]:::conv <--> soc["SoC: TI OMAP-L138"]:::dig
  d(["S/PDIF, optical, word clock"]):::ext <--> soc
  ddr["DDR SDRAM"]:::dig <--> soc
  fl["SPI NOR flash, Spansion S25FL256S, 32 MB"]:::dig <--> soc
  soc <-. "soft-JTAG at boot" .-> cpld["Altera MAX CPLD"]:::dig
  soc <--> phy["Ethernet PHY, SMSC LAN87xx"]:::dig <--> net(["AVB / network"]):::ext
  soc <--> usb(["USB"]):::ext
  midi(["MIDI IN, OUT"]):::ext <-.-> soc
  pan(["front panel and LCD"]):::ext <-.-> soc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the OMAP-L138, stock firmware

The OMAP-L138 holds two cores: an ARM926EJ-S running Linux and the control daemon, and an on-chip C674x DSP running
the mixer. The mixer and effects code was not disassembled; its blocks are inferred from MOTU's mixer and the AVB
stream configuration.

```mermaid
flowchart LR
  subgraph soc["OMAP-L138 SoC"]
    direction LR
    arm["ARM926EJ-S: Linux, MOTUAVBController, AVB stack"]:::dig -. "SysLink / Notify IPC" .-> dsp
    dsp["C674x DSP: mixer, EQ, dynamics, reverb"]:::dig
  end
  in(["inputs, AVB streams"]):::ext --> dsp --> out(["outputs, AVB streams"]):::ext
  web(["web app / OSC / host"]):::ext <-.-> arm
  net(["AVB: up to 16 in / 16 out"]):::ext <--> arm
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
| BB1 | Sound source | none: it passes, mixes and networks audio | — | inferred |
| BB2 | Mixer | on the SoC's on-chip C674x DSP, driven by the Linux control daemon over TI SysLink/Notify IPC | digital, DSP (on the SoC) | code (the SysLink symbols); inferred (the mixer blocks) |
| BB3 | Effects | EQ, compressor, reverb (MOTU's set); the DSP code was not read | digital, DSP (on the SoC) | documented (MOTU); inferred |
| BB4 | Control | `MOTUAVBController` on ARM-Linux serves the web app and OSC and drives the mixer and routing | digital, SoC ARM | code |
| BB5 | Networking | AVB/TSN: gPTP, AVDECC and 1722 streams, up to 16 in / 16 out | digital, SoC ARM | code |
| BB6 | Glue logic | a small Altera MAX CPLD, programmed from Linux at boot over soft-JTAG | digital, CPLD | code |
| BB7 | MIDI | DIN MIDI; the read/tunnel path is in the daemon and kernel, not traced | digital, SoC | inferred |
| BB8 | Conversion | Cirrus converters (the driver classes); MOTU's spec also names an ESS Sabre32 DAC | converter | code (Cirrus); documented (ESS, from MOTU) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | SoC | TI DaVinci DA850 / OMAP-L138: an ARM926EJ-S core running Linux plus an on-chip TMS320C674x DSP | code (kernel board file `da850-tamio.c`, `ARM926EJ-S`, SysLink `OMAPL1XX` symbols) |
| H2 | DSP | the SoC's on-chip C674x core; runs the mixer, driven over TI SysLink/Notify IPC | code (SysLink symbols); inferred (the mixer role) |
| H3 | Program and settings flash | Spansion S25FL256S, 32 MB SPI NOR; partitions Boot ≈ 5.7 MB, Linux 8.13 MB, RootFs 8 MB, User_Data the rest | code (U-Boot `mtdparts`) |
| H4 | RAM | DDR SDRAM, about 32–64 MB (part not identified) | inferred (`mem=32M` / `mem=55M` boot args) |
| H5 | Glue logic | Altera MAX CPLD (EPM series; density not read), programmed at boot from Linux | code |
| H6 | Converters | Cirrus CS4265 codec; CS5381, CS5346, CS5368 ADCs | code (driver class names) |
| H7 | Aux codec | TI TLV320AIC3x (role inferred) | code (the string); inferred (role) |
| H8 | Ethernet | DaVinci EMAC in the SoC; SMSC LAN8710/8720 (or LAN8700) PHY (RealTek support also compiled in) | code (PHY driver strings) |
| H9 | OS | embedded Linux 2.6.32 (DaVinci build) with an ext2 RAM-disk root filesystem; serial console `ttyS0,115200n8` | code |
| H10 | MIDI | one IN, one OUT (DIN) | documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | TI DaVinci DA850 / OMAP-L138 (ARM926EJ-S + on-chip C674x DSP) | the whole brain: the ARM runs Linux, the web app, the AVB stack and control; the on-chip C674x DSP runs the mixer | code (kernel paths `arch/arm/mach-davinci/da850-tamio.c`, `drivers/usb/musb/da830.c`, "DaVinci EMAC"; SysLink `OMAPL1XX`/`NotifySetupOmapl1xx`) |
| C2 | Altera MAX CPLD (EPM series; exact density not read) | audio/AVB glue logic; programmed at boot from Linux over soft-JTAG by `ssjt` with `Avb828ES.jbc` / `Avb8PreES.jbc` | code (`:EPM`, the Altera copyright string, `Avb828ES.jbc`, `/opt/ssjt -aPROGRAM`) |
| C3 | Spansion S25FL256S | 32 MB SPI NOR flash: Boot / Linux / RootFs / User_Data | code (U-Boot `mtdparts`) |
| C4 | DDR SDRAM, ~32–64 MB (part not identified) | Linux + DSP memory | inferred (`mem=32M`/`55M`) |
| C5 | Cirrus CS4265, CS5381, CS5346, CS5368 | A/D and D/A | code (driver classes `CAudioPort_CS4265`, `CS5381`, `CS5346`, `CS5368`, plus I2C error strings) |
| C6 | TI TLV320AIC3x | an aux/headphone codec | code (the string `tlv320aic3x`); inferred (role) |
| C7 | SMSC LAN8710/8720 (or LAN8700) | AVB Ethernet PHY (the SoC's EMAC is the MAC) | code (PHY driver strings; a RealTek PHY driver is also compiled in) |

There is no large FPGA and no separate ARM7 / Spartan / C672x as in the mk3 and 828x: the mixing is on the SoC's
on-chip C674x DSP, and the only external programmable logic is the small Altera MAX CPLD [code; inferred].

## Memory map

From the embedded U-Boot environment and the container carve.

| ID | Range / offset | Contents | Tag |
|---|---|---|---|
| M1 | SPI NOR partition 1, 5,963,776 bytes | Boot | code (U-Boot `mtdparts`) |
| M2 | SPI NOR partition 2, 8,519,680 bytes | Linux | code |
| M3 | SPI NOR partition 3, 8,388,608 bytes | RootFs | code |
| M4 | SPI NOR partition 4, the remainder | User_Data | code |
| M5 | RAM `0xC0008000` | kernel load/entry (U-Boot `bootm 0xc0007fc0`) | code |
| M6 | RAM `0xC1180000` | the 16 MB ext2 RAM disk (`initrd=0xC1180000,16M`) | code |
| M7 | RAM `0xC0700000` | TFTP load address for the network update script | code |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828es/sources/index.md).
