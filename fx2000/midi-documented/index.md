# Behringer Virtualizer 3D FX2000: documented MIDI

What Behringer's user manual documents, restated, then where one unit, or the code read from its flash, was found
to behave otherwise or to fill a gap. The program change mapping and the bypass behaviour were tried on a unit; the
dump's contents are from the code ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)) and not yet tried.

## Sources

The user manual's MIDI chapter, SETUP pages, MIDI implementation chart and controller table (D1 in
[sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md)). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channel | one channel, 1–16, or OFF, which switches MIDI off; set on the CHAN page and kept over power-off | documented |
| C2 | Omni | OMNI ON receives on all 16 channels | documented |
| C3 | Directions | controllers (CONT) and program changes (PRGM) each OFF, RECV (receive only), SEND (send only) or BOTH | documented |
| C4 | Maker ID | Behringer's `00 20 32`; the manual prints no SysEx bytes at all. The program's dump frame uses it ([X2](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md#X2)) | documented (the absence); code (the ID) |
| C5 | Banks | factory presets (I., in ROM) and user presets (U., in RAM), 100 each; CC 0 chooses the bank a program change recalls | documented |
| C6 | Ports | IN, OUT and THRU; THRU passes what arrives at IN | documented |

## Messages

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| M1 | Program Change | 0–99 recalls preset 001–100 of the bank set by CC 0, sent and received as PRGM allows | documented; measured 30 Nov 2026 (the numbering, D1 below) |
| M2 | Control Change | CC 0 and 102–116, below, sent and received as CONT allows. The code's handler takes the same numbers with the same meanings, and only on the unit's channel (or any, with OMNI on) | documented; code |
| M3 | CC 112, store | stores the current settings to user preset U.001–U.100 (value 0–99) without asking, only when SETUP → MIDI → STOR is ON; STOR is OFF after every power-on | documented |
| M4 | System Exclusive out | SETUP → MIDI → DUMP, then turn the wheel: the whole memory, all presets and settings, goes out; the display shows `GO` | documented |
| M5 | System Exclusive in | SETUP → MIDI → DR.EN, turn the wheel until it blinks: an incoming dump is stored as it arrives, without asking; turning the wheel again (`----`) stops it. Audio is off during any SysEx transfer | documented |
| M6 | Not sent or received | notes, velocity, aftertouch, pitch bend, song position and select, tune request, MIDI clock and real-time commands, local, all notes off, active sensing, reset. The receive parser drops every byte from `F8` up as it arrives and passes on no system common message | documented (the chart); code |

### Controllers

| ID | CC | Parameter | Values | Tag |
|---|---|---|---|---|
| CC1 | 0 | bank | 0 factory (ROM), 1 user (RAM) | documented |
| CC2 | 102 | algorithm | 0–70 (effects 1–71) | documented |
| CC3 | 103–108 | Edit A to Edit F | the effect's own range | documented |
| CC4 | 109 | EQ low | 0–32 for −16 to +16 dB | documented |
| CC5 | 110 | EQ high | 0–32 for −16 to +16 dB | documented |
| CC6 | 111 | mix | the effect's own range | documented |
| CC7 | 112 | store | 0–99 to U.001–U.100, with STOR on | documented |
| CC8 | 113 | in/out | 0 bypass, 1 effect in | documented |
| CC9 | 114 | combination mode | 0 `SER1`, 1 `SER2`, 2 `PARA` | documented |
| CC10 | 115 | input mode | 0 mono, 1 stereo | documented |
| CC11 | 116 | output mix | 0 external (100% wet), 1 internal | documented |

These are the same numbers, in the same order, as the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/midi-documented/index.md)'s dispatch table
[documented; code, on the DSP2024P].

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| D1 | **Preset numbers run 001–100**, and program change *n* recalls preset *n* + 1: program change 2 recalled I.003. The controller table and the preset sheet number them 001–100 too; only the manual's prose says I.000–I.100 and U.000–U.100 | measured 30 Nov 2026; documented |
| D2 | **Bypass with OUTPUT = EXTN silences the output**: no dry signal comes back, where the manual presents bypass as a way to hear the original signal | measured 28 and 30 Nov 2026 |
| D3 | **The bypass state is kept across program changes** | measured 30 Nov 2026 |
| D4 | **A program change mutes the output for about 100–200 ms** while the new preset loads | measured 30 Nov 2026 (by ear) |
| D5 | The manual documents no SysEx bytes, header or model byte. The code's frame is `F0 00 20 32 00 1E 0F`, 1,160 packed bytes, `F7` ([X2](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md#X2)) | documented (by its absence); code |
| D6 | **The DUMP sends one preset, not the whole memory**: each frame carries the working preset, its number and the SETUP settings, where the manual describes the complete storage going out ([M4](#M4)). Receiving one copies its preset into the working preset. To back up all 100 user presets, dump each one in turn | code; not tried on a unit |
| D7 | **No reply to any SysEx**: the program never answers a SysEx and has no request it serves; DR.EN accepts a dump only while that page is armed | code |
| D8 | Controllers and program changes are ignored while a dump is being received | code |
