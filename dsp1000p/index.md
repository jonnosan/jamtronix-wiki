# Behringer Virtualizer Pro DSP1000P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) |
| I2 | Model(s) covered | the DSP1000P Virtualizer Pro (dual-engine multi-effects, 1998). Its sibling the DSP2024P shares the data-line scramble, the 8051 + DSP design and part of the firmware ([compared](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md)). The DSP1200P Modulizer Pro is reported to be the same hardware with a different EPROM ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html)); it was not examined ([related models](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#related-models)) |
| I3 | Firmware studied | the program EPROM labelled **REV 1.0a** (the only build seen), read in full. All addresses in this folder are for that build |
| I4 | Units examined | one unit, over MIDI and audio (19–23 Dec 2026), running our [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md), which handles the stock messages unchanged, then test firmware of our own for the panel and the DSP, and our [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) since 21 Dec 2026, which it runs now. Findings tagged **measured** were confirmed on it; the rest are read from the firmware. The program EPROM was dumped off the chip and read off line (18 Dec 2026) |
| I5 | Findings as of | 28 December 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 1998 (documented: the manual, version 1.0, October 1998) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Socketed 32 KB EPROM, its data bits 3 and 4 swapped on the board (code); the socket observed; presets and settings sit in a 1 KB I²C EEPROM ([F1 to F4](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#F1), [U2](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#U2)) |
| I10 | Update path | None: no flash, no loader, no update file (code, inferred); a new program means burning a chip ([F2](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#F2), [U1](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's 8051 setting once data bits 3 and 4 are swapped back (code); [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) for the six DSP programs; [SDCC](https://sdcc.sourceforge.net/)'s `sdas8051` to build; [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) holds the patcher and the host side of firmware 2.0's monitor ([T1 to T8](https://wiki.jamtronix.com/dsp1000p/sources/index.md#tools)) |
| I12 | Hazards | A whole-unit dump in receive mode overwrites every preset and setting (code); it has no checksum; CC 28 with store enable on stores over a preset (documented, [M7](https://wiki.jamtronix.com/dsp1000p/midi-documented/index.md#M7), [TC2](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md#TC2)); EFFECT + STORE at power-on rewrites all 100 presets (documented, [K1](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#K1)); on firmware 2.0 the monitor's poke writes the EEPROM directly (code, [A2](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md#A2)), and so does VP303 3.03's, whose saved setups also overwrite presets (documented, [A2](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md#A2)) |
| I13 | How a custom build gets in | A replacement EPROM, re-scrambled, with no checksum to pass (code, measured 19 Dec 2026); done for [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) (measured 19 Dec 2026) and for the from-scratch [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) ([jonnosan/virtualizer-303](https://github.com/jonnosan/virtualizer-303)), which replaces the whole program (measured 21 Dec 2026); refitting the stock chip undoes it (inferred); native downloaded code is not possible without added hardware (code, [U3](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md#U3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manual's chart (program change + 11 CCs; it marks SysEx and clock ✕), restated and checked against the code | [midi-documented.md](https://wiki.jamtronix.com/dsp1000p/midi-documented/index.md) |
| S2 | Undocumented MIDI | **an undocumented SysEx set** `F0 00 20 32 dd 07 cc F7` — identify, a live read of the two level meters, a state read, and a **whole-unit dump on request**, which the panel's receive mode loads back; read from the code, the four replies confirmed on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the 8051 family part, the **DSP (a TI TMS57002, identified from the code)**, its host port, **what each of its six programs does**, the **DSP address and value encoding behind every panel parameter** (ranges, EQ, mix, reverb times), the key codes, **which bit lights which LED**, the display and the serial EEPROM, and ~1.9 KB of unused EPROM; from the code, with the keys, the LEDs and how the DSP chip behaves measured on a unit | [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md) |
| S4 | Boot and firmware | the EPROM, the boot sequence and **two power-on key combinations** (a factory reset and an undocumented version display), a **power-on delay-RAM test with an undocumented "rr" fault display**; no in-field update, but a socketed EPROM: our **[firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md)** and our **[VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md)** are built and tested, and the unit runs VP303 3.03 | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 1 KB serial EEPROM holds all 100 presets and the settings; that is what the dump transmits | [file-formats.md](https://wiki.jamtronix.com/dsp1000p/file-formats/index.md) |
| S6 | Menu map | the whole front panel from the code and the manual; stock firmware exposes no panel command, so **no script can drive a stock unit**; on [2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) and on [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) the monitor reads the display and presses keys | [menu-map.md](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md) |
| S7 | Custom firmware | **2.0**: tempo sync of every delay and LFO to MIDI clock, freeze, tap tempo, half / double time, a SysEx monitor (memory, EEPROM and DSP read/write, a remote panel) and a meter stream; source and a patcher for your own chip; tested on a unit. **VP303 3.03**, written from scratch: a 303-style bass synth, 606 and 808 style kits, a step sequencer, a DSP program of your own, and a SysEx monitor with DSP upload and a remote panel; tested on a unit, which runs it now | [firmware-2.0.md](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md), [vp303-3.03.md](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) |
| S8 | Custom firmware, from scratch | **3.03** turns the unit into a bassline synth and drum machine; nothing of the original firmware is left. In a repository of its own | [virtualizer-303](https://github.com/jonnosan/virtualizer-303) |

## Main findings

1. **An undocumented SysEx command set** the manual's chart denies (it marks SysEx ✕ both ways, though the manual's MIDI setup documents a bulk dump started from the panel): frame
   `F0 00 20 32 dd 07 cc F7`, model byte `07`, and four commands — `40` identify, `44` read the two level
   meters live, `45` read the state flags, `4F` **dump the whole unit on request** [code]. `dd` low nibble is
   the channel − 1, bit 5 = any channel, bit 6 = any model, so `7F` addresses any unit [code; measured 19 Dec 2026 (the four replies)].
   With the unit's MIDI channel set to `-`, it answers no SysEx at all [measured 19 Dec 2026].
2. **`4F` is a whole-unit backup with no panel action**: it sends the 1 KB EEPROM (all 100 presets and the
   settings) as 147 blocks of 7 bytes packed into 8 (a continuous MSB-first bitstream), ending in the ASCII
   marker `AllOK` [code; measured 19 Dec 2026 (1,184 bytes ending `AllOK`)].
3. **`44` reads the two level meters** — the DSP words at 0xFA and 0xFB, the same two values that drive
   the front-panel L/R LED ladders [code]. Every DSP program meters its **inputs**, not
   its outputs [code].
4. **A `4F` dump loads back, but only from the panel**: no SysEx command writes anything, yet the manual's dump
   **receive** mode (MIDI page `d` = 1, then STORE) is a full receiver for exactly the `4F` stream. It unpacks
   it, writes the whole 1 KB EEPROM and restarts. It checks no checksum or end marker, but ignores a dump made on
   another MIDI channel unless Omni is on; with the dump's device byte changed to `7F` it always loads [code; run in an
   emulator, 23 Dec 2026]. A second way back in is **per-preset CCs**: the unit sends a preset as CCs ending in
   CC 28 = its own slot, either when the preset is chosen with the wheel (the manual's archive recipe) or in answer to a
   received program change. With store enable on, playing them back stores each preset where it came from [code; the wheel
   recipe run in an emulator, 23 Dec 2026].
5. **No undocumented channel-voice messages**: only control change (CC 20–30 exactly) and program change
   (0–99 exactly) are acted on; real-time bytes, including clock, are dropped in the UART interrupt [code].
6. **Two power-on key combinations**: EFFECT + STORE held ~2 s is the documented factory reset; **EFFECT alone
   held at power-on shows "1.0"**, an **undocumented version display** the manual never mentions. Every
   power-on ends with a **delay-RAM test**; on a failure the unit stops showing **"rr"**, a fault display the
   manual doesn't mention. There is no user-reachable test or service mode [code].
7. **No remote panel in stock firmware** — no SysEx reads the panel or injects a key — but both halves exist in
   RAM: the full panel state (the 2½-digit number, both L/R ladders and the button LEDs) is a 16-byte buffer,
   and the key state is a 2-byte latch (every key code is in [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#keys), every LED's bit in
   [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#leds)). Reaching them
   needs custom firmware [code; inferred]: on [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md#a-remote-panel-through-the-monitor) the
   monitor reads the display and presses keys through them [measured 19 Dec 2026]; [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md#a-remote-panel-through-the-monitor)
   does the same through RAM of its own [measured 28 Dec 2026].
8. **Every panel parameter's DSP address is in the firmware's tables**, for all 32 effects: one routine per
   effect and parameter writes known DSP parameter words. The delay time is decoded in full: a length in
   **samples at 46.875 kHz** (12 MHz / 256) at DSP addresses `0x4B` (left) / `0x4C` (right), with a short gain
   dip around each change [code; measured 19 Dec 2026 (the sample rate: delays set from it time to within 0.5 ms on the unit)].
   That is what [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md)'s tempo sync writes.
9. **What the six DSP programs do, and every parameter's value** [code; reverb times also checked on an emulator]: 14-comb
   reverbs with a gate in every one; a delay family whose Delay/Echo difference is a straight vs crossed feedback
   matrix plus a filter; a 10-band vocoder; a hard-clip vocal distortion with a built-in noise gate; a three-line
   Doppler rotary. Reverb times are straight lines over Variation (Plate 1–8 s, not the manual's 0–9 s; Cathedral
   stalls near 10–10.5 s from Variation 25), EQ is one ~1 dB-a-step shelf everywhere, Mix is an equal-power
   crossfade, and **IN/OUT in External mode mutes** rather than bypasses ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#what-the-dsp-programs-do)).
10. **The EPROM is not full**: 1,957 bytes at `0x6377`–`0x6B1B` are unused (filled with `0x00`, not `0xFF`) — room
   for a patch without removing anything [code].
11. **Custom firmware works**: [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) adds MIDI-clock sync of every delay time and LFO
   rate, freeze on CC 64, tempo by CC 31 and by tapping, half / double time, a SysEx monitor and a meter stream,
   in that free space and in zero words the DSP-program loaders can make instead of read. Burned and tested on a
   unit [measured 19 Dec 2026].
12. **The hardware runs firmware written from scratch**: [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md), [virtualizer-303](https://github.com/jonnosan/virtualizer-303) (version 3.03) has its own
   8051 firmware and its own programs for the TMS57002. A 303-style bass voice with a second oscillator, 606- and 808-style
   drum kits, a step sequencer with MIDI clock, two LFOs, 8 saved setups, and room for one DSP program of your own sent over
   MIDI. It has no effects, and saving a setup overwrites presets. The repository has the manual with the full MIDI chart, the
   image to burn, both sources and tests; its web editor, with a demo unit that needs no hardware, is at
   [vp303.jamtronix.com](https://vp303.jamtronix.com). Burned and tested on a unit [measured 23 Dec 2026].

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1000p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
