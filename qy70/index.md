# Yamaha QY70

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha (1997) |
| I2 | Model(s) covered | the QY70, a hand-held "music sequencer": a 32-note XG tone generator, a 16-track sequencer with patterns and phrases, and a small arranger. The QY100 is its successor and shares much of the sequencer SysEx format [reported: [doffu0000/qy100-toolkit](https://github.com/doffu0000/qy100-toolkit)] |
| I3 | Firmware studied | **main-CPU mask ROM, Ver 1.10 (29 May 1997)**, 2 MB, read in Ghidra with the H8 module of [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (`h8_300h:BE:32:advanced`). Addresses in this folder are for that build. The sub-CPU ROM was not available to read |
| I4 | Units examined | one, opened on 24 Dec 2026 to read its chip markings. Everything else is an off-line read of a ROM image and of maker documents. **None of the MIDI behaviour below has been confirmed on a unit**, and the version on any particular unit may differ from the 1.10 studied |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1997 (reported) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Socketed 2 MB mask ROM for the main CPU, 27C160 pinout (code, measured 24 Dec 2026); the sub-CPU and wave ROMs are soldered and not read; user data sits in battery-backed SRAM ([F1 to F3](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#F1), [U2, U3](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#U2)) |
| I10 | Update path | None: a mask ROM with no loader (code); there is no owner-installable file ([U1](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#U1), [F4](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#F4)) |
| I11 | Tools to start with | Ghidra-Rare's H8 module on the main ROM; the [quick start](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qy70/ghidra-labels.csv); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)'s qy70 driver to run it (code); the emulation has no sub CPU ([T1, T2](https://wiki.jamtronix.com/qy70/sources/index.md#tools), [X1](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#X1)); [yamaha-qy70/qy70-tools](https://github.com/yamaha-qy70/qy70-tools) backs up songs over TO HOST |
| I12 | Hazards | One SysEx message reboots into test mode, where another erases all (code); untested on hardware ([U5](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#U5), [H3](https://wiki.jamtronix.com/qy70/menu-map/index.md#H3)); in bulk mode, `5F` dumps and clears replace or erase songs and styles without a question, and one undocumented clear erases everything (documented; code, [N1 to N7](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#N1), [H8, H9](https://wiki.jamtronix.com/qy70/menu-map/index.md#H8)); OCT DOWN + OCT UP + the leftmost black key at power-on erases user memory (code, [B2](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#B2)); the screen-dump start can overwrite stored songs (code, [H16](https://wiki.jamtronix.com/qy70/menu-map/index.md#H16)) |
| I13 | How a custom build gets in | A 27C160-class EPROM in the main ROM socket, undone by refitting the mask ROM (inferred); untried on a unit; no ROM self-check was found, and the MX29F1615 flash is reported pin-compatible (reported: [SukkoPera/OpenKickstartSwitcher](https://github.com/SukkoPera/OpenKickstartSwitcher), [U2](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#U2), [X1 to X5](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#what-a-replacement-main-rom-has-to-satisfy)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the XG tone-generator surface, the native sequencer SysEx and the identity reply, from the List Book | [midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md) |
| S2 | Undocumented MIDI | a factory **test-mode entry over SysEx**, a **screen dump** that answers only after a three-key start, and the native sequencer's **13 `5F` forms** from the code (one, clear-all, undocumented), with the bulk protocol's checksum and per-block reply; untested on hardware | [midi-undocumented.md](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md) |
| S3 | Hardware and memory map | two H8/3002 CPUs, the Yamaha SWP00 tone generator, the main-CPU memory map; from the code, one unit's main board and a [reported service-manual chip list](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); no schematic held | [hardware.md](https://wiki.jamtronix.com/qy70/hardware/index.md) |
| S4 | Boot and firmware update | a socketed mask ROM with no in-field loader; the factory test mode and its two entry paths | [boot-and-firmware.md](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage mapped; in-SRAM layout not read | [file-formats.md](https://wiki.jamtronix.com/qy70/file-formats/index.md) |
| S6 | Menu map | complete: 181 screens, jobs and dialogs, from the manual and the code; which jobs ask first and which can be undone; no remote navigation, but a gated screen dump | [menu-map.md](https://wiki.jamtronix.com/qy70/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The display can be read over MIDI, with a catch**: `F0 43 10 18 5A 01 F7` returns the screen only if the unit was switched on with OCT DOWN, OCT UP and the leftmost white key held, and that mode can overwrite stored songs. No message presses a key ([U6](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#U6)) | code; untested on hardware |
| F2 | **A factory test mode can be entered over MIDI** with a single SysEx message, `F0 43 10 18 5A 00 F7`: the handler sets a flag in battery-backed RAM and reboots, and the unit comes up in test mode. No maker document or other project describes this. It is a service path that can run destructive tests, so treat it as dangerous until proven otherwise ([U5](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#U5)) | code; untested on hardware |
| F3 | **The same test mode is reachable from the panel**: hold SONG + PATTERN + the forward (▶▶) key at power-on | reported ([Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450)) |
| F4 | **Two Hitachi H8/3002 CPUs**: a main CPU (10 MHz) running the whole panel, LCD, MIDI and sequencer out of a 2 MB mask ROM, and a sub CPU (12 MHz) with its own ROM driving the tone generator | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code (the main CPU) |
| F5 | **The tone generator is a Yamaha SWP00** (the same AWM2 engine family as the MU50), with its PCM in a separate 32 Mbit wave ROM, not in the 2 MB image studied | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F6 | **The documented MIDI is two worlds in one box**: an XG tone generator on model ID `4C`, and the QY70's own sequencer on model ID `5F` (147-byte song and pattern blocks) | documented |
| F7 | **No in-field firmware path, but the main ROM is in a socket**: the mask ROM cannot be reflashed, yet the chip lifts out without soldering, so a replacement is physically possible. The pinout is that of a 27C160 EPROM, and no ROM self-check was found ([details](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md)). Untried on a unit | code; documented; measured 24 Dec 2026 (the socket); inferred |
| F8 | **The native sequencer set is mapped from the code**: 13 forms, twelve of them the List Book's and one undocumented clear-all; all but bulk mode and its request wait for bulk mode, which is taken only on six stopped pages; the 147-byte block is one 128-byte block of user memory after 7-bit packing; the checksum is Yamaha's two's-complement rule, and each block gets an internal reply code whose wire bytes are still open ([N1 to N13](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#N1), [P1 to P8](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#P1)) | code; documented; inferred (the packing) |

## Sources

[sources.md](https://wiki.jamtronix.com/qy70/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
