# Roland JV-880 and JV-1080: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the card.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery RAM, CR2032 | JV-880: 64 patches, 16 performances, a rhythm setup, the system settings; JV-1080: 128 patches, 32 performances, two rhythm setups, the system | the panel, DT1 SysEx, bulk dump | documented |
| M2 | DATA card (M-256E and others), battery-backed | JV-880: 64 patches, 16 performances, a rhythm setup; JV-1080: performances, patches and rhythm setups as its card addresses show | Utility, Card; the address map's card range | documented |
| M3 | PCM card (SO-PCM1 series) | waves and their patches, read only | bank select, the card's patches | documented |
| M4 | SR-JV80 expansion board | 8 MB of waves with their patches and rhythm sets, read only | bank select MSB 84 on the JV-1080 | documented |
| M5 | wave ROM | the internal waves | read only | documented |

There is no filesystem in the computer sense. User data travels as DT1 messages and is kept on a computer as SysEx or
Standard MIDI files.

## Formats

### User memory

The layout in RAM is not decoded. Over MIDI every memory has an address ([JV-880](https://wiki.jamtronix.com/jv-1080/midi-documented/index.md#jv-880-base-addresses),
[JV-1080](https://wiki.jamtronix.com/jv-1080/midi-documented/index.md#jv-1080-base-addresses)), and the parameter offsets within a patch, a performance and a
rhythm setup are printed in the owner's manuals
([JV-880](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf), [JV-1080](https://static.roland.com/assets/media/pdf/JV-1080_OM.pdf))
(documented).

### DATA card

Not decoded. The card is formatted from Utility; its contents are reached through the card addresses of the map
(documented). MAME maps the JV-880's card at `0xE0000` (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)).

### SR-JV80 expansion board

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Electrical | a parallel ROM: 8-bit data, 20 address lines, a few chip enables; clones use AM29F016 flash | reported ([tadas-s/roland-expansion-clone](https://github.com/tadas-s/roland-expansion-clone)) |
| X2 | Layout | organised in 1 MB blocks; definition tables and headers, then the samples | reported ([PythonBlue/SRJV](https://github.com/PythonBlue/SRJV)) |
| X3 | Limits | at most 255 multisamples a board, 16 samples each; one sample at most 992 KB compressed | reported ([PythonBlue/SRJV](https://github.com/PythonBlue/SRJV)) |
| X4 | Patches | usually two patch tables on a board: one for the JV-80 family and one for the JV-2080 (the SR-JV80-04 board carries JD-990 patches instead) | reported ([PythonBlue/SRJV](https://github.com/PythonBlue/SRJV)) |
| X6 | The 22 boards | 01 to 19 and the three Experience boards: internal names, finishing dates from February 1992 to August 2000, and 123 to 1,604 waves a board, listed board by board at [dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html); all use the same DPCM compression | reported ([dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html)) |
| X5 | Other readers | The Usual Suspects' [Jade](https://theusualsuspects.io/downloads/jade) (a JD-990 emulator) loads board images; [PythonBlue/SRJV](https://github.com/PythonBlue/SRJV) extracts the waves to SFZ | reported |

### Patch files from other software

| ID | Format | Tool | Tag |
|---|---|---|---|
| F1 | JV-1080 SysEx and MIDI-file patch dumps to Roland Cloud's JV-1080 banks | [glitch191/JV1080-SysEx-to-BIN](https://github.com/glitch191/JV1080-SysEx-to-BIN) | reported |
| F2 | JV-880 waves to DecentSampler instruments | [charlesvestal/jv880-multisample](https://github.com/charlesvestal/jv880-multisample) | reported |
