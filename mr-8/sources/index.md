# Fostex MR-8: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | Fostex MR-8 owner's manual | — | [manualslib](https://www.manualslib.com/manual/53287/Fostex-Mr-8.html), [a university copy (PDF)](https://itwebstg.fullerton.edu/comm/rtvfstockroom/pdfs/mr8Manual.pdf) | panel and feature facts; it carries no test or service procedure |
| D2 | Fostex International support page | captured 28 Jul 2024 | [Wayback](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/multitracker_software_updates.shtml) | which firmware versions exist (MR-8 red v1.21; MR-8mkII v1.05; MR-8HD v1.31) |
| D3 | Sound On Sound, "Fostex MR8" review | 2004 | [soundonsound.com](https://www.soundonsound.com/reviews/fostex-mr8) | feature and MIDI-sync overview |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| F1 | v1.21, `mr08_mv1.21` (Motorola S-records) | 1,620,242 bytes | `398982ede511d0410c1de5525611bd5aa1a1e01f61bd211089e63f8ff4f4ec16` | Fostex's own download, [Wayback copy of 31 Mar 2013](http://web.archive.org/web/20130331153726/http://fostexinternational.com/docs/tech_support/downloads/MR8V121.zip) |
| F2 | v1.21 decoded program image | 540,672 bytes (0x84000) | `cd5907b06dc08c2e51b40dc050427d61ce50608e89b750f66ed688144c260d4b` | made locally by decoding the S-records of F1; never distributed |

Images are never kept in this repo; the sizes and hashes let you check your own copy.

## Tools

- One MR-8 running v1.21 and a copy of its CompactFlash card, read over USB (24 Dec 2026).
- Ghidra 12.2 with its built-in SuperH processor (`SuperH4:LE:32:default`), the image imported at its runtime base
  `0x8C400000`.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | No CPU note or firmware project for the MR-8 turned up in a web search; [oldmachinery](https://oldmachinery.blogspot.com/2022/12/another-time-another-fostex.html) (P2) is an owner's use and repair write-up |
| P2 | [oldmachinery: Another time, another Fostex (12 Dec 2022)](https://oldmachinery.blogspot.com/2022/12/another-time-another-fostex.html) | an owner's write-up: the 1.21 update from the card (STOP held at power-on), a 2 GB card after it, MIDI clock out, and the panel's tactile switches re-soldered |
