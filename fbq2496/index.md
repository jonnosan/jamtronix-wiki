# Behringer FBQ2496 (Feedback Destroyer Pro)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) |
| I2 | Model(s) covered | the FBQ2496 Feedback Destroyer Pro: a 1U, two-channel, 24-bit / 96 kHz feedback suppressor and parametric EQ, 20 filters per channel |
| I3 | Firmware studied | none: no firmware image or update file was found, so nothing has been read. No addresses in this folder |
| I4 | Units examined | **no unit was examined.** Everything here comes from Behringer's user manual, [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV that shows the top of the board, chip makers' documents, and the work others have published on the [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md) sibling |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2005 (reported: [Thomann](https://www.thomann.co.uk/behringer_fbq_2496_feedbackdes.htm)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | External boot memory the DSP loads at reset, chip not seen (documented, inferred); presumably under the board, and a small SPI flash is the usual choice for this DSP ([F2, F3](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#F2), [H4](https://wiki.jamtronix.com/fbq2496/hardware/index.md#H4)) |
| I10 | Update path | Not known: updates over MIDI are promised, no procedure or file found (documented, inferred); the sibling FBQ1000 updates the DEQ2496's way (reported: [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl), [U1 to U4](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#firmware-update)) |
| I11 | Tools to start with | A SHARC disassembler, such as [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc) (reported); it targets the ADSP-214xx, whose instruction set includes the 2126x's (inferred), and loads ADI boot streams; the chip's fixed memory map ([hardware.md](https://wiki.jamtronix.com/fbq2496/hardware/index.md#memory-map), documented); [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) for the siblings' update files (reported) |
| I12 | Hazards | Not known: no message that writes or erases is known; a factory-reset key combination reported for siblings may not apply to this panel (reported: [seventrumpet.com](https://seventrumpet.com/resetting-behringer-feedback-destroyer-pro-dsp-1124p/), [B4](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#B4)) |
| I13 | How a custom build gets in | Not known: no update path is known (inferred); the leads are a read of the boot memory off the board and the unpopulated pads by the DSP, possibly its JTAG header ([U4, U5](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#U4), [C7](https://wiki.jamtronix.com/fbq2496/hardware/index.md#C7)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete as far as Behringer documents it: a control-change map (14 controllers), MIDI on/off and channel; no SysEx, no program change, no chart | [midi-documented.md](https://wiki.jamtronix.com/fbq2496/midi-documented/index.md) |
| S2 | Undocumented MIDI | not studied: no firmware read, no unit | [midi-undocumented.md](https://wiki.jamtronix.com/fbq2496/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the main chips from a board seen in [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV (top side only); the DSP's own fixed memory map and boot modes from Analog Devices' hardware reference; nothing off the chip mapped | [hardware.md](https://wiki.jamtronix.com/fbq2496/hardware/index.md) |
| S4 | Boot and firmware update | how this DSP boots (four modes), from its maker's documents; the siblings' SysEx update scheme, which the FBQ1000 shares; no FBQ2496 update file or procedure found | [boot-and-firmware.md](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | nothing stored that the user can move; nothing decoded | [file-formats.md](https://wiki.jamtronix.com/fbq2496/file-formats/index.md) |
| S6 | Menu map | complete from the manual; nothing seen on a unit. No script navigation, but every filter value and mode has its own controller | [menu-map.md](https://wiki.jamtronix.com/fbq2496/menu-map/index.md) |

## Main findings

1. **The DSP is an Analog Devices ADSP-21261 SHARC** (150 MHz, 32-bit floating point, 144-lead LQFP), read off the
   board in [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV [reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board)]. No second processor is visible on the
   top side, so MIDI, panel and audio may all run on this one chip [inferred]. The DEQ2496 has a different
   design: a Blackfin host and two older ADSP-21065L SHARCs ([hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md)).
2. **The firmware lives in external memory, not in the DSP.** The ADSP-21261's on-chip ROM is the maker's mask ROM;
   the chip loads its program at reset from an external SPI flash or EEPROM, a parallel EPROM or an SPI host
   [documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html),
   [ADI EE-231](https://www.analog.com/media/en/technical-documentation/application-notes/EE.231.Rev.2.08.07.pdf))].
   The boot memory is not on the top side of the board, so it is presumably underneath [inferred].
3. **MIDI is control changes only**: 14 controllers select a channel and a filter and set its frequency, bandwidth
   and gain, the filter counts, and the SPEECH, FILTER LIFT, BYPASS, LEARN, FREEZE and PANIC functions [documented].
   Behringer documents no SysEx and no program change ([midi-documented.md](https://wiki.jamtronix.com/fbq2496/midi-documented/index.md)).
4. **No update file is known.** The manual promises software updates over MIDI but gives no procedure, and no file
   was found [documented; inferred]. The DEQ2496 updates over a SysEx boot loader that
   [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) can drive, and that tool covers the
   FBQ1000 too, with the DEQ2496's keys [reported]. Whether the FBQ2496 has such a loader is unknown; the
   siblings' model bytes (`12`, `16`, `1F`) and the wildcard `7F` give an identify request to try first
   ([midi-undocumented.md](https://wiki.jamtronix.com/fbq2496/midi-undocumented/index.md)) [inferred].
5. **The codec is reported to be a Cirrus Logic CS4272** (stereo 24-bit ADC and DAC)
   [reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22))];
   it is not on the top side of the board.
6. **Two relays give a hard bypass**, by BYPASS or when the power fails [documented]; they are Bestar BT-5S 5 V
   parts, one per channel [reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board)].
7. **The DSP's own memory map is fixed**: I/O registers from `0x00000000`, internal RAM blocks from `0x00040000`
   (with normal- and short-word aliases), and a loaded program starting at `0x00080000`; a disassembler for the
   ADSP-214xx, [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc), covers its instruction set [documented
   ([ADSP-2126x Hardware Reference](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf)); inferred (the disassembler)].

## Sources

[sources.md](https://wiki.jamtronix.com/fbq2496/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
