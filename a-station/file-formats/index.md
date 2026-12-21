# A-Station: file and filesystem formats

What the A-Station keeps in its flash, read from OS 2.1.02. It has no filesystem and no removable media:
everything lives at fixed flash addresses. The firmware image format and the update file are in
[boot-and-firmware.md](boot-and-firmware.md); the full flash and RAM map is in [hardware.md](hardware.md); how a
sound or the globals travel over MIDI is in [midi-documented.md](midi-documented.md) and
[midi-undocumented.md](midi-undocumented.md). Below is the stored data.

## Storage

| ID | Flash region | Holds | Tag |
|---|---|---|---|
| M1 | 0x200000 / 0x210000 | the factory and the updated OS images (firmware, not user data) | code |
| M2 | 0x21FF00 (one 256-byte page) | the **stored globals**; a defaults page sits at 0x21FE00 | code |
| M3 | 0x220000 | the **factory sound banks**: 100 programs × 128 bytes (0x3200) per bank | code |
| M4 | 0x226400 | the **four user banks** (programs 100–499), 128 bytes per program | code |

The addresses are the memory-map rows M6–M10 in [hardware.md](hardware.md).

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| C1 | a **program** (one sound) | 128 bytes; each byte is one parameter. The map from CC/NRPN to byte offset is at 0xA4AE: offsets 0–127 are the program's bytes (see [hardware.md](hardware.md) and the NRPN edits in [midi-undocumented.md](midi-undocumented.md)) | code |
| C2 | a **bank** | 100 consecutive programs, 128 bytes each (0x3200) | code |
| C3 | the **globals** | one 256-byte flash page; the globals dump reads the stored values, not the live ones ([midi-undocumented.md](midi-undocumented.md)) | code |

There is no on-media file format and no filesystem: a sound travels only as the parameter bytes its CC/NRPN
messages set, and a bank or the globals as the SysEx dump.
