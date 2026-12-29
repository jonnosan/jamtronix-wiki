# Novation A-Station

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation (2001) |
| I2 | Model(s) covered | the A-Station rack synth. The firmware also accepts a second product ID, very probably the K-Station's (the keyboard version), so some of this may apply there [code; inferred] |
| I3 | Firmware studied | **OS 2.1.02** (2005, the last), decoded from Novation's own update file. All firmware addresses are for that build. The factory OS 1.0.06, sent by the unit itself, was compared where it matters |
| I4 | Units examined | one A-Station, updated from OS 1.0.06 to 2.1.02 on 5 Dec 2026, running our [OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md) from 24 Dec 2026 and OS 3.0.05 since 26 Dec 2026. Its whole flash has been read; the factory-OS send, the demo song and the panel were tried on it. Findings tagged *code* only are untried |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2001 (reported) |
| I8 | Latest official firmware | OS 2.1.02 (2005) (documented: [downloads.focusrite.com](https://downloads.focusrite.com/novation/synthesisers-legacy/station)) |
| I9 | Program storage | Flash (reported), 256 KB (measured 24 Dec 2026); the OS runs from a copy in RAM; flash holds a factory OS at `0x200000` and the updated OS at `0x210000`, and the boot copies the newest valid one ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#F3)) [code] |
| I10 | Update path | A SysEx update file over MIDI, into a loader started by keys held at power-on (documented); the loader is in the factory OS image ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#U10)) [code]; 98 messages 250 ms apart worked ([U5](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#U5)) [measured 5 Dec 2026] |
| I11 | Tools to start with | Ghidra with the H8/300H module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) [code]; in advanced mode; the update file's packing and sums are decoded ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#the-update-file)) [code]; the unit sends its factory OS out of MIDI OUT ([U9](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#U9)) [measured 24 Dec 2026] |
| I12 | Hazards | Received dumps overwrite memory without asking, with memory protect off; [menu-map.md](https://wiki.jamtronix.com/a-station/menu-map/index.md#H13) (documented; code); nothing in the OS can overwrite the factory OS ([F7](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#F7)) [code]; an image of more than 143 blocks puts its sum on the OS-identity page (M8) and the boot after next falls back to the factory OS ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md#M5)) [code] |
| I13 | How a custom build gets in | An OS update file through the stock loader [measured 24 Dec 2026]; as [OS 3.0.05](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md#installing) does; undone by sending Novation's 2.1.02 file the same way, or by the factory-OS restore ([K2](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md#K2)) [code] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the user guide and the OS 2.1.02 notes, with several measured corrections | [midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md) |
| S2 | Undocumented MIDI | both directions read from the code: every CC and NRPN received through one map, the SysEx types, the transport; **everything the unit transmits** and when; a hidden factory-OS send; live versus stored globals | [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU confirmed from the code (H8/300H); chips reported from [polynominal.com's photos](https://www.polynominal.com/novation-a-station/index.html); image layout, the running memory map (flash, RAM, banks), the MIDI input and output paths and the sound DSP's program and host link mapped | [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md) |
| S4 | Boot and firmware update | the boot, the power-on keys, the loader (inside the OS image) and the update file, with its checksums, read from the code | [boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the flash banks, programs and globals, **the demo song** (a Standard MIDI File, with the player's rules) and what the 2.1.02 update does to the factory banks | [file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md) |
| S7 | Patched firmware | **OS 3.0.03 to 3.0.05** (ours): a SysEx monitor (peek, poke, call, play/stop, keys, panel, knob) and demo-player features; from 3.0.04 DSP programs of your own; on one unit and tested. A browser patcher and its source for 3.0.05 | [os-3.0.05.md](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md) |
| S6 | Menu map | complete: all 99 menu pages, the modes and the power-on functions, from the code and the manual; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/a-station/menu-map/index.md) |

## Main findings

1. **NRPN 104–107 edit one bit-field of a packed parameter** without resending the others: the value carries the
   field number and its new setting [code].
2. **CC 90 sets Distortion Level**, which the manual says has no CC; CC 113 and NRPN 24–26 reach program bytes the
   manual calls reserved [code].
3. **CC 121 (Reset All Controllers) does nothing**, though the manual lists it as received [code].
4. **Start is the only transport message used**: Stop, Continue, Song Position and Song Select are ignored [code].
5. **Dump requests need the bank and program bytes**, even for the globals, or there is no reply; and a program
   is stored only with control byte 1 [measured 5–6 Dec 2026].
6. **OS 1.0.06 ignores every dump request**; OS 2.1.02 answers them [measured 5 Dec 2026].
7. **The OS runs from RAM**: flash holds the **factory OS**, which nothing in the OS can overwrite, and the
   updated OS; the boot copies the newest valid one to RAM, checking a 32-bit word sum [code].
8. **Hold DEMO at power-on** (then MODE SELECT with it, release, MODE SELECT): an undocumented **factory-OS restore**
   [code].
9. **MIDI Tx channel mode, buttons 4 and 6 held**: the unit **sends its factory OS out of MIDI OUT** as an update
   file [code].
10. **The globals dump sends the stored globals, not the live ones**, and globals are stored only on leaving the
    mode: an NRPN to a global takes effect but doesn't show in a dump until then [code].
11. The OS update file is fully decoded: every block carries its word sum, and the end message the whole image's
    [code: checked against the file].
12. **Every panel edit is sent as the same CC or NRPN the unit receives** (the transmit table is the exact inverse of
    the receive map), only when the value changes; packed parameters go out as the whole byte. So the panel can be
    recorded into a sequencer and played back [code].
13. **With MIDI Local Control off, panel edits and program selections are sent but not applied** to the unit's own
    sound [code].
14. **Clock goes out only on Clock Source `IS` or `ES`**, regenerated from the unit's own clock; **pitch bend,
    pressure, Start/Stop and played notes are never sent** (no soft-thru) [code].
15. **Clock Source values**: 0 Auto, 1 Internal, 2 External, 3 `IS`, 4 `ES` [code].
16. **The factory-OS send works**: the unit examined sent its factory OS, **1.0.06**, every sum valid [measured 24 Dec 2026].
17. **The flash is 256 KB** and fully mapped: OSes, factory and user banks, filler, the **demo song** and the globals
    [measured 24 Dec 2026, by reading it all through OS 3.0.03].
18. **The demo song is a Standard MIDI File** at 0x239000, played as one part through the unit's own MIDI parser,
    SysEx included; it can be replaced without an OS update [code; measured 24 Dec 2026].
19. **The 2.1.02 update clears byte 43 (filter overdrive) in the factory banks too**, so an updated unit's factory
    sounds aren't the originals [code; measured 24 Dec 2026].
20. **The display and keys can be driven remotely** with OS 3.0.03: the display RAM and LEDs read back, key events
    put into the panel's own ring [code; measured 24 Dec 2026].
21. **LFO speed runs from 0 to 126.6 Hz**, not the 1 kHz of the specifications [code; measured 26 Dec 2026].
22. **A DSP program of your own loads over MIDI** with OS 3.0.05 and is played by the stock panel and MIDI code;
    RAM only, a power cycle restores the stock sound [measured 26 Dec 2026].

## Sources

[sources.md](https://wiki.jamtronix.com/a-station/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
