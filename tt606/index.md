# Cyclone Analogic TT-606 "Drum Drone"

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Cyclone Analogic |
| I2 | Model(s) covered | the TT-606 (an analogue 606-style drum machine). Its sibling the TT-78 runs the same RezOSDrum OS family and uses the same SysEx framing with its own product byte, so parts may apply there [inferred] |
| I3 | Firmware studied | RezOSDrum v1.0 as running on the unit. **The firmware itself was not read**: everything here comes from the unit's MIDI traffic, Cyclone's editor app (Cyclone Studio 2.0) and its captured sessions |
| I4 | Units examined | one TT-606, 22–23 Nov 2026 and after: backups taken and restored over MIDI, notes checked by ear |
| I5 | Findings as of | 15 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2016 (reported: [factmag.com](https://factmag.com/2016/12/01/cyclone-analogic-tt-606-tt-78-drum-machines)) |
| I8 | Latest official firmware | RezOSDrum v1.0, named in the 2016 manual as the current release; the power-on LEDs show which OS a unit runs (red fade-in with white blinking for v1.0) (documented); nothing newer found |
| I9 | Program storage | not known: the unit has not been opened and no firmware was read; the CPU is not identified ([hardware.md](https://wiki.jamtronix.com/tt606/hardware/index.md)) |
| I10 | Update path | A `*.tt606fw` file sent as SysEx by Cyclone's app, TAP held at power-on (documented; TAP: code); the app then sends what its code calls a reboot request ([U2](https://wiki.jamtronix.com/tt606/boot-and-firmware/index.md#U2), [M70](https://wiki.jamtronix.com/tt606/menu-map/index.md#M70)); the file's format is not read ([F3](https://wiki.jamtronix.com/tt606/boot-and-firmware/index.md#F3)) |
| I11 | Tools to start with | not known: the CPU is not identified; backups are decoded by [baskooiker/rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (reported) |
| I12 | Hazards | Restore packets sent while TAP is held overwrite the patterns (measured 22 Nov 2026); a button query with `42` in place of `40` is what the app calls a reboot request, never tried ([K4](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md#K4), code); backups carry the unit's serial number, so never share one |
| I13 | How a custom build gets in | not known: the update format is not read; the maker's route is SysEx with TAP held ([U2](https://wiki.jamtronix.com/tt606/boot-and-firmware/index.md#U2), code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the manual's RezOSDrum v1.0 chart, with one measured correction (RS/CP notes) | [midi-documented.md](https://wiki.jamtronix.com/tt606/midi-documented/index.md) |
| S2 | Undocumented MIDI | the backup/restore SysEx protocol decoded and working without Cyclone's app: framing, packing, checksum, connect, TAP unlock, the pattern and track formats | [midi-undocumented.md](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md) |
| S3 | Hardware and memory map | **not studied** | [hardware.md](https://wiki.jamtronix.com/tt606/hardware/index.md) |
| S4 | Boot and firmware update | **not studied** beyond what the manual says | [boot-and-firmware.md](https://wiki.jamtronix.com/tt606/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patterns and tracks decoded; kits and settings passed through | [file-formats.md](https://wiki.jamtronix.com/tt606/file-formats/index.md) |
| S6 | Menu map | complete for the panel, from the manual; what can be worked over MIDI instead; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/tt606/menu-map/index.md) |

## Main findings

1. **The whole backup and restore protocol**, run from a script with no Cyclone Studio: connect, request a backup,
   unlock, stream a restore; 597 of 597 packets acknowledged and the patterns confirmed on the machine
   [measured 22 Nov 2026].
2. **The machine's own write protection is TAP held**: a restore is refused unless a button query sees the TAP bit
   [measured 22 Nov 2026].
3. **The packet straight after the unlock is dropped** (Cyclone's own app loses pattern 1's fill this way), so a
   restore should start again from the first packet [measured 22 Nov 2026].
4. **Track data in a restore is ignored**, even the unit's own unmodified backup; only patterns load [measured 22 Nov 2026].
5. **The manual has RS and CP swapped**: note 37 plays the clap, 39 the rimshot [measured 22 Nov 2026].
6. **Backups carry the unit's serial number** in every packet, and a restore checks it; never share a backup file.

The framing, packing and pattern bit map were first worked out by
[rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT); what is ours is the connect and unlock
sequence, the restore behaviour, the track format and the corrections, each confirmed on a unit.

## Sources

[sources.md](https://wiki.jamtronix.com/tt606/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
