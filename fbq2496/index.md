# Behringer FBQ2496 (Feedback Destroyer Pro)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) |
| I2 | Model(s) covered | the FBQ2496 Feedback Destroyer Pro: a 1U, two-channel, 24-bit / 96 kHz feedback suppressor and parametric EQ, 20 filters per channel |
| I3 | Firmware studied | none: no firmware image or update file was found, so nothing has been read. No addresses in this folder |
| I4 | Units examined | **no unit was examined.** Everything here comes from Behringer's user manual, [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV that shows the top of the board, chip makers' documents, and the work others have published on the [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md) sibling |
| I5 | Findings as of | 22 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2005 (reported: [Thomann](https://www.thomann.co.uk/behringer_fbq_2496_feedbackdes.htm)) |
| I8 | Latest official firmware | not found |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete as far as Behringer documents it: a control-change map (14 controllers), MIDI on/off and channel; no SysEx, no program change, no chart | [midi-documented.md](https://wiki.jamtronix.com/fbq2496/midi-documented/index.md) |
| S2 | Undocumented MIDI | not studied: no firmware read, no unit | [midi-undocumented.md](https://wiki.jamtronix.com/fbq2496/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the main chips from a board seen in [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV (top side only); no memory map | [hardware.md](https://wiki.jamtronix.com/fbq2496/hardware/index.md) |
| S4 | Boot and firmware update | how this DSP boots, from its maker's documents; no update file or update procedure found | [boot-and-firmware.md](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md) |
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
   FBQ1000 too, with the DEQ2496's keys [reported]. Whether the FBQ2496 has such a loader is unknown.
5. **The codec is reported to be a Cirrus Logic CS4272** (stereo 24-bit ADC and DAC)
   [reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22))];
   it is not on the top side of the board.
6. **Two relays give a hard bypass**, by BYPASS or when the power fails [documented]; they are Bestar BT-5S 5 V
   parts, one per channel [reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board)].

## Sources

[sources.md](https://wiki.jamtronix.com/fbq2496/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
