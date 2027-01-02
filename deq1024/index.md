# Behringer DEQ1024 (Ultragraph Digital)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) |
| I2 | Model(s) covered | the DEQ1024 Ultragraph Digital: a 2U, two-channel, 24-bit / 96 kHz graphic equaliser — 31 ISO bands on one curve shared by both channels — with a feedback destroyer, gate, limiter, low/high-cut filters, stereo-image control and a pink-noise generator |
| I3 | Firmware studied | none read. The controller carries a label `DEQ1024 / 4 / V1.7a`, so the application is version 1.7a; nothing has been disassembled and there are no addresses in this folder |
| I4 | Units examined | **one unit opened and both boards examined and photographed, 2 Jan 2027.** Chip markings were read directly off the parts; nothing was sent to, or measured on, the running unit |
| I5 | Findings as of | 2 Jan 2027 |
| I6 | Study level | tried on a unit |
| I7 | Released | not found: Behringer's page lists it as Legacy ([0821-AAG](https://www.behringer.com/en/products/0821-AAG)); a [Mixonline launch piece](https://www.mixonline.com/recording/behringer-ultragraph-digital-deq1024-373160) and a retailer's "2010s" field disagree on the year |
| I8 | Latest official firmware | not found: no firmware download or version history on Behringer's [legacy product page](https://www.behringer.com/en/products/0821-AAG); the examined unit runs V1.7a |
| I9 | Program storage | in the controller PIC's own internal flash (measured 2 Jan 2027); the DSP is ROM-less and is loaded at reset by the PIC, so one chip holds both programs — there is no separate boot memory |
| I10 | Update path | none known (measured, inferred); the unit has no MIDI and no data port, and Behringer issued no update file — the firmware is not field-updatable by any documented means |
| I11 | Tools to start with | a PIC18 disassembler (Ghidra's PIC-18 module); then a Motorola DSP563xx disassembler for the DSP image the PIC streams out, and a PICkit-class ICSP programmer to read the flash (inferred) |
| I12 | Hazards | the controller flash may be code-protected (inferred); reading it is the only route and a protected part will not read out, so confirm the protection bit before relying on a dump |
| I13 | How a custom build gets in | re-flash the PIC over ICSP (inferred), if the part is not read-protected against writes; there is no other way in, and no in-field update path to fall back on |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: the unit has no MIDI port and no MIDI is documented | [midi-documented.md](https://wiki.jamtronix.com/deq1024/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: there is no MIDI interface to study | [midi-undocumented.md](https://wiki.jamtronix.com/deq1024/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the main chips read directly off both boards of one unit; the DSP's own architecture from its maker's documents; nothing off the chips mapped | [hardware.md](https://wiki.jamtronix.com/deq1024/hardware/index.md) |
| S4 | Boot and firmware update | how this DSP boots, and that the controller PIC holds and streams the program; no update path exists | [boot-and-firmware.md](https://wiki.jamtronix.com/deq1024/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | settings kept in the PIC; no removable medium and nothing decoded | [file-formats.md](https://wiki.jamtronix.com/deq1024/file-formats/index.md) |
| S6 | Menu map | complete for a panel with no screen: direct switches and buttons, no menu tree. No remote navigation (no data port) | [menu-map.md](https://wiki.jamtronix.com/deq1024/menu-map/index.md) |

## Main findings

1. **The controller is a Microchip PIC18LF6621** (8-bit, 64 KB flash, 64-lead TQFP), read directly off the board
   with its label removed [measured 2 Jan 2027]. Its flash holds the application (labelled **V1.7a**) and, almost
   certainly, the DSP's program as a blob it streams at boot.
2. **The audio DSP is a Freescale/Motorola DSP56364** (a 24-bit, 100 MHz DSP563xx part), marked
   `DSPB56364AF100 / J25D / QCC1130` [measured 2 Jan 2027]. It is ROM-less for the application and is loaded at
   reset by the controller — the same DSP and arrangement as the Behringer [FX2000](https://wiki.jamtronix.com/fx2000/hardware/index.md), and the
   same DSP563xx family as the [A-Station](https://wiki.jamtronix.com/a-station/hardware/index.md) (DSP56362).
3. **There is no separate boot memory.** No serial flash or EPROM sits by the DSP; its neighbours are a digital
   receiver and logic, and the one 8-pin part near it is in the power section [measured 2 Jan 2027]. So the PIC is
   the single firmware store, and a read of its flash is the only route in.
4. **The unit has no MIDI and no data port.** Neither manual shows a MIDI jack, and the only digital connections are
   the AES/EBU and S/PDIF *audio* ports [documented]. There is therefore nothing to probe over MIDI and no
   documented way to update the firmware.
5. **The digital audio front end is a Cirrus Logic CS8416** (a digital audio interface receiver, S/PDIF and AES3 in),
   read off a 28-lead part by the DSP [measured 2 Jan 2027]. Because the CS8416 has no converter, the analogue I/O
   forces a separate ADC/DAC codec (a Cirrus CS4271 was glimpsed but not confirmed) and, for the digital outputs, a
   transmitter [inferred].
6. **A hard relay bypass passes audio when the power is off** [documented], so a dead or unpowered unit still passes
   signal.

## Sources

[sources.md](https://wiki.jamtronix.com/deq1024/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
