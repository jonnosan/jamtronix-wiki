# A-Station: file and filesystem formats

What the A-Station keeps in its flash, read from OS 2.1.02. It has no filesystem and no removable media:
everything lives at fixed flash addresses. The firmware image format and the update file are in
[boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md); the full flash and RAM map is in [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md); how a
sound or the globals travel over MIDI is in [midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md) and
[midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md). Below is the stored data.

## Storage

| ID | Flash region | Holds | Tag |
|---|---|---|---|
| M1 | 0x200000 / 0x210000 | the factory and the updated OS images (firmware, not user data) | code |
| M2 | 0x21FF00 (one 256-byte page) | the **stored globals**; a defaults page sits at 0x21FE00 | code |
| M3 | 0x220000 | the **factory sound banks**: 100 programs × 128 bytes (0x3200) per bank | code |
| M4 | 0x226400 | the **four user banks** (programs 100–499), 128 bytes per program | code |
| M5 | 0x239000–0x23FFFF | the **demo song**, a Standard MIDI File (below) | code; measured 24 Dec 2026 |

The addresses are the memory-map rows M6–M11 in [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md).

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| C1 | a **program** (one sound) | 128 bytes; each byte is one parameter. The map from CC/NRPN to byte offset is at 0xA4AE: offsets 0–127 are the program's bytes (see [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md) and the NRPN edits in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)) | code |
| C2 | a **bank** | 100 consecutive programs, 128 bytes each (0x3200) | code |
| C3 | the **globals** | one 256-byte flash page; the globals dump reads the stored values, not the live ones ([midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)) | code |

There is no on-media file format and no filesystem: a sound travels only as the parameter bytes its CC/NRPN
messages set, and a bank or the globals as the SysEx dump.

## The factory banks after an update

| ID | Item | Detail | Tag |
|---|---|---|---|
| C4 | Byte 43 cleared | the 1.0.06 → 2.1.02 update's program conversion (0x4E9E, 300 pages from 0x220000) runs over the **factory banks as well as the user banks**: on one unit, factory bank 1 read from flash after the update differs from the bank's dump taken under 1.0.06 in 11 programs, all at byte 43 (filter overdrive), now 0 in every one. The factory sounds of an updated unit are not quite the originals | code; measured 24 Dec 2026 |
| C5 | Copies | user banks 1 and 2 of a unit never edited equal factory banks 1 and 2. The factory banks as read from flash, factory bank 1 as dumped under 1.0.06, and the demo song area are on the [Internet Archive: novation-a-station-factory-programs-and-demo](https://archive.org/details/novation-a-station-factory-programs-and-demo) ([sources.md](https://wiki.jamtronix.com/a-station/sources/index.md), R5) | measured 24 Dec 2026 |

## The demo song

The demo is a **Standard MIDI File** at 0x239000: `MThd`, one `MTrk`, its events from +0x16. The factory song is
called "Demo 3": format 0, 52 bars at 138 bpm (about 90 s), 788 notes in 2,257 events, 9,022 bytes of track,
written as 36 whole 256-byte pages (the rest of the last page zero, then the factory fill). The player (2.1.02,
0x4C10–0x4E5E; 1.0.06's at 0x49D8 matches) reads it by these rules:

| ID | Rule | Where | Tag |
|---|---|---|---|
| DS1 | **Always 384 ticks per quarter**: the header's division is loaded, then overwritten with 0x180 | 0x4E34 | code |
| DS2 | Tempo from FF 51 (µs per quarter); 500,000 until the first | 0x4DD8, 0x4C5C | code |
| DS3 | Delta times are variable-length, up to 4 bytes | 0x4D6E | code |
| DS4 | **Every channel message needs its status byte: no running status.** A data byte where a status is due is read and dropped, and the next *n* bytes go out as data, misaligning the rest. The factory song has none | 0x4D0A–0x4D38 | code |
| DS5 | Each status 0x80–0xEF gets **the unit's Rx channel** and goes through the unit's own MIDI parser, so the file's channels don't matter: it plays as one part | 0x4E0C | code |
| DS6 | F0 *len* data: F0 and the data go through the parser, so a SysEx dump in the song is received as from MIDI IN; F7 *len* data: the data alone. A current-sound dump (type 00) in the song changes the sound mid-song, and a later program change brings a factory sound back. Only type 00: a type 01/02 with control 1 would store | 0x4DF2, 0x4DF6 | code; measured 24 Dec 2026 |
| DS7 | Metas: 2F ends the song; 51 sets the tempo; 01–07 and 7F are skipped by their variable-length length; **any other by a one-byte length** | table at 0xA600 | code |
| DS8 | While it plays, program changes pick **factory** banks (flag 0xB125): the factory song selects with CC 0 = 0, CC 32 = 1 or 2, then a program change. The bank and program in use are restored at the end | 0x4C14, 0x41E8 | code |
| DS9 | **It starts only in UTILITY mode** (MODE SELECT until the UTILITY LED, then DEMO/AUDITION; elsewhere that key auditions the sound or steps a menu). It stops at FF 2F or on DEMO/AUDITION; no loop, no length check | 0x3474–0x348A, 0x4C88, 0x4CAC | code; measured 24 Dec 2026 |
| DS10 | **What breaks it**: an F0/F7 of length 0 sends 2³² bytes into the parser and hangs until power-off (a do-while with no key check); a tempo slower than about 57.2 bpm (FF 51 above 1,048,575 µs) wraps, and exactly 0x100000 divides by zero; a song or delta of 2²⁰ ticks or more wraps the clock (ticks × 4096 in 32 bits) | 0x4DFA, 0x4E34, 0x4D3C | code |
| DS11 | Timing: a 1 kHz timer interrupt (0x9AA). Measured by reading the player's clock: 724.5 ticks/s for a 114 bpm song (113.2 bpm), so the timer runs at about 993 Hz | 0x9AA | code; measured 24 Dec 2026 |

**Replacing it** needs no OS update: the song is data in flash, and the OS's own page writer (0xFDC) can write it.
A stock OS offers no MIDI route to that writer; [OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md)'s monitor does. Rebuilt from its own
`.mid` by these rules, the factory song comes out byte-identical to the flash, padding included. Write page 0 last
(after an empty song in it first), so a stop half-way leaves an empty demo or the whole new one, and keep other MIDI
off the unit's input while it writes (each page goes in with interrupts off, longer than one MIDI byte). A song should
select its own sound (CC 0 = 0, CC 32 = bank, program change, as the factory one does): on an arpeggio or delay sound
a busy part turns to mush.

