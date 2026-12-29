# TT-606: file and filesystem formats

What a TT-606 backup contains, decoded from captures and confirmed on a unit. The backup/restore **transport** —
the SysEx framing, the 6-bit packing, the connect/unlock/restore sequence and the commands — is in
[midi-undocumented.md](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md); below is the data those packets carry. The pattern bit map and the
framing were first decoded by [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) [reported].

> **A backup carries the unit's serial number** in every packet, and a restore is checked against it. Never
> publish or share a backup file. Nothing in this repo contains one.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory (type not yet mapped; [hardware.md](https://wiki.jamtronix.com/tt606/hardware/index.md)) | 64 patterns (4 pages × 16), each 1–64 steps with a fill; 9 tracks of up to 240 bars; kits and settings | the backup/restore SysEx protocol ([midi-undocumented.md](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md)) | documented (what it holds); measured 22 Nov 2026 (the backup format) |

There is no removable media and no filesystem exposed to the user: user data leaves the unit only as a
serial-numbered SysEx backup, whose decoded structure is below.

## Formats

The backup's sections, and the layout of a pattern and a track within it:

| ID | Sections | Contents | Tag |
|---|---|---|---|
| S1 | 0–3 | patterns 1–64, sixteen per section (one per coloured page). A pattern is 2 × pages packets: its 16-step pages, then its fill's pages | measured 22 Nov 2026 |
| S2 | 100–108 | the nine tracks | measured 22 Nov 2026 |
| S3 | 127 | the end of the backup | measured 22 Nov 2026 |
| S4 | others | not decoded, passed through. The manual says a backup also holds clips, kits and system settings (system colour, MIDI channels) | documented (what a backup holds) |

**A pattern packet's data** [measured 22 Nov 2026]:

All rows: measured 22 Nov 2026, unless a row says otherwise.

| ID | Bytes | Contents |
|---|---|---|
| P1 | 0 | pages << 5 \| sequence |
| P2 | 1–4 | `01 FE <step count> <flags>` (`01 FF …` = never written). The flags byte takes `00`/`20`/`40`/`80`, meaning unknown |
| P3 | 5–68 | 16 steps × 4 bytes |
| P4 | 69 | checksum |

**A step** is a 32-bit little-endian word. Each voice has two state bits (00 off, 01 hit, 10 flam, 11 roll) and an
accent bit; the cymbal's accent sits apart because byte 3 is full [measured 22 Nov 2026; reported (map: [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools))]:

All rows: measured 22 Nov 2026; the map reported ([rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools)), unless a row says otherwise.

| ID | Byte | Bits |
|---|---|---|
| W1 | 0 | BD 0–1 state, 2 accent; SD 3–4, 5 |
| W2 | 1 | LT 8–9, 10; HT 11–12, 13 |
| W3 | 2 | RS 16–17, 18; CP 19–20, 21; CY accent 22 |
| W4 | 3 | CH 24–25, 26; OH 27–28, 29; CY state 30–31 |

**A track section** is one record per 16-bar page: `00 FF <total bars>`, then per bar `<slot − 1, + 0x80 for the
fill> FF 01` (`FF FF 01` = an empty bar); up to 240 bars. A page whose content has odd length ends with the usual
checksum, an even one with `00 00`; pages past the end of the track are `00` plus (section + index − 1). For an
empty track's first page the unit has written both the checksum and checksum − 1 for identical content, so that
byte isn't strictly checked [code (generated records match the unit's own)]. **But the unit ignores track
sections on restore** (X5): tracks have to be entered on the panel.

