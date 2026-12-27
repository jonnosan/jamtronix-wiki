# The MOTU mk3 audio interfaces: firmware compared

MOTU's mk3 audio interfaces share one design: an ARM microcontroller runs the panel and loads a Xilinx FPGA, and in most
models a TI DSP, from a serial flash. This page compares what MOTU's firmware update files hold for six of them. For the
828mk3 and Hybrid set against the rest of the 828 line over time, see
[the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md).

| ID | Unit | Firmware read | Host connection | Mic inputs | MIDI DIN |
|---|---|---|---|---|---|
| M1 | [828mk3 Hybrid](https://wiki.jamtronix.com/motu-828mk3/index.md) | 1.01 | FireWire or USB 2.0 | 2 | IN and OUT |
| M2 | [828mk3 (FireWire)](https://wiki.jamtronix.com/motu-828mk3/index.md) | 1.06 | FireWire | 2 | IN and OUT |
| M3 | 896mk3 Hybrid | 1.02 | FireWire or USB 2.0 | 8 | **none** |
| M4 | Traveler-mk3 | 1.02 | FireWire | 4 | IN and OUT |
| M5 | UltraLite-mk3 Hybrid | 1.07 | FireWire or USB 2.0 | 2 | IN and OUT |
| M6 | Audio Express | 1.04 | FireWire or USB 2.0 | 2 | IN and OUT |

The update files were split and checked, and each ARM program decompiled. The DSP programs were unpacked but not
disassembled, and no FPGA design was decoded. Nothing was tried on a unit, and no updater was run. Tags: **documented**
(MOTU's manuals and pages), **code** (read from the update files), **reported**, **inferred**; see the
[top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## What is in each update file

All six files have the same container: a header with a size, a byte sum of all that follows and a version word, then
one section each for the ARM program, one or two FPGA bitstreams, and the DSP program. Every checksum verifies, and no
signature was seen. Whether the boot loader, which is in none of the files, checks more is not known. [code]

| ID | Unit | File, bytes | ARM program in use | FPGA (from the bitstream's ID) | Bitstreams, bytes each | DSP program, unpacked |
|---|---|---|---|---|---|---|
| U1 | 828mk3 Hybrid | 998,296 | to about `0x39650` | Spartan-3E XC3S500E | 2 × 283,776 (FireWire, USB) | 228,868 bytes |
| U2 | 828mk3 | 693,612 | to about `0x32FA0` | XC3S500E | 1 × 283,776 | 204,976 bytes |
| U3 | 896mk3 Hybrid | 1,116,568 | to about `0x3A060` | Spartan-3A XC3S700A | 2 × 341,618 | 231,492 bytes |
| U4 | Traveler-mk3 | 713,148 | to about `0x3A470` | XC3S500E | 1 × 283,776 | 227,872 bytes |
| U5 | UltraLite-mk3 Hybrid | 988,264 | to about `0x38A00` | XC3S500E | 2 × 283,776 | 216,920 bytes |
| U6 | Audio Express | 717,900 | to about `0x1D200` | Spartan-3A XC3S400A | 2 × 235,858 | **no DSP section** |

In every file the ARM program is a 240 KB image linked at `0x4000`, with RAM at `0x200000`; the rest of it is unused
padding. [code] A 16 KB boot loader below it, as in an AT91SAM7S256, is the 828mk3's arrangement
([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)); for the others it is [inferred].

## Inputs and outputs

Channel totals are MOTU's, at 44.1 or 48 kHz. [documented]

| ID | Unit | Analogue in | Analogue out | Digital | Clock | Total in / out | Source |
|---|---|---|---|---|---|---|---|
| IO1 | 828mk3 and Hybrid | 2 mic/guitar, 8 line | 8 line, 2 main XLR, phones, 2 mic sends | S/PDIF coax, 2 optical banks | word clock | see the device page | [hardware](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#io) |
| IO2 | 896mk3 Hybrid | 8 mic/line combo | 8 XLR, 2 main XLR, phones | AES/EBU, S/PDIF coax, 2 optical banks | word clock | 28 / 32 | [MOTU, I/O](https://motu.com/products/motuaudio/896mk3/i-o.html), [guide](https://cdn-data.motu.com/manuals/firewire-usb-audio/896mk3_User_Guide_Win.pdf) |
| IO3 | Traveler-mk3 | 4 mic/guitar, 4 line | 8 line, phones | AES/EBU, S/PDIF coax, 2 optical banks | word clock | 28 / 30 | [guide](https://cdn-data.motu.com/manuals/firewire-usb-audio/Traveler-mk3_User_Guide_Win.pdf) |
| IO4 | UltraLite-mk3 Hybrid | 2 mic/guitar, 6 line | 8 line, 2 main, phones | S/PDIF coax | none listed | 10 / 14 | [MOTU, I/O](https://motu.com/products/motuaudio/ultralite-mk3/i-o.html), [guide](https://cdn-data.motu.com/manuals/firewire-usb-audio/UltraLite-mk3_Hybrid_Win.pdf) |
| IO5 | Audio Express | 2 mic/guitar, 2 line | 4 line, phones | S/PDIF coax | none listed | 6 / 6 | [guide](https://cdn-data.motu.com/manuals/firewire-usb-audio/Audio_Express_User_Guide_Win.pdf) |

The 896mk3 guide cited is the FireWire model's. The Audio Express also has a foot switch input. [documented]

## Shared and different

| ID | Point | What was found | Tag |
|---|---|---|---|
| D1 | Control of the FPGA | all six ARM programs write and read a file of 8-bit registers at 16-bit addresses | code |
| D2 | DSP loading | the five with a DSP unpack it from the same Huffman format to a TI boot image, run from external RAM | code |
| D3 | DSP programs | five different builds; no two files are the same | code |
| D4 | Mixes | the five with a DSP name eight, MIX 1 to MIX 8; the Audio Express's guide gives four mix busses | code; documented |
| D5 | Audio Express mixer | with no DSP program, its mixing is presumably done in the FPGA | inferred |
| D6 | Two FPGA designs | the Hybrid models and the Audio Express carry two, one for each host connection | code; inferred (which is which, beyond the 828mk3) |
| D7 | Analogue control parts named in the program | PGA2500 mic gain: 828mk3 (both) and 896mk3. CS3308 volume: 828mk3 (both), UltraLite-mk3, Audio Express | code (names only) |

### How much ARM code is shared

Share of each program's words that lie in a run of 12 or more that the other program also has, with branch targets and
addresses blanked. Read across a row. It includes common library code, and it undercounts where the compiler rearranged
the same source.

| ID | Unit | 828 Hybrid | 828 FW | 896 | Traveler | UltraLite | Express |
|---|---|---|---|---|---|---|---|
| S1 | 828mk3 Hybrid | | 60 % | 77 % | 63 % | 67 % | 24 % |
| S2 | 828mk3 | 69 % | | 65 % | 70 % | 67 % | 26 % |
| S3 | 896mk3 Hybrid | 77 % | 56 % | | 65 % | 65 % | 24 % |
| S4 | Traveler-mk3 | 62 % | 61 % | 65 % | | 61 % | 24 % |
| S5 | UltraLite-mk3 Hybrid | 68 % | 59 % | 66 % | 63 % | | 30 % |
| S6 | Audio Express | 50 % | 47 % | 49 % | 50 % | 59 % | |

## MIDI

| ID | Unit | Sends MIDI from the control processor | Reads received MIDI | "All Notes Off" | Tag |
|---|---|---|---|---|---|
| C1 | 828mk3 Hybrid | yes | no | yes | code |
| C2 | 828mk3 | yes | no | yes | code |
| C3 | 896mk3 Hybrid | no MIDI ports | no | no | documented; code |
| C4 | Traveler-mk3 | yes | no | yes | code |
| C5 | UltraLite-mk3 Hybrid | yes | no | yes | code |
| C6 | Audio Express | yes | no | not found | code |

- In the five models with MIDI, the program writes a byte to one FPGA register (`0x74`) to send it, and reads back only
  IN and OUT activity flags (`0x75`) and transmitter status (`0x76`). No program reads `0x74`. [code]
- So none of these control programs takes control over MIDI IN: there is no handling of control changes, program changes
  or SysEx. The DIN bytes pass through the FPGA, to the computer or to MIDI OUT. [code; inferred (the path)]
- The DSP programs and FPGA designs have not been read, so this is not a statement about them. A DIN byte would have to
  pass through the FPGA to reach the DSP, and nothing read here shows that it does. [inferred]
- The 896mk3, with no MIDI ports, has no send or activity code at `0x74` and `0x75`, which supports what those two
  registers are. [code]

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

### Physical: the family

The control links are read from the firmware. The audio wiring, analogue stages and converters are inferred. Not every
model has every box.

```mermaid
flowchart LR
  a(["analogue sockets"]):::ext <--> an["preamps, trim, volume"]:::ana <--> cv["converters"]:::conv <--> fpga["Spartan-3E or 3A FPGA"]:::dig
  d(["digital and clock sockets"]):::ext <--> fpga
  fpga <--> dsp["TI DSP, not in Audio Express"]:::dig
  fpga <--> host["FireWire and USB interface chips"]:::dig <--> pc(["computer"]):::ext
  midi(["MIDI, not on 896mk3"]):::ext <-.-> fpga
  cpu["ARM microcontroller"]:::dig -. "SPI registers" .-> fpga
  cpu -. "boot and settings" .-> dsp
  fl["serial flash"]:::dig -.-> cpu
  pan(["front panel and LCD"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: stock firmware

The order of blocks inside the DSP and FPGA is inferred from manuals and panel menus.

```mermaid
flowchart LR
  in["inputs"]:::dig --> mix["mixes: 8 in DSP models, 4 in Audio Express"]:::dig --> route["output assignment"]:::dig --> out["outputs"]:::dig
  fx["EQ, dynamics, reverb (DSP models)"]:::dig <--> mix
  in --> toPC(["to computer"]):::ext
  pc(["computer playback"]):::ext --> route
  cpu["ARM: panel and settings"]:::dig -.-> mix
  cpu -.-> route
  midiin(["MIDI IN"]):::ext -. "through the FPGA" .-> midiout(["MIDI OUT or computer"]):::ext
  cpu -. "send only" .-> midiout
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The effects blocks are documented for the 828mk3 (see its [hardware page](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md)); for the other DSP
models they are [inferred].

### Logical: modified firmware

None known.

## Not covered

The 4pre (reported to have no MIDI ports) and Track16 firmware was not read. No mk3 FireWire-only 896mk3 or
UltraLite-mk3 update was found in MOTU's downloads.

The **828x** has since been read off line: it is the Thunderbolt generation on this same ARM7 (AT91SAM7S256) + TI
C6722 platform, with the FPGA moved to a Spartan-6 and its DSP program byte-identical to the 828mk3 Hybrid's —
see [motu-828x](https://wiki.jamtronix.com/motu-828x/index.md). The later **828es** is a different design again (an embedded-Linux TI
OMAP-L138 SoC, not this bare-metal platform) — see [motu-828es](https://wiki.jamtronix.com/motu-828es/index.md). The **2024 USB-C 828** is a
third architecture again (a TI DRA7/AM57xx Sitara SoC running bare-metal C++, with a Lattice iCE40 FPGA and no AVB) —
see [motu-828-2024](https://wiki.jamtronix.com/motu-828-2024/index.md). All are set in the whole
828 line in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md).

## Sources

MOTU's downloads, read off line. No image is in this repository.

| ID | File | Bytes | SHA-256 | Download |
|---|---|---|---|---|
| F1 | `828mk3Hybrid.bin` | 998,296 | `7242cf6230b11bfb0f81342268b002fe000dffd540949f9d952c19236cfc865d` | [download](https://motu.com/en-us/download-center/download/120) |
| F2 | `828mk3.bin` | 693,612 | `89b55a3409211180112454a0da4aa1ce1185be7d6ef93bd369bdc7a67456d4e8` | [download](https://motu.com/en-us/download-center/download/149) |
| F3 | `896mk3hybrid.bin` | 1,116,568 | `be05b232fdb4656ee52912c767884a54df695fd3a16128101360dfa9070c2c9a` | [download](https://motu.com/en-us/download-center/download/160) |
| F4 | `FullImage_Travelermk3.bin` | 713,148 | `f27a264a3e366bb93821db086c97a64b82539ff183dce610f260cff7624ff7d0` | [download](https://motu.com/en-us/download-center/download/280) |
| F5 | `ultralitemk3hybrid.bin` | 988,264 | `2cc9dee19964d456a5e9a2fb4b343daaaf92f8d279c83141e60ed8ea97a50163` | [download](https://motu.com/en-us/download-center/download/175) |
| F6 | `audioexpress.bin` | 717,900 | `ab137b972430b3a4503c24e18527dfa4b38469e9246da520ca55d0b64e4cb385` | [download](https://motu.com/en-us/download-center/download/206) |

Manuals and MOTU pages are linked where used. The 828mk3's chips and connectors: [motu-828mk3/sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md).
