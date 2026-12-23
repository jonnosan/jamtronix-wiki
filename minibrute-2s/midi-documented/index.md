# Arturia MiniBrute 2S: documented MIDI implementation

## Sources

The MiniBrute 2S user manual (v1.0) and the MIDI Control Center (MCC) manual. **Neither prints a MIDI
implementation chart or a SysEx specification** — the MIDI behaviour is described only in prose, and the editable
settings are presented as MCC controls, not as wire messages. Details in [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md).

## Conventions

- Arturia's MIDI manufacturer ID is **`00 20 6B`** (three bytes). (documented)
- The modern Arturia editor protocol ("MCC v2") frames every message as
  `F0 00 20 6B <dev> 42 <cmd> <pr> <p> <c> [value…] F7`, where `<dev>` is the unit's device ID (or `7F` for
  all-call) and `42` is a fixed sub-ID. The byte-level frame is not documented by Arturia; it is read from the
  firmware and set out in [midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md). (code)

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On / Off | The pads and the step sequencer send notes; the device plays received notes | manual | documented |
| M2 | Clock + Start/Stop | Follows external MIDI clock; clock source is INT / USB / MIDI / CLK, selectable, with analog sync alongside (24 ppq over MIDI) | manual | documented |
| M3 | Mod wheel | the manual lists MIDI Control Center settings for its channel and CC number and calls CC 1 the usual choice. The 2S panel has no wheel or strip; the settings belong to the MiniBrute 2 | manual | documented (the settings); inferred (the model) |
| M4 | Transport | Can send CC or MMC (configurable). Factory values: CC 51 stop, 50 record, 54 play, on the user channel | manual + code | documented; code |
| M5 | Panel knobs | the manual lists no CC for them | manual | documented |
| M7 | Also received | pitch bend, channel pressure, and CC 123 (all notes off). Program change is ignored | code | code |
| M6 | Settings | The MCC-editable settings (channels, sync type, pad curve, scales, CV options, transport, …) are carried as SysEx and stored by MCC as opaque dumps (`.MiniBrute2` full / `.MiniBrute2_ds` settings only) | manual + code | documented |

## Where the unit differs from the documents

- The maker documents **no** SysEx and **no** implementation chart, yet the firmware has a full SysEx control
  protocol and an Identity Reply (see [midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md)). (code)
- **Transport.** With SYNC at USB or MIDI the unit follows Start, Stop, Continue, clock and song position on that port: Stop pauses,
  Continue goes on, Start while playing begins again. With SYNC at INT or CLK it ignores them and sends Start, Continue and Stop itself,
  on USB and DIN. (code; not tried on a unit)
