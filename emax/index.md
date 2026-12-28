# Emax (Emax, Emax HD, Emax SE)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emax keyboard and rack (1986), Emax HD with a hard disk, Emax SE (new software), SE HD, and the SCSI-fitted "Emax Plus". The 16-bit Emax II (1989) is a different design and is not covered |
| I3 | Firmware studied | none read. Boot ROM parts from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) and E-mu's service documents |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Summer NAMM 1986, keyboard and rack (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)); HD in 1987; SE in 1988; external SCSI in late 1988 (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax)) |
| I8 | Latest official firmware | not found by number. The SE software (1988) is the last E-mu update found, with the SCSI "Emax Plus" disk for retrofitted SE units (documented: [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c); [SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)); E-mu's test disk had to be version 2.3 or later (documented: [Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| I9 | Program storage | OS loaded from floppy at each start, over a 2732 boot EPROM (documented: service manual); the OS is larger than its 64 KB of RAM, so parts load as modules open; SCSI units take a 28-pin boot EPROM at IC13 ([V1](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#V1), [V5](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#V5), [V8](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#V8)) |
| I10 | Update path | a new OS disk, copied on with Special 1, Copy Software (documented: [U1](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#U1)); boot ROM changes by chip swap ([U4](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#U4)); the SE update disk converts a unit once ([U5](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#U5)) |
| I11 | Tools to start with | the NS32016 module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) for the NS32008 CPU (documented: service manual names the CPU); [MAME emax](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) is a skeleton with no sound; [EMXP](https://www.emxp.net/) and the [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) for disks (reported: [A2](https://wiki.jamtronix.com/emax/sources/index.md#A2), [A4](https://wiki.jamtronix.com/emax/sources/index.md#A4)) |
| I12 | Hazards | SysEx `F0 18 02 1D F7` erases all presets, sequences and samples (documented: [S9](https://wiki.jamtronix.com/emax/midi-documented/index.md#S9)); the hidden floppy write test destroys the disk's data ([H5](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#H5)); a program change on an SE HD can load a whole bank over memory (reported: [D18](https://wiki.jamtronix.com/emax/midi-documented/index.md#D18)) |
| I13 | How a custom build gets in | a modified OS disk, since the OS loads fresh at every start (inferred); the boot ROM is not rewritten, so any good disk undoes it ([U3](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#U3)); one unofficial OS for SE units, [EMAX 4.4 Loop Bar Seq](https://www.matrixsynth.com/2026/10/new-os-with-loop-bar-sequencer-for-emax.html), is reported |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for channel messages: E-mu's chart of 16 Dec 1986, MIDI set-up, Supermode, overflow; and E-mu's SysEx command set from [E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) (software 3.0, 16 Dec 1986) | [midi-documented.md](https://wiki.jamtronix.com/emax/midi-documented/index.md) |
| S2 | Undocumented MIDI | an owner's use of one documented command; song position, which the chart says is not received, is reported to work | [midi-undocumented.md](https://wiki.jamtronix.com/emax/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from E-mu's service manual, with addresses from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) | [hardware.md](https://wiki.jamtronix.com/emax/hardware/index.md) |
| S4 | Boot and firmware update | boot ROM self-tests and their LEDs, OS from floppy, **a hidden diagnostics page**, E-mu's SE update and SCSI retrofit procedures | [boot-and-firmware.md](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media; images and banks handled by other people's tools; byte layout not described here | [file-formats.md](https://wiki.jamtronix.com/emax/file-formats/index.md) |
| S6 | Menu map | every module's functions from the owner's manual 2.0, the Special and diagnostics pages in full, the SE additions; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emax/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: Master 8 (Special), then 8, which the Special menu does not list, then Yes. Seven pages: bank RAM, sample RAM, RS-422 loop-back, floppy write and verify, panel test, filter trims | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| F2 | **The boot ROM tests the unit with the panel LEDs**: all light at power-on and each goes out as its test passes; the one left lit names the fault | documented ([Emax Diagnostics and Trims](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| F3 | E-mu's SysEx (`F0 18 02 cc …`) requests and sets voice, preset and sample parameters and machine status, loads banks, erases presets or everything, and moves samples fast at 500 kbaud over the RS-422 port. It has no key press or display read | documented ([E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf)); the last sentence inferred |
| F4 | A National NS32008 at 8 MHz runs a disk-loaded OS in 64 KB, with overlays; the E-chip, a 50,000-transistor custom chip, does all sample playback, data expansion and volume shaping | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| F5 | Samples are 12-bit in and out, stored compressed about 2 to 1 by the E-chip; the default rate is 27.778 kHz | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); reported ([Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| F6 | The chart says song position is not implemented; a 1987 review found song pointers working with a tape synchroniser | documented ([Emax owner's manual 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)); reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| F7 | An owner drove filter cutoff from a fader with command `1A` (change a voice parameter); the change is heard from the next note | reported ([synth-diy.org Emax list, 2003](https://synth-diy.org/yg-archives2/group/emax/message/1567/)) |
| F9 | The **SE update** is a disk, not a chip: booted once it converts the unit ("SE updated. Please Re-boot"), then SE software is copied onto every disk; SE disks won't boot an un-updated Emax. The SE adds digital effects, spectrum synthesis, stacked presets, a global MIDI channel, HD bank loading by two program changes, and a harder test-mode entry | documented ([Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c)) |
| F10 | The **SCSI retrofit** (SE units only) swaps the boot EPROM for an HD one (IP355, 28-pin) and a timing PAL (IP356), adds an NCR 5380, and on Rev 2 CPU boards needs cuts, jumpers and an adapter board; Rev 1 boards can't take it | documented ([SCSI retrofit instructions](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions)) |
| F8 | Floppy images (`.em1`, with the OS image `emaxos.emx` beside them) on the [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/); banks read by [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471); [EMXP](https://www.matrixsynth.com/2007/06/emxp.html) converts them | reported |

Related: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md), whose sound the E-chip was designed to resemble; [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md), with the same CPU family and diagnostics scheme.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emax/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
