# DigiTech VHM5 Vocalist

| ID | Item | Value |
|---|---|---|
| I1 | Maker | DigiTech (DOD Electronics Corporation), designed with IVL Technologies of Canada and made in Canada (documented: [DigiTech's VHM5 manual](https://web.archive.org/web/20050129122848/http://digitech.com/ftp_mirror/PDFs/Discontinued%20Products/Manuals/VHM5.pdf), introduction and rear panel) |
| I2 | Model(s) covered | the **VHM5 Vocalist**, a desktop five-part vocal harmony processor (the voice plus four harmonies) with a one-octave keyboard, a vocoder mode and automatic and manual pitch correction (documented). Later Vocalists (Vocalist II, [Studio Vocalist](https://wiki.jamtronix.com/studio-vocalist/index.md)) are other designs, not covered |
| I3 | Firmware studied | program **v1.02** and **v1.09**, read 29 Dec 2026 ([sources.md](https://wiki.jamtronix.com/vhm5/sources/index.md#firmware-builds-read)): the CPU, the MIDI receiver, the SysEx frame, commands and dump layout, and the difference between the two; v1.02 is the one mapped in detail. The DSP's two 1 KB microcode ROMs (1.00A, 1.00B) are public too, in the same zip `digitech_vhm-5.zip` of the Internet Archive's [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection), and were not read. DigiTech's manual is for version 1.0 |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1991: the manual's MIDI chart is dated June 1991 (documented); reviewed October 1991 at about £899 (reported: [Sound On Sound, Oct 1991](https://www.muzines.co.uk/articles/digitech-vhm5/7504)) |
| I8 | Latest official firmware | 1.09, the newest seen (reported: the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)); no DigiTech document naming it was found |
| I9 | Program storage | A 27C512 EPROM, 64 KB, the whole 8051 code space with no banking (code); the DSP runs microcode from two CY7C281 PROMs at U24 and U25 (reported: the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)); sockets not known |
| I10 | Update path | EPROM swap (inferred: two program versions exist as EPROMs); the code has no loader, and no SysEx command takes code ([U1](https://wiki.jamtronix.com/vhm5/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's `8051:BE:16:default` on the 64 KB image at 0 (code); full coverage needs a disassembly pass beyond auto-analysis ([J6](https://wiki.jamtronix.com/vhm5/boot-and-firmware/index.md#J6)); our labels are in the [Ghidra quick start](https://wiki.jamtronix.com/vhm5/boot-and-firmware/index.md#ghidra-quick-start); MAME has no driver (reported: [MAME's source tree](https://github.com/mamedev/mame/tree/master/src/mame)) |
| I12 | Hazards | Restore Factory Programs overwrites user programs 1–128 (documented); a received bulk dump (command `40`) loads all 128 programs, and a single dump (`41`) one, with no request or confirmation (code); the user memory's battery is not described ([K1](https://wiki.jamtronix.com/vhm5/menu-map/index.md#K1)) |
| I13 | How a custom build gets in | A new 27C512 in place of the program EPROM, built for the 8052 at address 0 (code: the map; inferred: the route); refitting the original undoes it; dump the user programs over MIDI first (documented: the MIDI Dump page); no custom firmware is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what DigiTech published: the MIDI chart (June 1991, version 1.0), the MIDI Parameters page, program-change and note maps for key and variation, chord recognition, controller assignment and the dump; SysEx is marked sent and received but its bytes are not given | [midi-documented.md](https://wiki.jamtronix.com/vhm5/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx frame `F0 00 00 10 dd 20 cc pp`, its four commands and the dump's encodings, from the code; two parameter-write commands the manual doesn't list; harmony notes sent as MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/vhm5/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, panel and specifications from the manual; the CPU (8052 class), its interrupts and the memory map from the code; the microcode PROMs from the dump's note | [hardware.md](https://wiki.jamtronix.com/vhm5/hardware/index.md) |
| S4 | Boot and firmware update | 1.02 and 1.09 read: 1.09 is a full rebuild that adds Anti-Feedback; the start from the code; no test mode; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/vhm5/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 128 editable and 128 factory programs, four variations each, 128 song lists of 32 steps; not decoded | [file-formats.md](https://wiki.jamtronix.com/vhm5/file-formats/index.md) |
| S6 | Menu map | the program screen, the Program Edit and Utility loops and the MIDI sub-menus, from the manual's menu maps; programs and bypass by MIDI, no key press or display read | [menu-map.md](https://wiki.jamtronix.com/vhm5/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two firmware builds and the DSP microcode are public**: program v1.02 (labelled 1991, IVL) and v1.09 on 27C512 EPROMs, and two 1 KB CY7C281 microcode PROMs, in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)) |
| F2 | **A microcoded DSP**: the sound is made by a processor that runs from two small fast PROMs, not a stock DSP chip, like IVL's earlier IPS-33 harmony machine, whose two microcode PROMs are reported to run 256 instructions per sample at 8 MHz | reported (the PROMs: the [VHM5 note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt) and the [IPS-33 note](https://archive.org/download/vintage-synth-firmware-collection/digitech_ips-33.zip/digitech_ips33.txt)); inferred (a custom DSP); documented (IVL and DigiTech made both, the manual's introduction) |
| F3 | **Pitch correction, automatic and manual**: automatic moves the sung note to the nearest tone of the chosen scale; manual moves it to the note held on the keyboard or sent by MIDI, and passes it unchanged when none is held | documented |
| F4 | **MIDI picks key and variation three ways**: by program change (48 numbers: 4 variations × 12 keys), by single notes (C3–B6: 4 octaves for the 4 variations) or by reading chords played on a keyboard, with a keyboard split | documented |
| F5 | **SysEx is sent and received** (the chart), for the program dump, one program or all; DigiTech gives no bytes, and the code shows them ([F8](#F8)) | documented; code |
| F6 | **Program change 256 bypasses the harmonies**, and program changes in and out can be re-mapped | documented |
| F7 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |
| F8 | **The SysEx frame is DigiTech's**: `F0 00 00 10 dd 20 cc pp … F7`, maker ID `00 00 10`, device number in the low nibble, model `20` for the VHM5, then a command and a program number; the receiver checks the maker ID, device and model before the command | code |
| F9 | **Four commands, and no request**: `40` loads a bulk dump (128 programs), `41` one program, and `00` and `01` write a value into one parameter location, which the manual doesn't list; nothing asks the unit for a dump or an identity, so dumps go out only from the MIDI Dump page | code |
| F10 | **The CPU is an 8052-class 8051**: Timer 2 makes the 31,250 baud MIDI clock; the program is one flat 64 KB image | code |
| F11 | **1.09 is a full rebuild of 1.02**: 54,281 of the 65,536 bytes differ; it adds an Anti-Feedback function and IVL's credit strings; the SysEx frame, commands and dump format are the same in both | code |
| F12 | **No test mode and no remote panel**: no test, service or calibration code or text; start-up reads no keys; no SysEx presses a key or reads the display. The unit sends its harmony voices as notes and its program changes on two channels | code |

Related: [Studio Vocalist](https://wiki.jamtronix.com/studio-vocalist/index.md), which DigiTech says takes the VHM5's dumps (its v1.02 code refuses them: [F8](https://wiki.jamtronix.com/studio-vocalist/index.md#F8)); [VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/index.md),
a later IVL engine read in full; [TSR-24S](https://wiki.jamtronix.com/tsr-24s/index.md), DigiTech's own SysEx conventions.

## Sources

[sources.md](https://wiki.jamtronix.com/vhm5/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
