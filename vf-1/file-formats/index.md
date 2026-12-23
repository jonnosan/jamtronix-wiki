# BOSS VF-1: file and filesystem formats

What user data the VF-1 keeps, as far as it can be seen from outside. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md); how a dump travels over MIDI is in
[midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md). This file is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | internal memory, kept through power-off (flash or battery-backed RAM; not known which) | 202 user patches, the UTILITY settings with the PC MAP | SysEx bulk dump and load only; no card, disk or USB | documented; inferred (the medium) |
| S2 | internal, read-only | 202 preset patches (PA, PB) | not readable over MIDI: the address map has no preset area | documented (absence) |
| S3 | the edit buffer | the patch being played or edited | SysEx at `10 00 00` (bulk) and `20 00 00` (write only) | documented |

There is no file on any medium: a stored item exists outside the unit only as the SysEx of a dump, usually kept as a
`.syx` file or a Standard MIDI File by whoever made it. Writing to memory shows `Keep Power ON !` on screen
[documented].

## Formats

All values travel as nibbles: a parameter of size 2 is one byte, size 4 a 16-bit value, high nibble first
([midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) C9). Offsets below count nibble addresses in 7-bit arithmetic.

### Patch

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | slot | 512 nibble addresses per user patch (`00 04 00`); UA n at `00 00 00` + (n − 1) × `00 04 00`, UB n the same from `04 00 00` | documented; inferred (the stride) |
| R2 | `00 00`–`01 23` | the common area: algorithm, category, a 13-character name with a zero terminator, four Assigns (full table: [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md), P1–P11) | documented |
| R3 | `01 24`–`02 73` at most | the algorithm's parameters; the layout depends on the algorithm (table A in [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md)) | documented |
| R4 | to `03 03` | a dumped patch is 388 nibble addresses long, past the last documented parameter; the rest is not decoded | inferred (from a shared patch file and the MI) |

### A patch as SysEx

| ID | Form | Messages | Size | Tag |
|---|---|---|---|---|
| X1 | TEMP dump, 1.12 and later | DT1 `10 00 00` with 164 nibbles (the common area); DT1 `10 00 00` with 244 (common area and the first parameters); DT1 `10 01 74` with 144 (the rest, to `03 03`); the SCR (`60 00 00`, data `00 00`) | 598 bytes | inferred (from a patch file shared in the [owners' group](https://synth-diy.org/yg-archives2/group/BOSSVF1/files), checksums verified); reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| X2 | one patch in a PATCH dump, 1.12 and later | the first three messages of X1, to the patch's own slot | 585 bytes | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| X3 | one patch, 1.10 and earlier | the common area once: messages two and three of X1 | 410 bytes | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| X4 | PATCH dump | all user patches, the edit buffer and two SCRs: 118,781 bytes on 1.12+ (202 × 585 + 585 + 26), 83,256 on 1.10 (202 × 410 + 410 + 26), 82,436 on 1.00 (200 patches) | as stated | reported ([thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/), [thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/)); inferred (1.00) |

The repeat of the common area in X1 and X2 probably sets the algorithm before the parameters that depend on it
arrive [inferred]. A dump from one version may not load as expected into another; no report covers that [inferred].

### UTILITY

| ID | Range | Contents | Tag |
|---|---|---|---|
| U1 | `08 00 00`–`08 01 3B` | tuner, system, user scales, global and MIDI settings | documented |
| U2 | `08 01 3C`–`08 09 3B` | the PC MAP: 128 entries of bank and patch, 8 nibble addresses each | documented |
| U3 | — | the DEV. ID is not in the map, so a UTILITY dump doesn't carry it | documented (absence) |

Field tables: [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md), T1–T19. Stored user patches and the PC MAP need the PWR
trigger (`70 00 00`) after a bulk write, or they are not kept [documented].
