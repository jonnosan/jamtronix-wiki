# Kawai Q-80: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM | inside the unit; the operating system does not load from disk | none known by number | reported ([Sound On Sound, Feb 1989](https://www.muzines.co.uk/articles/fighting-hard/4495)) |
| V2 | Update ROM P130B (Q80), KP058F (Q80EX) | Kawai's part numbers for the update chip | which version each holds is not stated | documented ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |

No image is linked here; Kawai never published one. The manual shows no version screen.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the memory kept by the lithium battery is there as left; the three demo songs (SWING, MELLO, SPAZZ) come in songs 1–3 from the factory | documented ([owner's manual, p. 41](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=51)) |
| B2 | After switch-on the first SELECT LED flashes: the TRACK SELECT keys cover tracks 1–8 | documented ([owner's manual, p. 44](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=54)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SELECT** held at power-on | reset (Q80 and Q80EX) | not stated; a reset is taken to clear songs and data files (inferred) | documented ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |

No test mode is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Kawai supplied the update as a replacement ROM (P130B for the Q80); fitting it means opening the unit and changing the chip | documented (part number); the chip swap inferred |
| U2 | Save the songs and data files to disk first: the work is done with the power off and the battery memory is not documented to survive a ROM change | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The CPU and the program ROM's type and size, and whether it is socketed |
| Q2 | Which software versions shipped, and what P130B changed |
| Q3 | Whether the Q-80EX is a Q-80 with a new ROM (KP058F) or new hardware |
| Q4 | What the SELECT reset clears, and whether any key at power-on starts a test mode |
