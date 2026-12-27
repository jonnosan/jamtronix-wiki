# E-mu EOS Ultra series: documented MIDI implementation

What E-mu documents, restated in our own words. The Ultras run the same EOS as the Classic units, so E-mu's SysEx document
(Draft #30, for EOS 4.00) and the EOS 4.0 manual apply to both; they are restated, and checked against EOS 4.62 on a Classic, in
[e6400/midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md). This page lists what is different on an Ultra.

## Sources

E-mu, *Remote Preset Editing via MIDI SysEx*, Draft #30 (EOS 4.00); the *EOS 4.0* manual and its 4.6 and 4.7 addenda; *EOS
Technical Documents* (1999); the *Emulator 4 Ultras* comparison chart (1999). Details in [sources.md](https://wiki.jamtronix.com/eos-ultra/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 18 21 dd 55 …`: E-mu, EOS product, device ID 0–126 (`7F` any), editor designator `55` | documented (Draft #30) |
| N2 | Identity Reply | `F0 7E dd 06 02 18 01 04 mm 05 v v v v F7`; member `07` = E4XT Ultra, `08` = E6400 Ultra; the version as four ASCII characters | documented (Draft #30) |
| N3 | MIDI ports | one In, Out and Thru as standard; a second set (32 channels) on the E4XT Ultra and E-Synth Ultra, an option (D-WAM, 6862) on the E6400 Ultra and E5000 Ultra | documented (comparison chart) |
| N4 | Second MIDI port name | "MIDI B", tested by the X-MIDI key of the serial test when the D-WAM board is fitted | documented (technical documents) |

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| D1 | Editor SysEx, `55` commands | presets, voices, zones, samples, parameters by ID; parameters marked Ultra-only in the document are live only on Ultras | documented (Draft #30); reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| D2 | Word clock | supported from 4.01, Ultras only (with the D-WAM board where it is an option) | documented (software history) |
| D3 | MIDI clock | the sequencer follows MIDI clock (not MTC) | reported ([Sound On Sound, Aug 1999](https://www.soundonsound.com/reviews/emu-e4xt-ultra)) |
| D4 | SMDI | sample transfer over SCSI, as on the Classic | documented; reported ([Sound On Sound, Aug 1999](https://www.soundonsound.com/reviews/emu-e4xt-ultra)) |
| D5 | MIDI File Dump of an OS | received by the Ultra boot loader at power-on with Enter held; see [boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#firmware-update) | documented (E-Loader manual) |
| D6 | Standard MIDI files | the sequencer plays formats 0 and 1 (Jukebox) | reported ([Sound On Sound, Nov 1999](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |

## Where the unit differs from the documents

Nothing was tried on a unit here. [lentferj/eosed](https://github.com/lentferj/eosed) reports that an E4XT Ultra on 4.70 answers the
identity request as documented (member `07 05`) and that its parameter IDs match the document, worked against a real unit; the
4.70 bugs reported by [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) are in
[midi-undocumented.md](https://wiki.jamtronix.com/eos-ultra/midi-undocumented/index.md#messages) (reported).
