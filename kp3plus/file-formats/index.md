# KP3+: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md); the SysEx dump payloads are in
[midi-documented.md](https://wiki.jamtronix.com/kp3plus/midi-documented/index.md). This file is the data once it is off the card.

## Storage

| ID | Medium | How reached | Tag |
|---|---|---|---|
| S1 | SD / SDHC card | a FAT filesystem driver in the firmware (FAT12/16/32) | code |

The device has **no factory sample or preset content** to extract: the four sample banks start empty and are
filled by sampling the input or loading from the card, and the "program memories" are user snapshots. There is
therefore nothing factory to read out of a KP3+ over MIDI.

## Formats

**The `.p3a` all-data file.** The card's whole-unit save. Its structure is documented by the open-source parser
[JoseJX/KaossPad](https://github.com/JoseJX/KaossPad): 512-byte blocks padded with `0xFF`, a `KP3F` magic, then
`GLOB`, `PROG` and `SMPL` chunks, with sample audio as raw 48 kHz 16-bit stereo big-endian PCM. [reported]

The maker's MIDI implementation document gives the matching field maps, which tie the `.p3a` chunks to the SysEx
dump payloads (full tables: [midi-documented.md](https://wiki.jamtronix.com/kp3plus/midi-documented/index.md)):

| ID | Chunk / dump | Map | Size | Tag |
|---|---|---|---|---|
| F1 | `GLOB` / Global Data dump | global settings; the BPM is a 16-bit field at bytes 18–19 (200–3000 = 20.0–300.0 BPM) and the pad-LED screen-saver text is ten ASCII bytes at 2–11 | 256 bytes | documented |
| F2 | `PROG` / Program Memory dump | one of the eight program-memory snapshots | 702 bytes | documented |
| F3 | `SMPL` / Sample Header dump | a sample bank's header (the sample's DSP address and length; zero = empty) | 16 bytes | documented |

The equivalence of the `GLOB` chunk and the Global Data dump payload is **inferred** (the dump payload is proven;
matching it to a real `.p3a` from a card is not yet done). The sample audio format is **reported** (from the parser
above). "Not decoded": the per-sample flags in a `.p3a` sample chunk (one-shot vs loop, beats, original BPM).
