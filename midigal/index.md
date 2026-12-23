# MidiSizer MidiGAL

A small MIDI processor box (one MIDI IN, one MIDI OUT, an 8×2 LCD, a clickable encoder and a switch) designed by
MidiSizer as a hardware superset of the Mutable Instruments MIDIpal. It runs one firmware at a time: the stock
MIDIpal firmware, or one of MidiSizer's own (MidiArp, MidiSeq, MidiDisp and others).

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MidiSizer (designer Pete Kvitek, GitHub [kvitekp](https://github.com/kvitekp)) |
| I2 | Model(s) covered | MidiGAL; the stock [MIDIpal](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual) firmware it runs |
| I3 | Firmware studied | **none read.** Everything here comes from the designer's pages and the MIDIpal manual and source |
| I4 | Units examined | none for this write-up: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | not found |
| I8 | Latest official firmware | one version per application: MidiArp 1.14 (April 2026), MidiSeq 1.16 (December 2025) (documented: [midisizer.com](https://midisizer.com/)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the MIDIpal firmware's SysEx and clock handling, and MidiSizer's notes on its own firmwares, restated | [midi-documented.md](https://wiki.jamtronix.com/midigal/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet studied; MidiSizer's own firmwares are closed and their SysEx (other than the update) is not described | [midi-undocumented.md](https://wiki.jamtronix.com/midigal/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips and fuses, from the designer; the schematic is published | [hardware.md](https://wiki.jamtronix.com/midigal/hardware/index.md) |
| S4 | Boot and firmware update | update over MIDI with two boot loaders; firmware files published | [boot-and-firmware.md](https://wiki.jamtronix.com/midigal/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | MIDIpal settings in EEPROM, readable and writable by SysEx; MidiSizer's formats not described | [file-formats.md](https://wiki.jamtronix.com/midigal/file-formats/index.md) |
| S6 | Menu map | the MIDIpal firmware's app list and in-app navigation, from its manual; MidiSizer's firmwares only in outline | [menu-map.md](https://wiki.jamtronix.com/midigal/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Most of the device is public**: an ATmega328P at 20 MHz, a published schematic, a published test-firmware source offered as a base for new firmware, and the unmodified MIDIpal v1.4 firmware runs on it ([MidiGAL page](https://midisizer.com/midigal/), [build page](https://midisizer.com/midigal/building-midigal/)) | documented |
| F2 | **Two boot loaders with different SysEx manufacturer IDs**: the MIDIpal one and MidiSizer's own. A unit takes the update files for its own boot loader; MidiSizer ships `_pal` variants for MIDIpal-bootloader units | documented |
| F3 | Firmware is updated over MIDI IN with the encoder held at power-on, from a SysEx file or a [Web MIDI updater](https://www.kvitek.com/midisizer/midigal); owners leave 150–250 ms between packets | documented; reported (timing) |
| F4 | The stock MIDIpal firmware has a **documented SysEx settings protocol**: read and write any EEPROM block, dump everything, and **select the running app remotely** (the unit reboots into it) | documented |
| F5 | Alternative firmware is plentiful: [pichenettes/midipal](https://github.com/pichenettes/midipal) and its forks ([MachFour/midipal](https://github.com/MachFour/midipal), [Ixox/midipal](https://github.com/Ixox/midipal), [lauterzeit/midipal](https://github.com/lauterzeit/midipal)) and the designer's own [kvitekp/midigrids](https://github.com/kvitekp/midigrids) | documented; reported (forks) |
| F6 | What stays closed: the source of MidiSizer's own apps (MidiDisp, MidiArp, MidiSeq, MidiClk, MidiSync, MidiScale, MidiLFO) and of its boot loader. They ship as SysEx update files, so they are AVR images readable off line | documented; inferred (readable) |

## Sources

[sources.md](https://wiki.jamtronix.com/midigal/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
