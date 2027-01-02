# Korg electribe 2 (electribe and electribe sampler, 2014)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the 2014 **electribe** (often called "electribe 2"; files are named `electribe2`) and the **electribe sampler** (same body, adds sampling). Not the older ER-1, EA-1, EMX-1 or ESX-1 |
| I3 | Firmware studied | **Korg's OS 2.02 for the electribe (synth), `SYSTEM.VSB`, checked on its bytes** ([R1](https://wiki.jamtronix.com/electribe-2/sources/index.md#R1)): the file header, the application's first words (the ARM vector table) and its trailer, and the text strings. **Nothing was disassembled**: the memory map, boot chain and board support are reported from [bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe), [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe), [KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe) and [vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re). The sampler's 2.02 file was not read. Offsets in this folder are offsets in the `SYSTEM.VSB` file |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2014 (reported) |
| I8 | Latest official firmware | 2.02 for both the electribe and the electribe sampler (21 July 2016) (documented: [Korg](https://www.korg.com/us/support/download/software/0/367/2578/)) |
| I9 | Program storage | not known: the chip that holds the program is not named; `SYSTEM.VSB` is a 0x100-byte header and a 0x200000-byte application (code: checked on 2.02, [B2](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#B2)); `BOOT.VSB` is a backup of the flash's AIS boot script, which holds the secondary boot loader (reported: [Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| I10 | Update path | An update file on the SD card, run from DATA UTILITY > SOFTWARE UPDATE (documented); 2.02 is the last, and older units go through an intermediate version first ([B1](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#B1)); the image is not encrypted (code: 2.02 opens with plain ARM code, [B6](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#B6)) and carries no signature that we or others found ([B8](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#B8)) |
| I11 | Tools to start with | Ghidra's ARM setting, with the published [vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re) project (reported); [BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) has an emulator that boots the real 2.02 code (reported); [PORK Emulatribe 2](https://github.com/APOTHEKKER/PORK-Emulatribe-2) runs `SYSTEM.VSB` on an emulated ARM926 (reported); [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts) for the update header (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | A failed update write can leave the unit unbootable, with JTAG the only way back (reported: [Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)); SysEx function `11` writes the current pattern ([midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md#X6), documented); on BLECH units its SysEx channel can write the firmware file ([midi-undocumented.md](https://wiki.jamtronix.com/electribe-2/midi-undocumented/index.md#U1), reported) |
| I13 | How a custom build gets in | A patched `SYSTEM.VSB` through the normal SD-card update (reported: [Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to)); [Hacktribe](https://github.com/bangcorrupt/hacktribe), [BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) and [Freetribe](https://github.com/bangcorrupt/freetribe) go this way ([alternative firmware](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#alternative-firmware-and-tools)); Korg's 2.02 file undoes it (inferred), JTAG a failed write ([U2](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#U2), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Korg's MIDI Implementation (rev. 1.00) restated: notes, CCs, pattern change, the SysEx dump set, clock | [midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md) |
| S2 | Undocumented MIDI | no MIDI handler read by us; the stock image's strings show a factory test mode; what others have added is listed | [midi-undocumented.md](https://wiki.jamtronix.com/electribe-2/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips as reported by others; no memory map of our own | [hardware.md](https://wiki.jamtronix.com/electribe-2/hardware/index.md) |
| S4 | Boot and firmware update | the update file's header, length and checksum checked on 2.02's bytes; the boot chain and recovery as others decoded them; the factory test keys | [boot-and-firmware.md](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the SD-card files and the dump sizes; layouts decoded by others | [file-formats.md](https://wiki.jamtronix.com/electribe-2/file-formats/index.md) |
| S6 | Menu map | the edit menu, utilities and global pages, from Korg's manuals; the factory test mode (keys reported, page names in the code); no remote navigation on stock firmware; a panel drawing for both models | [menu-map.md](https://wiki.jamtronix.com/electribe-2/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **This unit is thoroughly opened up by others**: a patch set with a plugin VM and an emulator of the real 2.02 code ([BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe), [altstrument](https://altstrument.org/firmware/korg-electribe-2/blech-gelumpe)), the sampler patch [Hacktribe](https://github.com/bangcorrupt/hacktribe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/hacktribe)) and an open replacement firmware, [Freetribe](https://github.com/bangcorrupt/freetribe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/freetribe)) | reported |
| F2 | Main CPU a **TI AM1802 (ARM926)**, DSP an **Analog Devices Blackfin ADSP-BF523** | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| F3 | The update file `SYSTEM.VSB` is a `KORG SYSTEM FILE`: a 0x100-byte header and a 0x200000-byte application. 2.02's header gives product `E2`, version `02 02` and model ID `00 01 23` (`23`: the synth); the application opens with the ARM vector table, so it is plain little-endian ARM code, **not encrypted**, and ends in a trailer whose last word is a 16-bit checksum | code (checked on the 2.02 bytes) |
| F4 | Korg documents the whole stock SysEx set: identity, a Korg search-device reply, pattern and global dumps and requests, pattern write, and status replies, under `F0 42 3g 00 01 23` | documented |
| F5 | A **remote panel exists, but only on patched units**: [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) presses buttons, turns knobs and reads the display over [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe)'s SysEx; stock firmware has none | reported |
| F6 | **A factory test mode is in the stock firmware**, opened by keys held at power-on: switch, LED, LCD, knob, pad, memory, MIDI, card, sync and audio checks ([menu-map.md](https://wiki.jamtronix.com/electribe-2/menu-map/index.md#S14)). No service manual or schematic is public | reported ([Hacktribe wiki: Test Mode](https://github.com/bangcorrupt/hacktribe/wiki/Test-Mode)); code (the test page names are strings in 2.02) |
| F7 | **No signature**: the header alone selects the model, so the sampler's file with the synth's header installs on the synth, and patched images go in through Korg's own update. That is what makes custom firmware feasible here | reported ([Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to), [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)); code (the header's other bytes are blank, with no room for one) |

## Sources

[sources.md](https://wiki.jamtronix.com/electribe-2/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
