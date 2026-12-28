# Fostex MR-8mkII / MR-8HD: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | Fostex International support page | captured 28 Jul 2024 | [Wayback](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/multitracker_software_updates.shtml) | the firmware versions (MR-8mkII v1.05; MR-8HD v1.31) |
| D2 | Music Thing post on the MR-8mkII | 4 Jun 2006 | [Music Thing](https://musicthing.blogspot.com/2006/06/8-track-portable-recording-with.html) | the release year, price and phantom power (README I7) |

No MIDI implementation chart or service manual was obtained.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| F1 | v1.05, `MR8MV105.MOT` (Motorola S-records; serves MR-8mkII and MR-8HD) | 2,236,904 bytes | `04b10b4d25a0f60040d6fe28daa3a9450db85a22f7d4a933caea0088b92a3e62` | Fostex's own download, [Wayback copy](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/downloads/MR8mk2_V105.zip) (inside `MR8mk2_V105.zip`, sha256 `1bd82cf0c399c5b08fdf35eb24b7a3a366f9c398bb78aeb1b6fccf3e7c3d7eeb`) |
| F2 | v1.05 decoded image | 745,628 bytes (base `0x60000000`) | `2ccce0499147f31e07c9ccfb6ff612933949fff00fcbebbd8392195009c1c399` | decoded locally from the S-records of F1; never distributed |

Images are never kept in this repo; the sizes and hashes let you check your own copy.

## Tools

- Ghidra 12.2, processor `ARM:LE:32:v5t`, image based at `0x60000000`. The application is largely Thumb, so it was
  disassembled with the Aggressive Instruction Finder and seeded Thumb entry points.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | No teardown, CPU note or firmware project turned up for the MR-8mkII or MR-8HD |
