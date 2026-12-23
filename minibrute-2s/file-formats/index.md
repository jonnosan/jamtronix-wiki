# Arturia MiniBrute 2S: file and filesystem formats

## Storage

There are no removable media. Patterns, chain and settings are in a separate serial flash chip, 512 KB, on SPI2; calibration and the USB
serial text are in the microcontroller's own flash (code; inferred: the chip size, from its ID bytes).

| ID | Where | What | Tag |
|---|---|---|---|
| F1 | serial flash, (bank × 16 + pattern) × `0x1000`, counted from 0 | one pattern, `0x254` bytes; byte `0x250` is its state: `A5` saved, `AA` edited, `FF` empty | code |
| F2 | serial flash `0x40000` | the chain, `0x11` bytes | code |
| F3 | serial flash `0x41000` | the settings, `0x80` bytes; byte offset = control id; `AA` at `02` and `55` at `7C` mark it valid | code |
| F4 | MCU flash `0x0803F000` | `+0x00` USB serial text (17 bytes), `+0x20` MiniBrute 2 wheel and strip calibration (12), `+0x30` pad thresholds (34) | code |
| F5 | MCU flash `0x0803F800` | the update marker (8 bytes) | code |

The MIDI Control Center saves `.MiniBrute2` (all) and `.MiniBrute2_ds` (settings only) files; their layout was not decoded. How the data
moves over the wire (the control ids, the pattern transfer and the five extra settings) is in
[midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md). The firmware file is in [boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md).

## Formats

The meaning of each byte inside a pattern is not set out here.

### Label table

A table of four-character labels starts at `0x080230A8`: `Hold`, the quantise grid (`Qnt8` to `1/32`), the arpeggiator modes, the clock
types, the bank names, then at `0x08023114` `None Chro Funk Boya Coun Blue Motu Gold`. These are texts for the unit's **own
four-character display**. The last group names the hidden demo patterns (see [menu-map.md](https://wiki.jamtronix.com/minibrute-2s/menu-map/index.md)). `Gold` is only in
`1.0.18.73`. (code)
