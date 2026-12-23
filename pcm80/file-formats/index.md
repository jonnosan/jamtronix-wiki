# PCM 80: file and filesystem formats

Where the PCM 80 keeps user data. The storage is documented in Lexicon's service manual; the on-media byte
layouts have not been read from the host ROM. The firmware EPROM and the error log are in
[boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md); the SysEx dump and the screen-read are in
[midi-documented.md](https://wiki.jamtronix.com/pcm80/midi-documented/index.md) and [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | battery-backed NVRAM (32 KB, at `$B0000`) | the user **registers**, **setups** and the **error log** | documented: service manual |
| M2 | PCMCIA Type I SRAM card (64 KB–1 MB, windowed at `$80000`) | user storage and software updates | documented: service manual |
| M3 | program EPROM (27C020, at `$C0000`) | the firmware, the DSP56002 code and the Z80/LexiChip microcode (not user data) | documented: service manual; code |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | a **register / setup** | travels as the documented SysEx dump ([midi-documented.md](https://wiki.jamtronix.com/pcm80/midi-documented/index.md)), in half-bytes with a 7-bit sum; what each byte means is not decoded | documented; code |
| C2 | the **error log** | a 20-record structure in NVRAM ([boot-and-firmware.md](https://wiki.jamtronix.com/pcm80/boot-and-firmware/index.md)) | code |
| C3 | the on-NVRAM and on-card byte layouts | **not decoded** from the host ROM | — |

The display can be read back as ASCII over SysEx ([midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md)), but that is a
screen read, not a stored file.
