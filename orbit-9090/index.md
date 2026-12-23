# E-mu Orbit 9090 ("The Dance Planet", V1 and V2)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1996) |
| I2 | Model(s) covered | the Orbit 9090 (V1 firmware, 1996) and Orbit V2 (the 9095 EPROM upgrade, OS 2.00, 1997, same hardware and samples). The Planet Phatt and Carnaval are reported to be the same hardware with other OS and sample ROMs [reported], so the hardware notes should apply to them |
| I3 | Firmware studied | **OS V2.00** ("1997 E-mu v2.00"). All firmware addresses in this folder are for that build |
| I4 | Units examined | one Orbit running V2.00 (version reply read over MIDI). Its documented SysEx was used on 5 Dec 2026 and later; the undocumented remote panel was tried on 10 Dec 2026 |
| I5 | Findings as of | 15 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | V1 1996, V2 1997 (documented) |
| I8 | Latest official firmware | V2.00 (1997) (documented) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's own MIDI specification in the V2 manual, plus every documented message's handler read in the code | [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md) |
| S2 | Undocumented MIDI | the whole image read: three undocumented commands (the screen dump and switch press tried on a unit); no hidden parameter, RPN or NRPN | [midi-undocumented.md](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, both sound chips and the RAM layout from the code; chips from a board photo; no schematic or service manual found | [hardware.md](https://wiki.jamtronix.com/orbit-9090/hardware/index.md) |
| S4 | Boot and firmware update | the boot (RAM probe, settings check), the factory values, the ROM checksum and the hidden diagnostics menu, from the code (untried); updates are EPROM swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the stored records; dumped over SysEx, no filesystem | [file-formats.md](https://wiki.jamtronix.com/orbit-9090/file-formats/index.md) |
| S6 | Menu map | complete for the main screen, both menus and Beats (80 screens), from the code, and all but Beats walked on a unit; **a script can navigate the main screen and both menus** | [menu-map.md](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md) |

## Main findings

1. **A remote front panel in stock OS 2.00**: `F0 18 0A dd 17 F7` returns the 2 × 16 LCD's 32 characters, the cursor
   position and the LED state; `F0 18 0A dd 19 0s F7` presses Master, Edit, Enter, the Cursor button or turns the data
   wheel one step. The whole Master and Edit menus can be driven from a computer [measured 10 Dec 2026: screen dump and
   Cursor presses]. It is the protocol E-mu [documented for the screenless Proteus SoundEngine Music Module](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (product
   `04`), which the Orbit inherited without it appearing in its own manual [documented for the SoundEngine; code].
2. **Master volume over SysEx**: `F0 18 0A dd 14 vv F7` sets it (one raw byte), `F0 18 0A dd 16 F7` asks for it [code].
3. **Nothing else hidden**: the command table's other 31 slots are ignored, every parameter number the OS accepts is
   in the manual, there is no RPN or NRPN handling, and the only universal message is the documented MIDI Tuning
   Standard dump [code].
4. **Documented messages, more exactly than the manual**: `03` takes any number of parameter/value groups in one
   message; the preset-dump checksum is not checked; out-of-range values are clamped; with Global Tempo at a BPM,
   incoming MIDI clock is dropped; Continue and Song Position are ignored [code]. Details in
   [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md).
5. **Beats MIDI Out sends everything on channel 16, and sends pan as CC 16, not CC 10**; the Orbit never sends
   clock, Start or Stop [code].
6. **Beats data**: the beat patterns are ROM only; RAM holds each beat's tempo, X-Factor and preset, and 28 Songs
   whose layout and event codes are decoded. **The OS holds 28 factory Songs** and restores them on a settings
   reset [code].
7. **The Beats screen can't be reached remotely**: only the physical Master + Edit chord opens it, so MIDI Start/Stop
   and Song Select for Beats need a hand on the panel first [code].
8. **A hidden diagnostics menu**, entered by holding two panel buttons at power-on, very probably both cursor buttons.
   Some of its tests wipe user memory [code; untried].
9. **Both sound chips located**: a sample-address chip at 0x800000 and a per-voice chip at 0xA00000 in two halves of
   16 voices [code; roles inferred].

## Sources

[sources.md](https://wiki.jamtronix.com/orbit-9090/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
