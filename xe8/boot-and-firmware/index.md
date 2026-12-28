# Akai XE8: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | not known | none found | not known |

Akai published no image or update file, and no source names a version.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on every display segment and LED lights | documented |
| B2 | the unit then plays: PLAY/EDIT SELECT at PLAY plays program 1's 16 sounds from MIDI or the SHOT key | documented |

### Power-on keys

None documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no loader, no update SysEx, no update card | documented (none named) |
| U2 | a change would mean replacing the program chip once it is identified | inferred |
| U3 | before opening the unit: send the programs out with UTILITY parameter 3 and record the SysEx, or copy them to the program chart; changing the battery loses them | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The CPU, the program chip and whether it is socketed: a board photo would settle whether it is the XR10's design |
| Q2 | Whether there are power-on keys for a test or reset, as the XR10 has (0+9 initialises, 3+4 a test, by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)) |
| Q3 | The software version and where the unit shows it |
