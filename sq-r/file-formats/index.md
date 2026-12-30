# Ensoniq SQ-R: file and filesystem formats

What user data the SQ-R stores and how. The SysEx transfers are in [midi-documented.md](https://wiki.jamtronix.com/sq-r/midi-documented/index.md#sysex-transfers).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM | 80 internal sounds, presets, System settings | the panel, SysEx | documented |
| M2 | MC-32 or MC-64 RAM card | sounds (banks A and B) and presets; a battery goes in a new card first; formatted when first written | Store Sounds, Store Presets | documented |
| M3 | SC and ISC ROM cards | sounds, read only | the card bank | documented |
| M4 | ROM | 100 factory sounds and the drum kits | read only | documented |

Cards can go in and out with the power on, except while being written (documented).

## Formats

Not decoded. Ensoniq's SysEx specification gives the sound and preset records (a sound is 204 data bytes, its name at offset 177: reported, [ensqsqed sq/messages.py](https://github.com/lentferj/ensqsqed/blob/main/sq/messages.py)); a card very probably holds the
same records (inferred).
