# ESI (ESI-32, ESI-4000, ESI-2000)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | ESI-32 (32 voices, 1994), ESI-4000 (64 voices, 1997; Standard, Turbo and Turbo Zip) and ESI-2000 (64 voices, about 2000), all 2U racks with the same interface; the Turbo option board (effects, outputs, S/PDIF) more briefly. They descend from the [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md) family, not the [Emulator IV](https://wiki.jamtronix.com/e6400/index.md) |
| I3 | Firmware studied | OS 1.04, 2.10, 3.0 and 3.02 in hand and read off line (3.02 in a 68000 disassembler, the other three diffed against it): the MIDI/SysEx command surface, the diagnostics module, and a debug monitor that is compiled in but dormant. The rest is from E-mu's manuals and brochure, reviews and other people's tools |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | ESI-32: previewed November 1994 (reported: [Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)); ESI-4000: 1997 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax); [Sound On Sound, Jan 1998](https://www.soundonsound.com/reviews/emu-esi4000)); ESI-2000: reviewed May 2000 (reported: [Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)) |
| I8 | Latest official firmware | 3.02, by its use in [emu3fs](https://github.com/dagargo/emu3fs) and a flash chip offered for all three models (reported: [emu3fs](https://github.com/dagargo/emu3fs); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)); no E-mu list found |
| I9 | Program storage | OS in flash, a socketed PLCC-32 chip by a parts listing (reported: [V1](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#V1), [H2](https://wiki.jamtronix.com/esi/hardware/index.md#H2)); it boots without a disk (reported: [B1](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#B1)); the dumps read here are two 256 KB chips holding the high and low bytes of a 512 KB program (code) |
| I10 | Update path | Upgrade kits and flash chips, which were sold (reported: [U1](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#U1)); how E-mu delivered updates otherwise is not stated; E-mu's ESI 3.02 Installation Guide was not read ([Q1](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#Q1)) |
| I11 | Tools to start with | a 68000 disassembler, the CPU a 68000-family part by its vector table (code: [H1](https://wiki.jamtronix.com/esi/hardware/index.md#H1)); no emulator for the whole unit is listed; [dagargo/emu3fs](https://github.com/dagargo/emu3fs), [dagargo/emu3bm](https://github.com/dagargo/emu3bm) and [EMXP](https://www.emxp.net/) for disks and banks (reported: [A1](https://wiki.jamtronix.com/esi/sources/index.md#A1), [A2](https://wiki.jamtronix.com/esi/sources/index.md#A2), [A7](https://wiki.jamtronix.com/esi/sources/index.md#A7)) |
| I12 | Hazards | diagnostics' RAM, sine and hard-disk tests wipe sample memory or the drive (code: [G4](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#G4), [G9](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#G9), [G11](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#G11)); Initialize EEprom resets the EEPROM and system settings (code: [G8](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#G8)); a Program Change with MIDI Load Bank on replaces memory from disk (documented: [D8](https://wiki.jamtronix.com/esi/midi-documented/index.md#D8)); the debug monitor is compiled in but dormant (code: [F9](#F9)) |
| I13 | How a custom build gets in | A replacement flash chip, as a 3.02 chip is sold for all three models (inferred: [F3](#F3)); untried; whether a boot loader survives a failed update is open ([Q1](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#Q1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from E-mu's charts (ESI-32 manual and the OS 3.00 ESI manual, identical): on the chart, receive only but for the sample dump, and no SysEx | [midi-documented.md](https://wiki.jamtronix.com/esi/midi-documented/index.md) |
| S2 | Undocumented MIDI | substantial (code): an E-mu manufacturer SysEx command set (cmd 0–5, one replying with a name catalogue) plus the full Sample Dump Standard, behind a device-id gate; a Program-Change bank load ("REMOTE LOAD") from the unit's own drive; a 68000 debug monitor compiled in but dormant. No remote panel over MIDI. Identical across OS 1.04–3.02 | [midi-undocumented.md](https://wiki.jamtronix.com/esi/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and options from E-mu's manual and brochure; the CPU and sound chips not identified | [hardware.md](https://wiki.jamtronix.com/esi/hardware/index.md) |
| S4 | Boot and firmware update | OS in flash, socketed; **hidden diagnostics behind a code**, as on the Emulator III | [boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the EMU3 disk filesystem and the ESI bank header, reported by [emu3fs](https://github.com/dagargo/emu3fs) and [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) | [file-formats.md](https://wiki.jamtronix.com/esi/file-formats/index.md) |
| S6 | Menu map | every module's numbered functions and the Master/Global submodules from the ESI-32 manual's menu map; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/esi/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: in Master/Global, Special, press 0 (the menu lists 1 to 8) and enter the code 1358; one page sends 1 kHz or 19 kHz test tones from every output. The Emulator III uses the same code | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); for the Emulator III documented ([Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md)); code (OS 3.02: the 1358 check and the module's items, [boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#the-diagnostics-module-from-os-302)) |
| F2 | The ESI-32 is an Emulator IIIX in a smaller box: the same voice design and most of the same screens, with fewer outputs and ports | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1); [Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)) |
| F3 | The OS is in flash memory, so the unit boots without a disk; a PLCC-32 flash chip with OS 3.02 is offered for all three models | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1); [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |
| F4 | Disks use E-mu's EMU3 filesystem, shared with the Emulator III and IV; [emu3fs](https://github.com/dagargo/emu3fs) mounts them on Linux, and OS 3.02 handles disks up to 14 GB | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |
| F5 | An ESI bank starts with the text "EMU SI-32 v3", holds up to 256 presets and 999 samples, and stores audio as 16-bit little-endian PCM | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| F6 | E-mu's chart lists **no SysEx** and nothing transmitted but the sample dump, yet a 68000 disassembly of OS 3.02 shows the unit **does** receive an E-mu manufacturer SysEx command set (`F0 18 20`, commands 0–5) and the full Sample Dump Standard behind a device-id gate, and **replies** to a catalogue request. A 2001 article's mention of SysEx editing (zones excepted) fits this | documented (chart, [ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html?page=218)); code; reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| F7 | The units import Emax II, EIII/EIIIX and Akai S1000 data; EOS samplers in turn read ESI banks | documented ([ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)); reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| F8 | **"REMOTE LOAD"** is a MIDI Program-Change feature, not a host push: a magic Program Change arms, and the next Program Change loads that bank from the sampler's own attached SCSI or floppy drive | code |
| F9 | A **GDB-like 68000 debug monitor** is compiled into every OS version but **dormant**: it installs on the CPU exception vectors, yet its only arming routine has no callers in the 512 KB image, so shipping firmware never enters it; its transport would be a dual-port-RAM mailbox at a dedicated debug address | code |

Related: [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md), whose design it repackages; [Emax II](https://wiki.jamtronix.com/emax-ii/index.md), which it replaced; [E6400](https://wiki.jamtronix.com/e6400/index.md), which reads its banks.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/esi/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
