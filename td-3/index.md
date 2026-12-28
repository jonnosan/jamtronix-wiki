# Behringer TD-3

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe), 2019– |
| I2 | Model(s) covered | the TD-3 analogue bass line synthesizer (all the colour variants share one firmware download). The TD-3-MO has its own USB IDs and firmware and is not covered |
| I3 | Firmware studied | **1.3.7** (the latest, March 2021) read in full, and **1.2.6** (March 2020) compared: its SysEx dispatch accepts exactly the same command bytes. All firmware addresses in this folder are for **1.3.7** |
| I4 | Units examined | one TD-3 running **1.2.6**, over USB and DIN MIDI on 15 Dec 2026: read-only queries, all 64 pattern dumps, a pattern write and read-back, test mode, calibration mode (entered and left, nothing saved), notes, Start and clock |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2019 (reported: [Thomann](https://www.thomann.co.uk/behringer_td_3_sr.htm)) |
| I8 | Latest official firmware | 1.3.7 (March 2021) (reported) |
| I9 | Program storage | The GD32F350's on-chip flash: a 10 KB loader, then the application (code); the application sets read protection level 1 at first boot, so a debugger can't read it ([B1, B2](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#B1), [H2](https://wiki.jamtronix.com/td-3/hardware/index.md#H2)) |
| I10 | Update path | A `.syx` update file, after `03 30` puts the unit in its loader (code); Behringer's SynthTribe app fetches and sends it ([W2](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#W2), [U1 to U5](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's Arm Cortex setting on the image decoded from the update file (code); [garyburton/td3-base](https://github.com/garyburton/td3-base), a clean-room rewrite of 1.3.7, also runs as a browser emulator (reported); [utajum/SynthHUB](https://github.com/utajum/SynthHUB) has a SysEx codec for its settings ([T1, T2](https://wiki.jamtronix.com/td-3/sources/index.md#tools)) |
| I12 | Hazards | SysEx `58` overwrites all 64 patterns with random ones, without confirmation (code); `7D` resets the settings, and `03 30` enters the loader with any Behringer model bytes, so another product's update file triggers it (code, [T10](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T10), [T7](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T7), [T17](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T17)); calibration mode saves new pitch-CV points ([T15](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T15)); test then calibration mode left the sequencer dead until power-off (measured 15 Dec 2026, [H7](https://wiki.jamtronix.com/td-3/menu-map/index.md#H7)) |
| I13 | How a custom build gets in | A `.syx` update file of your own through the loader (code, inferred); untried; the second header field, probably a checksum, is not identified; owners recover units stuck in the loader by sending 1.2.4 (reported, [U7](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#U7), [U6](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md#U6)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the quick start guide's short table only; the code and the unit add a lot to it | [midi-documented.md](https://wiki.jamtronix.com/td-3/midi-documented/index.md) |
| S2 | Undocumented MIDI | **the whole SysEx dispatch read from the code** (every accepted command byte), the receive and send paths, and the main parts tried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU and flash layout from the code; settings EEPROM map; panel controls mapped through test mode | [hardware.md](https://wiki.jamtronix.com/td-3/hardware/index.md) |
| S4 | Boot and firmware update | the update file's format decoded (an unusual nibble packing); the loader itself is not in any file and the flash is read-protected | [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the EEPROM map, and the **pattern and track layouts**, checked against 64 pattern dumps | [file-formats.md](https://wiki.jamtronix.com/td-3/file-formats/index.md) |
| S6 | Menu map | complete for the panel, from the code and the quick start guide; what loses a pattern without warning; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/td-3/menu-map/index.md) |

## Main findings

1. **The full SysEx command set**, read from the firmware's dispatch: the commands [others had already published](https://303patterns.com/td3-midi.html)
   (identity, version, settings, pattern read and write) and **ten undocumented ones**, including a **pitch-CV
   calibration mode** (`03 10` + `0D`), an **operation-mode query** (`02`), test-mode LED patterns, a DIN loop-back
   test and a factory-jig command [code; measured 15 Dec 2026 (the calibration mode and the mode query)].
2. **`58` overwrites all 64 patterns with random ones**, with no confirmation [code]. Don't send it.
3. **`03 30` reboots the unit into its firmware loader, and is accepted with any Behringer model bytes** in the
   header, not only the TD-3's. Every Behringer update file starts with `03 30`, so sending *another* Behringer
   product's update file to a TD-3 would put it into update mode [code].
4. **The TD-3 is a two-way USB–DIN MIDI bridge**: everything arriving at DIN IN is copied to USB [measured 15 Dec 2026] and to
   DIN OUT as a soft THRU [code], and USB messages it doesn't consume are passed out of DIN [code].
5. **Song Position Pointer is ignored** [code]; Start, Continue, Stop and clock are acted on only from the
   selected clock source [code], and it follows DIN Start and clock in time [measured 15 Dec 2026].
6. **Accent over MIDI is velocity above a threshold** (strictly greater; factory threshold 96) [code; heard on a
   unit]. Its own sequencer sends velocity 80, or 112 for accented steps, and a slide as overlapping notes
   [measured 15 Dec 2026].
7. **The firmware read-protects its own flash at every start-up** (protection level 1), so the loader can't be
   read out with a debugger [code].
8. **A probe session can leave the sequencer dead until power-off**: after test mode and calibration mode the
   unit would not start from MIDI or from its own START key until power-cycled [measured 15 Dec 2026].
9. **Choosing A or B doesn't load that pattern for editing.** Stopped, with 1A chosen, pressing B and then editing works on
   1A's notes and stores them over 1B; pressing 1–8 again first avoids it ([menu-map.md](https://wiki.jamtronix.com/td-3/menu-map/index.md), H10) [code].

## Sources

[sources.md](https://wiki.jamtronix.com/td-3/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
