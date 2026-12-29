# Antares ATR-1a Auto-Tune

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Antares Audio Technologies, Scotts Valley, California (documented); all Antares hardware is now out of support (reported: [Antares end-of-support page](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document)) |
| I2 | Model(s) covered | ATR-1a Auto-Tune, a 1U real-time pitch corrector for one monophonic voice or instrument; and its sibling the original ATR-1 (1998), the same unit with older software, which owners could bring up to ATR-1a by changing one chip (reported: [Sound On Sound, July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)). Where the ATR-1 differs, the rows say so |
| I3 | Firmware studied | none read; facts from Antares's ATR-1a owner's manual (Rev 1.0, October 2000) and two Sound On Sound reviews. No firmware image is known publicly (see [No public firmware dump](#no-public-firmware-dump)) |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | ATR-1 reviewed October 1998 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-atr1)); ATR-1a manual dated October 2000 (documented), reviewed July 2001 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)); the Auto-Tune plug-in it is built on came out in 1997 (documented) |
| I8 | Latest official firmware | not found: the manual's start-up screen shows "ATR-1a version 1.3" while its MIDI chart is headed version 1.13 (documented); no Antares release list or download was found, and the maker no longer supports the unit (reported: [Antares](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document)) |
| I9 | Program storage | One socketed program chip (reported: [Sound On Sound, July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)); its type and size are not published; programs, songs and settings are kept in EEPROM (documented) |
| I10 | Update path | Chip swap: the ATR-1 to ATR-1a upgrade was a new IC, an IC puller and instructions (reported: [Sound On Sound, July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)); the unit has MIDI In only and no update message is documented (documented) |
| I11 | Tools to start with | not known; neither the CPU nor the DSP is named in any source found. "56-bit internal processing" in the specifications fits a Motorola DSP56000-family DSP, whose accumulators are 56 bits wide (inferred); a board photo would settle it |
| I12 | Hazards | Out-of-range SysEx values are not checked and give unpredictable results (documented); program and song SysEx write straight to EEPROM, with no confirmation and no way to read back first, as there is no MIDI Out (documented); the replacement chip must go in with its dot, not its label, as the guide (reported: [Sound On Sound, July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)); only the supplied 7-pin AC supply may be used (documented) |
| I13 | How a custom build gets in | A new chip in the program socket (inferred from the update path); refitting the stock chip undoes it (inferred); no custom firmware is known, and a dump of the stock chip is needed first |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what the manual gives: seven SysEx messages (mode, bypass, system, program and song data), the controllers and channel messages, and the chart; receive only | [midi-documented.md](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md) |
| S2 | Undocumented MIDI | none known; nothing read from the firmware | [midi-undocumented.md](https://wiki.jamtronix.com/atr-1a/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; no chip is identified and no service manual was found | [hardware.md](https://wiki.jamtronix.com/atr-1a/hardware/index.md) |
| S4 | Boot and firmware update | start-up screen with the version; update by chip swap; no power-on keys documented | [boot-and-firmware.md](https://wiki.jamtronix.com/atr-1a/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | EEPROM with 50 programs, 20 songs and the system settings; their SysEx records are documented byte by byte | [file-formats.md](https://wiki.jamtronix.com/atr-1a/file-formats/index.md) |
| S6 | Menu map | every page from the manual; no key press or display read is documented, so a script cannot navigate, though it can switch mode, bypass and program by MIDI | [menu-map.md](https://wiki.jamtronix.com/atr-1a/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | A documented SysEx set under the Antares ID `00 01 26` with a device number 0–15: select Program or Song mode, bypass on and off, and whole system (14 bytes), program (31 bytes) and song (34 bytes) records; there is no checksum, no dump request and no reply, since the unit has no MIDI Out | documented |
| F2 | A program or song record goes to EEPROM but does not take effect until that program or song is selected again; system records take effect at once; the manual asks for 200 ms between records for the EEPROM write | documented |
| F3 | Target notes can come from MIDI live (Note mode: the held notes are the scale) or be captured into a program's scale (Make Scale From MIDI) | documented |
| F4 | Speed, vibrato rate and vibrato delay can each be put on a controller from 14 to 31; controller 96 (data increment) steps programs or song steps; pitch bend is ±200 cents | documented |
| F5 | The firmware is one socketed chip: the ATR-1 became an ATR-1a by changing it; no image has been published | reported ([Sound On Sound](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)); the absence checked 29 Dec 2026 |
| F6 | The version shown at start-up (1.3) and the one on the MIDI chart (1.13) disagree in the same manual | documented |

## No public firmware dump

No image of the ATR-1 or ATR-1a program chip was found anywhere, as checked on 29 Dec 2026:

| ID | Where | What was found |
|---|---|---|
| W1 | The [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) on the Internet Archive, its full file list | no Antares file |
| W2 | The [MAME source](https://github.com/mamedev/mame/tree/master/src/mame) | no Antares driver or ROM entry |
| W3 | Internet Archive searches for ATR-1, ATR-1a and Antares with EPROM, firmware or ROM | manuals only: copies of the ATR-1a manual and an [ATR-1 user's guide](https://archive.org/details/manualzilla-id-7304149) |
| W4 | Antares's own site | an end-of-support notice and no hardware downloads ([Antares](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document)) |
| W5 | The [altstrument](https://altstrument.org) directory and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | no entry |

The program chip is socketed (reported: [Sound On Sound, July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)),
so a dump needs no soldering: lift the chip, read it, and note its part number, its label and the version the unit
shows at start-up. An ATR-1 that was never upgraded holds the older software, and is worth reading too (inferred).

## Sources

[sources.md](https://wiki.jamtronix.com/atr-1a/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
