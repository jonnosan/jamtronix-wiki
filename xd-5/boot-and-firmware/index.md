# Kawai XD-5: boot and firmware

## Firmware images

| ID | Version | Where it lives | Tag |
|---|---|---|---|
| V1 | 1.2, Kawai part HP019B | a program ROM, by the form of the update; the chip is not identified | documented ([Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); inferred (a ROM) |

Kawai published no image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on the display shows a start screen for a few seconds | documented |
| B2 | the unit then starts in KIT play mode | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SYSTEM + PREV** held at power-on | reset | not stated | documented ([Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Kawai's update to 1.2 is a part, HP019B: a chip fitted in service, not a file | documented (the part); inferred (fitted in service) |
| U2 | before any change: SAVE to a DC-16 card, or a full MIDI data dump from WRITE, and keep Kawai's factory SysEx banks | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The CPU and program chip, whether socketed, and whether the board is the K4's |
| Q2 | What SYSTEM + PREV erases, and whether other key pairs open a test mode |
| Q3 | Where the unit shows its version |
