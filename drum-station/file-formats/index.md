# Novation Drum Station: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md); the SysEx dump
is in [midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md) and [midi-undocumented.md](https://wiki.jamtronix.com/drum-station/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | AT28C64 EEPROM (8 KB) | the 15 user programs, the MIDI channels and the auto-trigger tempo | the panel's WRITE; SysEx dumps | documented (what is kept); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (the chip) |
| M2 | Program ROM | the 25 factory programs | read-only | inferred |

There is no card or disk. Programs leave the unit only as SysEx (documented).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Program | every knob of both kits plus the per-program utility settings (front cut, velocity routing, note off, GM kit, output set, assign banks, distortion). Byte layout not decoded | documented (contents) |
| F2 | Globals | MIDI receive and transmit channels, auto-trigger tempo (global, not per program). MAME's hand-made defaults put a MIDI channel (10) at EEPROM offsets `0x07FB` and `0x07FE` and the auto-trigger tempo at `0x07FC`; the factory EEPROM is not dumped, so these are MAME's guesses | documented (contents); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (offsets) |
| F3 | SysEx program dump | `F0 00 20 29 02 01 22` + **140 data bytes** + `F7`, each data byte sent as **two MIDI bytes, high nibble first** (so the 140 bytes occupy 280 wire bytes and the whole message is 288 bytes — the size of the one published dump). The 140-byte byte layout is not decoded | code (20 Dec 2026) |
| F4 | SysEx bulk dump | command `0x11`, the same nibble split, **2048 data bytes**; carries the MIDI channels too (the manual's "SA" save). It is the user memory `0xB000`–`0xB7FF`, byte for byte | code (20 Dec 2026); measured 26 Dec 2026 |
| F5 | Demo song | program ROM `0x674A`-`0x7FD7`: MIDI messages with running status, each followed by a time byte. `FE` only adds time; any other `Fx` byte starts the song again. Channel 10 plays inside, channel 1 (a bass part) goes to MIDI OUT. 1,804 events, about 42 bars | code; inferred (the bar count) |
