# TC-Helicon VoicePrism Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | TC-Helicon (TC-IVL Ventures: TC Electronic of Denmark and IVL Technologies of Canada) |
| I2 | Model(s) covered | the VoicePrism Plus vocal harmony and voice-modelling rack, and the VoicePrism it grew from: a VoicePrism with the VoiceCraft card fitted is a VoicePrism Plus (documented). Later TC-Helicon units (VoiceWorks, VoiceLive) are other designs, not covered |
| I3 | Firmware studied | none read. TC names its host update files `VPxxx`, for the version; no version numbers were found in the public sources |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | the VoicePrism in 2000, the Plus by 2001 (reported: [Sound On Sound, Nov 2001](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus); the VoicePrism manual's PDF is dated Nov 2000) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Flash, erased and rewritten over MIDI (documented); it also holds the user presets and preferences; the VoiceCraft card has software of its own ([V1](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#V1), [V2](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#V2)) |
| I10 | Update path | SysEx files over MIDI IN, after an upgrade code is entered on the panel (documented); one file erases the flash, the next writes it ([U3](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#U3), [U4](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#U4)); how the card is updated is not published |
| I11 | Tools to start with | not known: the host processor is not named in a public source; ADSP-21xx tools for the 2181 (the self test names it); no emulator of the unit found |
| I12 | Hazards | The flash erase also wipes every user preset and setting (documented); after an erase the unit does not start until a whole program is sent ([U5](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#U5)) |
| I13 | How a custom build gets in | A file in TC's update format through the same MIDI upload (inferred: the format is not documented); undone by sending `ClearFlash` and TC's own file again ([U5](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#U5), inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what TC published: the chart, the controller list and the Plus's parameter-edit SysEx (55 parameters in 11 groups: 1–9, 11 and 20) | [midi-documented.md](https://wiki.jamtronix.com/voiceprism-plus/midi-documented/index.md) |
| S2 | Undocumented MIDI | the upload messages and the dump format are unpublished; TC marks several parameter groups reserved | [midi-undocumented.md](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the parts the self test checks and the connectors; no memory map | [hardware.md](https://wiki.jamtronix.com/voiceprism-plus/hardware/index.md) |
| S4 | Boot and firmware update | TC's upgrade procedure, its recovery steps and the built-in self test | [boot-and-firmware.md](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what is stored where; no format decoded | [file-formats.md](https://wiki.jamtronix.com/voiceprism-plus/file-formats/index.md) |
| S6 | Menu map | the edit buttons and Utility pages, from the VoicePrism manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/voiceprism-plus/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The firmware is updated over MIDI**: on the Utility Upgrade page a three-letter code opens an upload screen; a `ClearFlash` SysEx file erases the host's flash, then the new version is sent with about 60 ms after each message, and the unit restarts | documented ([TC's VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)) |
| F2 | **A service file skips the code**: TC's technician procedure sends an internal `Upload` SysEx file that puts every unit on the MIDI chain into the upload screen without the panel code, so units can be updated in a daisy chain | documented (the same upgrade guide) |
| F3 | **The parts the self test names**: an FPGA, flash, an audio ROM, RAM, an EEPROM and an ADSP-2181 DSP, with an address bus and a bit bus. The host processor is not named in any public source; the VoiceCraft card carries software of its own, with its own version number | documented ([TC's VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf); the card, [VoicePrism Plus manual supplement](https://web.archive.org/web/20110617100829/http://www.tc-helicon.com:80/download/manuals/voiceprismplus/VoicePrismPlus_11.pdf)) |
| F4 | **A built-in self test** at power-on (Left arrow, Preview and Store held within three seconds) checks the FPGA, address bus, flash, audio ROM, bit bus, RAM, EEPROM and the 2181, then the panel. It will not start with cables in the MIDI jacks | documented ([TC's VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)) |
| F5 | **Parameter edit by SysEx**: `F0 00 01 38 02 00 01 05 01 01 gg vv pp 01 00 00 xx F7` sets one preset parameter on a Plus: voice mix, detune, gender, vibrato, scoop, timing, mix sends, modulation, harmony, lead and voice modelling. TC-Helicon's maker ID is `00 01 38` | documented ([TC's VP+ SysEx document](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf)) |

## Sources

[sources.md](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
