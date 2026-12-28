# E-mu Planet Phatt and Carnaval

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the Planet Phatt ("The Swing System", model 9091) and the Carnaval (Latin sounds), 1U sound modules with Beats. Both are reported to be the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md)'s hardware with another OS and sample set ([Sound On Sound](https://www.soundonsound.com/reviews/emu-carnaval-latin); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)), so the Orbit folder's code-read findings are the nearest guide |
| I3 | Firmware studied | Planet Phatt 1.01 and Carnaval 1.00, read 29 Dec 2026: each a pair of 27C2001 EPROMs, interleaved into one 512 KB image ([sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md#firmware-builds-read)), the same builds [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) names. The [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md)'s read, of the same board, is the guide for what was not re-derived |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | Planet Phatt 1996 (documented: operation manual FI542 Rev B, © 1996; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) gives 1997); Carnaval 1997 (reported: [Sound On Sound, July 1997](https://www.soundonsound.com/reviews/emu-carnaval-latin)) |
| I8 | Latest official firmware | not found; 1.01 (Planet Phatt) and 1.00 (Carnaval) are the builds [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) holds (reported) |
| I9 | Program storage | Two 256 KB EPROMs (27C2001), high and low bytes, 512 KB at 0 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); socketed as on the Orbit (inferred) |
| I10 | Update path | EPROM swap: neither build has a loader, flash or update message (code), as on the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra's `68000:BE:32:default` on the interleaved image at 0 (code); our labels files are in the [Ghidra quick start](https://wiki.jamtronix.com/planet-phatt/boot-and-firmware/index.md#ghidra-quick-start); [MAME's emu68k skeleton](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), not working, no sound; the [Orbit's memory map](https://wiki.jamtronix.com/orbit-9090/hardware/index.md#memory-map) (reported) |
| I12 | Hazards | A received preset or bank dump replaces user presets at once (documented); hidden diagnostics at power-on, some of whose tests can wipe presets, are in both builds' code ([K1](https://wiki.jamtronix.com/planet-phatt/boot-and-firmware/index.md#K1); which keys open them is inferred) |
| I13 | How a custom build gets in | Two new EPROMs in place of the originals, as E-mu's own Orbit V2 kit went in (inferred); undone by refitting them (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the Planet Phatt: E-mu's MIDI specification in the operation manual (channel messages, 19 SysEx commands, preset format); the Carnaval's own document not found | [midi-documented.md](https://wiki.jamtronix.com/planet-phatt/midi-documented/index.md) |
| S2 | Undocumented MIDI | the remote front panel (screen dump, button press) and master volume are in both builds' code; untried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/planet-phatt/midi-undocumented/index.md) |
| S3 | Hardware and memory map | from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [polynominal.com](https://www.polynominal.com/emu-carnaval/index.html) and the manual; the I/O, LCD, sound-chip and RAM addresses the code uses | [hardware.md](https://wiki.jamtronix.com/planet-phatt/hardware/index.md) |
| S4 | Boot and firmware update | EPROM swaps; the boot's diagnostics test and the checksum block read from the code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/planet-phatt/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the preset, beat and Song records, from E-mu's SysEx tables | [file-formats.md](https://wiki.jamtronix.com/planet-phatt/file-formats/index.md) |
| S6 | Menu map | main screen, every Master and Edit page and Beats, from the Planet Phatt manual; a script could navigate it if the Orbit's panel commands work here | [menu-map.md](https://wiki.jamtronix.com/planet-phatt/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The same SysEx family as the Orbit**: product ID `0A`, and it also answers `04` (Proteus). The version reply `F0 18 0A dd 0B ss r1 r2 r3 F7` gives the module type, `02` Orbit and `03` Planet Phatt, then the version in ASCII | documented ([Planet Phatt manual](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf)) |
| F2 | **A remote front panel**: both builds answer E-mu's Proteus SoundEngine panel commands, `F0 18 0A dd 17 F7` (the 32 display characters, the cursor and the LEDs come back as `18`) and `F0 18 0A dd 19 0s F7` (press a button or turn the wheel), as the [Orbit](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md) does. E-mu documents the pair for the SoundEngine module, not in the Planet Phatt manual | code; untried |
| F3 | **Beats and Songs over SysEx**: user beat settings (`30`/`31`) and the 28 Songs (`32`/`33`) can be read and written, besides presets (`00`/`01`), single parameters (`02`/`03`), the tuning table, program map, configuration and name lists; the code receives `31` and `33` as well as sending them | documented; code (received) |
| F4 | 68000 at 10 MHz, two 27C2001 program EPROMs, an LCD on the CPU bus and a 68901 MFP in MAME's model; 32 voices from an 8 MB sample ROM, 6 outputs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp); [polynominal.com](https://www.polynominal.com/emu-carnaval/index.html)); voices and outputs documented |
| F5 | Sending banks needs about 100 ms between presets, or the input buffer overflows | documented |
| F6 | **The version reply names the unit**: module type `03` on the Planet Phatt and `04` on the Carnaval (the Orbit's is `02`), set at start-up by a probe of the sound hardware, and `00` if the probe fails | code |
| F7 | **Diagnostics at power-on**: the start-up code reads the panel through the I/O chip and, on one key pattern, runs a diagnostics menu (auto test, panel, LCD, RAM, program ROM, the G- and H-chip tests, MIDI, Initialize) instead of booting | code (the test and the menu); inferred (which keys) |

## Sources

[sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
