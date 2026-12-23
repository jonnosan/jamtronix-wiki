# Novation A-Station

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation (2001) |
| I2 | Model(s) covered | the A-Station rack synth. The firmware also accepts a second product ID, very probably the K-Station's (the keyboard version), so some of this may apply there [code; inferred] |
| I3 | Firmware studied | **OS 2.1.02** (2005, the last), decoded from Novation's own update file. All firmware addresses are for that build |
| I4 | Units examined | one A-Station, updated from OS 1.0.06 to 2.1.02 on 5 Dec 2026; its documented SysEx, CCs and NRPNs used over MIDI since. **The undocumented findings below are from the code and untried** |
| I5 | Findings as of | 15 Dec 2026 (boot and update path: evening; transmit side: late) |
| I6 | Study level | tried on a unit |
| I7 | Released | 2001 (reported) |
| I8 | Latest official firmware | OS 2.1.02 (2005) (documented: [downloads.focusrite.com](https://downloads.focusrite.com/novation/synthesisers-legacy/station)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the user guide and the OS 2.1.02 notes, with several measured corrections | [midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md) |
| S2 | Undocumented MIDI | both directions read from the code: every CC and NRPN received through one map, the SysEx types, the transport; **everything the unit transmits** and when; a hidden factory-OS send; live versus stored globals | [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU confirmed from the code (H8/300H); chips reported from [polynominal.com's photos](https://www.polynominal.com/novation-a-station/index.html); image layout, the running memory map (flash, RAM, banks) and the MIDI input and output paths mapped | [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md) |
| S4 | Boot and firmware update | the boot, the power-on keys, the loader (inside the OS image) and the update file, with its checksums, read from the code | [boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the flash banks, programs and globals | [file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md) |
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

## Sources

[sources.md](https://wiki.jamtronix.com/a-station/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
