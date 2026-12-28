# Waldorf Microwave: file and filesystem formats

What user data the two Microwaves store and how. The dumps are in [midi-documented.md](https://wiki.jamtronix.com/microwave/midi-documented/index.md#messages).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Microwave I: battery-backed static RAM | sounds, multis, user waves and wavetables, tables, maps, globals | the panel; SysEx | documented |
| M2 | Microwave I: RAM card (cartridge) | sounds and multis; a cartridge dump moves a whole card | the slot; SysEx `14` / `54` | documented |
| M3 | Microwave II: flash | the OS, and also the user memory (sounds A001–B128, multis, wavetables, globals) | the panel; SysEx; the Dump menu's Reorganize Memory tidies its file system | documented; flash holding presets reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Formats

### Microwave I sound

180 data bytes, about 160 used: oscillators, waves (wavetable, start wave, start sample), mixer, filter, three envelopes and the eight-step wave envelope, modifiers; a valid flag of `55` at the end. Byte by byte in Waldorf's SysEx 2.00 document (documented); not copied here.

### Microwave I waves and tables

Waves 0–245 and 368–505 are ROM and ignored when received; 246–367 are user waves. A wave control table lists the waves of a wavetable; positions 0 and 60 must hold valid waves (documented).

### Microwave II sound

256 bytes (SDATA), the first byte a sound format version; parameter list in the 2.16 document and the manual's appendix (documented).

### Microwave II waves and tables

A wave is 128 signed 8-bit samples; a table refers to 64 waves. 506 factory waves and 32 factory tables, with user waves and tables in RAM (reported: [The Usual Suspects](https://theusualsuspects.io/technical/xenia)).
