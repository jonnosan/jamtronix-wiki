# Ensoniq ASR-10 and EPS-16 Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Ensoniq |
| I2 | Model(s) covered | the ASR-10R rack and ASR-10 keyboard (1992–93); the ASR-88 is the same design with a weighted keyboard. The EPS-16 Plus and EPS-16 Plus rack (1990), the ASR's predecessor with the same file system and SysEx framing, are covered where the sources speak of them |
| I3 | Firmware studied | the ASR-10's boot ROM 1.50B and OS 3.53, read off line 28–30 Dec 2026 ([R1 to R3](https://wiki.jamtronix.com/asr-10/sources/index.md#firmware-builds-read)); the rest from Ensoniq's ASR [service manual](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf) (November 1995), the [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/) of Rubber Chicken Software, [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp), the emulator projects [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) and [peroberg/OpenASR](https://github.com/peroberg/OpenASR), and owners' tools such as [mikewolak/epstool](https://github.com/mikewolak/epstool) and [jforsten/epslin](https://github.com/jforsten/epslin) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | ASR-10 1992 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/asr-10), [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)); the rack after it, shipped with ROM 1.50B (documented: service manual); EPS-16 Plus 1990 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_EPS-16_Plus)) |
| I8 | Latest official firmware | ASR OS 3.53 on disk and EPS-16 Plus OS 1.30 (reported: [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)); boot ROM 1.50B, with ROM 3.50 for the ASR-88 only (documented: Ensoniq's [service manual](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf)) |
| I9 | Program storage | OS loaded from floppy or SCSI disk at each start, over a boot ROM in two EPROMs (documented: service manual); the EPROMs are U19 (lower) and U22 (upper), 128 KB each in MAME's set ([V1](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#V1), [P2](https://wiki.jamtronix.com/asr-10/hardware/index.md#P2); reported: MAME) |
| I10 | Update path | a new OS disk, then COPY OS TO DISK onto other disks (documented: service manual); the boot ROM by swapping both EPROMs, needed for OS 1.50 on ([U1](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's own 68000 language and our two labels files (code: [quick start](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#ghidra-quick-start)); two emulators run the original ROM and OS, [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) and [OpenASR](https://github.com/peroberg/OpenASR); [MAME esqasr](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp) is a skeleton; [EpsLin](https://github.com/jforsten/epslin) and [epstool](https://github.com/mikewolak/epstool) for disks (reported: [A3](https://wiki.jamtronix.com/asr-10/sources/index.md#A3), [A6](https://wiki.jamtronix.com/asr-10/sources/index.md#A6)) |
| I12 | Hazards | SysEx can delete instruments, edit wave data in place and overwrite disk files (reported); commands `17`, `1A`, `1C`, `14` and `1D`–`2F` ([X5](https://wiki.jamtronix.com/asr-10/midi-documented/index.md#X5), [X7](https://wiki.jamtronix.com/asr-10/midi-documented/index.md#X7), [X9](https://wiki.jamtronix.com/asr-10/midi-documented/index.md#X9)); the hidden GPR and INSTRUCTION MONITOR pages can damage data (reported: [K2](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#K2)) |
| I13 | How a custom build gets in | a modified OS disk, since the OS loads from disk at each start; the boot ROM checks only a magic word and the ROM and OS versions before running it (code: [B9](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#B9)), and nothing is written to the boot ROM, so any good OS disk undoes it (inferred: [U3](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#U3)); no custom OS is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | framing, commands and status codes of Ensoniq's External Command Specification, as restated by two open-source projects; Ensoniq's ASR-10 edition itself was not read | [midi-documented.md](https://wiki.jamtronix.com/asr-10/midi-documented/index.md) |
| S2 | Undocumented MIDI | a serial monitor on the MIDI port in the boot ROM (code); no SysEx beyond Ensoniq's specification found | [midi-undocumented.md](https://wiki.jamtronix.com/asr-10/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from MAME and the service manual; the memory map from the boot ROM's code; SIMM rules | [hardware.md](https://wiki.jamtronix.com/asr-10/hardware/index.md) |
| S4 | Boot and firmware update | boot ROM versions, OS versions with dates, ROM and disk compatibility, the hidden diagnostic pages, error codes; from the code: the start-up test, the OS checks, the monitor; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the Ensoniq disk format (blocks, FAT, directory, file types) and PC image formats, reported | [file-formats.md](https://wiki.jamtronix.com/asr-10/file-formats/index.md) |
| S6 | Menu map | the mode keys and the command pages, from the service manual and owners' notes; a script could press keys but the result is reported as unusable | [menu-map.md](https://wiki.jamtronix.com/asr-10/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The OS is loaded from floppy or SCSI at every start, over a boot ROM** that is a resident kernel (code: the MIDI port, disks, a scheduler, the test pages), so an OS change is a new disk, but ROM 1.00 units can run only OS 1.25 or earlier and need ROM 1.50B for later ones | documented (service manual); code (ROM 1.50B) |
| F2 | **COMMAND then ENV1 opens pages missing from the owner's manual**: software versions (OS, ROM, keyboard), keyboard calibration, DOS status, analog inputs, DC offset, a MIDI loop test, register and instruction monitors, and ESP tests | documented (service manual, part); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)) |
| F3 | **SysEx header `F0 0F 03 0n`**, shared by EPS, EPS-16 Plus and ASR-10: get and put of instrument, layer and wavesample parameters and wave data, create, copy, delete, DSP edits, a virtual button press and, on the ASR-10 and EPS-16 Plus, a save-to-disk command | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| F4 | On OS 3.53 the virtual button press is reported unusable: the unit jumps to the Edit screen when it gets one | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html)) |
| F5 | Disks are 512-byte blocks: the ASR's HD floppy 3,200 blocks (20 sectors a track), the EPS's DD 1,600; device ID block 1, OS block 2, directory blocks 3–4 (39 entries of 26 bytes), FAT from block 5 (170 three-byte entries a block) | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html), [jforsten/epslin](https://github.com/jforsten/epslin)) |
| F7 | **A serial monitor on the MIDI port, in the boot ROM**: memory read and write and the registers, behind the hidden monitor pages and on any unhandled CPU exception ([B11](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#B11)) | code |
| F8 | **The boot ROM accepts an OS after only a magic-word and version check**: no other check of the OS was seen, so a modified OS disk should start ([B9](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#B9)) | code; inferred (no other check) |
| F6 | Two emulators run the original ROM and OS: [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) and [peroberg/OpenASR](https://github.com/peroberg/OpenASR) (on MAME) | reported |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/asr-10/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
