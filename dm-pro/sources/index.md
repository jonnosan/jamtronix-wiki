# Alesis DM Pro: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, DMPro MIDI Sysex Specification | v1.00, 25 Jan 1999 | [alesis.com](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf) | every SysEx message, the packing, the card protocol, the data layouts |
| D2 | Alesis, DM Pro Reference Manual (Erik Norlander) | 1998 | [alesis.com](https://www.alesis.com/rscdn/1578/documents/DM_Pro_RefManual.pdf) | panel, modes, cards, version display, re-initialise, the chart |
| D3 | Alesis, DM Pro product page | current | [alesis.com](https://www.alesis.com/products/view/dm-pro-drum-module) | specifications; the v1.02 preset bank |
| D4 | Alesis, DM Pro (D6) Trigger Test Procedure, in the DM Pro service manual | software V2.00, trigger V2.00; rev D, 28 Dec 1999 | [manualslib.com](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html?page=8) | the factory test procedure's power-on keys ([K2](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#K2)); its schematic sheets: the CPU, SRAM and voice chip ([H1](https://wiki.jamtronix.com/dm-pro/hardware/index.md#H1), [H4](https://wiki.jamtronix.com/dm-pro/hardware/index.md#H4) to [H6](https://wiki.jamtronix.com/dm-pro/hardware/index.md#H6)) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Bytes | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 2.00 main (9-61-0007, checksum C16D) | 524,288 | `934619953e1b12c1c2f37e6f5f626f05232c4b3280bef2544d9cc8edea11e459` | a public firmware collection |
| R2 | 2.00 trigger (9-61-0008, checksum 06E9) | 65,536 | `cab5a2ab5db4ea5cd4a3aa370748cb5dcf3fa86c096e09d944395e0db80a3a27` | a public firmware collection |

The main image is stored with each 16-bit word's bytes swapped against the CPU's order.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [JSynthLib DM Pro driver](https://github.com/jpcaruana/jsynthlib/tree/master/src/main/java/org/jsynthlib/drivers/alesis/dmpro) | a Java editor's drivers for the DM Pro's drum kits and effects (a mirror of [JSynthLib](https://sourceforge.net/projects/jsynthlib/)) |
| A2 | [Sound On Sound, Jun 1999: Alesis DM Pro](https://www.soundonsound.com/reviews/alesis-dm-pro) | review: voices, ROM, effects, cards, triggers |
| A3 | [altstrument](https://altstrument.org) | the custom-firmware directory: no DM Pro entry (28 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: Alesis's SR18 only (28 Dec 2026) |
