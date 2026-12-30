# Simmons SDS 9

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Simmons (Simmons Electronics) |
| I2 | Model(s) covered | the **SDS 9** brain (1985), the control unit of Simmons's five-pad kit: a computer-controlled hybrid with a software-generated bass drum, sampled snare, rim and cross-stick from EPROMs, and analogue toms; 20 factory and 20 user kits, MIDI in and out, tape dump. The pads are not covered |
| I3 | Firmware studied | **main program 6.0 read** off line in Ghidra: a 16 KB 27128 image from a dump shared publicly, with the three sound EPROMs (snare, rim A, rim B), which are sample data (SHA-256s in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md#firmware-builds-read)); addresses in this folder are for 6.0 |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1985: the user guide's foreword is dated April 1985 (documented); reviewed July and August 1985 (reported: [International Musician & Recording World, Jul 1985](https://www.muzines.co.uk/articles/simmons-sds9/12562), [One Two Testing, Jul 1985](https://www.muzines.co.uk/articles/simmons-sds9/11803), [Electronics & Music Maker, Aug 1985](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| I8 | Latest official firmware | not found; 6.0 is the newest seen (code: the image read), and a 4.0 EPROM has been offered for sale as dealer stock (reported: [Reverb listing](https://reverb.com/item/16546675-simmons-sds-9-eprom-v4-0-firmware)) |
| I9 | Program storage | one 27128 EPROM (16 KB, IC47) beside an 8031 (reported: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)); the snare and rim sound EPROMs sit in sockets behind a hatch (documented) |
| I10 | Update path | EPROM swap at IC47 (inferred); no loader is documented ([U1](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's 8051 (`8051:BE:16`, base 0) for the 8031 (code: [quick start](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#ghidra-quick-start)); no emulator; the schematic set gives every peripheral's address ([hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#memory-map)) |
| I12 | Hazards | initialising the user kits or the MIDI data resets them (documented); the user guide names both functions, what each erases is inferred; a tape or MIDI load replaces the kits (inferred) |
| I13 | How a custom build gets in | a new 27128 at IC47, undone by refitting the old one (inferred); save kits to tape or MIDI first ([U2](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#U2)); no custom program is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the user guide's MIDI chapter headings (notes, modes, kit and MIDI data dumps) and reviews; no byte-level document found; the 6.0 program's note path read | [midi-documented.md](https://wiki.jamtronix.com/sds-9/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found in the 6.0 read; no SysEx handler found, though the guide documents MIDI dumps | [midi-undocumented.md](https://wiki.jamtronix.com/sds-9/midi-undocumented/index.md) |
| S3 | Hardware and memory map | **a full owner-drawn schematic**: 8031, 27128, 6116, 8255, an 8-bit ADC for pads and knobs, an 8-bit DAC and analogue demultiplexers for the control voltages, the snare's EPROM player; the address map read off its decoder and matched to the program | [hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md) |
| S4 | Boot and firmware update | start-up, interrupts and 31,250-baud serial set-up from the 6.0 program; no test mode or power-on keys found; EPROM swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery-backed 6116; tape; snare and rim sound EPROMs (raw 8-bit samples); nothing else decoded | [file-formats.md](https://wiki.jamtronix.com/sds-9/file-formats/index.md) |
| S6 | Menu map | the three modes on the MODE button, bank and kit select, the play-mode buttons; programming pages summarised; nothing a script can press | [menu-map.md](https://wiki.jamtronix.com/sds-9/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **An 8031 brain**: an Intel 8031 at 12 MHz runs a 16 KB 27128 program EPROM with a 2 KB 6116 SRAM kept by a 3.6 V battery; an 8255 drives the 7-segment display and the programme and mode LEDs and reads the buttons; MIDI is the 8031's own serial port, set to 31,250 baud | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)); code (the baud rate) |
| F2 | **The CPU makes the bass drum**: the "thump and click" bass voice is software, written through a ZN428 8-bit DAC whose output five 4051 demultiplexers spread into sample-and-held control voltages, trigger pulses and the bass audio for the voices | documented (software bass); reported (the circuit: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F3 | **An address map from the schematic**: program `0x0000`–`0x3FFF`; DAC outputs `0x4000`–`0x4027` (write: the address picks the output, the byte is the level); ADC `0x6000`–`0x600F` (the address picks the input: six hit levels, seven knobs); the 8255 at `0x8000`; an output latch at `0xA000` (2-skin, tape disable); battery RAM at `0xE000` ([hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#memory-map)) | reported (the decode: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)); code (the program's accesses) |
| F4 | **A MIDI note-on drives the bass audio**: the program scales the velocity against a stored level and writes it to `0x4006`, the bass drum's audio output; real-time bytes are dropped. No SysEx handler was found in the read, though the guide documents kit and settings dumps over MIDI | code; reported (the wiring); documented (the dumps) |
| F5 | **The snare and rims are EPROM players**: a voltage-controlled clock steps 4024 and 4040 counters through a 2764 or 27128 sound EPROM into a DAC0800, with an analogue envelope, restarted from the 8031's P3.4 and P3.5; a switch picks 8 KB or 16 KB. The rim player has two EPROM sockets (rim A and rim B). Owners could fill these EPROMs with their own samples on Simmons's EPROM blower | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics), [Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359)); code (the images are sample data) |
| F6 | The toms are analogue voices, with a "second skin" oscillator (about 100 Hz) switched by the CPU through the latch at `0xA000`; the schematic draws a CEM3394 on each tom voice, the chip of the SDS800 series | documented (analogue toms); reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| F7 | No test mode, power-on keys or remote panel were found in the 6.0 read; the three set-up calls at `0x134F`, `0x380B` and `0x227F` are where a test would start | code; inferred (the candidates) |
| F8 | No custom firmware or emulator is known; the SDS 9 is not on [altstrument](https://altstrument.org/), and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) has no Simmons heading (checked 28 Dec 2026). Other Simmons brains have projects: [StillNotWorking/sds7mrkII](https://github.com/StillNotWorking/sds7mrkII) (SDS7) and [MikeMnemonic/Simmons_SDS6_Emulator](https://github.com/MikeMnemonic/Simmons_SDS6_Emulator) (SDS6) | reported |

Related: [HR-16](https://wiki.jamtronix.com/hr-16/index.md) and [D4](https://wiki.jamtronix.com/d4/index.md), later drum units on the same 8031 family.

## Sources

[sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
