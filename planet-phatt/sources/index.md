# E-mu Planet Phatt and Carnaval: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Planet Phatt Operation Manual | FI542 Rev B, © 1996 | [polynominal.com](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf) | panel, connectors, Master and Edit pages, Beats, specifications, the MIDI specification |
| D2 | E-mu, Proteus SoundEngine Music Module MIDI specification, note 9 | | [hermannseib.com](https://www.hermannseib.com/english/soundeng.htm); also [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (its certificate had expired on 28 Dec 2026) | the front panel commands the Orbit inherited |

Facts are paraphrased from these documents, not quoted. No Carnaval manual was found.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Planet Phatt 1.01, the two 27C2001 EPROMs interleaved (high byte even) | 524,288 bytes | `efa50097cac76f422ef969524e88ccdad06b01657c6f54c08d51fc844a56d4f3` | a public collection of EPROM images on the Internet Archive; each chip matches the CRC32 and SHA-1 of [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)'s `phatt` set |
| R2 | Carnaval 1.00, the same way | 524,288 bytes | `45f37986141b2f8b996a5f6561ef816f8e5d6d865a8a37fcaaf933d304392131` | the same collection; each chip matches MAME's `carnaval` set |

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu68k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) | a skeleton driver for E-mu's 68000 modules: the Planet Phatt (1.01) and Carnaval (1.00) on the Orbit's machine model; CPU, EPROMs, LCD, I/O addresses; no sound, not working |
| A2 | [Edisyn: Planet Phatt editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuplanetphatt) | a patch editor for the Planet Phatt, Orbit V1 and V2, Carnaval, Vintage Keys and Vintage Keys Plus, over the documented SysEx |
| A3 | [ppc (SourceForge)](https://sourceforge.net/projects/ppcontrol/) | a Linux remote and SysEx editor for the Planet Phatt, Orbit and Carnaval |
| A4 | [polynominal.com: Planet Phatt](https://www.polynominal.com/Emu-planet-phatt/index.html) and [Carnaval](https://www.polynominal.com/emu-carnaval/index.html) | overview pages: CPU part, DACs, sample ROM size and count |
| A5 | [Sound On Sound, July 1997: E-mu Carnaval](https://www.soundonsound.com/reviews/emu-carnaval-latin) | review: functionally the same as the Orbit and Planet Phatt; voices, presets, outputs, Beats |
| A6 | [Vintage Synth Explorer: Planet Phatt](https://www.vintagesynth.com/e-mu/planet-phatt) and [Carnaval](https://www.vintagesynth.com/e-mu/carnaval) | overviews |
| A7 | [lemus-dev/lemus: Proteus/1 XR](https://github.com/lemus-dev/lemus/tree/main/machines/proteus) | a working emulator of an earlier E-mu 68000 module running its own firmware; a sibling, not this unit |
| A8 | [Orbit 9090 folder](https://github.com/jonnosan/jtx-undocumented-midi-details/tree/main/orbit-9090) | this repo's code-read study of the same hardware: memory map, remote panel, diagnostics, Beats data |
| A9 | [altstrument.org](https://altstrument.org/) | the custom-firmware directory: no Planet Phatt or Carnaval entry; the [Orbit 9090's](https://altstrument.org/devices/e-mu-orbit-9090/) lists no firmware (28 Dec 2026) |
| A10 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the custom-firmware list: no Planet Phatt or Carnaval entry under E-mu (28 Dec 2026) |
