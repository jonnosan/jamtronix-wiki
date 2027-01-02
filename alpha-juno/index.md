# Roland Alpha Juno-1 and Alpha Juno-2

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the Alpha Juno-1 (JU-1, 49 keys) and Alpha Juno-2 (JU-2, 61 keys with velocity, aftertouch and a cartridge slot): six-voice DCO synths (documented: [JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985), [HS-10](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf) and [HS-80](https://cdn.roland.com/assets/media/pdf/HS-80_OM.pdf) owner's manuals). Related, not covered: the HS-10 and HS-80 (SynthPlus 10 and 80; the HS-80 adds panel switches and input jacks) and the [MKS-50](https://cdn.roland.com/assets/media/pdf/MKS-50_OM.pdf) module |
| I3 | Firmware studied | JU-1 2.6U and JU-2 2.5U, from a public firmware collection (the images MAME's sets name), read for SysEx receive and version text; versions known: JU-1 1.4, 1.5, 2.3U, 2.5U, 2.6U, and JU-2 1.1, 1.2, 1.4, 2.1U, 2.2U, 2.4U, 2.5U (reported: [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp) names JU-1 2.6 and JU-2 2.4 and 2.5 images (reported) |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | JU-1 1985, JU-2 1986 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)); the JU-1 service notes are dated December 1985 (documented) |
| I8 | Latest official firmware | JU-1 2.6U, JU-2 2.5U (reported: [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)); no dates found |
| I9 | Program storage | One 16 KB EPROM (27128) beside a ROM-less 8032, socketed (documented); see [V1](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#V1) |
| I10 | Update path | EPROM swap only; Roland supplied replacement EPROMs by label (documented: service notes); see [U1](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra's built-in 8051 language (the 8032 is an 8052-class part), EPROM at code `0x0000` (inferred); [MAME's alphajuno](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp) maps it, no sound (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | Power-on key pairs reset the settings or copy the presets over the 64 memory tones (documented); see [K2](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#K2), [K3](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#K3) |
| I13 | How a custom build gets in | A 27128, or a larger pin-compatible EEPROM, in the program socket; undone by refitting the original (reported: [Jeroen Oldenhof](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/)) |
| I14 | Presets | 64 preset tones read-only, 64 memory tones in battery RAM; on the JU-2 64 more on an M-64C cartridge (documented; the cartridge reported: [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#spec)) |
| I15 | Processor | P8032AH (8051 family) at 12 MHz, a Roland MB87123 DCO chip, an IR3R05 filter and amplifier chip (documented: service notes; the clock reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the HS-10's implementation (channel messages, MIDI functions, APR, IPR, BLD and the handshake set), whose format byte names the JU-1 and JU-2 | [midi-documented.md](https://wiki.jamtronix.com/alpha-juno/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: JU-1 2.6U and JU-2 2.5U take only the documented SysEx; no Identity reply | [midi-undocumented.md](https://wiki.jamtronix.com/alpha-juno/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the JU-1 chip list from the service notes; MAME's memory map for both models | [hardware.md](https://wiki.jamtronix.com/alpha-juno/hardware/index.md) |
| S4 | Boot and firmware update | versions, the images MAME names, four service-note power-on keys and the version display | [boot-and-firmware.md](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery RAM, tape, cartridge; the 32-byte tone record | [file-formats.md](https://wiki.jamtronix.com/alpha-juno/file-formats/index.md) |
| S6 | Menu map | play, tone modify, edit, name, write, tune/function, MIDI and data transfer, from the HS-10 owner's manual; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/alpha-juno/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A service test mode**: OCT TRANSPOSE DOWN + TUNE/FUNCTION held at power-on shows `$ADJ/INS MODE!!` and gives the four tone-modify buttons test roles (rotary voice assignment, a VCF test sine, hold, a basic-wave setting). Three more key pairs check the RAM and LCD, reset the function memory, or copy the presets into memory ([K1](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#K1)–[K4](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#K4)) | documented ([JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985), pp. 11–12) |
| F2 | **The CPU is an 8051-family P8032AH with an external 27128 EPROM**; the MKS-50 has an MSM80C31F with the same EPROM type | documented (JU-1 and [MKS-50](https://archive.org/details/roland_MKS-50_SERVICE_NOTES) service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| F3 | Roland SysEx `F0 41 op 0n 23 …`: format `23` for the JU-1 and JU-2, APR `35` (36 values and a 10-character name), IPR `36`, BLD `37` (four 32-byte tones a message, in nibbles), and the handshake codes `40`–`4F` | documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf), MIDI implementation) |
| F4 | **A third-party build exists**: Jeroen Oldenhof patched JU-2 2.5 to drive an OLED display, by disassembling the 8051 code and changing every display write; MAME carries it as a set | reported ([Jeroen Oldenhof](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| F5 | The 16-character display is addressed as two lines of eight (`0x00` and `0x40`) | reported ([Jeroen Oldenhof](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| F6 | PORTAMENTO + MOD RATE held at power-on briefly shows the program version and a date | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| F7 | The tone-modify buttons send IPR parameter 48 when pressed (increment or decrement of ENV TIME, BRILLIANCE, MOD DEPTH or MOD RATE); the unit ignores it when received | documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf)) |

## Sources

[sources.md](https://wiki.jamtronix.com/alpha-juno/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
