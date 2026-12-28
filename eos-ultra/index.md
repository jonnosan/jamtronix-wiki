# E-mu EOS Ultra series

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (E-mu/Ensoniq, part of Creative Technology) |
| I2 | Model(s) covered | the Ultra racks of 1999–2000, on the E4 Ultra main board (schematic SK10485) with a ColdFire CPU: **E4XT Ultra**, **E6400 Ultra**, **E5000 Ultra**, **E-Synth Ultra**, and the **E4 Platinum**, an E4XT Ultra with every option fitted [documented: technical documents, E-mu's comparison chart; reported for the Platinum]. There were no Ultra keyboards (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/emu/emulator4)). The 68020 Classic units are in [e6400](https://wiki.jamtronix.com/e6400/index.md) and [emulator-iv](https://wiki.jamtronix.com/emulator-iv/index.md) |
| I3 | Firmware studied | none read here. Versions named: EOS 4.01, 4.02, 4.10, 4.5, 4.6, 4.61, 4.7, 4.70; the Ultra "Primary Loader" 01f05. The few addresses in this folder are reported, from [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) (EOS 4.70) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1999: the E4XT Ultra reviewed in August 1999, the E5000 Ultra in November 1999 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-e4xt-ultra), [Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)); E4 Platinum 2000 (reported: [soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-e4-platinum/)) |
| I8 | Latest official firmware | EOS 4.70 (reported: [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta), which patches it); 4.7 is Ultra only (documented: EOS 4.7 addendum) |
| I9 | Program storage | CPU flash: boot loader in the first 128 KB, EOS from `0x20000`, run in place (reported: [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)); map in [A1](https://wiki.jamtronix.com/eos-ultra/hardware/index.md#A1) and [A2](https://wiki.jamtronix.com/eos-ultra/hardware/index.md#A2) |
| I10 | Update path | An OS floppy at power-on, or an OS by MIDI File Dump with Enter held (documented: [U1](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#U2)); also [emu.tools](https://www.emu.tools/) in a browser (reported); erase RFX plug-ins before 4.7, then initialise the EEPROM and recalibrate ([U5](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#U5), [U6](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#U6)) |
| I11 | Tools to start with | Ghidra 68000, ColdFire variant, for the ColdFire 5206 (documented: parts list); [eosflash](https://github.com/nkrypth/eosflash) unpacks E-mu's writers and the header is in [M1](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#M1) to M6 (reported); no emulator is known |
| I12 | Hazards | An OS sent by MIDI File Dump after Enter at power-on rewrites the OS flash (documented: [K1](https://wiki.jamtronix.com/eos-ultra/menu-map/index.md#K1)); a failed transfer leaves the loader waiting for another (inferred); AutoTest and the hard-disk write test destroy the disk's data ([K4](https://wiki.jamtronix.com/eos-ultra/menu-map/index.md#K4)) |
| I13 | How a custom build gets in | a patched EOS sent over MIDI like an update (reported: [U4](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#U4)); [EOS 4.71 beta](https://github.com/rfidmusic/EOS-4.71-beta) is built that way from the owner's 4.70; the loader is kept, so E-mu's 4.70 can be flashed back (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the EOS SysEx document applies as on the Classic; Ultra-only additions (second MIDI port, identity codes) restated | [midi-documented.md](https://wiki.jamtronix.com/eos-ultra/midi-documented/index.md) |
| S2 | Undocumented MIDI | the remote front panel, reported by four projects on Ultras; bugs in 4.70 reported | [midi-undocumented.md](https://wiki.jamtronix.com/eos-ultra/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from E-mu's Ultra parts list; the CPU's address map reported from the 4.70 code | [hardware.md](https://wiki.jamtronix.com/eos-ultra/hardware/index.md) |
| S4 | Boot and firmware update | boot diagnostics, the version list, floppy and MIDI (E-Loader) updates, the image format (reported) | [boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | as on the Classic, plus EOS FAT (4.7) and Ultra-only bank chunks | [file-formats.md](https://wiki.jamtronix.com/eos-ultra/file-formats/index.md) |
| S6 | Menu map | modules, the Ultra-only pages and the boot loader prompts, at page level; a script can press keys and read the screen by the reported remote panel | [menu-map.md](https://wiki.jamtronix.com/eos-ultra/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The remote front panel works on Ultras**: keys, data wheel and 240 × 64 screen reads over `F0 18 7F`, used by [midimachines](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/), [lentferj/eosed](https://github.com/lentferj/eosed) (E4XT Ultra, 4.70), [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) (E5000) and [emu.tools e-remote](https://www.emu.tools/#/e-remote); its full command set, read on the Classic, is in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) | reported |
| F2 | **The OS can be loaded over MIDI**: hold Enter at power-on, then send the OS with E-mu's E-Loader as MIDI File Dump; on the Classic this code is absent. [emu.tools](https://www.emu.tools/) re-implements the loader in a browser | documented (E-Loader manual); reported ([e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-update), code) |
| F3 | An unofficial EOS 4.71-beta2 exists, built as a patch to the owner's own 4.70 and sent over MIDI: tempo-synced LFOs, more filters, a pan-range fix, a clock fix | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| F4 | The CPU is a ColdFire 5206 (the parts list), or MCF5206e (read from the reset code); an Altera FLEX 6016 FPGA beside the G-, H- and K-chips of the Classic; an EMU8000 for the effects; 8 MB of CPU RAM | documented; reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) |
| F5 | The boot diagnostics differ from the Classic's: seven LEDs for CPU and flash, DRAM, FPGA load, G-chip, FPGA register, LCD, K-chip, and a bus loop a technician can scope | documented (technical documents) |
| F6 | The OS image is LZ77-compressed with its own header (magic `0x76543211`), decompressed by the boot loader into flash at `0x20000` | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)); code in [e6400](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images) |
| F7 | EOS 4.7 adds a FAT32-based disk format, "EOS FAT", for Ultras only | documented (EOS 4.7 addendum) |

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/eos-ultra/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
