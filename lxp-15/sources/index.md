# Lexicon LXP-15 and LXP-15 II: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Lexicon, LXP-15 Owner's Manual (070-07831 Rev 1) | 1991; MIDI chart version 1.31 | [midimanuals.com](http://www.midimanuals.com/manuals/lexicon/lxp-15/owners_manual_english/lxp-15_owners_original.pdf) | the LXP-15's SysEx, diagnostics, specifications |
| D2 | Lexicon, LXP-15 II Owner's Manual (070-10273) | 1994 | [midimanuals.com](http://www.midimanuals.com/manuals/lexicon/lxp-15ii/owners_manual_english/lxp-15-ii_owners_original.pdf) (slow to answer, and no Wayback copy as of 28 Dec 2026) | panel, pages, MIDI page, SysEx chapter, diagnostics, specifications |
| D3 | Harman, LXP-15 / 15 II factory reset | 2026 | [Harman help centre](https://harman.helpjuice.com/en_US/lxp-15-15-ii-factory-reset) | the maker's current reset procedure |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Bytes | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 2.00 (Copyright 1994) | 65,536 | `ff7ba4dba58c3f3db78cbd3735db8f4ed1e1e28bf724b3f22524bd7f2cce6d4e` | a public firmware collection |
| R2 | 1.31 (Copyright 1991) | 65,536 | `06b81a096df61acab288e12ce18288533431b2334252745aa412de77408955ac` | a public firmware collection |

## Tools

Ghidra, `z80:LE:16:default`.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, May 1995: Lexicon LXP15 II](https://www.soundonsound.com/reviews/lexicon-lxp15-ii) | review: what changed from the LXP-15, the dealer upgrade, 78 control sources |
| A2 | [lacojim/Ardour-MIDI-Patch-Files](https://github.com/lacojim/Ardour-MIDI-Patch-Files) | MIDNAM patch-name files, among them the LXP-15 (and the LXP-5 and Reflex) |
| A3 | [altstrument](https://altstrument.org) | the custom-firmware directory: no LXP-15 entry; sibling Lexicon entries (Reflex, PCM 70) list editors only (28 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Lexicon entry (28 Dec 2026) |
