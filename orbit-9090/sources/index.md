# Orbit 9090: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | E-mu, *Orbit V2 Operation Manual* | FI560 Rev. A, 1997, 140 pp. MIDI specifications: printed pp. 109–124 | [polynominal.com](https://www.polynominal.com/emu-orbit/emu-orbit-manual-v2.pdf) | the documented MIDI implementation, specifications |
| W2 | E-mu, *Orbit Operation Manual* | FI517 Rev. A, 1996, 130 pp. | [polynominal.com](https://www.polynominal.com/emu-orbit/emu-orbit-manual.pdf) | V1 differences |
| W3 | E-mu, *Proteus SoundEngine (Music Module) MIDI specification*, note 9 | | [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | the front panel request, data and switch press the Orbit inherited |
| W4 | E-mu, *SysEx specification for the Proteus 2000 family* | v2.2, 2003 | [archive.org](https://archive.org/details/synthmanual-e-mu-proteus-family-sysex-spec) | comparison: the later remote front panel protocol |
| W5 | E-mu, *Proteus (1) technical manual extract* | schematics rev D, June 1989 | [proteus.nekoweb.org](https://proteus.nekoweb.org/proteus1_schematics.pdf) | the family's hardware pattern |
| W6 | Studio Repair, "E-MU Orbit 9090 – Digital Circuitry" (board photo) | | [studiorepair.com](http://studiorepair.com/gallery/E-MU/Orbit/slides/E-MU_Orbit_9090_Mainboard__STUDIOREPAIR_06112101_1705179160.html) | chips |
| W7 | polynominal.com Orbit, Planet Phatt and Carnaval pages | | [polynominal.com](https://www.polynominal.com/emu-orbit/index.html) | model numbers (9090, 9095), shared hardware, DACs |

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | Orbit OS V2.00, even bytes (U23, "MSB") | EPROM dump | 262,144 | `193e62c6694fa071cb8175784c841b473d641f0d30ba57d20cde2427cb19e5e9` | a community archive of synth EPROM dumps |
| R2 | Orbit OS V2.00, odd bytes (U24, "LSB") | EPROM dump | 262,144 | `efcd07262cc9ae5f94e660217292e112f9e19e50ba1c9af6cae396e2528f42c3` | the same |
| R3 | R1 and R2 interleaved, even byte first: the 68000 image the addresses refer to | made from R1 + R2 | 524,288 | `991da68445e2d9cc8a51b3f63082c8087152fc6fa31753f5d161355c7bbc8745` | |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | capstone (68000) and our own Python scripts | a linear disassembly (it loses sync in data areas), string and absolute-address scans |
| T1a | Ghidra 12.2 with its own 68000 module | the whole image: functions seeded from the vectors and from the jump tables inside the code, cross-references, the C-compiled parts decompiled; the parameter descriptors decoded with a short Python script |
| T2 | A MIDI interface and a Python script | every "measured" row |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [E-mu's Proteus SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (W3) | the remote panel commands themselves, for product `04` |
| Y2 | [Sound Quest MIDI Quest](https://www.squest.com/Products/MidiQuest13/Instruments/E-MUOrbit/index.html) | a commercial librarian/editor listing the Orbit (the documented SysEx) |
| Y3 | ["Orbedit" (discussed on Gearspace)](https://gearspace.com/threads/orbedit-software-for-e-mu-orbit.1272405/) | preset editing over the documented SysEx; no mention of the panel commands found |
| Y4 | [Edisyn: Planet Phatt / Orbit editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuplanetphatt) | a patch editor for the Planet Phatt, Orbit V1 (9090) and V2 (9095), Carnaval and Vintage Keys, over the documented SysEx |
| Y5 | [ppc (SourceForge)](https://sourceforge.net/projects/ppcontrol/) | a Linux remote and SysEx editor for the Planet Phatt, Orbit and Carnaval (GPL-2.0, 2013): global and preset parameters; whether its remote uses the panel commands is not stated |
| Y6 | [altstrument.org: Orbit 9090](https://altstrument.org/devices/e-mu-orbit-9090/) | the custom-firmware directory's entry; no firmware listed |
| Y7 | [MAME emu68k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) | a skeleton driver for the E-mu 68000 modules, the Orbit 9090 among them (V1.00 and V2.00 ROM sets, the same machine as the Planet Phatt and Carnaval); no sound, not working (reported) |
