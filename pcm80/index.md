# Lexicon PCM 80

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Lexicon (effects processor shipped 1994–95; this build dated 1995) |
| I2 | Model(s) covered | the **PCM 80** (1U stereo effects processor). Its sibling **PCM 90** (the reverb-focused model) shares the SysEx family frame, and a **PCM 81** also exists; much of the architecture probably carries across, but only the PCM 80 image was read [inferred] |
| I3 | Firmware studied | **Host ROM OS V1.10** (build string "Aug 10 1995"), with **V1.00** kept for comparison. The 256 KB image was read in Ghidra as **16-bit real-mode x86** (the host CPU is an 8086-family NEC V40). Addresses in this folder are ROM-window addresses (the ROM maps at `$C0000`) or Ghidra's own `FUN_` labels for that build |
| I4 | Units examined | the OS was read **off line**; nothing was sent to a unit for this write-up. Earlier, a unit answered a Universal Identity Request (measured 13 Dec 2026) and its program-change load behaviour was observed (measured 30 Nov 2026); both are carried in below. The architecture and memory map are from the **service manual**, not from a unit |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 1994 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/lexicon-pcm80-1)) |
| I8 | Latest official firmware | V1.10 (build of 10 Aug 1995) is the newest seen ([B1](https://wiki.jamtronix.com/pcm80/sources/index.md)); no official list of versions was found. |
| I9 | Program storage | One socketed 256 KB EPROM, a 27C020 at U39 (documented); by the service manual; it also holds the DSP and Z80 code that the V40 sends at boot ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#F1)) [documented: service manual; code] |
| I10 | Update path | None for the host program: an EPROM swap (documented); by the service manual and the code ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#U1)); PCMCIA cards update only the DSP side and data (documented: service manual) |
| I11 | Tools to start with | Ghidra as 16-bit real-mode x86 for the NEC V40, ROM at `$C0000` [code]; as in [README.md](https://wiki.jamtronix.com/pcm80/index.md#I3); the embedded DSP and Z80 blocks need their own tools ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#F2)) [code] |
| I12 | Hazards | SysEx bank and register writes overwrite, memory protect or not [code]; [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md#R5); Down + Tap at power-on erases the NVRAM ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#K7)) [documented: service manual; code] |
| I13 | How a custom build gets in | A replacement EPROM at U39 [inferred]; its 8-bit sum must come out to 0 for the power-on test ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md#U3)) [code]; putting the original chip back undoes it [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | from the User Guide and its MIDI chart; the full SysEx bytes live in a separate Lexicon document that was not available | [midi-documented.md](https://wiki.jamtronix.com/pcm80/midi-documented/index.md) |
| S2 | Undocumented MIDI | the host ROM is **x86**, not 68000; the SysEx frame and command set read from the code, including commands that press buttons, turn knobs and return the display. None has been tried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md) |
| S3 | Hardware and memory map | a multi-processor design (NEC V40 host + LexiChip-2 + Tacochip + DSP56002 + slave Z80); the full host memory map from the service manual | [hardware.md](https://wiki.jamtronix.com/pcm80/hardware/index.md) |
| S7 | DSP side | what the DSP56002 runs, its memory, the block format the host loads it with, and how the three sound chips connect | [sound-chip.md](https://wiki.jamtronix.com/pcm80/sound-chip/index.md) |
| S4 | Boot and firmware | the V40 boots straight from a socketed EPROM, power-on diagnostics and key combinations, the error log, and why "custom firmware" means burning a new EPROM | [boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage mapped; on-media byte layouts not read | [file-formats.md](https://wiki.jamtronix.com/pcm80/file-formats/index.md) |
| S6 | Menu map | complete, with the Edit matrix of all ten algorithms, from the manuals and the code; **by the code a script can press every button, turn both knobs and read the display** (not tried on a unit) | [menu-map.md](https://wiki.jamtronix.com/pcm80/menu-map/index.md) |

## Main findings

1. **The host ROM reads as 16-bit x86, not 68000.** The reset vector at ROM offset `0x3FFF0` is `EA 00 00 00 C0`
   = `JMP C000:0000`, and the whole image decompiles cleanly as 8086-family code. The host CPU is a **NEC V40
   (µPD70208)** running the user interface, MIDI and the boot-time download of the DSP side [documented: service
   manual; code].
2. **One 256 KB Host ROM holds everything**: the V40 program and, as downloaded blocks, the DSP56002 code and the
   Z80/LexiChip-2 microcode. The high-entropy, non-x86 regions of the image are that downloaded code and data
   [documented: service manual; code].
3. **Register dumps are sent as half-bytes**, low one first, with a 7-bit sum at the end, and **received ones ignore memory
   protect** [code].
4. **The ROM 8-bit checksum is 0.** The power-on "ROM Checksum Test" adds the whole ROM and expects an 8-bit sum
   of 0; both images sum to `0x00` exactly, so a hand-built EPROM would need a corrected final byte to pass POST
   [measured 16 Dec 2026].
5. **The SysEx frame is `F0 06 07 <device> <command> … F7`**: `06` Lexicon, `07` the PCM 80, device 0–126 or `7F` for any
   [code]. The PCM 90 has `08` in place of `07` [reported: [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor)].
6. **The code has a full remote panel over SysEx**: press any button, turn either knob, read the display as text, and have
   display and LED changes sent as they happen. Not tried on a unit. The messages are in
   [menu-map.md](https://wiki.jamtronix.com/pcm80/menu-map/index.md#remote-navigation) [code].
7. **The V40 boots straight from a socketed 27C020 EPROM**; there is no in-field update path for the host code, so
   custom host firmware would mean burning a replacement EPROM [documented: service manual; code].
8. **Documented SysEx**: Lexicon is manufacturer `06`; device IDs 0–126, whole-unit bulk dumps (current effect, banks,
   maps, chains and setups) at three speeds, plus SysEx automation — the surface is described in the User Guide but
   its exact bytes are in a separate Lexicon document that was not available [documented].
9. **The DSP56002's programs are plain, readable code in the ROM.** A 406-word kernel is loaded at start-up, then one of five effect programs,
   as simple blocks of operation, count, address and data ([sound-chip.md](https://wiki.jamtronix.com/pcm80/sound-chip/index.md)) [code].

## Sources

[sources.md](https://wiki.jamtronix.com/pcm80/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
