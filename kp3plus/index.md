# KP3+

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | KAOSS PAD KP3+ |
| I3 | Firmware studied | System Updater **1.04** (8 July 2016, the last release) — the `KORG SYSTEM FILE` VSB image read in full. Addresses are for build 1.04 |
| I4 | Units examined | the documented dumps were captured and validated on a unit (15 December 2026); of the undocumented service messages only `0x59` was sent, and the update protocol used (26 and 27 December 2026) |
| I5 | Findings as of | 30 December 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2013 (reported: [engadget.com](https://www.engadget.com/2013-03-26-korg-kaoss.html)) |
| I8 | Latest official firmware | System Updater 1.04 (8 July 2016) (documented: [Korg](https://www.korg.com/us/support/download/product/0/124/)) |
| I9 | Program storage | On-chip flash of the H8S/2215, 256 KB [code]; the DSP's programs are in it too and are sent to the DSP at boot ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#boot-sequence)) [code] |
| I10 | Update path | A `.VSB` file over USB, into a loader opened by buttons held at power-on (documented); Korg's updater sends it; in update mode the unit is a vendor USB device, not MIDI ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#UP1)) [code; measured 26 Dec 2026] |
| I11 | Tools to start with | Ghidra with the H8 module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) [code]; as in [sources.md](https://wiki.jamtronix.com/kp3plus/sources/index.md); the image is not encrypted or compressed ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#B3)) [code]; the update protocol is mapped ([UP1](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#UP1) to UP4) [measured 26 Dec 2026] |
| I12 | Hazards | Power lost late in an update may leave no update mode [inferred]; that is the last step of an update from another version ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#UF2)) [code; inferred]; lost mid-update, the unit was recovered by a whole update ([UF8](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#UF8)) [measured 27 Dec 2026]; service SysEx `59`, `70`, `71` and `73` write memory or restart the DSP ([midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md#U3)) [code] |
| I13 | How a custom build gets in | A patched 1.04 image sent with the stock update protocol [measured 27 Dec 2026]; as [kpand0ra](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#AF1) does; the first 8 KB, with the update mode, stay Korg's, and Korg's 1.04 goes back the same way ([AF6](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#AF6)) [measured 26 Dec 2026] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the dump/request/status set and the CC/note control map; the firmware's own validation table confirms the documented receive set is the whole of it | [midi-documented.md](https://wiki.jamtronix.com/kp3plus/midi-documented/index.md) |
| S2 | Undocumented MIDI | a channel-independent `F0 42 21 … 7F` service protocol — a DSP load/reset channel and a two-stage effect-parameter editor — write-only over MIDI; and the reports the factory test program sends; code-read, `0x59` also tried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md) |
| S7 | Inside the DSP | the kernel, five effect slots, 41 effect types, the pad mapping and the delay memory; slots and memory partly checked on a unit | [dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md) |
| S3 | Hardware and memory map | H8S/2215 control CPU + a TMS320VC5501 DSP: the parts reported from the KP3's service-manual parts list, the code consistent with them (no schematic) | [hardware.md](https://wiki.jamtronix.com/kp3plus/hardware/index.md) |
| S4 | Boot and firmware update | the `KORG SYSTEM FILE` VSB container, a plain public updater, the DSP program streamed from the H8S flash at boot, 17 power-on button combinations; our unofficial firmware, kpand0ra | [boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the `.p3a` all-data file, the SysEx dump-payload maps and what the unit needs of a card | [file-formats.md](https://wiki.jamtronix.com/kp3plus/file-formats/index.md) |
| S6 | Menu map | complete: every menu, page and power-on combination in the code, with the factory test program; little watched on a unit | [menu-map.md](https://wiki.jamtronix.com/kp3plus/menu-map/index.md) |

## Main findings

- **A factory test program, opened by buttons held at power-on.** 17 combinations are in the code, and the owner's manual
  and updater document two. The others open 16 tests, a pad calibration, the version number and a page that writes the
  factory defaults. Korg's [KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) documents much the same for the older KP3. [code]
- **An undocumented, channel-independent service protocol**: `F0 42 21 … 7F <sub> …` (the maker's documented header is
  `F0 42 3g 00 01 1A`, channel-matched). It carries five sub-commands that **load and reset the second-processor DSP
  over its host port** and a **two-stage effect-parameter editor**. The whole protocol is **write-only over MIDI** —
  no handler on it reaches any MIDI-out path — so it loads the DSP but cannot read it back out over MIDI. [code]
- **`0x72` is a single-parameter editor** the documented protocol has no message for: a `GROUP ITEM VALUE` selector
  plus a 14-bit data value, validated at three levels, that writes a RAM shadow and posts a mailbox message to the
  DSP. [code]
- **Effects are chains of up to five small DSP programs**, and a slot runs whatever code is written into it: with `0x59` a unit ran a
  pass-through and a pad-controlled clipper that are not Korg's. Four complete effects are in the flash that no program uses. [code; measured 26 Dec 2026]
- **`0x71` sets a 21-bit address then streams data to external memory at `0x200000`** — a host-port window with a
  reset line and a ready flag, i.e. a DSP access channel tunnelled over MIDI. [code; the host-port identity inferred]
- **The documented receive path is complete**: the firmware looks up incoming function codes in a validation table
  that holds exactly the eight documented codes and nothing else. [code]
- The pad, level, FX depth, HOLD and the eight program buttons are reachable by plain **Control Change**, so basic
  remote control needs no SysEx. [documented; dumps validated on a unit, measured 15 Dec 2026]
- **No remote front panel over MIDI**: the pad-LED display is not exposed to the host, and no message injects a key
  press; the only host-readable text is *stored* data returned by the documented dumps. [code]
- **New effects can be added**: [kpand0ra](https://kpand0ra.jamtronix.com), by the author of these pages, is a patch for Korg's 1.04 that loads up to eight of them from the SD card or over MIDI,
  installed and removed from a web page ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#an-unofficial-firmware-kpand0ra)). [measured 27 Dec 2026]

Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Sources

[sources.md](https://wiki.jamtronix.com/kp3plus/sources/index.md).
