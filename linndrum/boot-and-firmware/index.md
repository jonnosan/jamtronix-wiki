# LinnDrum: boot and firmware

## Firmware images

| ID | Version | Size | Seen | Tag |
|---|---|---|---|---|
| V1 | 2.1 | 2 × 4,096 bytes | matches the set in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |
| V2 | 3.1 | 2 × 4,096 bytes | matches the set in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |

The two were assembled to different addresses, so few bytes sit in the same place, but the routines looked at are the same. Hashes are in
[sources.md](https://wiki.jamtronix.com/linndrum/sources/index.md). Neither image holds a version number as text (code).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the stack is set to `0x20ED` | code (2.1, 3.1) |
| B2 | the byte at `0x2022` is compared with `0xA5`; if it differs, the pattern memory is taken as lost and set up afresh | code (3.1); the meaning inferred |
| B3 | mode flags are cleared, so the unit starts in pattern mode at the first pattern | code (3.1); documented |
| B4 | `0x4000` is tested for extra RAM and the result kept as a flag | code (3.1 only) |

No key held at power-on is documented, and none was seen in the start-up code read so far.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two program EPROMs; there is no loader | documented; code |
| U2 | drum sounds are changed the same way. The maker sold replacement chips | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | What else changed between 2.1 and 3.1 |
| Q2 | What 3.1 does with memory it finds above 8 KB |
| Q3 | Whether earlier versions than 2.1 were sold |
