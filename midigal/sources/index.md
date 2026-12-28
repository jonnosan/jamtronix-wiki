# MidiSizer MidiGAL: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MidiGAL page, with the designer's answers in its comments | read 2026 | [midisizer.com/midigal](https://midisizer.com/midigal/) | hardware, firmware list, boot loaders |
| D2 | Building MidiGAL | read 2026 | [midisizer.com/midigal/building-midigal](https://midisizer.com/midigal/building-midigal/) | CPU, fuses, ISP header, update procedure |
| D3 | MidiGAL schematic | 2015 | [midigal_sch.pdf](https://midisizer.com/wp-content/uploads/2015/03/midigal_sch.pdf) | parts |
| D4 | Firmware pages: MidiDisp, MidiSeq, MidiArp | read 2026 | [MidiDisp](https://midisizer.com/midigal/mididisp/), [MidiSeq](https://midisizer.com/midigal/midiseq-sequencer/), [MidiArp](https://midisizer.com/midiarp/) | firmware functions |
| D5 | MIDIpal manual (Mutable Instruments, HTML archive) | firmware v1.4 era | [manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual), [firmware archive](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/firmware) | SysEx, clock, apps, update |

## Firmware builds read

None.

## Tools

| ID | Tool | Use |
|---|---|---|
| L1 | [Web MIDI updater](https://www.kvitek.com/midisizer/midigal) | sends MidiGAL firmware (the designer's) |
| L2 | `tools/hex2sysex/hex2sysex.py` in [pichenettes/midipal](https://github.com/pichenettes/midipal) | turns a build into an update file |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [pichenettes/midipal](https://github.com/pichenettes/midipal) | the MIDIpal firmware source the MidiGAL runs (no licence detected) |
| A2 | [pichenettes/avril](https://github.com/pichenettes/avril) | the AVR library it is built on; the designer's fork [kvitekp/avril](https://github.com/kvitekp/avril) |
| A3 | [MachFour/midipal](https://github.com/MachFour/midipal) | a MIDIpal fork with changes of its own (9 commits ahead) |
| A4 | [Ixox/midipal](https://github.com/Ixox/midipal) | a MIDIpal fork ported to a 2×16 LCD |
| A5 | [lauterzeit/midipal](https://github.com/lauterzeit/midipal) | a MIDIpal fork with Song Position changes |
| A6 | [kvitekp/midigrids](https://github.com/kvitekp/midigrids) | MidiGrids for the MidiGAL, by the designer (source only) |
| A7 | [kvitekp/midi2trigger](https://github.com/kvitekp/midi2trigger) | the designer's ATmega328 MIDI-to-trigger firmware |
| A8 | [elektronauts: "Anybody using MidiGAL?"](https://www.elektronauts.com/t/anybody-using-midigal/50068) | owners' notes |
| A9 | [fredguile/midipal](https://github.com/fredguile/midipal) | a MIDIpal fork, "custom firmware 1.5" (21 commits ahead): the channel filter also passes or blocks Start, Stop and Continue |
| A10 | [Midipal on the Arduino Nano](https://handeyeco.github.io/tech-blog/nano-midipal) | Independent write-up of porting MIDIpal firmware: ATmega328P with 20 MHz assumed vs 16 MHz Nano, the `muboot.hex` MIDI bootloader needs ICSP, fuse changes |
