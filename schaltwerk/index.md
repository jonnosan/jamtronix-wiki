# Doepfer Schaltwerk

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Doepfer Musikelektronik (Gräfelfing, Germany) |
| I2 | Model(s) covered | Schaltwerk, the 19-inch 8-track MIDI pattern sequencer with 16 CV and 8 gate outputs; the 230 V version with its own supply and the export version with an external one; both main boards (27C512 EPROM, then 27C010 from autumn 1998) and the blue-LED edition |
| I3 | Firmware studied | V1.10 and V1.30, Doepfer's own files, read in part 29 Dec 2026 ([sources.md](https://wiki.jamtronix.com/schaltwerk/sources/index.md#firmware-builds-read)): their start, strings and the difference between them, and V1.30 by function: its interrupt vectors, the MIDI receive path with its real-time handlers, and the SysEx handler, very probably at `0x857A` (inferred), whose commands are not yet traced. Doepfer publishes V1.10, V1.20, V1.30 and V1.31 on its [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1997 (documented: [Doepfer's timeline](https://doepfer.de/time.htm)); V1.10 is dated 3 Apr 1997 (documented: [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)); the English manual is dated August 1997 |
| I8 | Latest official firmware | V1.30 (27C512, first board) and V1.31 (27C010, second board), dated summer 2000 (documented: [download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)) |
| I9 | Program storage | One socketed EPROM, 27C512 (64 KB) on the first board or 27C010 (128 KB) on the second (documented); a sticker on the chip gives the version ([boot-and-firmware.md](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#V1)) |
| I10 | Update path | EPROM swap: burn Doepfer's published binary into a new chip and fit it (documented); or have a dealer do it ([U1](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#U1)); no update over MIDI is documented |
| I11 | Tools to start with | Ghidra's `8051:BE:16:default` on Doepfer's binary at 0 (code), with our [quick start](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/schaltwerk/ghidra-labels.csv) for V1.30; an EPROM programmer for 27C512 or 27C010 (documented); Doepfer's Werkmap renumbers dumps (documented); no emulator found |
| I12 | Hazards | START held at power-on formats all patterns and songs after one OK (documented); a received pattern or song dump overwrites its slot, and a failed one leaves it half-written ([midi-documented.md](https://wiki.jamtronix.com/schaltwerk/midi-documented/index.md#D6)); a reversed EPROM is destroyed at switch-on (documented); a test mode is in the code, its entry not known ([B5](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#B5); code) |
| I13 | How a custom build gets in | A new EPROM in its socket (inferred from the update path); refitting the old chip undoes it (inferred); no custom firmware is known ([hardware.md](https://wiki.jamtronix.com/schaltwerk/hardware/index.md#logical-modified-firmware)) |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the dump header (shared with the [Regelwerk](https://wiki.jamtronix.com/regelwerk/index.md)), pattern, bank and song dumps, program-change selection of patterns and songs, hold controllers, the effects' note inputs, track event types and sync; no byte layout, no request message | [midi-documented.md](https://wiki.jamtronix.com/schaltwerk/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the SysEx handler is located in V1.30 (inferred) but its commands not traced; a test mode named in the code | [midi-undocumented.md](https://wiki.jamtronix.com/schaltwerk/midi-undocumented/index.md) |
| S3 | Hardware and memory map | sockets, panel and specifications from the manual and product page; CPU, chips and memory map not documented | [hardware.md](https://wiki.jamtronix.com/schaltwerk/hardware/index.md) |
| S4 | Boot and firmware update | V1.0 to V1.31 with what each changed; the EPROM swap; the power-on START format | [boot-and-firmware.md](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the fields of a track, a pattern and a song; not decoded to bytes | [file-formats.md](https://wiki.jamtronix.com/schaltwerk/file-formats/index.md) |
| S6 | Menu map | the sixteen menu buttons and the transport keys, from the manual; pages inside each menu listed, not mapped as states; a script cannot press keys or read the display | [menu-map.md](https://wiki.jamtronix.com/schaltwerk/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The SysEx header is the Regelwerk's: Doepfer ID `00 20 20`, device `12`, `20` single dump, type `01` pattern, number minus one; a bank of 32 patterns goes as 32 such blocks | documented ([header page](https://doepfer.de/pub/rw_sw_sysformat.htm), manual) |
| F2 | Program changes select patterns and songs, each on its own channel, through a table the user fills in; two controllers (64 and 66 by default) hold the arpeggio and the chord trigger | documented |
| F3 | Each track can take notes from MIDI IN 1, IN 2 or both to work as an arpeggiator, step recorder, overdub recorder, transposer or chord trigger, or chop events as a gater; track 8 can transpose the others | documented |
| F4 | The program lives in one socketed EPROM and Doepfer publishes four builds (two code versions, each for two chip sizes) with what changed; V1.30 changed only DIN-sync handling | documented |
| F5 | Doepfer's documents give no key-press, display-read or dump-request message, so the panel can't be driven remotely by documented means; the V1.30 SysEx handler is located, very probably at `0x857A` (inferred), but its commands are not yet traced; the same author's [Regelwerk](https://wiki.jamtronix.com/regelwerk/index.md) receiver takes only its documented dump | documented (what the documents hold); code (the Regelwerk); inferred (the consequence) |
| F6 | **An 8051 runs it**, by the Regelwerk's author and in its layout: each binary starts with an 8051 long jump to `0x01A0`; and the code names a `SCHALTWERK-TEST` mode that no document mentions | code |
| F7 | V1.30 differs from V1.10 in 77% of its bytes: the program was rebuilt, not patched, so the sync change can't be found by comparing bytes; V1.30's clock, start, continue and stop handlers were found by function instead ([J5](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#ghidra-quick-start)), and V1.10's are not yet | code |

Related: [Regelwerk](https://wiki.jamtronix.com/regelwerk/index.md), the fader box and smaller sequencer that reads and writes the same patterns.

## Sources

[sources.md](https://wiki.jamtronix.com/schaltwerk/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
