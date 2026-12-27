# ESI (ESI-32, ESI-4000, ESI-2000)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | ESI-32 (32 voices, 1994), ESI-4000 (64 voices, 1997; Standard, Turbo and Turbo Zip) and ESI-2000 (64 voices, about 2000), all 2U racks with the same interface; the Turbo option board (effects, outputs, S/PDIF) more briefly. They descend from the [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md) family, not the [Emulator IV](https://wiki.jamtronix.com/e6400/index.md) |
| I3 | Firmware studied | none read. Everything here is from E-mu's manuals and brochure, reviews and other people's tools |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | ESI-32: previewed November 1994 (reported: [Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)); ESI-4000: 1997 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax); [Sound On Sound, Jan 1998](https://www.soundonsound.com/reviews/emu-esi4000)); ESI-2000: reviewed May 2000 (reported: [Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)) |
| I8 | Latest official firmware | 3.02, by its use in [emu3fs](https://github.com/dagargo/emu3fs) and a flash chip offered for all three models (reported: [emu3fs](https://github.com/dagargo/emu3fs); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)); no E-mu list found |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the ESI-32 manual's MIDI functions, sample dump and SMDI mention; its chart was not read cleanly | [midi-documented.md](https://wiki.jamtronix.com/esi/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; zones are reported not to be editable by SysEx | [midi-undocumented.md](https://wiki.jamtronix.com/esi/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and options from E-mu's manual and brochure; the CPU and sound chips not identified | [hardware.md](https://wiki.jamtronix.com/esi/hardware/index.md) |
| S4 | Boot and firmware update | OS in flash, socketed; **hidden diagnostics behind a code**, as on the Emulator III | [boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the EMU3 disk filesystem and the ESI bank header, reported by [emu3fs](https://github.com/dagargo/emu3fs) and [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) | [file-formats.md](https://wiki.jamtronix.com/esi/file-formats/index.md) |
| S6 | Menu map | every module's numbered functions and the Master/Global submodules from the ESI-32 manual's menu map; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/esi/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: in Master/Global, Special, press 0 (the menu lists 1 to 8) and enter the code 1358; one page sends 1 kHz or 19 kHz test tones from every output. The Emulator III uses the same code | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); for the Emulator III documented ([Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md)) |
| F2 | The ESI-32 is an Emulator IIIX in a smaller box: the same voice design and most of the same screens, with fewer outputs and ports | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1); [Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)) |
| F3 | The OS is in flash memory, so the unit boots without a disk; a PLCC-32 flash chip with OS 3.02 is offered for all three models | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |
| F4 | Disks use E-mu's EMU3 filesystem, shared with the Emulator III and IV; [emu3fs](https://github.com/dagargo/emu3fs) mounts them on Linux, and OS 3.02 handles disks up to 14 GB | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |
| F5 | An ESI bank starts with the text "EMU SI-32 v3", holds up to 256 presets and 999 samples, and stores audio as 16-bit little-endian PCM | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| F6 | Zones can't be programmed by SysEx from a computer editor | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| F7 | The units import Emax II, EIII/EIIIX and Akai S1000 data; EOS samplers in turn read ESI banks | documented ([ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)); reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |

Related: [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md), whose design it repackages; [Emax II](https://wiki.jamtronix.com/emax-ii/index.md), which it replaced; [E6400](https://wiki.jamtronix.com/e6400/index.md), which reads its banks.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/esi/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
