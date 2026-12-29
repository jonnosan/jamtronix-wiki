# Novation Drum Station: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md); the SysEx dump
is in [midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md) and [midi-undocumented.md](https://wiki.jamtronix.com/drum-station/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | EEPROM, 2 KB (28C17AF on our unit) | the 15 user programs, the MIDI channels and the auto-trigger tempo | the panel's WRITE; SysEx dumps | documented (what is kept); measured 20 and 26 Dec 2026 (the chip, its contents) |
| M2 | Program ROM | the 25 factory programs, 136 bytes each from `0x5A02`: program *n* at `0x5A02` + 136*n*, up to the demo song at `0x674A` | read-only | code; measured 26 Dec 2026 (six of them compared with what the unit loads) |

There is no card or disk. Programs leave the unit only as SysEx (documented).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Program | every knob of both kits plus the per-program utility settings. 136 bytes in both the program ROM and the EEPROM, unpacked to 140 when chosen: [the edit buffer](#the-edit-buffer) | documented (contents); measured 26 Dec 2026 (layout) |
| F2 | EEPROM | program 25 + *n* at `0xB000` + 136*n*; settings in the last 8 bytes: MIDI transmit channel `0xB7FB`, receive channel `0xB7FE`. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) also puts the auto-trigger tempo at `0xB7FC`. `0xB7FD` held the number of the program in use | measured 26 Dec 2026 (programs, both channels); inferred (`0xB7FD`); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (tempo) |
| F3 | SysEx program dump | `F0 00 20 29 02 01 22` + **140 data bytes** + `F7`, each data byte sent as **two MIDI bytes, high nibble first** (so the 140 bytes occupy 280 wire bytes and the whole message is 288 bytes — the size of the one published dump). The unit receives them straight into [the edit buffer](#the-edit-buffer), so they are laid out like it | code (20 Dec 2026) |
| F4 | SysEx bulk dump | command `0x11`, the same nibble split, **2048 data bytes**; carries the MIDI channels too (the manual's "SA" save). It is the user memory `0xB000`–`0xB7FF`, byte for byte | code (20 Dec 2026); measured 26 Dec 2026 |
| F5 | Demo song | program ROM `0x674A`-`0x7FD7`: MIDI messages with running status, each followed by a time byte. `FE` only adds time; any other `Fx` byte starts the song again. Channel 10 plays inside, channel 1 (a bass part) goes to MIDI OUT. 1,804 events, about 42 bars | code; inferred (the bar count) |

## The edit buffer

The program being played, 140 bytes at CPU data `0x0100`. Places are offsets in hex. A knob byte holds 0-127 in bits 0-6 (front
cut 0-99). Measured on 26 Dec 2026: each CC set to three values on a unit and read back, each level by sound.

All rows: measured 26 Dec 2026 (each CC set to three values on a unit and read back), unless a row says otherwise.

| ID | Drum | Places |
|---|---|---|
| E1 | 909 bass drum | level `01`, tune `00` (CC 76), attack `02` (CC 77), decay `03` (CC 78), distortion `05` high half (CC 107), pan `05` low half (CC 106), front cut `04` (CC 105) |
| E2 | 909 snare | level `0B`, tune `0A` (CC 79), tone `0C` (CC 80), snappy `0D` (CC 81), distortion `0F` high half (CC 110), pan `0F` low half (CC 109), front cut `0E` (CC 108) |
| E3 | 909 low tom | level `15`, tune `14` (CC 85), decay `16` (CC 86), distortion `18` high half (CC 84), pan `18` low half (CC 83) |
| E4 | 909 mid tom | level `1A`, tune `19` (CC 90), decay `1B` (CC 91), distortion `1D` high half (CC 89), pan `1D` low half (CC 88) |
| E5 | 909 high tom | level `24`, tune `23` (CC 95), decay `25` (CC 96), distortion `27` high half (CC 94), pan `27` low half (CC 93) |
| E6 | 909 rim shot | level `07`, tune `06` (CC 98), pan `09` low half (CC 97) |
| E7 | 909 clap | level `11`, tune `10` (CC 100), pan `13` low half (CC 99) |
| E8 | 909 closed hat | level `1F`, tune `1E` (CC 102), decay `20` (CC 103), distortion `22` high half (CC 101), pan `22` low half (CC 111) |
| E9 | 909 open hat | level `33`, tune `32` (CC 104), decay `34` (CC 113), pan `36` low half (CC 112) |
| E10 | 909 crash | level `29`, tune `28` (CC 115), decay `2A` (CC 116), pan `2C` low half (CC 114) |
| E11 | 909 ride | level `2E`, tune `2D` (CC 118), decay `2F` (CC 119), pan `31` low half (CC 117) |
| E12 | 808 bass drum | level `38`, tune `37` (CC 23), tone `39` (CC 24), decay `3A` (CC 25), distortion `3C` high half (CC 22), pan `3C` low half (CC 21), front cut `3B` (CC 20) |
| E13 | 808 snare | level `46`, tune `45` (CC 29), tone `47` (CC 30), snappy `48` (CC 31), distortion `4A` high half (CC 28), pan `4A` low half (CC 27), front cut `49` (CC 26) |
| E14 | 808 low tom | level `51`, tune `50` (CC 35), decay `52` (CC 36), distortion `54` high half (CC 34), pan `54` low half (CC 33) |
| E15 | 808 mid tom | level `5B`, tune `5A` (CC 40), decay `5C` (CC 41), distortion `5E` high half (CC 39), pan `5E` low half (CC 38) |
| E16 | 808 high tom | level `65`, tune `64` (CC 45), decay `66` (CC 46), distortion `68` high half (CC 44), pan `68` low half (CC 43) |
| E17 | 808 rim shot | level `3E`, tune `3D` (CC 48), pan `40` low half (CC 47) |
| E18 | 808 clap | level `42`, tune `41` (CC 50), pan `44` low half (CC 49) |
| E19 | 808 cowbell | level `6A`, tune `69` (CC 53), distortion `6C` high half (CC 52), pan `6C` low half (CC 51) |
| E20 | 808 closed hat | level `4C`, tune `4B` (CC 55), decay `4D` (CC 56), pan `4F` low half (CC 54) |
| E21 | 808 open hat | level `56`, tune `55` (CC 58), decay `57` (CC 59), pan `59` low half (CC 57) |
| E22 | 808 crash | level `5F`, tone `60` (CC 61), decay `61` (CC 62), pan `63` low half (CC 60) |
| E23 | 808 low conga | level `76`, tune `75` (CC 65), distortion `78` high half (CC 64), pan `78` low half (CC 63) |
| E24 | 808 mid conga | level `72`, tune `71` (CC 68), distortion `74` high half (CC 67), pan `74` low half (CC 66) |
| E25 | 808 high conga | level `6E`, tune `6D` (CC 71), distortion `70` high half (CC 70), pan `70` low half (CC 69) |
| E26 | 808 maracas | level `7A`, tune `79` (CC 73), pan `7C` low half (CC 72) |
| E27 | 808 claves | level `7E`, tune `7D` (CC 75), pan `80` low half (CC 74) |

| ID | Place | Holds | Tag |
|---|---|---|---|
| G1 | bit 7 of a level byte | velocity moves the level; clear: every hit equally loud | measured 26 Dec 2026 |
| G2 | the low half with pan | 0 to 8: left to right, 4 centre, on the main outputs; 9 to 14: individual output 1 to 6 (DSP buses `0x3FC0`, `0x3FC2`, up to `0x3FCA`) | code (emulator); inferred (which bus is which output) |
| G3 | `81` to `84` | the drums of assign banks A to D. `81` moves notes 12-23, `83` notes 96-107, `84` notes 108-119; changing `82` did not move bank B's notes (84-95) in the emulator, so B is by position only. Drum numbers: 0-10 the 909, 11-21 the 808 | code (emulator); inferred (`82`) |
| G4 | `85` to `8A` | six more 5-bit numbers; no note's drum followed them; use not found | code (emulator) |
| G5 | `8B` | the kit on the General MIDI notes: 1 the 909, 0 the 808 | measured 25 Dec 2026 |
| G6 | `08`, `12`, `17`, `1C`, `21`, `26`, `2B`, `30`, `35`, `3F`, `43`, `4E`, `53`, `58`, `5D`, `62`, `67`, `6B`, `6F`, `73`, `77`, `7B`, `7F` | no knob or CC writes them, but the sound follows them; meaning not worked out | code (emulator) |

**Stored, a program is 136 bytes**: places `00` to `80` as they are, then 7 bytes holding `81` to `8A` as ten 5-bit numbers and
`8B` as one bit, lowest bits first (measured 26 Dec 2026: stored bytes against the buffer).
