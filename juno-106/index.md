# Roland Juno-106

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the Juno-106, a 61-key six-voice synthesizer with DCOs (documented). Relatives not covered here: the Juno-106S and HS-60, versions with built-in speakers (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_Juno-106)), and the MKS-7 Super Quartet module, which [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) runs in the same driver and whose bass section uses the same 80017 chip (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_Juno-106)) |
| I3 | Firmware studied | the CPU board's v5 and module board's v2 EPROM images, from a public firmware collection (the same as MAME's set); v5 read for its MIDI receive only. Two programs: the CPU board's (IC1 with an external EPROM at IC2, or a mask-ROM CPU) and the module board's (IC29, with EPROM IC37 or a mask-ROM CPU) (documented: service notes). [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)'s juno106 set names `v5 a_5.ic2` and `v2 b_2.ic37`, 8 KB each (reported) |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | February 1984 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_Juno-106)); the service notes' first edition is dated 31 Jul 1984 (documented) |
| I8 | Latest official firmware | not found; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)'s set is labelled v5 (CPU board) and v2 (module board) (reported) |
| I9 | Program storage | Two NEC CPUs, each a µPD7810 with a 2764 EPROM or a µPD7811 with its program inside (documented); see [V1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#V1) and [V2](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#V2) |
| I10 | Update path | None for owners: Roland changed EPROMs or CPUs (documented: the service notes' parts change notes); see [U1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra with the community uPD78xx module, or MAME's unidasm; MAME's juno106 is a skeleton, no sound (reported); see [V3](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#V3); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | Loading from tape overwrites a whole bank group when protect is off (documented); see [K1](https://wiki.jamtronix.com/juno-106/menu-map/index.md#K1) |
| I13 | How a custom build gets in | On a µPD7810 board, a new 2764 in IC2 or IC37 (inferred from the service notes); undone by refitting the original EPROM; see [U2](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#U2) |
| I14 | Presets | 128 patches in two bank groups, A and B, of 8 banks × 8 (documented) |
| I15 | Processor | two NEC µPD7810G or µPD7811G at 12 MHz: master on the CPU board, slave on the module board (documented: service notes) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the owner's manual's MIDI implementation: the three MIDI functions, channel messages, and the three SysEx messages `30`, `31` and `32` with the parameter table | [midi-documented.md](https://wiki.jamtronix.com/juno-106/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: the v5 program takes only the documented SysEx; two behaviours reported by [williamweston/jamrouter](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt) are in midi-documented.md | [midi-undocumented.md](https://wiki.jamtronix.com/juno-106/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, CPU ports and the voice path from the service notes; both CPUs' maps from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) | [hardware.md](https://wiki.jamtronix.com/juno-106/hardware/index.md) |
| S4 | Boot and firmware update | the program chips, the documented test mode (KEY TRANSPOSE at power-on), chip swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery RAM, tape; the 18-byte patch record as sent in SysEx | [file-formats.md](https://wiki.jamtronix.com/juno-106/file-formats/index.md) |
| S6 | Menu map | complete for the owner's manual and the service test mode; no script can press keys or read the display | [menu-map.md](https://wiki.jamtronix.com/juno-106/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A test mode**: switch on holding KEY TRANSPOSE. The BANK buttons then load fixed settings for the adjustments, POLY 1 and 2 choose unison, non-rotary or rotary assignment, MIDI CH sets the D/A output to 0 V, and the SAVE and VERIFY lights show the MIDI function switch ([K1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#K1)) | documented (service notes) |
| F2 | **Every panel control is on the wire**: with the MIDI function switch on III, moving a slider or switch sends `F0 41 32 0n pp vv F7`, and the same message received sets it, so the whole sound can be played from MIDI ([X3](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#X3)) | documented (owner's manual) |
| F3 | Choosing a patch sends its 18 values as `F0 41 30 0n pp …`, and MANUAL sends the panel as `F0 41 31 0n 00 …`; there is no dump request and no bulk dump over MIDI, only the tape interface ([X1](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#X1), [X2](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#X2)) | documented (owner's manual) |
| F4 | Two µPD7810/7811 CPUs at 12 MHz share the work: the master reads keys, panel and MIDI and sends the slave key and parameter data over a 31.25 kbaud serial line it also uses for MIDI OUT; the slave runs the envelopes, LFO, two 8253 timers for the DCOs and a 12-bit D/A for the CVs ([H1](https://wiki.jamtronix.com/juno-106/hardware/index.md#H1), [H2](https://wiki.jamtronix.com/juno-106/hardware/index.md#H2)) | documented (service notes) |
| F5 | Each voice is one A1QH80017A (VCF and VCA in one chip) and half of an MC5534A wave generator ([H6](https://wiki.jamtronix.com/juno-106/hardware/index.md#H6), [H7](https://wiki.jamtronix.com/juno-106/hardware/index.md#H7)) | documented (service notes) |
| F6 | Changing patch sends two patch messages, the old patch and then the new one; and the last note-off is sent as All Notes Off ([W1](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#W1), [W2](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#W2)) | reported ([williamweston/jamrouter](https://github.com/williamweston/jamrouter/blob/master/doc/juno-106.txt)) |

## Sources

[sources.md](https://wiki.jamtronix.com/juno-106/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
