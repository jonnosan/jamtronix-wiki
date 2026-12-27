# Akai S3000XL family: undocumented MIDI

Everything accepted or sent that Akai's documents leave out. No firmware was read and nothing was sent to a unit for
this page: the S2000 rows were found and tried on an S2000 by [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), the S3000XL rows on
an S3000XL with OS 2.00 by [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md).

## Summary

The stock S2000 OS is a SCSI target with a remote front panel (key presses, the data wheel and a jump to any mode and
page) and MIDI over SCSI; it has no screen read. On the S3000XL the miscellaneous SysEx bytes include the current mode,
so a script can change mode without the panel, and several values hang the unit until it is switched off. Neither model
answers anything but its own exclusive channel.

## Messages

### SCSI remote

The stock S2000 OS 2.00 at SCSI ID 6 (the factory setting), as a processor-type target (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).

| ID | SCSI command | Function | Tag |
|---|---|---|---|
| R1 | `12` INQUIRY | answers `AKAI EMI`, `S2000 SAMPLER`, `2.00` | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| R2 | `09 00 01 00 00 00` / `09 00 00 …` | MIDI over SCSI on / off. While on, the MIDI IN socket is ignored and MIDI the OS sends goes to the SCSI buffer | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| R3 | `0C 00 nn nn nn 00` + data | MIDI bytes in | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| R4 | `0D` / `0E 00 nn nn nn 00` | how many MIDI bytes wait to go out / fetch them. The reply buffer is 256 bytes and a waiting reply is dropped after about 10 ms | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| R5 | `20 m a b c d` + 5 data bytes | **front panel**: data byte 0 is `40` + key to press, `C0` + key to release (key = row × 4 + column); bytes 1 and 2 turn the data wheel; with `m` = 2 it also jumps to the mode and page `a b c d`. Keys tried: LOAD 8, EXIT 5, SAVE 25, EFFECTS 12, GLOBAL 13 | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |

The same `09`, `0C`, `0D`, `0E` commands were tried on an S1000 ([S1000 family](https://wiki.jamtronix.com/s1000/midi-undocumented/index.md#sysex-and-samples-over-scsi)). Akai's MESA II editor talks to the S2000
over SCSI with the documented SysEx functions; its traffic is recorded in [michaelsanois/mesa2-research](https://github.com/michaelsanois/mesa2-research) (reported).

### Miscellaneous bytes and hazards (S3000XL)

| ID | Message | What happens | Tag |
|---|---|---|---|
| U1 | write miscellaneous byte 91, values 0–10 | sets the mode: 0 SINGLE, 8 GLOBAL, 9 SAVE, 10 LOAD; the others are the remaining modes, not yet named | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U2 | byte 91 = 11 | the firmware crashes: the LCD fills with a repeating `0054`, the panel is dead, a power cycle is needed | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U3 | byte 91 = 9 or 10 (SAVE, LOAD) while byte 0, the device selector, is on an empty floppy drive | a malformed reply, then no answers until a power cycle. Byte 0 starts as 0 (floppy) | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U4 | bytes 6–9, the LOAD page's type of load, written while a volume is selected | a real disk load started and the unit ended at BUSY until switched off | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U5 | effect selection FX1–FX4 | 0–204 and 239–255 accepted, 205–238 refused; 239 was acknowledged and then stopped the unit with an internal divide overflow error | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U6 | an exchange cut off half way by the sender | the unit stops answering until switched off | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| U7 | extended reads past the last item | the previous read's data, with no error ([midi-documented.md](https://wiki.jamtronix.com/s3000xl/midi-documented/index.md#where-the-unit-differs-from-the-documents)) | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |

### Discovery

| ID | Message | What happens | Tag |
|---|---|---|---|
| D1 | any request on another exclusive channel | ignored: the unit answers only on its own channel and has no broadcast address, so finding one means trying RSTAT (`F0 47 cc 00 48 F7`) on each channel. The factory channel is 0 | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| D2 | `15` SETEX | sets the exclusive channel; after it, nothing answers on the old one | documented; reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |

### Third-party firmware

| ID | Message | Function | Tag |
|---|---|---|---|
| T1 | `F0 7D 53 …` (Rosetta OS only) | a lab SysEx on a patched S2000 OS: ping, peek and poke memory, write voice-chip registers, load code; also over SCSI | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)) |

## How it was found

Not found here. [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md) disassembled OS 2.00 for the S2000 and tried the SCSI commands with an
ESP32-S3 as SCSI initiator; [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) swept SysEx values against an S3000XL and recorded each result.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the S3000XL, S3200XL and CD3000XL OS has the S2000's SCSI front panel (`20`) |
| Q2 | The mode numbers 1–7 of byte 91 |
| Q3 | Whether any stock message reads the screen |
| Q4 | Whether the units follow MIDI clock for Standard MIDI File playback |
