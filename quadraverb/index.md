# Alesis QuadraVerb Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the **QuadraVerb Plus**: the original QuadraVerb's hardware with the later "Plus" OS EPROM, which adds resonators, a ring modulator, sampling, multi-tap delay and auto-pan/tremolo. Everything the original does still applies [documented] |
| I3 | Firmware studied | the **Plus** OS EPROM, two builds (64 KB each, a 27C512): **2.03**, and one labelled v2.00 that calls itself **2.01** on screen. The archived dumps have the EPROM's low eight address lines in reverse order (A0↔A7 … A3↔A4); put back in order, the text is readable and the ROM's own checksum passes [code]. Addresses in this folder are for 2.03 in the right order |
| I4 | Units examined | the firmware was read off line. Nothing in the undocumented findings here has been tried on a unit, except where a page says measured |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 1991 for the Plus (inferred from the review dates): reviewed in April 1991 as just upgraded, with a £12 chip upgrade for existing owners (reported: [Music Technology, April 1991](https://www.muzines.co.uk/articles/alesis-quadraverb-plus/813)); offered in a [Sound On Sound competition in February 1991](https://www.muzines.co.uk/articles/win-an-alesis-quadraverb-plus/7378) (reported). The original QuadraVerb was reviewed in March 1989 (reported: [Home & Studio Recording](https://www.muzines.co.uk/articles/alesis-quadraverb/1377)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | one socketed 27C512 EPROM, U19, the whole 8051 code space (documented, code: [F1](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F1), [C1](https://wiki.jamtronix.com/quadraverb/hardware/index.md#C1)); the archived dumps have address lines A0 to A7 reversed (code: [F2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F2)); the programs live in battery-backed RAM ([S3](#S3)) |
| I10 | Update path | none in the field: no update message and no loader (code, inferred: [U1](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#U1)); a new firmware is a new 27C512 in the socket, which is what the Plus upgrade itself is (documented: [F1](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F1); inferred: [U2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | an 8051 disassembler for the 80C31, once A0 to A7 are put back in order (code: [H1](https://wiki.jamtronix.com/quadraverb/hardware/index.md#H1), [F2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F2)); [Lemus](https://github.com/lemus-dev/lemus) emulates the whole unit and decoded the DASP 24's instructions (reported: [R2](https://wiki.jamtronix.com/quadraverb/sources/index.md#R2)) |
| I12 | Hazards | BYPASS + PROGRAM at power-on overwrites all 100 programs, without asking (code, untried: [K2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#K2)); program dumps with SYSEX ENABLE on are written at once, with no checksum (code: [H7](https://wiki.jamtronix.com/quadraverb/menu-map/index.md#H7)); command `04` writes raw bytes to the effects chip (code: [N14](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md#N14)) |
| I13 | How a custom build gets in | a new 27C512 burnt and swapped into the socket (code, inferred: [U2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#U2)); undone by refitting the old EPROM (inferred: [U3](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#U3)); the image needs its A0 to A7 order and the checksum in its last two bytes (code: [F2](https://wiki.jamtronix.com/quadraverb/boot-and-firmware/index.md#F2)) |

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
