# KP3+: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md); the SysEx dump payloads are in
[midi-documented.md](https://wiki.jamtronix.com/kp3plus/midi-documented/index.md). This file is the data once it is off the card.

## Storage

| ID | Medium | How reached | Tag |
|---|---|---|---|
| S1 | SD / SDHC card | a FAT filesystem driver in the firmware (FAT12/16/32) | code |

The device has **no factory sample or preset content** to extract: the four sample banks start empty and are
filled by sampling the input or loading from the card, and the "program memories" are user snapshots, set at the factory to
programs 0, 22, 40, 67, 84, 92, 98 and 145 (counted from 0) with FX DEPTH 127, HOLD off and no pad motion (`0x762A`). [code] There is
therefore nothing factory to read out of a KP3+ over MIDI.

**The card.** Read from the code of 1.04; the routines were also run in an emulator on made-up FAT12, FAT16 and FAT32 cards.

| ID | Fact | Where | Tag |
|---|---|---|---|
| SC1 | the card needs a partition table: the `55 AA` signature, a first partition whose end cylinder byte (`0x1C5`) is not 0, and a start and length inside the card. One formatted without a partition table isn't mounted | `0x1CF96`, `0x1D0C6` | code |
| SC2 | sectors are 512 bytes | `0x1D0C6` | code |
| SC3 | at power-on the card is mounted and its root folder searched for `0.p3a`. Without that file the card is let go again at once | `0x221E2`–`0x22226` | code |
| SC4 | the card's state is the byte `0xFFD624`: 2 to be started, 5 started, 6 mounted, 4 no FAT found, 3 error | `0x22136` | code |
| SC5 | folder entries: first `0x1E696`, next `0x1E6BA`; deleted, long-name and label entries are given too. A file is opened by its entry number (`0x1EA2C`), read 512 bytes at a time (`0x1EA88`) and closed (`0x1EA58`) | | code |
| SC6 | ten file types are known by name: P3G, P3P, P3S, P3A, WAV, AIF, KPG, KPP, KPS and KPA | table `0x25388` | code |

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
