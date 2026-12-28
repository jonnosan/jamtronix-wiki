# Yamaha A3000, A4000 and A5000

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | A3000 (1997) and A3000 Version 2 (1998); A4000 and A5000 (1999–2000), which share one manual and one OS file family. Where a row says "A4000/A5000" it holds for both; the A5000 adds a second CPU and tone generator, two MIDI inputs and more effects |
| I3 | Firmware studied | none read; facts from Yamaha's documents and other people's published findings only. Firmware-derived facts are those of the [A-Series emulator](https://github.com/finny76/A5005-FB), for its A4000/A5000 build 1.50A |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | A3000 1997 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000), [Sound On Sound, July 1997](https://www.soundonsound.com/reviews/yamaha-a3000)); A4000/A5000 manual and MIDI data dated September–November 1999 (documented), reviewed April 2000 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)); [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000) gives 2000 |
| I8 | Latest official firmware | A3000: Version 2, a 1998 upgrade kit (reported: [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)); A4000/A5000: 1.50 (reported: [Sweetwater](https://www.sweetwater.com/sweetcare/articles/what-current-os-for-a5000/), July 2002; the [A-Series emulator's](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) image reports `V1.50A`) |
| I9 | Program storage | Flash on the A4000/A5000, ROM chips on the A3000 (reported: [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)); on the A4000/A5000 two 28F800B5 chips, a boot block below `0x040000` and the OS above it ([hardware.md](https://wiki.jamtronix.com/a5000/hardware/index.md#H3)); settings in EEPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#B4)) |
| I10 | Update path | An OS file loaded from disk with LOAD OS on the A4000/A5000 (documented); everything in memory is erased, and NO at the prompt keeps the old OS ([boot-and-firmware.md](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#U1)); COMMAND/EXIT + ASSIGNABLE + AUDITION at power-on takes an OS over MIDI, even over a corrupt one (reported: [Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers); [K2](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#K2)); the A3000 took new ROM chips, the Version 2 kit (reported: [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000); [U6](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#U6)) |
| I11 | Tools to start with | The [A-Series emulator](https://github.com/finny76/A5005-FB) runs the owner's A4000/A5000 OS file (reported); its own repository is [sneak-thief/A-Series](https://github.com/sneak-thief/A-Series); Ghidra's SuperH setting for the SH-2 (inferred from the reported CPU, [hardware.md](https://wiki.jamtronix.com/a5000/hardware/index.md#P1)); [axklib](https://github.com/tphzz/axklib) for floppies, SFS hard disks and CD-ROMs (reported); nothing found for the A3000 |
| I12 | Hazards | Bulk dumps and the switch remote overwrite or format without asking (documented); bulk dumps replace memory with Bulk Protect off ([midi-documented.md](https://wiki.jamtronix.com/a5000/midi-documented/index.md#bulk-dump)); remote key presses can reach FORMAT, DELETE or LOAD OS ([menu-map.md](https://wiki.jamtronix.com/a5000/menu-map/index.md#K5)); the Test Entry message is undescribed and untried ([midi-undocumented.md](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#U1)); F1 + ASSIGNABLE at power-on is a factory reset ([K1](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#K1)); recovery from an interrupted OS write is not documented by Yamaha, and an owner's write-up does it through the MIDI update mode ([U5](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#U5), reported: [Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)) |
| I13 | How a custom build gets in | An OS file loaded by LOAD OS, the route the A4000/A5000 offers (inferred); Yamaha's own file would undo it (inferred); no custom OS is known, see [hardware.md](https://wiki.jamtronix.com/a5000/hardware/index.md#logical-modified-firmware); whether the loader checks the file is not known; the [A-Series feasibility study](https://github.com/sneak-thief/A-Series/blob/main/docs/OPEN_FIRMWARE_FEASIBILITY.md) names the MIDI update mode as the way in (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of message families, from Yamaha's MIDI data format | [midi-documented.md](https://wiki.jamtronix.com/a5000/midi-documented/index.md) |
| S2 | Undocumented MIDI | one undescribed message in Yamaha's own chart (Test Entry); a debug monitor reported from the firmware | [midi-undocumented.md](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | A4000/A5000 chips and map reported from the emulator project; A3000 chips not found | [hardware.md](https://wiki.jamtronix.com/a5000/hardware/index.md) |
| S4 | Boot and firmware update | update paths for both generations; factory reset | [boot-and-firmware.md](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | floppy, hard disk (Yamaha's SFS) and CD-ROM, reported by [axklib](https://tphzz.github.io/axklib/) and the emulator | [file-formats.md](https://wiki.jamtronix.com/a5000/file-formats/index.md) |
| S6 | Menu map | A4000/A5000 modes and functions from the manual; a script can press every key, but cannot read the display | [menu-map.md](https://wiki.jamtronix.com/a5000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Yamaha documents a remote panel**: a SysEx "switch remote" message presses any of the panel's keys and turns the five knobs, on the A3000 and the A4000/A5000. Nothing reads the display back | documented |
| F2 | Yamaha's own chart lists a **Test Entry** message, `F0 43 10 58 7F 00 00 F7`, and describes it nowhere; on the related [QY70](https://wiki.jamtronix.com/qy70/index.md) a Yamaha test-entry message reboots into a factory test mode | documented (listed only); the comparison inferred |
| F3 | The A4000/A5000 OS is in flash and updated from a file with the panel's LOAD OS command; the A3000's is in ROM chips, so Version 2 came as a kit | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| F4 | Hard disks use Yamaha's own filesystem (SFS, signature `YAMAHA_dev3`), not FAT; floppies are FAT12 with a `YAMAHA.SYM` catalogue | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html), [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| F5 | A4000/A5000: Hitachi SH7043A (SH-2) CPU and a SWP30B tone generator; the A5000 has two of each. A jumper byte turns on a serial debug monitor in the firmware | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/README_Technical.md)) |
| F6 | **Software emulation** of the A4000/A5000 exists (the [A-Series emulator](https://github.com/finny76/A5005-FB), GPL), needing the owner's OS file; none of the A3000 was found | reported ([A-Series emulator](https://github.com/finny76/A5005-FB)) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/a5000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
