# Squarp Pyramid

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Squarp Instruments |
| I2 | Model(s) covered | Pyramid (legacy; not the Hapax or Hermod). The unit examined is an MK1, the one whose touchpad is flush with the case |
| I3 | Firmware studied | **PyraOS 4.03** (10 October 2023, the last listed), read off line. Addresses in this folder are for 4.03 |
| I4 | Units examined | one MK1: project files saved and loaded and MIDI output logged, 29 November to 7 December 2026; then, over the SysEx monitor of our [PyraOS patch](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md), the panel key map, the inject reach, the screen-read and the top-level menu confirmed on the hardware, 17 and 24 December 2026. Everything tagged code is **untried** on the unit; where it also says **emulated**, the 4.03 program did it in an emulator made for the [menu map](https://wiki.jamtronix.com/pyramid/menu-map/index.md) |
| I5 | Findings as of | 27 December 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2015 (reported: [Synthtopia](https://www.synthtopia.com/content/2015/05/22/pyramid-sequencer-now-available-for-pre-order/)) |
| I8 | Latest official firmware | PyraOS 4.03 (10 October 2023) (documented: [squarp.net](https://squarp.net/legacy/pyramid/firmware/)) |
| I9 | Program storage | STM32F4 flash: PyraOS at `0x08010000`, the Boot7 boot loader in the first 64 KB (code, measured 17 Dec 2026: [F1](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#F1), [F3](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#F3)) |
| I10 | Update path | `PyraOs.bin` on a FAT32 SD card, menu encoder held at power-on (documented: [P1](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P1), [P2](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P2)); the boot loader does it, so a unit whose PyraOS won't start still updates ([P3](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P3), measured 17 Dec 2026) |
| I11 | Tools to start with | Ghidra ARM Cortex (Thumb-2) at base `0x08010000` (code: [F1](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#F1)); 4.03 is a debug build whose failed checks name their source files ([F4](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#F4), code); the [pyram0d page](https://pyram0d.jamtronix.com) drives a patched unit from the browser ([T9](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#T9), measured 24–27 Dec 2026); our Ghidra [quick start](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/pyramid/ghidra-labels.csv); no public emulator |
| I12 | Hazards | Every SD update, and FX at power-on, erase the settings and CV calibration (code: [P5](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P5), [B2](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#B2)); `PyraOs.bin` must lie below 4 GB on the card ([P6](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P6)); the patched build's POKE and CALL can crash a running unit ([status](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#status)) |
| I13 | How a custom build gets in | a patched `PyraOs.bin` by the normal SD update, as [PyraOS 4.03-M6 (pyram0d)](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) is (measured 24–27 Dec 2026: [T1](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#T1)); no CRC or signature, only a version field ([P4](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#P4)); undone by flashing stock 4.03 the same way ([installing](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md#installing)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Squarp's chart V4.0, the settings, and where the code adds detail | [midi-documented.md](https://wiki.jamtronix.com/pyramid/midi-documented/index.md) |
| S2 | Undocumented MIDI | complete for input: no hidden stock commands; the TURBO MIDI message decoded; the firmware's panel key codes mapped | [midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md) |
| S3 | Hardware and memory map | processor, ports and memory from the code; no schematic | [hardware.md](https://wiki.jamtronix.com/pyramid/hardware/index.md) |
| S4 | Boot and firmware update | power-on keys complete; the boot loader read from the running unit (Boot7 V1.32), its SD updater and no-signature-check confirmed | [boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | project files decoded; effect automation from the code only | [file-formats.md](https://wiki.jamtronix.com/pyramid/file-formats/index.md) |
| S6 | Menu map | complete for PyraOS 4.03, from the guide, the code and the emulator; the top level confirmed on the unit | [menu-map.md](https://wiki.jamtronix.com/pyramid/menu-map/index.md) |
| S7 | Our patched firmware, **PyraOS 4.03-M6 (pyram0d)** | a SysEx monitor (PEEK/POKE/CALL/SET_FLAGS) over USB or MIDI IN, with CALL-based key-inject and a framebuffer screen-read for a full remote panel; a mended card driver (SAVE FAILED and LOAD FAILED instead of a hang, cards past 4 GB); pages that send a `.syx` file from the card and catch a SysEx dump onto it; made in the browser from your own 4.03 file at [pyram0d.jamtronix.com](https://pyram0d.jamtronix.com), source in [jonnosan/pyram0d](https://github.com/jonnosan/pyram0d) | [pyraos-4.03-m6.md](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) |
| S8 | A tool | [pyram0d.jamtronix.com](https://pyram0d.jamtronix.com): builds pyram0d from your own stock image, puts it on the card, drives the remote panel and the card from the browser, and takes it off again | [jonnosan/pyram0d](https://github.com/jonnosan/pyram0d) |

## Main findings

- **The project file `core.pyr` is plain text**, one `KEY:VALUE` per line, and the notes are standard MIDI files beside
  it, so a whole project (tracks, sequences, chain, routing) can be written on a computer. A project built that way
  loaded on the unit with its lengths, outputs and tempo right. [measured 5 Dec 2026; key list from code]
- **Loading a project brings the SETTINGS menu's values with it**: `core.pyr` holds a copy of the MIDI, CV, pedal and
  touchpad settings. [code; not every key traced]
- **A factory self-test at power-on**: hold encoder 1 for the whole test, or encoder 2, 3 or 4 to start at a later part.
  The same start-up check holds the documented CV calibration (encoder 5) and default settings (FX, which **also erases
  the CV calibration**). [code]
- **RESET SETTINGS in the menu erases the CV calibration too**, on one CLICK and with no question. [code; emulated]
- **Remote control moves the screen more than the chart says**: CC 66 and CC 70 go to LIVE mode, and CC 0 closes the assign
  pages, ends recording when it selects another track, and leaves an effect's page. [code; emulated]
- **TURBO MIDI, decoded**: the Pyramid announces each speed change on MIDI A with a SysEx message carrying Elektron's
  manufacturer ID, then changes speed without waiting for an answer. An x8 speed that the manual doesn't list can
  be set from a project file, but not from the menu. [code]
- **In stock firmware, no SysEx command of its own, and no way to load a project over MIDI**: received SysEx is passed
  on or dropped. The documented controls (PYRAMiDi, assigned notes and CCs, clock and transport) are all there is. [code]
- **Song Position is only good for position 0**, which returns to the start; any other position is ignored. [code]
- **A patched build, [PyraOS 4.03-M6 (pyram0d)](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md), adds a full remote panel over USB or MIDI** (ours, not Squarp's):
  a SysEx monitor (PEEK/POKE/CALL), CALL-based injection of any button, pad, transport key, chord or encoder turn, and a
  screen read by PEEK-ing the display framebuffer. The boot loader accepts a modified app (no signature check).
  [measured 24 Dec 2026]
- **Stock 4.03's card code has faults that can lose data**: addresses wrap at 4 GB, a pulled card hangs the unit, and SAVE
  can fail unnoticed ([details](https://wiki.jamtronix.com/pyramid/hardware/index.md#card-faults-in-stock-403)). **A firmware update also erases the saved settings
  and the CV calibration.** [code; emulated]
- **The USB port is class compliant** and is started only at power-on, if MISC > USB is ON. [code; measured 24 Dec 2026]

Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Sources

[sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md).
