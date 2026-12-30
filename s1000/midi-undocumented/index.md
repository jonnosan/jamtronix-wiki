# Akai S1000 family: undocumented MIDI

Everything accepted or sent that the documents read here leave out. The S1000's 4.40 image was read for this page, so
far on its transmit side only; the message rows below are other people's findings, or our inference from one.

## Summary

The SysEx set travels over SCSI as well as over MIDI, with a raw, faster path for sample data; a script on a SCSI
initiator can drive the documented editor commands without a MIDI cable. Several rules of the SysEx set (duplicate
names, program 255, the sample rates) are side effects worth knowing before writing to a unit. No remote front panel,
no screen read and no memory peek or poke is known on stock firmware. In our read of 4.40 the SysEx transmit side is mapped
(below); the receive side, where an S950-style peek or poke would show, is not yet traced, so neither is ruled out.

## Messages

### SysEx and samples over SCSI

Tried on an S1000 at SCSI ID 6 by [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md), with SCSI2Pi as the initiator; `nn nn nn` is a byte count, most significant first.

| ID | SCSI command (6 bytes) | Function | Tag |
|---|---|---|---|
| U1 | `09 00 01 00 00 00` | MIDI over SCSI on | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U2 | `09 00 01 01 00 00` | raw ("bulk") sample transfer on | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U3 | `09 00 00 00 00 00` | back to normal MIDI | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U4 | `0C 00 nn nn nn 00` + data | sends a SysEx message to the sampler | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U5 | `0D 00 00 00 00 00` | returns how many reply bytes wait, in three bytes | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U6 | `0E 00 nn nn nn 00` | reads the waiting reply | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| U7 | `0D`, `0E`, `0C` with the last byte `80` | the same for raw 16-bit little-endian sample data, in bytes; the SysEx request that starts it counts sample frames | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |

The same commands, from the stock S2000 OS, are listed in the [S3000XL family's page](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#scsi-remote), and an
earlier Linux implementation is the [lakai](https://sources.debian.org/src/lakai/0.1-3/lakai.c/) library. Akai's own document set read here does not describe them; whether
an Akai SCSI document does is not known (inferred).

### Side effects of the documented messages

| ID | Message | What happens | Tag |
|---|---|---|---|
| U8 | PDATA or SDATA with the name of an item already in memory | the old item is deleted first | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| U9 | KDATA for program 255 | the keygroup goes into the program made last | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| U10 | PDATA that creates a program | dummy keygroups are made, to be filled at once with KDATA | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| U11 | SDATA replacing a sample | its length field has to match the existing sample | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| U12 | a standard sample dump at a rate other than 44,100 or 22,050 Hz | kept by a tuning offset, as those two are the only native rates; up to 63 filler words may be added at the start | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |
| U13 | sample names ending `-L` and `-R` | the pair is treated as one stereo sample by the editing pages | reported ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)) |

### What 4.40 sends

| ID | Item | Value | Tag |
|---|---|---|---|
| U14 | Header builder (`0xE39B`) | `F0 47 cc op 49`: Akai's ID, the exclusive channel (from RAM, one of two places by a flag), the function code, then `49` (the bytes `B4 F0` at `0xE39B`, `B4 47` at `0xE3A0`, `B4 49` at `0xE3BC`). Akai's document gives `48` as the S1000's model byte ([V1](https://wiki.jamtronix.com/s1000/midi-documented/index.md#V1)); 4.40's transmitter writes `49`. What `49` means is open until the receive parser is traced (Q6) | code; `48` documented |
| U15 | Numbers | 14-bit values go as two 7-bit bytes, low first (`0xEB84`); blocks go as 7-bit groups ending `F7` (`0xE33D`) | code |

## How it was found

The transmit rows (U14, U15) are from our reading of the 4.40 image in Ghidra, from the MIDI send routine (`0x82B5`) back to its callers. The rest was not found here: it collects others' work. The SCSI commands were captured and replayed against an S1000 by
[HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md); the side effects are notes in Frank Neumann's transcription on
[lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html), from Akai's document.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether stock S1000 firmware has a SCSI front-panel command like the S2000's `20` command ([S3000XL family](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#scsi-remote)) |
| Q2 | Whether the S1000 answers a Universal Identity Request |
| Q3 | What CASPACK (`1D`) does |
| Q4 | Whether the S1100 and S1100EX use the model byte `48` too |
| Q5 | Whether MIDI clock, start and stop do anything; the documents read here don't say |
| Q6 | What the model byte `49` that 4.40 writes (U14) means beside the documented `48`: a later format byte, an S1100 value, or one the receiver also takes; it turns on the receive parser's compare |
| Q7 | The receive side of 4.40: its function-code table, and whether it has an S950-style peek, poke or execute |
