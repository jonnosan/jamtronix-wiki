# DigiTech Studio Vocalist

| ID | Item | Value |
|---|---|---|
| I1 | Maker | DigiTech (DOD Electronics Corporation, Sandy, Utah) (documented: [DigiTech's product page, 1997](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm)); the program EPROM's label credits IVL (reported: the [collection's note for the dump](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)) |
| I2 | Model(s) covered | the **Studio Vocalist**, a 2U vocal harmony processor and pitch corrector with four harmony outputs, a one-octave keyboard and an optional digital I/O card (documented). The later **Studio Vocalist EX** is reported to be the same unit with EX firmware 3.02 ([a seller's listing of an upgraded unit](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); it is named here, not studied |
| I3 | Firmware studied | **v1.02**, read 29 Dec 2026: the 128 KB image of the host's program EPROM, `digitech_studio_vocalist_v1-02.bin` in `digitech_studio_vocalist.zip` of the Internet Archive's [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)); the harmony DSP's own program is not in it. Mapped: banking, MIDI in and out, the SysEx header and commands, the menus' reset path |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1995: reviewed in August 1995 (reported: [Sound On Sound, Aug 1995](https://www.soundonsound.com/node/4925530)); the v1.02 EPROM label is dated 1995 (reported: the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)) |
| I8 | Latest official firmware | 3.02, the EX upgrade, by an owner's account (reported: [a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); no DigiTech document naming the last version was found |
| I9 | Program storage | One NM27C010 EPROM (128 KB) holds v1.02 (reported: the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)); banked: a fixed low 32 KB and three switchable 32 KB windows (code, [hardware.md](https://wiki.jamtronix.com/studio-vocalist/hardware/index.md#memory-map)); DigiTech sold the EX upgrade as an EPROM kit, so the chip is probably socketed (inferred) |
| I10 | Update path | EPROM swap (reported: DigiTech's EX upgrade kit put 3.02 in, [a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); the code has no loader: no SysEx command writes the program ([U1](https://wiki.jamtronix.com/studio-vocalist/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in 8051 language (code: an 8051-family host, reset `LJMP 0x002E`); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/studio-vocalist/boot-and-firmware/index.md#ghidra-quick-start); MAME has no driver for it (reported: [MAME's source tree](https://github.com/mamedev/mame/tree/master/src/mame)) |
| I12 | Hazards | the factory initialisation on the panel (code); it is reached from a menu and asks for Store before it runs; a received bulk dump (command `F`) writes user data, so dump the programs first (code: the receiver; inferred: what it overwrites) |
| I13 | How a custom build gets in | A new 27C010-class EPROM in place of the stock one (inferred: no loader in the code); refitting the original undoes it; the EX kit is DigiTech's own use of this route (reported: [a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)); no custom firmware is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: DigiTech's 1997 product page (front-panel keys sent as MIDI, notes control the vocoder, a dump compatible with the VHM5 and Vocalist II) and a review; the owner's manual and its MIDI chart were not found online in a readable copy | [midi-documented.md](https://wiki.jamtronix.com/studio-vocalist/midi-documented/index.md) |
| S2 | Undocumented MIDI | from the code: the SysEx header (DigiTech `00 00 10`, model `24`), six commands `A` to `F`, program and bulk dumps; no remote panel or display read-back | [midi-undocumented.md](https://wiki.jamtronix.com/studio-vocalist/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, converters and the panel from DigiTech's page; the 8051 host, its banking and memory map from the code; the DSP not in the image | [hardware.md](https://wiki.jamtronix.com/studio-vocalist/hardware/index.md) |
| S4 | Boot and firmware update | 1.02 read; the EX upgrade as an EPROM kit (3.02); no loader, no test mode; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/studio-vocalist/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 99 user and 99 factory programs and a song list; storage not known | [file-formats.md](https://wiki.jamtronix.com/studio-vocalist/file-formats/index.md) |
| S6 | Menu map | the panel controls only; nothing a script can press except what MIDI does | [menu-map.md](https://wiki.jamtronix.com/studio-vocalist/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The program is public and read**: v1.02, one 128 KB NM27C010 EPROM image, labelled 1995 and IVL, in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection); it is the host's program only, with the harmony DSP's code elsewhere | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)); code (what the image holds) |
| F2 | **Pitch correction is built in**: besides scalic, chordal, chromatic and vocoder harmony, it corrects a sung note to the note held on the keyboard or sent by MIDI, and passes the voice through untouched when none is held | documented ([DigiTech's page](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm), the feature); reported ([Sound On Sound, Aug 1995](https://www.soundonsound.com/node/4925530), how it works) |
| F3 | **The front panel speaks MIDI**: DigiTech lists sending front-panel key presses as MIDI for automation, and receiving the VHM5's and Vocalist II's program dumps | documented ([DigiTech's page](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm)) |
| F4 | **It is IVL's design, under DigiTech's ID**: the EPROM is labelled IVL, like the [VHM5](https://wiki.jamtronix.com/vhm5/index.md)'s; but its SysEx uses DigiTech's maker ID `00 00 10`, not IVL's `00 00 0B` as on the later [VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/index.md) | reported (the label); code (the IDs) |
| F5 | **An EX upgrade by EPROM**: DigiTech's EX kit replaced the program with 3.02; no image of 3.02 was found | reported ([a seller's listing](https://reverb.com/item/101965620-digitech-studio-vocalist-ex)) |
| F6 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |
| F7 | **SysEx is `F0 00 00 10 dd 24 cc ... F7`**: device number (`10` for any), model `24`, then one of six ASCII command letters `A` to `F`: parameter edits, a program dump out (`B`), a bulk dump in (`F`) and three more; a bad header answers `Invalid Sysex Header` on the screen | code |
| F8 | **VHM5 and Vocalist II dumps are recognised but refused** in v1.02: models `20` and `21` get a "dumps not supported" message, though DigiTech's page lists taking them in ([W1](https://wiki.jamtronix.com/studio-vocalist/midi-documented/index.md#W1)) | code; documented (the page) |
| F9 | **No hidden test mode and no remote panel**: the only special routine is a factory initialisation on the panel; the panel's moves go out as MIDI and notes, controllers and program changes come in, but no SysEx presses keys or reads the screen | code |

Related: [VHM5](https://wiki.jamtronix.com/vhm5/index.md), the first IVL Vocalist; [VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/index.md), a later IVL voice engine
read in full; [TSR-24S](https://wiki.jamtronix.com/tsr-24s/index.md), DigiTech's own SysEx conventions.

## Sources

[sources.md](https://wiki.jamtronix.com/studio-vocalist/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
