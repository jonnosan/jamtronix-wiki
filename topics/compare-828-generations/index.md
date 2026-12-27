# The MOTU 828 across its generations

MOTU's 828 has been a 1U rackmount audio interface since 2001, and the name has stayed on the front panel through
seven redesigns. What changed each time was the computer connection — FireWire, then FireWire-or-USB, then Thunderbolt,
then Ethernet audio networking, then USB-C — and, alongside it, how much mixing and effects the box does on its own.
This page sets the generations side by side. It is about the 828 line over time; the
[mk3-family firmware comparison](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md) instead compares the mk3-generation 828 with its mk3 siblings
(896mk3, Traveler-mk3, UltraLite-mk3, Audio Express).

**Five of these generations have now had their firmware read off line**: the two mk3-generation units (828mk3 and
828mk3 Hybrid; see [motu-828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md)), the [828x](https://wiki.jamtronix.com/motu-828x/index.md), the
[828es](https://wiki.jamtronix.com/motu-828es/index.md) and the [2024 USB-C 828](https://wiki.jamtronix.com/motu-828-2024/index.md). For the original 828 and the
828mkII, the facts come from MOTU's own pages and press releases and from independent reviews, read on the web;
neither was opened, and **no unit of any generation was opened or probed for this page.** Tags: **documented** (a maker's page or document),
**reported** (a review or news item), **code** (read from firmware, in our own work), **inferred**. See the
[top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## The generations at a glance

| ID | Generation | Introduced | Host connection | Analog I/O | Digital I/O | Onboard mixer | Effects | MIDI | Notes |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 828 (original) | 2001 | FireWire (IEEE 1394) | 8 line out, 6 line in + 2 combo mic/line in (48 V) | 1 optical bank (ADAT 8-ch or TOSLink), S/PDIF (RCA) | CueMix Plus (hardware through-monitoring, no mixer) | none on the hardware | **none** | first FireWire audio interface; 24-bit to 48 kHz; no word clock BNC |
| G2 | 828mkII | 2003 | FireWire; later also a USB 2.0 edition | 10 line out, 8 line in (2 front combo mic/line/inst, 48 V) | 1 optical bank (ADAT 8-ch / TOSLink), S/PDIF (RCA) | CueMix DSP mixer (up to 4 mixes, 16 presets, stand-alone) | none built in (aux-send effects loop for outboard gear) | 1 IN, 1 OUT | word clock BNC added; 24-bit to 96 kHz |
| G3 | 828mk3 | 2008 | FireWire | 2 mic/guitar + 8 line in; 8 line out, 2 main XLR, phones | S/PDIF coax, 2 optical banks (ADAT / TOSLink) | CueMix FX mixer, on a dedicated DSP chip | EQ, compressor, leveler, limiter, reverb | 1 IN, 1 OUT | 24-bit to 192 kHz; firmware read by us [code] |
| G4 | 828mk3 Hybrid | 2011 | FireWire **or** USB 2.0 | as 828mk3 | as 828mk3 | as 828mk3 | as 828mk3 | 1 IN, 1 OUT | adds a USB 2.0 host option (a second FPGA image); firmware read by us [code] |
| G5 | 828x | 2014 | Thunderbolt **or** USB 2.0 | 2 mic/guitar + line in; line out, main, phones | S/PDIF, 2 optical banks | CueMix FX mixer (32-bit float) | EQ, compressor, reverb | 1 IN, 1 OUT | 28 in / 30 out; 24-bit to 192 kHz; FireWire dropped for Thunderbolt |
| G6 | 828es | 2017 | Thunderbolt **or** USB 2.0, **plus** AVB/TSN Ethernet | 2 mic/guitar + 8 line in; 8 line out, 2 main, phones | S/PDIF, 2 optical banks, word clock, time code | CueMix 5 mixer (48-channel, 32-bit float) | EQ, compressor, reverb | 1 IN, 1 OUT | 28 in / 32 out; ESS Sabre32 DACs; Gigabit AVB networking, Wi-Fi/web control |
| G7 | 828 (USB-C) | 2024 | USB-C (USB 3, 5 Gbps; USB 2 compatible) | 2 combo mic/guitar + line in; up to 10 analog out, 2 phones | S/PDIF, 2 optical banks | CueMix 5 mixer | 4-band EQ, compressor, reverb | 1 IN, 1 OUT (with Thru) | 28 in / 32 out; 24-bit to 96 kHz; Wi-Fi control. Firmware read: a **third, distinct architecture** — a TI Sitara DRA7/AM57xx SoC, bare-metal C++, Lattice iCE40 FPGA, no AVB [code]; see [motu-828-2024](https://wiki.jamtronix.com/motu-828-2024/index.md) |

Where a cell repeats the row above ("as 828mk3"), the published figures are the same; the mk3 and Hybrid are the same
hardware with different host options. [documented; code]

## How the line evolved

### FireWire, and a box that only monitored (2001)

The original 828 was, by MOTU's account, the first FireWire audio interface. [reported] It gave eight balanced line
outputs and eight inputs — two of them front combo XLR/jack mic inputs with 48 V phantom — plus one optical bank
(ADAT or TOSLink) and RCA S/PDIF, in a single rack space, at 24-bit and up to 48 kHz. [documented] It had **no MIDI**
and **no mixer**: monitoring was "CueMix Plus", a hardware path that summed a chosen input to the main outputs with no
latency, not a mix engine. [documented]

### CueMix DSP and MIDI (828mkII, 2003)

The 828mkII kept the FireWire connection and the 1U format but added the parts the original lacked: a
**MIDI In and Out**, **word clock** on BNC, two more analog outputs (ten in all), 96 kHz, and above all **CueMix
DSP** — a real on-board mixer that could run up to four independent mixes with up to sixteen stored presets and work
stand-alone from the front panel, with no host computer. [documented] It still had no built-in effects; for reverb you
patched outboard gear through an aux-send loop. [documented] A USB 2.0 edition of the mkII was sold later alongside the
FireWire one. [reported]

### Effects on a DSP chip (828mk3, 2008; Hybrid, 2011)

The mk3 redesign is the one whose firmware we have read. [code] It moved the mixer onto a dedicated floating-point DSP
and turned CueMix into **CueMix FX**, adding per-channel EQ and dynamics (compressor, leveler, limiter) and a reverb.
[code] Inside, an Atmel ARM7 control processor runs the panel and boots a Xilinx Spartan-3E FPGA and a TI TMS320C6722
DSP from a serial flash; the FPGA carries the audio interfaces and MIDI, and the mixer's coefficients are sent from the
ARM to the DSP. [code] The front-panel MIDI is handled by the FPGA, and the control processor **only transmits** MIDI —
it never reads a received MIDI byte — so the unit does not respond to MIDI control on its own. [code] The mk3 ran at up
to 192 kHz. [documented] Three years later the **828mk3 Hybrid** added a USB 2.0 host option to the same hardware,
loading a different FPGA image depending on whether a FireWire or a USB cable is connected. [code] The two mk3 units,
and their siblings, are compared in detail in the [mk3-family firmware comparison](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md).

### Thunderbolt (828x, 2014)

The 828x carried the mk3-era feature set — the same 28-in / 30-out shape, CueMix FX with its effects, MIDI, up to
192 kHz — and swapped the host connection: **Thunderbolt** (and USB 2.0), with FireWire dropped. [reported] MOTU kept
selling the FireWire 828mk3 for FireWire users at the time. [reported]

Its firmware confirms the 828x is the mk3 platform one generation on: the same Atmel AT91SAM7S256 ARM7 control
processor and TI TMS320C6722 DSP — whose program is **byte-identical** to the 828mk3 Hybrid's — and the same MOTU
update container and control/debug surface. [code] The one real change inside is the FPGA, from the mk3's
Spartan-3E to a Xilinx Spartan-6 XC6SLX45T, whose hard PCIe block and GTP transceivers carry Thunderbolt; FireWire
is gone (one FPGA configuration in the update file, no FireWire transport manager in the code). [code; inferred]
MIDI is still transmit-only from the control processor. [code] See [motu-828x](https://wiki.jamtronix.com/motu-828x/index.md).

### Ethernet audio, and a networked box (828es, 2017)

The 828es kept Thunderbolt and USB but added a feature none of the earlier 828s had: a **Gigabit AVB/TSN Ethernet**
port, so several interfaces can be joined over standard Cat-5e into one larger system, with Wi-Fi and web-app control
of the mixer. [documented] It is a 28-in / 32-out unit with ESS Sabre32 DACs, a 48-channel mixer and 32-bit
floating-point effects, in one rack space. [documented]

Its firmware is a clean break from the mk3/828x bare-metal design: it runs **embedded Linux 2.6.32** on a TI DaVinci
**OMAP-L138** (an ARM926EJ-S core plus an on-chip TMS320C674x DSP that runs the mixer), with a small Altera MAX CPLD
for glue, a 32 MB Spansion SPI NOR flash, and Cirrus converters; a single image serves the 828ES, 8PreES and
UltraLite AVB. [code] The mixer is driven by a web-server daemon (MOTU Pro Audio Control) on the Linux side —
the "AVB / Pro Audio" platform shared across MOTU's networked interfaces; MOTU's own specs name an ESS Sabre32
output DAC that the firmware's driver strings do not. [code; documented] See [motu-828es](https://wiki.jamtronix.com/motu-828es/index.md).

### USB-C (828, 2024)

The current model drops back to a single, simpler host connection — **USB-C** (USB 3, 5 Gbps; USB 2 compatible, class
compliant so it needs no driver) — while keeping the 28-in / 32-out shape, two 5-pin MIDI DIN sockets with Thru, and a
CueMix 5 mixer with four-band EQ, compression and reverb. [documented] It runs at up to 96 kHz and is controlled over
Wi-Fi as well as USB. [documented] MOTU dates it to NAMM, January 2024. [reported]

Its firmware is a third clean break — neither the mk3/828x bare-metal ARM7-plus-Spartan platform nor the 828es
embedded-Linux design. It is a **TI Sitara DRA7xx/AM57xx** application SoC (a dual Cortex-A15 MPU, an on-chip C66x DSP
for the mixer, a PowerVR SGX GPU for the colour LCD, and a Cortex-M4 "IPU"), running a **bare-metal C++** program with
no operating system, with a **Lattice iCE40 Ultra** FPGA for audio glue and a **USB-C** device interface — and, unlike
the 828es, **no AVB networking stack**. The firmware ships as a brand-new `MOTU828` container wrapping one plaintext
ARM ELF, with a 192-byte signature trailer. The converters are named only by board designator in the image, so their
exact parts are not known from firmware. Control is a host SysEx "property" key/value surface. [code] This is MOTU's
"Gen5" USB platform; so there are now three distinct 828 architectures at the firmware level — mk3/828x, 828es, and
this one. See [motu-828-2024](https://wiki.jamtronix.com/motu-828-2024/index.md).

## The mixer's names, in order

The clearest single thread through the line is what MOTU calls its monitoring, which grew from a hardware path into a
full effects mixer. [documented; code]

| ID | Name | From | What it is |
|---|---|---|---|
| X1 | CueMix Plus | 828 (2001) | hardware through-monitoring: a chosen input summed to the outputs, no mixer, no effects |
| X2 | CueMix DSP | 828mkII (2003) | a stand-alone mixer: several mixes, stored presets, no built-in effects |
| X3 | CueMix FX | 828mk3 (2008) | the mixer on a DSP chip, with EQ, dynamics and reverb [code] |
| X4 | CueMix 5 | 828es / 828 USB-C era | the mixer with Wi-Fi and web-app control |

## Connectivity over time

```mermaid
timeline
    title MOTU 828 host connection by generation
    2001 : 828 — FireWire
    2003 : 828mkII — FireWire (USB 2.0 edition later)
    2008 : 828mk3 — FireWire
    2011 : 828mk3 Hybrid — FireWire or USB 2.0
    2014 : 828x — Thunderbolt or USB 2.0
    2017 : 828es — Thunderbolt, USB 2.0, AVB Ethernet
    2024 : 828 — USB-C
```

## What is and is not firmware-read here

- **828mk3 and 828mk3 Hybrid:** firmware read off line (the Hybrid's v1.01 update). Chips, the register file, the
  CueMix FX effects set and the MIDI transmit-only behaviour are **code**. See [motu-828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md) and
  the [mk3-family comparison](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md). No unit was probed.
- **828x:** firmware read off line (the v1.03 update). The ARM7, the C6722 DSP (its program byte-identical to the mk3
  Hybrid's), the Spartan-6 FPGA, the dropped FireWire and the transmit-only MIDI are **code** / **code**. See
  [motu-828x](https://wiki.jamtronix.com/motu-828x/index.md). No unit was probed.
- **828es:** firmware read off line (MOTU AVB 1.3.4+157). The OMAP-L138 SoC, its on-chip C674x DSP, the Altera CPLD,
  the 32 MB SPI NOR flash, the Cirrus converters and the embedded-Linux/AVB design are **code**. See
  [motu-828es](https://wiki.jamtronix.com/motu-828es/index.md). No unit was probed.
- **828 (2024, USB-C):** firmware read off line (v1.1.8+2458f7dace00). The TI DRA7/AM57xx SoC, its on-chip C66x DSP and
  PowerVR GPU, the Lattice iCE40 Ultra FPGA, the USB-C stack, the absence of AVB and the bare-metal C++ design are
  **code**; the converter parts are not named in the image. See [motu-828-2024](https://wiki.jamtronix.com/motu-828-2024/index.md). No unit was
  probed.
- **828 (original), 828mkII:** **no firmware read, no unit opened or probed.** Every figure in their rows
  is **documented** (MOTU) or **reported** (a review or news item), with sources below.
- Years differ from loose recollection: the 828mk3 Hybrid is **2011**, the 828x is **2014** (not 2012), and the 828es
  is **2017** (not 2018), on the dates of MOTU's and the press's own announcements. [documented; reported]

## Sources

The web sources below cover the generations not read from firmware; the 828mk3, 828x and 828es firmware sources are
on their device pages. No firmware image, for any generation, is in this repository.

| ID | Generation | Source | URL |
|---|---|---|---|
| S1 | 828 (original) | Sound On Sound review, July 2001 | https://www.soundonsound.com/reviews/motu-828 |
| S2 | 828mkII | Sound On Sound review, July 2004 | https://www.soundonsound.com/reviews/motu-828-mkii |
| S3 | 828mkII (USB 2.0 edition) | B&H listing, "828mkII USB2 Interface" | https://www.bhphotovideo.com/c/product/411002-REG/MOTU_8600_828mkII_USB2_Interface.html |
| S4 | 828mk3 (release year) | MOTU NAMM 2008 press release | https://cdn-data.motu.com/marketing/motu_products/audio_interfaces/828mk3/828mk3%20NAMM%202008%20PR.pdf |
| S5 | 828mk3 / Hybrid (firmware, I/O) | our mk3-family comparison and device page | [compare-motu-mk3.md](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md), [motu-828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md) |
| S6 | 828x | CDM, "828x gets Thunderbolt", 21 Jan 2014 | https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/ |
| S7 | 828x (shipping) | SonicState news, 22 Jan 2014 | https://sonicstate.com/news/2014/01/22/new-motu-828x-interface-with-thunderbolt-/ |
| S8 | 828es | KVR Audio news, 27 Sep 2017 | https://www.kvraudio.com/news/38634 |
| S9 | 828es (specs) | MOTU 828es specifications | https://motu.com/products/proaudio/828es/specs.html |
| S10 | 828 (USB-C) | Sound On Sound news, "MOTU redesign 828 interface", Jan 2024 | https://www.soundonsound.com/news/motu-redesign-828-interface |
| S11 | 828 (USB-C, specs) | MOTU 828 overview / specifications | https://motu.com/products/motuaudio/828x/specs.html |
| S12 | 828 (USB-C, shipping) | KVR Audio, "MOTU ships redesigned 828", NAMM 2024 | https://www.kvraudio.com/news/motu-ships-redesigned-828-audio-interface-59768 |
