# Yamaha SU200: file and filesystem formats

What user data the device stores and how. The firmware's location is in
[boot-and-firmware.md](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md); there is no MIDI dump of any kind
([midi-documented.md](https://wiki.jamtronix.com/su200/midi-documented/index.md)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory: most likely the 1 MB Intel 28F800B5 flash | the 24 samples and their pad settings, the loop-track tempo, the MIDI settings; kept over power-off | only by the firmware | documented (kept over power-off); inferred (which chip) |
| M2 | SmartMedia card, 3.3 V, 2–32 MB (larger if SSFDC-compliant) | volumes (all 24 samples with their settings, one numbered file each) and WAV files (one pad each) | Job mode: SAVE, LOAD, DELETE (also format) | documented |

A card must be formatted in the SU200 first, and the manual warns that such a card may not work in other devices
(documented).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Volume file | all samples and settings; the EFFECT CONTROL knob and ribbon settings are not saved. Byte layout not decoded | documented; no card read |
| F2 | WAV export | one pad as a WAV file; the display shows the first six letters of a name | documented |
| F3 | WAV import | 16-bit linear WAV at 44.1, 22.05, 11.025 or 5.5125 kHz | documented |
| F4 | Card filesystem | not examined | — |
| F5 | Internal flash layout | not decoded | — |
