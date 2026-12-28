# Waldorf Microwave (I and II)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Waldorf Electronics GmbH, Germany (now Waldorf Music) |
| I2 | Model(s) covered | the Microwave of 1989 (called the Microwave I since 1997), a 19" rack wavetable synth with a Waldorf ASIC and analogue filters; and the Microwave II rack of 1997, all digital on a DSP, with its siblings the Microwave XT (1998, desktop with knobs) and XTk (keyboard), which run the same OS. Two machines with nothing in common inside but the wavetables |
| I3 | Firmware studied | none read. Microwave I: OS versions 1.x and 2.00 from Waldorf's SysEx documents; Microwave II/XT/XTk: OS 2.18 in the manual, 2.33 the last ([altstrument](https://altstrument.org/devices/waldorf-microwave-xt/)); addresses here are others' |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Microwave 1989; Microwave II 1997; XT 1998; XTk 1999 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Waldorf_Music)) |
| I8 | Latest official firmware | Microwave I: OS 2.0 (1994), on EPROMs (reported: [Wikipedia](https://en.wikipedia.org/wiki/Waldorf_Music)); Microwave II/XT/XTk: 2.33, a MIDI file from Waldorf (reported: [altstrument](https://altstrument.org/devices/waldorf-microwave-xt/)) |
| I9 | Program storage | Two socketed 64 KB EPROMs on the I, a 512 KB flash on the II holding a 256 KB OS image plus presets (documented, reported); the II's is an MX29F400 ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)); see [V1](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#V1), [V3](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#V3) |
| I10 | Update path | EPROM swap on the I, a MIDI file of SysEx on the II (documented); the II takes it at any time, with no receive mode ([U2](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | 68000 disassembly, and CPU32 and DSP56300 for the II (reported); [Gearmulator](https://github.com/dsp56300/gearmulator)'s Xenia runs the stock Microwave II OS (reported); no emulator runs the Microwave I program |
| I12 | Hazards | II: power lost during an OS update can't be undone (documented); a pre-2.18 OS ruins an XTk ([U4](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#U4), documented); the remote panel can press the power button ([R2](https://wiki.jamtronix.com/microwave/midi-documented/index.md#R2)); I: the Mode-key service mode warns it wipes memory ([K1](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#K1), documented) |
| I13 | How a custom build gets in | A patched update MIDI file on the II, new EPROMs on the I (reported, inferred); [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) does the first, undone by Waldorf's own file (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for both: Waldorf's SysEx documents for Microwave I OS 1.0, 1.25 and 2.00, and for the Microwave II OS 2.16, with the II's manual | [midi-documented.md](https://wiki.jamtronix.com/microwave/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found beyond the documents; both remote-control messages are documented | [midi-undocumented.md](https://wiki.jamtronix.com/microwave/midi-undocumented/index.md) |
| S3 | Hardware and memory map | Microwave I: chips from Waldorf's service documentation and schematics; Microwave II: chips and memory map from [The Usual Suspects](https://theusualsuspects.io/technical/xenia) and [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib) | [hardware.md](https://wiki.jamtronix.com/microwave/hardware/index.md) |
| S4 | Boot and firmware update | the I's service mode and EPROM change; the II's MIDI-file update and OS sending | [boot-and-firmware.md](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the stored items of both, summarised; byte tables in Waldorf's documents | [file-formats.md](https://wiki.jamtronix.com/microwave/file-formats/index.md) |
| S6 | Menu map | the I's six-key panel and service mode; the II's page groups; **the II's panel can be pressed and its display read over SysEx** | [menu-map.md](https://wiki.jamtronix.com/microwave/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The Microwave II has a documented remote front panel**: SysEx turns any of its five encoders and presses any button, the power button included, and another message dumps the 80 characters of the display with the LEDs | documented ([Microwave II SysEx 2.16](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/)) |
| F2 | **The Microwave I has documented remote buttons too**: SysEx `76h` presses or releases Shift, Store, Compare, Recall, Mode or OK, or turns the dial; there is no display read, so a script must start from power-up | documented ([Microwave SysEx 2.00](https://waldorfmusic.com/legacy-microwave/)) |
| F3 | **A custom OS exists for the II**: [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) patches Waldorf's 2.33 update file in the browser, adding oscillator 2 wavetables, X-Mod, warp and MPE; Waldorf's own file puts the stock OS back | reported ([altstrument](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition)) |
| F4 | **The stock Microwave II OS runs in emulation**: [Gearmulator](https://github.com/dsp56300/gearmulator)'s Xenia emulates the MC68331, the DSP56303 and the panel controller and boots an owner's image | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| F5 | The II takes an OS update whenever one arrives, with no receive mode, and can send its own OS out of MIDI Out to update another; the XT and XTk use the same OS | documented ([Microwave II manual](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/)) |
| F6 | The Microwave I is a 68000 with two 27512 EPROMs, 55257 static RAMs and a Waldorf ASIC that makes the waves, into CEM analogue filters; holding Mode at power-on opens a service mode with memory, key, LED, MIDI, voice and filter tests | documented (Waldorf's service documentation, [polynominal.com](https://www.polynominal.com/site/studio/gear/synth/waldorf_microwave/waldorf_microwave-service-manual.pdf)) |

Relatives: the [Access Virus](https://wiki.jamtronix.com/virus/index.md) and [Nord Rack 2](https://wiki.jamtronix.com/nord-rack-2/index.md) also run on DSP56300-family chips; the Nord's host CPU is the same 68331 family as the Microwave II's.

## Sources

[sources.md](https://wiki.jamtronix.com/microwave/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
