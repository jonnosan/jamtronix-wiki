# DEQ2496: file and filesystem formats

What the DEQ2496 stores for the user, read from the 2.5 firmware. It has no removable media: the application, the
user presets, the settings and the boot logo all live in one program flash. The firmware image and the hidden
boot-logo editor are in [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md); the settings map and the self-sent streams
are in [midi-undocumented.md](https://wiki.jamtronix.com/deq2496/midi-undocumented/index.md). Below is the stored data.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | program flash (SST39SF040, 512 KB) | the application, the **user presets**, the **settings** and the **boot logo** | reported; code (the chip and its unlock) |

The CPU sees flash offset `n` at `0x2000_0000 + 2n`, so the presets are at `0x200E_8000` and the settings at `0x200F_8000` ([hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md), M2).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **settings / edit buffer** | fully mapped, so every setting reads back: `62` sends everything as NRPNs, and the edit buffer's fields are decoded in [midi-undocumented.md](https://wiki.jamtronix.com/deq2496/midi-undocumented/index.md) | code |
| C2 | a **user preset** | the stored form of a settings set; the on-flash byte layout is not separately decoded, but its content is the mapped settings of C1. One 4 KB flash block holds eight presets, so storing one erases and rewrites all eight: a power cut at that moment can cost the other seven | code; inferred (the loss) |
| C3 | the **boot logo** | an editable bitmap reached through a hidden power-on editor ([boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md)) | code |

There is no filesystem: presets and settings sit at fixed areas of the one flash. Over MIDI they travel as SysEx (`20`, `21`, `60`, `61`), and `62` sends every setting as NRPNs ([midi-undocumented.md](https://wiki.jamtronix.com/deq2496/midi-undocumented/index.md)).
