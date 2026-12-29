# Antares AVP-1 Vocal Producer: boot and firmware

## Firmware images

| ID | Build | What is known | Tag |
|---|---|---|---|
| V1 | AVP-1 firmware, version not known | the start-up screen shows the version briefly, but the manual prints no number; the manual is Rev 1.2 of January 2002 | documented |

The program chip's part number, size, socket and format are not published, and no image of any version is public
([README](https://wiki.jamtronix.com/avp-1/index.md#no-public-firmware-dump)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Plug in the supply; there is no power switch | documented |
| B2 | The footswitch's type (open or closed when released) is sensed now, so connect it first; a normally closed switch plugged in later reads as held | documented |
| B3 | The firmware version is shown briefly | documented |
| B4 | The Select Preset page appears | documented |

### Power-on keys

None documented in the manual. A retailer's support note, seen only as a search-result summary (its site refused our
fetch), says some early units shipped uninitialised and were fixed by holding a front-panel key at power-on
([Sweetwater](https://www.sweetwater.com/insync/?p=203762)); which key, and what it erases, is not confirmed (reported,
unread). The ATR-1a has no documented power-on keys either ([ATR-1a](https://wiki.jamtronix.com/atr-1a/boot-and-firmware/index.md#power-on-keys)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No update procedure, loader or update file is documented; the manual says registered owners would be told of software upgrades | documented |
| U2 | The dumps carry presets and Setup values only; no message is documented that loads a program | documented |
| U3 | If an upgrade was ever shipped, a chip swap like the [ATR-1's](https://wiki.jamtronix.com/atr-1a/boot-and-firmware/index.md#U1) is the likeliest form, by the same maker and era | inferred |
| U4 | Back up first: All Presets + Setup to a sequencer from the dump page | documented |
| U5 | Antares no longer supports the unit; the AVP-1 is named on its end-of-support page ([Antares](https://help.antarestech.com/hc/en-us/articles/41115334630164-Antares-End-Of-Support-Document)) | reported (the page's search listing; the page refused our fetch) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The controller, the DSP, the program chip's type and size, and whether it is socketed |
| Q2 | The firmware version on the start-up screen, and whether more than one was released |
| Q3 | Whether there are power-on keys: the initialisation the retailer's note describes, a test, or a diagnostic |
| Q4 | Where the factory presets for the restore page are kept |
