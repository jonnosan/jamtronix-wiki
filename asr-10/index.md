# Ensoniq ASR-10 and EPS-16 Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Ensoniq |
| I2 | Model(s) covered | the ASR-10R rack and ASR-10 keyboard (1992–93); the ASR-88 is the same design with a weighted keyboard. The EPS-16 Plus and EPS-16 Plus rack (1990), the ASR's predecessor with the same file system and SysEx framing, are covered where the sources speak of them |
| I3 | Firmware studied | none: no firmware image was read. Facts are from Ensoniq's ASR [service manual](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf) (November 1995), the [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/) of Rubber Chicken Software, [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp), the emulator projects [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) and [peroberg/OpenASR](https://github.com/peroberg/OpenASR), and owners' tools such as [mikewolak/epstool](https://github.com/mikewolak/epstool) and [jforsten/epslin](https://github.com/jforsten/epslin) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | ASR-10 1992 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/asr-10), [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)); the rack after it, shipped with ROM 1.50B (documented: service manual); EPS-16 Plus 1990 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_EPS-16_Plus)) |
| I8 | Latest official firmware | ASR OS 3.53 on disk and EPS-16 Plus OS 1.30 (reported: [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)); boot ROM 1.50B, with ROM 3.50 for the ASR-88 only (documented: Ensoniq's [service manual](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | framing, commands and status codes of Ensoniq's External Command Specification, as restated by two open-source projects; Ensoniq's ASR-10 edition itself was not read | [midi-documented.md](https://wiki.jamtronix.com/asr-10/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found beyond owners' reports on how documented messages behave | [midi-undocumented.md](https://wiki.jamtronix.com/asr-10/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from MAME and the service manual; SIMM rules; no full memory map | [hardware.md](https://wiki.jamtronix.com/asr-10/hardware/index.md) |
| S4 | Boot and firmware update | boot ROM versions, OS versions with dates, ROM and disk compatibility, the hidden diagnostic pages, error codes | [boot-and-firmware.md](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the Ensoniq disk format (blocks, FAT, directory, file types) and PC image formats, reported | [file-formats.md](https://wiki.jamtronix.com/asr-10/file-formats/index.md) |
| S6 | Menu map | the mode keys and the command pages, from the service manual and owners' notes; a script could press keys but the result is reported as unusable | [menu-map.md](https://wiki.jamtronix.com/asr-10/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The OS is loaded from floppy or SCSI at every start; the EPROMs hold only the loader** (the "ROM BIOS"), so an OS change is a new disk, but ROM 1.00 units can run only OS 1.25 or earlier and need ROM 1.50B for later ones | documented (service manual) |
| F2 | **COMMAND then ENV1 opens pages missing from the owner's manual**: software versions (OS, ROM, keyboard), keyboard calibration, DOS status, analog inputs, DC offset, a MIDI loop test, register and instruction monitors, and ESP tests | documented (service manual, part); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)) |
| F3 | **SysEx header `F0 0F 03 0n`**, shared by EPS, EPS-16 Plus and ASR-10: get and put of instrument, layer and wavesample parameters and wave data, create, copy, delete, DSP edits, a virtual button press and, on the ASR-10 and EPS-16 Plus, a save-to-disk command | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| F4 | On OS 3.53 the virtual button press is reported unusable: the unit jumps to the Edit screen when it gets one | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html)) |
| F5 | Disks are 512-byte blocks: the ASR's HD floppy 3,200 blocks (20 sectors a track), the EPS's DD 1,600; device ID block 1, OS block 2, directory blocks 3–4 (39 entries of 26 bytes), FAT from block 5 (170 three-byte entries a block) | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html), [jforsten/epslin](https://github.com/jforsten/epslin)) |
| F6 | Two emulators run the original ROM and OS: [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) and [peroberg/OpenASR](https://github.com/peroberg/OpenASR) (on MAME) | reported |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/asr-10/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
