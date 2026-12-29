# Yamaha QY70: file and filesystem formats

Where the QY70 keeps user data, read from the Ver 1.10 main-CPU ROM. It has no removable media on this model:
songs, patterns and settings live in battery-backed SRAM. The firmware (mask ROM) and update path are in
[boot-and-firmware.md](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md); the native-sequencer bulk dump is in
[midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md). Below is the storage itself.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | external SRAM (128 KB, `HM628128`, at 0x200000) | the user **songs, patterns and phrases**; cleared and re-initialised at boot if the RAM magic is absent | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| M2 | battery-backed SRAM (32 KB, `M5M5256`, at 0x600000) | the work area and the **saved settings**; holds the init magic `0x51593758` = ASCII "QY7X" at 0x604404, which marks user memory as valid | code |
| M3 | mask ROM (2 MB) and wave ROM (32 Mbit) | the firmware, the XG voice/drum-kit tables and the PCM samples (not user data) | code; reported |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | a **song / pattern / phrase** | dumped over SysEx as the native sequencer's 147-byte blocks (model `5F`), each one 128-byte block of user memory after 7-bit packing; see [midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md) and [the bulk protocol](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#native-sequencer-bulk-protocol). The in-SRAM byte layout of a song's notes has not been decoded from this image | documented; code; inferred (the packing) |
| C3 | user-memory blocks | M1 is handed out as 1024 blocks of 128 bytes, allocated in rotation, so a song's data need not be contiguous | code |
| C4 | song directory | 20 songs, a 42-byte (`0x2A`) record each, from `0x6038f2`: 16 header words, a word at +`0x20`, and at +`0x28` a marker that reads `0xFEFE` when the song is empty (so `0x60391a` is record 0's marker, not a second table). Saving a song writes all three. A song's data is reached through pointers and is variable in size (`0x05cf62` walks it); the information dump sends a separate 16-byte summary per song | code |
| C5 | pattern directory | 64 user patterns, a 2-byte entry each, from `0x603c3a` | code |
| C6 | setup block | 32 bytes in the List Book, 37 in the `5F` frame (the same 32 after packing, inferred); stored in the work RAM | documented; code |
| C2 | the **"QY7X" magic** | the four bytes at 0x604404 that mark the battery SRAM as holding valid user memory; their absence triggers the boot re-initialisation of M1 | code |

There is no filesystem: user memory is a fixed region of SRAM, read and written in place and transferred over
SysEx.
