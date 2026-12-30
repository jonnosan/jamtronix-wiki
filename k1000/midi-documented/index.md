# Kurzweil 1000 series: documented MIDI implementation

## Sources

[Kurzweil 1000 Series Developer Information](https://www.k1000.net/downloads/Manuals/K1Ksysex.pdf) (Kurzweil Music Systems, 1988; via K1000.net): the MIDI implementation (1st edition, March 1988), the system
exclusive messages, the binary data transfer protocol (2nd edition, April 1988) and an object overview. Restated in
our words below; reviews add the program scheme ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)).
Details in [sources.md](https://wiki.jamtronix.com/k1000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Parts | 16-part multitimbral; 20 voices (PX: 24), fewer when a program layers soundfiles | reported |
| V2 | Chaining | up to 12 modules can be linked over MIDI for 288 voices | reported |
| V3 | SysEx | maker ID `07`; device ID `00` by default, settable `00`–`7F`; the byte after the device ID is a product ID (`64` for the 1000 series) or, for the packet protocol, a message ID `78`–`7F` | documented |
| V4 | Product IDs | four bytes `64 p2 p3 p4`: PX `64 01 00 00`, PX Plus `64 01 01 01`, SX `64 01 02 00`, HX `64 01 03 00`, GX `64 01 04 00`, AX Plus `64 01 05 00`, 1200 Pro `64 01 05 02`, K1000 SE `64 02 01 00`, EX `64 03 01 01`, EGP `64 04 01 00` | documented |
| V5 | Data format | binary data goes seven bits a byte, each group of seven bytes followed by a byte of their high bits; packet checksums are 14 bits, the sum rotated left one bit before each 7-bit value is added, over the data bytes only | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Program change 0–99 | selects a program | review | reported |
| D2 | Program change 101 and up | selects a playlist of 100 programs, then a second program change picks one (program 925 is sent as 109, then 25) | review | reported |
| D3 | MIDI controllers | the version 5 OS adds more MIDI control sources, and keeps MIDI channel assignments through power-off | review | reported |
| D4 | SysEx dumps | used by Kurzweil's ObjectMover librarian and by the third-party editors K-edit and Kurle (named in [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) | review | reported |
| D5 | `F0 7E dev 06 01 F7` | version request; the reply is `F0 7E dev 06 02 07`, the four product ID bytes, two bytes of engine (OS) version and two of setup version, `F7` | developer information | documented |
| D6 | `F0 07 dev 64 01` buttons… `F7` | remote front panel: any number of button codes. `10` play/edit, `11` mode/layer, `12`/`13` chan/menu up/down, `14` both, `15`/`16` prog/param up/down, `17` both, `18`/`19` value yes/no, `1A` both; on the K1000 keyboard also `00`–`09` digits, `1B` enter, `1C` store, `20`–`22` banks A–C | developer information | documented |
| D7 | button code `7F` in D6 | "send display": the unit answers `F0 07 dev 64 02` and its display as ASCII, `F7` | developer information | documented |
| D8 | `F0 07 dev 64 03` type (2) id (2) RAM-flag `F7` | dump request for an object or a group (type `00` all types, id `00` all of a type; a non-zero flag limits it to objects in RAM) | developer information | documented |
| D9 | `F0 07 dev 64 04` pairs… `F7` | channel setup: a pair `00 m` sets the mode (1 Omni, 2 Poly, 3 Multi); a pair `c e` with `c` 1–16 enables (`00`) or disables (`01`) that channel | developer information | documented |
| D10 | `F0 07 dst 78`–`7B` src speed packs size(2) `F7` | sync levels 0 to 3: the two sides agree speed, packets outstanding and packet size before data moves (`78` may go to device 127 as a general call) | developer information | documented |
| D11 | `F0 07 dst 7C src pkt size(2)` data checksum(2) `F7` | data packet; packet numbers run 0–127 | developer information | documented |
| D12 | `F0 07 dst 7E src pkt F7`, `F0 07 dst 7F src pkt F7` | ACK, NAK; on a NAK the sender sends that packet again | developer information | documented |

## Where the unit differs from the documents

The 2.1 code's table for the 1000's own messages lists only `01` (D6, D7); whether 2.1 handles the dump request (D8) and channel setup (D9) by another route is open: [midi-undocumented.md](https://wiki.jamtronix.com/k1000/midi-undocumented/index.md). Everything else matches the code (code, 2.1).
