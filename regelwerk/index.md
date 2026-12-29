# Doepfer Regelwerk

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Doepfer Musikelektronik (Gräfelfing, Germany) |
| I2 | Model(s) covered | Regelwerk, the 19-inch MIDI fader box with an 8-track pattern sequencer and 8 CV / 8 gate outputs; both main boards (the first, with a 27C512 EPROM, to autumn 1998; the second, with a 27C010, after it), both fader types (Radiohm, then ALPS) and the blue-LED edition |
| I3 | Firmware studied | V1.70 and V1.71, Doepfer's own files, read 29 Dec 2026 ([sources.md](https://wiki.jamtronix.com/regelwerk/sources/index.md#firmware-builds-read)); the V1.70 code disassembled for its start, SysEx receiver and dump builder. Doepfer publishes V1.70 and V1.71 (the same code for the two EPROM sizes) on its [download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm); addresses here are V1.70's; this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1998 (documented: [Doepfer's timeline](https://doepfer.de/time.htm)); the first listed software, V1.10, is dated 11 May 1998 (documented: [download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)); reviewed February 1999 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| I8 | Latest official firmware | V1.70 (27C512, first board) and V1.71 (27C010, second board), both dated 30 Jul 1999 (documented: [download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) |
| I9 | Program storage | One socketed EPROM on the main board, 27C512 (64 KB) or 27C010 (128 KB) by board (documented); the main board is the one carrying the MIDI and sync sockets ([boot-and-firmware.md](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#V1)); V1.3 used 65,004 of the first board's 65,535 bytes (documented: [mailing-list summary](https://doepfer.de/faq/rw_faq.htm)) |
| I10 | Update path | EPROM swap: burn Doepfer's published binary into a new chip and fit it (documented); Doepfer also offered to reprogram a sent-in EPROM for bug fixes; no update over MIDI on either board, Doepfer says (documented: [mailing-list summary](https://doepfer.de/faq/rw_faq.htm); [U1](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's `8051:BE:16:default` on Doepfer's binary at 0 (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#ghidra-quick-start); an EPROM reader and programmer for 28-pin 27C512 or 32-pin 27C010 (documented); Doepfer's Windows tools for dumps, the [Regelwerk Editor](https://doepfer.de/pub/regelwrk/RegelwerkEditor.htm) and Werkmap (documented); no emulator found |
| I12 | Hazards | START held at power-on formats all user memory after one OK (documented); a received preset or pattern dump overwrites its slot without asking; a reversed EPROM is destroyed at switch-on, and Doepfer warns that preset memory may be damaged during the swap, so dump first ([boot-and-firmware.md](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#U2)); editing a chunk dump's bytes other than its two number bytes can corrupt the memory manager (documented: [header page](https://doepfer.de/pub/rw_sw_sysformat.htm)); a test mode is in the code, its entry not known ([B6](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#B6); code) |
| I13 | How a custom build gets in | A new EPROM in the main board's socket (inferred from the update path); refitting the old chip undoes it (inferred); no custom firmware is known ([hardware.md](https://wiki.jamtronix.com/regelwerk/hardware/index.md#logical-modified-firmware)) |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the dump header and its three block types, the transmit and receive behaviour, sync and real-time, the fader, key and string events and the five MIDI-input modes; no full byte layout and no dump request | [midi-documented.md](https://wiki.jamtronix.com/regelwerk/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: V1.70's receiver takes only the documented dump; a test mode named in the code | [midi-undocumented.md](https://wiki.jamtronix.com/regelwerk/midi-undocumented/index.md) |
| S3 | Hardware and memory map | sockets, panel and specifications from the manual; CPU, chips and memory map not documented | [hardware.md](https://wiki.jamtronix.com/regelwerk/hardware/index.md) |
| S4 | Boot and firmware update | every listed version V1.10 to V1.71 with its changes; the EPROM swap; the power-on START format; the test mode in the code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the fields of a preset, a pattern and a snapshot with their defaults; not decoded to bytes | [file-formats.md](https://wiki.jamtronix.com/regelwerk/file-formats/index.md) |
| S6 | Menu map | the sixteen menu buttons and the transport keys, from the manual; pages inside each menu listed, not mapped as states; a script cannot press keys or read the display | [menu-map.md](https://wiki.jamtronix.com/regelwerk/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Doepfer published the **dump header**: `F0 00 20 20 12 00 20 tt nn …`, Doepfer's ID `00 20 20`, device `12` shared with the [Schaltwerk](https://wiki.jamtronix.com/schaltwerk/index.md), `20` single dump, type `01` pattern, `03` chunk (a preset's strings and names), `04` preset, `nn` the slot minus one | documented ([header page](https://doepfer.de/pub/rw_sw_sysformat.htm)) |
| F2 | A preset goes out as two blocks: a fixed one of 1,034 bytes (the manual says 1,035) and a chunk whose length follows the strings; with no strings the chunk is empty or not sent | documented ([mailing-list summary](https://doepfer.de/faq/rw_faq.htm), manual) |
| F3 | Patterns use the Schaltwerk's format, so either unit stores the other's patterns; fields the Regelwerk can't edit are carried | documented |
| F4 | The program lives in one **socketed EPROM** and Doepfer publishes the binaries (V1.70/V1.71) with a **changelog from V1.10**; V1.3 had filled the 64 KB chip, which is why the second board takes a 27C010 | documented |
| F5 | Each fader can take incoming MIDI that matches its event and act on it: overdub or multiply velocity, set the fader's stored value from outside (a total recall), or hook on; strings of up to 30 bytes go out on faders, keys, preset recall and the transport keys | documented |
| F6 | Doepfer's documents give no key-press or display-read message and no dump request, so the menus can't be driven remotely by documented means; V1.70's SysEx receiver, in the path traced, matches the documented dump header and no other command was found there | documented (what the documents hold); code (the receiver); inferred (the consequence) |
| F7 | **An 8051 runs it**: each binary starts with an 8051 long jump to `0x01A0`, with the serial (MIDI) and timer interrupts at their standard places; the exact part, very probably an 80C32 with external ROM, is not known | code; inferred (the part) |
| F8 | **An undocumented test mode**: the code names a `REGELWERK -TEST`, beyond the documented START format; how it is entered and what it offers were not traced | code |
| F9 | Dumps carry **no checksum**; in the receive path traced the only command is `20`, the documented dump, and no dump request is documented or was found | code |

Related: [Schaltwerk](https://wiki.jamtronix.com/schaltwerk/index.md), its larger sibling sharing the SysEx header and pattern format.

## Sources

[sources.md](https://wiki.jamtronix.com/regelwerk/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
