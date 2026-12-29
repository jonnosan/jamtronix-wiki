# Antares ATR-1a Auto-Tune: boot and firmware

## Firmware images

| ID | Build | What is known | Tag |
|---|---|---|---|
| V1 | ATR-1 software (1998) | its version number was not found; tracks down to 50 Hz; no Make Scale From MIDI | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| V2 | ATR-1a software, 1.3 or 1.13 | the start-up screen in the manual reads "ATR-1a version 1.3"; the MIDI chart in the same manual is headed version 1.13; adds Make Scale From MIDI and tracking down to 25 Hz (bass mode) | documented; reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) for what changed |

The firmware is one socketed chip (reported: [Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)).
Its part number, size and format are not published, and no image of any version is public
([README](https://wiki.jamtronix.com/atr-1a/index.md#no-public-firmware-dump)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Plug in the supply; there is no power switch | documented |
| B2 | The footswitch's type (open or closed when released) is sensed now, so connect it first | documented |
| B3 | A start-up screen shows the firmware version on the first line and the owner message (20 characters, factory "ATR-1a Processor") on the second, for a few moments | documented |
| B4 | The unit opens in the mode it was last in, Program or Song; Program mode from the factory | documented |

### Power-on keys

None documented, and none reported. No factory reset, test mode or diagnostic was found in the manual or the reviews.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | ATR-1 owners received a small IC, an IC extraction tool and instructions, and changed the chip themselves | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| U2 | The new chip goes in the same way round as the old one; the dot on it shows the way, not its label; anti-static care is advised | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| U3 | An upgraded ATR-1 gets the ATR-1a software and keeps its old colour scheme | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| U4 | No update over MIDI: the unit has MIDI In only and the SysEx set has no update message | documented |
| U5 | Whether a new chip keeps the EEPROM's programs and songs is not stated; with no MIDI Out they cannot be backed up from the unit, only resent from a computer that already holds them | documented (no Out); inferred (the rest) |
| U6 | Recovery: put the old chip back (inferred). Antares no longer supports the hardware (reported: [Antares](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document)) | inferred; reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program chip's type, size and position, and whether the controller and DSP are separate chips |
| Q2 | Whether the version is 1.3 or 1.13, and the ATR-1's last version |
| Q3 | Whether there are power-on keys: a factory reset, a test, or the version shown again |
| Q4 | Whether a chip swap clears the EEPROM |
