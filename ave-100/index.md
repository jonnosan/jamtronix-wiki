# AVE-100

A desktop vocal processor: pitch correction, harmony, delay and reverb, a looper, Vocal Erase and a key detector.
Sold by Shenzhen Audota Technology; the firmware is built by Mooer and shares its container and updater with Mooer's
guitar pedals.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Audota (Shenzhen Audota Technology Co., Ltd.); firmware by Mooer Audio |
| I2 | Model(s) covered | AVE-100 |
| I3 | Firmware studied | V1.2.0, from Audota's updater V1.2.0 for macOS (`AVE_100.mr`); addresses in this folder are for V1.2.0 |
| I4 | Units examined | none: everything here is read from the firmware and the updater, some of it run in an emulator |
| I5 | Findings as of | 22 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2026 (reported: [Thomann](https://www.thomann.nl/audota_ave_100_vocal_multi_effects.htm)) |
| I8 | Latest official firmware | V1.2.0 (29 Oct 2026) (documented: [en.audota.com](https://en.audota.com/products/ave-100)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: the unit has no MIDI | [midi-documented.md](https://wiki.jamtronix.com/ave-100/midi-documented/index.md) |
| S2 | Undocumented MIDI | none; no hidden control channel over USB either | [midi-undocumented.md](https://wiki.jamtronix.com/ave-100/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU family, memory map, audio path, pitch-correction chain (code) | [hardware.md](https://wiki.jamtronix.com/ave-100/hardware/index.md) |
| S4 | Boot and firmware update | update file format, update protocol, a hidden power-on test mode | [boot-and-firmware.md](https://wiki.jamtronix.com/ave-100/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | settings slots located, not decoded | [file-formats.md](https://wiki.jamtronix.com/ave-100/file-formats/index.md) |
| S6 | Menu map | complete from the manual and the code; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/ave-100/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| H1 | **A hidden test mode**: hold the C and B key buttons while powering on. All LEDs light in one colour, audio passes straight through, and it **rewrites the two pads' calibration** in flash. Details in [boot-and-firmware.md](https://wiki.jamtronix.com/ave-100/boot-and-firmware/index.md) | code |
| H2 | **No remote control of any kind** in normal running: USB is a class-compliant audio device only (44.1 kHz, 24-bit, stereo each way), with no MIDI, no HID and no vendor requests | code |
| H3 | **Nine scales are in the firmware**, the major and minor reachable from the panel and seven more (harmonic and melodic minor, and the dorian, phrygian, lydian, mixolydian and locrian modes) that no code path selects | code |
| H4 | **The correction is limited to about ±1.15 semitones** from the sung pitch, whatever the knob: a note further from the target is moved only that far | code; run in an emulator |
| H5 | **USB playback is mixed into both outputs and the headphones, and KeyLearn hears it**, but it is left out of the USB recording; AUX is in all of them | code |
| H6 | **No checksum or signature** on the update image in the file, the updater or the application; the boot loader that receives it is not in the file and is unread | code |
| H7 | The pitch detector updates every 21.8 ms from a 43.5 ms window and reads 73.5 to 919 Hz; above about 840 Hz it misreads | code; run in an emulator |

## Sources

[sources.md](https://wiki.jamtronix.com/ave-100/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
