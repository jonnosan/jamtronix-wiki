# Akai S1000 family: undocumented MIDI

Everything accepted or sent that the documents read here leave out. No firmware was read for this page: every row is
someone else's finding, or our inference from one.

## Summary

The SysEx set travels over SCSI as well as over MIDI, with a raw, faster path for sample data; a script on a SCSI
initiator can drive the documented editor commands without a MIDI cable. Several rules of the SysEx set (duplicate
names, program 255, the sample rates) are side effects worth knowing before writing to a unit. No remote front panel,
no screen read and no memory peek or poke is known on stock firmware.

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

## How it was found

Not found here: this page collects others' work. The SCSI commands were captured and replayed against an S1000 by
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
