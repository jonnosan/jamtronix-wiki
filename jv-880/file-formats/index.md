# Roland JV-880: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the card.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery RAM, CR2032 | 64 patches, 16 performances, a rhythm setup, the system settings | the panel, DT1 SysEx, bulk dump | documented |
| M2 | DATA card (M-256E and others), battery-backed | 64 patches, 16 performances, a rhythm setup | Utility, Data Card; the address map's card range | documented |
| M3 | PCM card (SO-PCM1 series) | waves and their patches, read only | bank select, the card's patches | documented |
| M4 | SR-JV80 expansion board | waves with their patches and rhythm sets, read only | bank select | documented |
| M5 | IC17 | the preset patches and performances, the demo songs, parameter tables and the screen text | read only | code |

There is no filesystem in the computer sense. User data travels as DT1 messages and is kept on a computer as SysEx or
Standard MIDI files.

## Formats

### User memory

The layout in battery RAM is not decoded. Over MIDI every memory has an address ([base addresses](https://wiki.jamtronix.com/jv-880/midi-documented/index.md#base-addresses)),
and the parameter offsets within a patch, a performance and a rhythm setup are printed in the
[owner's manual](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf) (documented).

### IC17 contents

| ID | IC17 offset | CPU address | Contents | Tag |
|---|---|---|---|---|
| X1 | `0x00000`–`0x0FFFF` | `0x40000` | preset patch group A: records of about 60 bytes with 12-character names | code |
| X2 | `0x10000`–`0x1FFFF` | `0x10000` | preset performances and patches | code |
| X3 | `0x20000`–`0x2BFFF` | `0x20000` | the demo songs (Intro, Guitars, Synthony, Piano Hop, String Thing, Lost Weekend) | code |
| X4 | `0x2C000`–`0x3BFFF` | `0x2C000` | tone and wave parameter tables, and the DT1 buffer routine near `0x2E800` | code |
| X5 | `0x3C000`–`0x3FFFF` | `0x3C000` | the screen text: every edit, system and utility page, and the test menu | code |

### DATA card

Not decoded. The card is formatted from Utility; its contents are reached through the card addresses of the map
(documented). MAME maps it at `0xE0000` (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)).

### SR-JV80 expansion board

Its format is in [jv-1080/file-formats.md](https://wiki.jamtronix.com/jv-1080/file-formats/index.md#sr-jv80-expansion-board), from
[PythonBlue/SRJV](https://github.com/PythonBlue/SRJV) and [tadas-s/roland-expansion-clone](https://github.com/tadas-s/roland-expansion-clone) (reported).
