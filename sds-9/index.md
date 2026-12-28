# Simmons SDS 9

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Simmons (Simmons Electronics) |
| I2 | Model(s) covered | the **SDS 9** brain (1985), the control unit of Simmons's five-pad kit: a computer-controlled hybrid with a software-generated bass drum, sampled snare, rim and cross-stick from EPROMs, and analogue toms; 20 factory and 20 user kits, MIDI in and out, tape dump. The pads are not covered |
| I3 | Firmware studied | none read; no version is named in the documents read. No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1985: the user guide's foreword is dated April 1985 (documented); reviewed July and August 1985 (reported: [International Musician & Recording World, Jul 1985](https://www.muzines.co.uk/articles/simmons-sds9/12562), [One Two Testing, Jul 1985](https://www.muzines.co.uk/articles/simmons-sds9/11803), [Electronics & Music Maker, Aug 1985](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | one 27128 EPROM (16 KB, IC47) beside an 8031 (reported: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)); the snare and rim sound EPROMs sit in sockets behind a hatch (documented) |
| I10 | Update path | EPROM swap at IC47 (inferred); no loader is documented ([U1](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's 8051 for the 8031 (reported: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)); no emulator; the schematic set maps the ports, ADC, DAC and latches |
| I12 | Hazards | initialising the user kits or the MIDI data resets them (documented); the user guide names both functions, what each erases is inferred; a tape or MIDI load replaces the kits (inferred) |
| I13 | How a custom build gets in | a new 27128 at IC47, undone by refitting the old one (inferred); save kits to tape or MIDI first ([U2](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#U2)); no custom program is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the user guide's MIDI chapter headings (notes, modes, kit and MIDI data dumps) and reviews; no byte-level document found | [midi-documented.md](https://wiki.jamtronix.com/sds-9/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/sds-9/midi-undocumented/index.md) |
| S3 | Hardware and memory map | **a full owner-drawn schematic**: 8031, 27128, 6116, 8255, an 8-bit ADC for pads and knobs, an 8-bit DAC and analogue demultiplexers for the control voltages, the snare's EPROM player; no address map | [hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md) |
| S4 | Boot and firmware update | power-up state and a power-up error code from the user guide; EPROM swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery-backed 6116; tape; snare and rim sound EPROMs (raw 8-bit samples); nothing else decoded | [file-formats.md](https://wiki.jamtronix.com/sds-9/file-formats/index.md) |
| S6 | Menu map | the three modes on the MODE button, bank and kit select, the play-mode buttons; programming pages summarised; nothing a script can press | [menu-map.md](https://wiki.jamtronix.com/sds-9/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **An 8031 brain**: an Intel 8031 at 12 MHz runs a 16 KB 27128 program EPROM with a 2 KB 6116 SRAM kept by a 3.6 V battery; an 8255 drives the 7-segment display and the programme and mode LEDs and reads the buttons; MIDI is the 8031's own serial port | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F2 | **The CPU makes the bass drum**: the "thump and click" bass voice is software, written through a ZN428 8-bit DAC whose output a 4051 demultiplexer also spreads into sample-and-held control voltages (decays, trigger pulses, the bass audio) for the analogue voices | documented (software bass); reported (the circuit: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F3 | **Pads and knobs through one ADC**: a 4067 multiplexer feeds the six hit levels and seven programme knobs into a ZN427 8-bit ADC; a 555 gives the CPU a 1 kHz interrupt and a sawtooth | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F4 | **The snare is an EPROM player**: a voltage-controlled clock steps 4024 and 4040 counters through a 2764 or 27128 sound EPROM into a DAC0800, with an analogue envelope; a switch picks 8 KB or 16 KB. Owners could fill these EPROMs with their own samples on Simmons's EPROM blower | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics), [Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359)) |
| F5 | The toms are analogue voices, with a "second skin" oscillator (about 100 Hz) switched by the CPU; the schematic draws a CEM3394 on each tom voice, the chip of the SDS800 series | documented (analogue toms); reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F6 | No custom firmware or emulator is known; the SDS 9 is not on [altstrument](https://altstrument.org/), and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) has no Simmons heading (checked 28 Dec 2026). Other Simmons brains have projects: [StillNotWorking/sds7mrkII](https://github.com/StillNotWorking/sds7mrkII) (SDS7) and [MikeMnemonic/Simmons_SDS6_Emulator](https://github.com/MikeMnemonic/Simmons_SDS6_Emulator) (SDS6) | reported |

Related: [HR-16](https://wiki.jamtronix.com/hr-16/index.md) and [D4](https://wiki.jamtronix.com/d4/index.md), later drum units on the same 8031 family.

## Sources

[sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
