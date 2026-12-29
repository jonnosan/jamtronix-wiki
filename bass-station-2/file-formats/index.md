# Bass Station II: file and filesystem formats

The user data the synth stores and how. The firmware container is in
[boot-and-firmware.md](https://wiki.jamtronix.com/bass-station-2/boot-and-firmware/index.md); the SysEx that carries these over the wire is in the midi-* files.

## Storage

All user data lives in the MCU's on-chip flash (there is no removable media and no USB mass storage). The firmware
update rewrites only the lower application region; the pages above it hold persistent user data and survive an
update [code].

| ID | Item | Where | Reached by | Tag |
|---|---|---|---|---|
| S1 | Patches | flash patch store, 128 patches (0–63 factory, 64–127 user) | Program Change; On-Key Dump; SysEx `40`/`41`/`00`/`01` | code; documented |
| S2 | AFX overlays | 8 banks in flash at `(bank+0x41)*0x800`, 2,048 bytes/bank | AFX SysEx `49`–`4F`; key recall; NRPN 0:112 bank-select | code |
| S3 | Tuning tables | 9 tables in RAM, 1–8 stored in flash | MTS SysEx; saved by `48` or SAVE on the tuning page | code; documented |
| S4 | Globals: MIDI channel, tune, input gain, wheel calibration | 16-byte records at `0x0801F000` | the On-Key global pages, NRPN 64:n, SysEx `04`/`44` (**don't send `04`**, [midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md)) | code |
| S5 | Greeting | `0x08020800` | SysEx `47` | code; documented |
| S6 | Analogue calibration | 32 bytes at `0x0801A800` | the power-on calibration; SysEx classes `0x74`/`0x75` (**do not send**) | code |

## Formats

### Patch dump

The patch SysEx is `F0 00 20 29 00 33 00 <00|01> … F7`. The firmware accepts **two message lengths — 122 and 154
bytes** — the 154-byte form being the current one; the current-patch dump the synth emits is 154 bytes [code].
Novation does not document the byte layout. The **byte-by-byte parameter offset table is prior art**
([francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx)): a fixed-offset bitfield map (not CC/NRPN-indexed), a 16-byte
ASCII patch name near the end, and the two-byte value encoding (byte1 = value÷2, byte2 = 0 or 0x40) confirmed in
the dump builder here [reported; code (the two lengths and the encoding)]. Byte 125 of the 154-byte dump holds the
patch's AFX overlay bank as bank × 8 [measured 17 Dec 2026].

### AFX overlay slot

New here — Novation's documents give the `4E`/`4F` SysEx frame ([midi-documented.md](https://wiki.jamtronix.com/bass-station-2/midi-documented/index.md), S10 and S11) but not the body. Read from the code [code; the per-field
parameter names are inferred]:

All rows: code (the firmware image; the per-field parameter names inferred), unless a row says otherwise.

| ID | Field | Detail |
|---|---|---|
| O1 | Slot size | **81 bytes** (`0x51`): byte[0] = occupied flag (`0x00` written, `0xFF` empty), then 80 bytes of patch-parameter image |
| O2 | Payload grouping | the 80 bytes are blitted from three contiguous live-patch RAM regions (52 + 20 + 8 bytes); the groups correspond to the guide's "overlay parameter list" (osc sync/waves/ranges/tunings, mixer, filter, envelopes, LFOs, arp, fx) but are not named field-by-field in the code |
| O3 | SysEx body | the `4E`/`4F` frame is **106 bytes**: 9 bytes of header (`F0 00 20 29 00 33 00`, command, slot number) + **96 bytes of standard MIDI 7-bit packing** (12 blocks of [1 high-bits byte + 7 data bytes]) + `F7`, decoding to the 81-byte slot |
| O4 | Bank layout | 8 banks, 25 slots each (25 × 81 = 2,041 ≤ 2,048); current bank in RAM, loaded on bank change; bank select = NRPN 0:112 / SysEx `50`, write-protect = NRPN 0:116. On a unit, banks 1–4 held 25 used overlays and 5–8 were blank, the guide's defaults (measured 17 Dec 2026) |
| O5 | Key recall | MIDI notes 48–72 (C2–C4, 25 keys) map to overlay 0–24; an empty slot is initialised from the current patch |
| O6 | Index quirk | export accepts slots 0–25; import, copy, move and clear do **not check** the number, and above 24 they write past the bank in RAM. Use 0–24 only |

### v4.15 overlay-config table

v4.15 adds a separate **25 × 16-byte overlay-config table** (400 bytes) managed by SysEx `51`–`58`: clear-all,
clear-one, write-16, read-16-back, set one value, select, read the MIDI channel (see [midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md),
D6) [code]. On a unit, `54` answered for records 0 to 25, and the table read the same in every bank compared
([midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md), T4) [measured 17 Dec 2026].

### Tuning tables

9 tables of per-note retuning, written by MTS real-time SysEx; tables 1–8 are saved to flash by `48` or by SAVE on the
tuning page. Table 0 is reset at every power-on [code; documented].
