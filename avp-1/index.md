# Antares AVP-1 Vocal Producer

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Antares Audio Technologies, Scotts Valley, California (documented: the [owner's manual](https://archive.org/details/manuallib-id-2674328)); all Antares hardware, the AVP-1 named, is now out of support (reported: [Antares end-of-support page](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document), from its search listing) |
| I2 | Model(s) covered | the **AVP-1 Antares Vocal Producer**, a 1U mono channel strip for voice: input trim, mic modeler with tube saturation, Auto-Tune pitch correction, compressor and gate, de-esser, two-band EQ, automatic double tracking, 35 presets, MIDI In and Out (documented). It follows the [ATR-1a](https://wiki.jamtronix.com/atr-1a/index.md) Auto-Tune unit: the same pitch controls (speed and sensitivity 0–25, detune ±100 cents, detection up to C6), the same 2 × 20 LCD, knob, cursor and PAGE keys, no power switch and a footswitch sensed at power-on (documented, both manuals); its mic modeler comes from the AMM-1 (reported: [Sound On Sound, May 2002](https://www.soundonsound.com/reviews/antares-avp1)) |
| I3 | Firmware studied | none: **no dump is public anywhere we checked** on 29 Dec 2026: not in the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) (972 files, no Antares file), not in [MAME](https://github.com/mamedev/mame) (no Antares driver), not from Antares (no hardware downloads; the unit is out of support), and not in archive.org searches for the AVP-1 and for Antares firmware (one copy of the manual). No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | about 2002: the owner's manual is Rev 1.2 of January 2002 (documented); Antares's site showed the unit from November 2001 and called it new in April 2002 (reported: [Wayback Machine](https://web.archive.org/web/20020407234132/http://www.antarestech.com/products/avp.html)); reviewed May 2002 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) |
| I8 | Latest official firmware | not found: the start-up screen shows the version, but the manual prints no number (documented); no Antares release list or download was found, and the maker no longer supports the unit (reported) |
| I9 | Program storage | not known; no chip is identified in any source found (not known); 35 presets and the Setup values are kept without a stated memory type, and the factory presets can be restored from the panel (documented) |
| I10 | Update path | None documented (documented); the manual promises registered owners notice of software upgrades but gives no procedure; the dumps carry presets and settings only (documented); the ATR-1 was upgraded by a chip swap ([U3](https://wiki.jamtronix.com/avp-1/boot-and-firmware/index.md#U3), inferred) |
| I11 | Tools to start with | not known; neither the CPU nor the DSP is named anywhere found, nor the converters or the sample rate (not known); the unit's own SysEx dumps can be recorded from its MIDI Out and decoded without opening it ([L1](https://wiki.jamtronix.com/avp-1/midi-undocumented/index.md#L1), inferred) |
| I12 | Hazards | Only the supplied 9 V AC, 1000 mA supply may be used (documented); an owner reports that a 500 mA substitute made the voice sound robotic (reported: [Audiofanzine](https://en.audiofanzine.com/vocal-processor/antares-audio-technology/AVP-1-Vocal-Producer/user_reviews/)); a received dump or a factory restore overwrites presets without a backup (documented, [TC1](https://wiki.jamtronix.com/avp-1/menu-map/index.md#TC1), [TC2](https://wiki.jamtronix.com/avp-1/menu-map/index.md#TC2)); factory and user presets share the 35 locations (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) |
| I13 | How a custom build gets in | Not known: the program chip is not identified (not known); whether it is socketed is not published; no custom firmware is known, and a dump of the stock program is needed first |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what the manual gives: channel or OMNI, program change on or off, any controller 0–127 for each of 32 parameters, four kinds of SysEx dump out and reception in; no byte layout and no chart | [midi-documented.md](https://wiki.jamtronix.com/avp-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none known; nothing read from the firmware; leads listed | [midi-undocumented.md](https://wiki.jamtronix.com/avp-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, supply and specifications from the manual; no chip is identified and no service manual was found | [hardware.md](https://wiki.jamtronix.com/avp-1/hardware/index.md) |
| S4 | Boot and firmware update | start-up screen with the version; no update procedure; no power-on keys documented | [boot-and-firmware.md](https://wiki.jamtronix.com/avp-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 35 presets and Setup values; dump contents documented, layout not | [file-formats.md](https://wiki.jamtronix.com/avp-1/file-formats/index.md) |
| S6 | Menu map | every page from the manual: five modules, Setup, save, dump and restore; no key press or display read is documented, so a script cannot navigate | [menu-map.md](https://wiki.jamtronix.com/avp-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **No firmware dump is public**, and no chip is identified: not the CPU, the DSP, the converters or the program memory | reported (the absence, 29 Dec 2026) |
| F2 | **A MIDI Out and four SysEx dumps**: all presets and Setup, all presets, Setup only, or one preset, each reloaded only into the parts it carries; reception is off until enabled, and a bad dump is reported on screen. The [ATR-1a](https://wiki.jamtronix.com/atr-1a/index.md) has no MIDI Out, so this is the first Antares unit here whose memory can be read over MIDI | documented; the comparison documented in both manuals |
| F3 | **No SysEx layout is documented**: no device number, header, request or checksum; Antares's ID `00 01 26` and the ATR-1a's frame are the starting guess | documented (the absence); inferred (the guess) |
| F4 | **32 parameters, each on any controller 0–127**, and program changes for the 35 presets on one channel or OMNI; nothing else is received | documented |
| F5 | The Auto-Tune module is the ATR-1a's in its controls, and adds four input-type algorithms; detection reaches down to 42 Hz | documented |
| F6 | No custom firmware, emulator or teardown is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: [ATR-1a](https://wiki.jamtronix.com/atr-1a/index.md), Antares's earlier Auto-Tune rack unit.

## No public firmware dump

No image of the AVP-1's program was found anywhere, as checked on 29 Dec 2026:

| ID | Where | What was found |
|---|---|---|
| W1 | The [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) on the Internet Archive, its full file list (972 files) | no Antares file |
| W2 | The [MAME source](https://github.com/mamedev/mame/tree/master/src/mame) | no Antares driver or ROM entry; the name appears only for unrelated computer games |
| W3 | Internet Archive searches for the AVP-1 and Vocal Producer, and for Antares with firmware, EPROM or ROM | one copy of the [owner's manual](https://archive.org/details/manuallib-id-2674328); nothing else for the unit |
| W4 | Antares's own site: the current help centre and the old site's archived files | an end-of-support notice; on the old site, the manual, product images and audio demos only, no update file |

A dump needs the unit opened and the program chip found; if it is socketed, lift and read it, and note its part
number, its label and the version the unit shows at start-up (inferred).

## Sources

[sources.md](https://wiki.jamtronix.com/avp-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
