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
| C1 | a **song / pattern / phrase** | dumped over SysEx as the native sequencer's 147-byte blocks (model `5F`); see [midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md). The in-SRAM byte layout has not been decoded from this image | documented; code |
| C2 | the **"QY7X" magic** | the four bytes at 0x604404 that mark the battery SRAM as holding valid user memory; their absence triggers the boot re-initialisation of M1 | code |

There is no filesystem: user memory is a fixed region of SRAM, read and written in place and transferred over
SysEx.
