# MOTU 828 (2024, USB-C): hardware

From an initial off-line read of the v1.1.8+2458f7dace00 firmware update. The chips are identified from strings in
the firmware, from the ELF section and program headers, and from the SoC register and clock names the code uses; the
section addresses are the TI DRA7xx/AM57xx memory map. No schematic, service manual or teardown was found, and no
unit was examined. The audio connectors are MOTU's published figures, reported; the USB-C host interface and MIDI are
also seen in the firmware.

## I/O

All rows: documented (MOTU's specifications page, D3), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT / Thru | out | 5-pin DIN | MIDI | MOTU lists a Thru function |
| IO3 | USB-C | in / out | USB-C | audio and control to a computer (USB 3, 5 Gbps; USB 2 compatible; class compliant) | the generation's one host port; whether it can power the unit: not stated |
| IO4 | Mic / guitar inputs | in | 2 × XLR / 1/4" combo | mic or instrument | front |
| IO5 | Analogue line inputs | in | 1/4" TRS | line, balanced | rear |
| IO6 | Analogue line outputs | out | 1/4" TRS | line, balanced | rear; up to 10 analogue outputs in all |
| IO7 | Main outputs | out | 2 × XLR | analogue | |
| IO8 | Phones | out | 2 × jack | stereo headphones, two independent | front |
| IO9 | S/PDIF coax | in / out | 2 × RCA | S/PDIF digital audio | |
| IO10 | Optical A, B | in / out | 2 optical sets, TOSLINK | ADAT or S/PDIF | |
| IO11 | Power | in | not stated | not stated | polarity not stated |

MOTU's figure for the 2024 828 is 28 in / 32 out, up to 96 kHz, over a single USB-C connection, with Wi-Fi/web control
[reported: [Sound On Sound](https://www.soundonsound.com/news/motu-redesign-828-interface), [KVR Audio](https://www.kvraudio.com/news/motu-ships-redesigned-828-audio-interface-59768)].
No AVB Ethernet, no Thunderbolt and no word-clock BNC are listed for this generation, and none is seen in the
firmware. The exact connector details were not confirmed against a MOTU user guide for this write-up; see
[the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) for the line in context.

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

The SoC, DSP, GPU and FPGA are read from the firmware (strings, the ELF sections, the SoC register names, the FPGA
bitstream header). The converters are named only by board designator (ADC0/1, DAC0/1); their exact part numbers are
not in the image. The analogue stages and the audio wiring are inferred. The USB-C host connection uses a daughtercard
the firmware calls the "Host Card".

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages: preamps, 48V, pad, volume"]:::ana <--> cv["converters: ADC0, ADC1, DAC0, DAC1 (parts not identified)"]:::conv <--> soc["SoC: TI DRA7xx/AM57xx"]:::dig
  d(["S/PDIF, optical"]):::ext <--> soc
  ddr["DDR3 SDRAM, part not identified"]:::dig <--> soc
  fl["SPI NOR flash, part not identified"]:::dig -.-> soc
  soc <-. "SPI at boot" .-> fpga["FPGA: Lattice iCE40 Ultra iCE5LP4K"]:::dig
  soc <-. "I2C" .-> an
  soc <--> hc["Host Card controller"]:::dig <--> usb(["USB-C"]):::ext
  midi(["MIDI IN, OUT"]):::ext <-.-> soc
  pan(["front panel and colour LCD"]):::ext <-.-> soc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the SoC, stock firmware

The DRA7xx/AM57xx holds several cores. A **Cortex-A15 MPU** runs the bare-metal C++ application (`.text` at the entry
address): boot, the clocks, PMIC and SmartReflex, I2C, the FPGA load, USB, the panel/UI and the SysEx control surface.
An on-chip **C66x DSP** runs the audio mixer and effects (its image is `.dspimage`); a **PowerVR SGX GPU** renders the
colour LCD (`.gpuimage`); a **Cortex-M4 "IPU"** is brought up (its MMU is configured) but its role was not determined.
The mixer and effects code was not disassembled; its blocks are inferred from MOTU's CueMix 5.

```mermaid
flowchart LR
  subgraph soc["TI DRA7xx/AM57xx SoC"]
    direction LR
    mpu["Cortex-A15 MPU: boot, I2C, USB, FPGA load, panel/UI, SysEx"]:::dig
    dsp["C66x DSP: mixer, EQ, dynamics, reverb"]:::dig
    gpu["PowerVR SGX GPU: colour-LCD UI"]:::dig
    ipu["Cortex-M4 IPU (role not determined)"]:::dig
    mpu -. "load + start" .-> dsp
    mpu -. "render" .-> gpu
  end
  in(["inputs, USB streams"]):::ext --> dsp --> out(["outputs, USB streams"]):::ext
  host(["USB-C host, Wi-Fi/web"]):::ext <-.-> mpu
  midiin(["MIDI IN"]):::ext -.-> mpu -.-> midiout(["MIDI OUT"]):::ext
  lcd(["colour LCD + front panel"]):::ext <-.-> gpu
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
| BB1 | Sound source | none: it converts, mixes and networks audio | — | inferred |
| BB2 | Mixer | on the SoC's on-chip C66x DSP (the `.dspimage` the MPU loads and starts); CueMix 5 | digital, DSP (on the SoC) | code (the DSP image and load); inferred (the mixer blocks) |
| BB3 | Effects | 4-band EQ, compressor, reverb (MOTU's CueMix 5 set); the DSP code was not read | digital, DSP (on the SoC) | documented (MOTU); inferred |
| BB4 | Control | the Cortex-A15 application: the panel/UI, USB, and a host SysEx property get/set surface | digital, SoC MPU | code |
| BB5 | Audio transport | USB-C only (CDC + HID + WinUSB); no AVB, no Thunderbolt | digital, SoC + Host Card | code |
| BB6 | UI render | the PowerVR SGX GPU drives the colour LCD (brightness, contrast, saturation) | digital, SoC GPU | code (the GPU image and the menu); inferred (the render role) |
| BB7 | Glue logic | a Lattice iCE40 Ultra FPGA, SPI-programmed by the MPU at boot: audio clock/reset/routing | digital, FPGA | code |
| BB8 | MIDI | DIN MIDI; the path is in the MPU application, not traced | digital, SoC | inferred |
| BB9 | Conversion | an analogue board with ADC0/1 and DAC0/1 (parts not identified); the MPU reports "No analog board detected" when absent | converter | code (the designators); inferred (the stages) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | SoC | TI Sitara DRA7xx / AM57xx: a dual **Cortex-A15** MPU, an on-chip **C66x** DSP, a **PowerVR SGX** GPU and a **Cortex-M4** "IPU"; exact part and speed grade not read | code (DRA7 register/clock strings; the ELF section map; ARMv7-A "7VE" attributes) |
| H2 | Application code | a **bare-metal C++** program (no Linux), entry `0x84000000`, built with Arm GNU Toolchain 13.2.rel1 and newlib | code (ELF headers, `.comment`, libstdc++ symbols) |
| H3 | DSP | the SoC's on-chip C66x core; runs the mixer, loaded and started by the MPU | code (`.dspimage`; "DSP Loaded", "INFO: DSP Sample Rate") |
| H4 | GPU | the SoC's PowerVR SGX core; renders the colour LCD | code (the GPU image sections); inferred (the role) |
| H5 | Glue logic | Lattice iCE40 Ultra `iCE5LP4K-SWG36` FPGA, SPI-programmed at boot | code (the bitstream header, "Programming FPGA") |
| H6 | Converters | an analogue board carrying ADC0, ADC1, DAC0 and DAC1; exact parts not in the image | code (board designators only) |
| H7 | Program / boot flash | SPI NOR, holding this image and the FPGA bitstream; exact part not read | inferred |
| H8 | RAM | DDR3 SDRAM at `0x80000000`; part and size not read | inferred |
| H9 | Host connection | USB-C (USB 3, 5 Gbps; USB 2 compatible; class compliant), via a "Host Card" daughtercard; a CDC + HID + WinUSB device | code |
| H10 | Network | the SoC has an Ethernet MAC + MDIO PHY, but no AVB/gPTP/AVDECC/1722 stack is present | code |
| H11 | MIDI | one IN, one OUT (DIN), with a Thru function | documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | TI Sitara DRA7xx / AM57xx SoC (dual Cortex-A15 + C66x DSP + PowerVR SGX GPU + Cortex-M4 IPU) | the whole brain | code (literal DRA7 register/clock strings — `RM_DSP1_RSTCTRL`, `CM_DSP1_DSP1_CLKCTRL`, `CTRL_CORE_CONTROL_DSP1_RST_VECT`, SmartReflex/ABB, `IODelayRecalibration`; the section map, OCMC `0x40300000`, L4_WKUP `0x4AE00000`, IPU1 MMU `0x58880800`; ARMv7-A "7VE" attributes = Cortex-A15); exact part/grade not read |
| C2 | on-chip C66x DSP (DSP1) | audio mixer / DSP engine | code (`.dspimage` at `0x84034368`; "Enable DSP Clock", "DSP Loaded", "DSP: %s") |
| C3 | on-chip PowerVR SGX GPU | colour-LCD UI rendering | code (`.gpuimage` / `.gpu_data` / `.gpu_shared`); inferred (the role, from the colour-LCD brightness/contrast/saturation menu) |
| C4 | Lattice iCE40 Ultra `iCE5LP4K-SWG36` (36-ball WLCSP) | audio clock/reset/routing glue, SPI-programmed at boot | code (bitstream header ASCII `Lattice / iCEcube2 2020.12.27943 / Part: iCE5LP4K-SWG36 / Date: Nov 8 2023`; iCE40 sync word `0x7EAA997E`; "Programming FPGA", "FPGA CDONE…") |
| C5 | analogue board: ADC0, ADC1, DAC0 (A/B), DAC1 (A/B) | A/D and D/A conversion | code (designators only: "ADC 0 (IC790)", "ADC 1 (IC700)", "DAC 0 (IC800A)", "DAC 1 (IC800B)", "No analog board detected"); **exact converter part numbers not in the image** — no Cirrus/AKM/ESS strings, unlike the 828es |
| C6 | I2C expanders / mux / PMIC | board control | code ("I2C Mux (IC4)", "Power I2C Expander (IC3)", "Jack Detect I2C Expander (IC5)", "pmic gpio") |
| C7 | SPI NOR flash | holds this image and the FPGA bitstream | inferred ("Invalid SPI Channel", the FPGA over SPI); exact part not read |
| C8 | DDR3 SDRAM at `0x80000000` | MPU / DSP / GPU memory | inferred (the DDR base and the 4.7 MB GPU image placed there) |
| C9 | "Host Card" / "USB3 Option Card" controller | the USB-C host-connection daughtercard | code ("Host Card Controller", "USB3 Option Card", "No Host Card Present") |
| C10 | Ethernet MAC + MDIO PHY (on-SoC MAC) | present but with no AVB stack; likely service/bring-up or unused on this USB model | code ("GMAC DPLL", "mdio read/write phy:…"); no AVB strings anywhere |

There is no Spartan FPGA and no separate ARM7 as in the mk3/828x, and no Altera CPLD and no embedded Linux as in the
828es: the mixing is on the SoC's on-chip C66x DSP, the UI is rendered by the SoC's GPU, and the only external
programmable logic is the Lattice iCE40 Ultra FPGA [code].

## Memory map

From the ELF section and program headers of the carved payload. The addresses `0x40300000` (OCMC on-chip SRAM),
`0x4AE00000` (L4_WKUP interconnect), `0x58880800`/`0x58882000` (IPU1 MMU) and `0x80000000` (DDR) are the TI
DRA7xx/AM57xx map; the carved sections confirm each.

| ID | Section | VADDR | Size | Contents | Tag |
|---|---|---|---|---|---|
| M1 | `.boot` | `0x40300000` | `0x5B0` | boot stub in OCMC_RAM1 (on-chip SRAM) | code |
| M2 | `.constdata` | `0x40304000` | `0xDD59` | const / rodata (the readable strings) | code |
| M3 | `.data` | `0x40311D60` | `0x13980` | data and a `0x4000xxxx` pointer/vector table | code |
| M4 | `.bss` | `0x40325700` | `0x13660` | zero-init | code |
| M5 | `.gpu_shared` | `0x40339000` | `0x200` | GPU shared memory | code |
| M6 | `.ram_nocache` | `0x40375000` | `0x900` | non-cached RAM | code |
| M7 | `.stack` | `0x40376000` | `0xA000` | stack | code |
| M8 | `.l4_wkup` | `0x4AE00000` | `0x200000` | L4_WKUP interconnect window (SoC fingerprint) | code |
| M9 | `.ipu1_unicache_mmu` | `0x58880800` | `0x800` | IPU1 (Cortex-M4) unicache MMU | code |
| M10 | `.ipu1_mmu` | `0x58882000` | `0x1000` | IPU1 MMU | code |
| M11 | `.gpuimage` | `0x80000000` | `0x48524C` (4.74 MB) | PowerVR SGX GPU microcode + UI/display assets (in DDR) | code (placement); inferred (the role) |
| M12 | `.gpu_data` | `0x83F00000` | `0x1E340` | GPU data | code |
| M13 | `.text` | `0x84000000` | `0x34368` (213 KB) | the main Cortex-A15 application code (entry) | code |
| M14 | `.dspimage` | `0x84034368` | `0x20000` (128 KB) | the C66x DSP image, loaded to DSP1 | code |
| M15 | `.fpgaimage` | `0x84054368` | `0x116AA` (71 KB) | the Lattice iCE40 Ultra bitstream | code |

The MPU, DSP, GPU and FPGA images all ship in the one ELF; the Cortex-A15 application programs the FPGA, loads and
starts the DSP, and brings up the GPU at boot [code]. The SoC uses TI's McASP multichannel audio serial port between
the converters and the digital side [code: "Digital McASP", "McASP Reset Timeout"].

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828-2024/sources/index.md).
