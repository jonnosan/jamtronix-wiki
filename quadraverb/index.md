# Alesis QuadraVerb Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the **QuadraVerb Plus**: the original QuadraVerb's hardware with the later "Plus" OS EPROM, which adds resonators, a ring modulator, sampling, multi-tap delay and auto-pan/tremolo. Everything the original does still applies [documented] |
| I3 | Firmware studied | the **Plus** OS EPROM, two builds (64 KB each, a 27C512): **2.03**, and one labelled v2.00 that calls itself **2.01** on screen. The archived dumps have the EPROM's low eight address lines in reverse order (A0↔A7 … A3↔A4); put back in order, the text is readable and the ROM's own checksum passes [code]. Addresses in this folder are for 2.03 in the right order |
| I4 | Units examined | the firmware was read off line. Nothing in the undocumented findings here has been tried on a unit, except where a page says measured |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | not found |
| I8 | Latest official firmware | not found |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual and the Plus addendum; the SysEx program format is the one [Bob Page documented in 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy) | [midi-documented.md](https://wiki.jamtronix.com/quadraverb/midi-documented/index.md) |
| S2 | Undocumented MIDI | notes, with the resonator pitch table; opening any page by SysEx; which messages are echoed; no display read and no button press | [midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) |
| S3 | Hardware and memory map | 8051-family CPU, 64 KB EPROM, 32 KB battery-backed RAM with the programs, DASP 24 effects chip, one shared 16-bit converter; from the service manual and the code | [hardware.md](https://wiki.jamtronix.com/quadraverb/hardware/index.md) |
| S4 | Boot and firmware update | start-up, and three undocumented power-on button combinations, **one of which erases every program**; the socketed EPROM | [boot-and-firmware.md](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 128-byte program, with the Plus additions | [file-formats.md](https://wiki.jamtronix.com/quadraverb/file-formats/index.md) |
| S7 | Effects chip | the DASP 24's instruction format, decoded by [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md); how the firmware loads its programs, and how the sampler works | [sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md) |
| S6 | Menu map | complete: 237 states in all eight configurations, from the code; any page opens by SysEx, nothing reads the display back | [menu-map.md](https://wiki.jamtronix.com/quadraverb/menu-map/index.md) |

## Main findings

1. **Holding BYPASS at power-on with another button does three undocumented things**: with STORE it resets the settings and keeps the
   programs; with **PROGRAM it overwrites all 100 programs**; with CONFIG it runs diagnostics [code; untried].
2. **A SysEx message can open any page** that the present configuration has, and change nothing [code; untried]. Nothing reads the
   display back and nothing presses a button [code].
3. **Notes play the Resonators** [documented]. The code adds the detail: five notes at once, pitch from a 61-step table, velocity sets
   the input level in MIDI GATED mode [code].
4. **Dumps received with SYSEX ENABLE on are written at once**, with no question and no checksum; a program number of `65` or higher
   means all 100 [code].
5. A program is **128 bytes, sent as 147** ([Bob Page, 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy)) [documented; code]. The ROM holds 90 factory programs [code].
6. **The "Plus" is itself an EPROM swap** into original QuadraVerb hardware. There is no in-field loader (no MIDI
   firmware update), so a custom build would mean burning a new 27C512 [documented; code].
7. **The effects chip runs 96 instructions per sample at 41,666.67 Hz.** Its instruction set was decoded by [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md). Our reading of the
   sampler, which the CPU steers by counting 21 samples every 504 CPU cycles, fits it [reported; code].

## Sources

[sources.md](https://wiki.jamtronix.com/quadraverb/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
