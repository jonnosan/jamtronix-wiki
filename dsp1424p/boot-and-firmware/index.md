# Behringer Ultramizer Pro DSP1424P: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program memory | not known; the DSP1000P's and DSP2024P's are socketed EPROMs with two data lines swapped on the board | none named | inferred |

Behringer published no image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the last preset is recalled; a new preset takes effect about a second after it is chosen, marked by a dot in the display | documented |
| B2 | store enable turns itself off at power-off | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | not read | the manual has a section on restoring factory defaults (1.3.3), not legible in the copy read; on the DSP1000P it is EFFECT + STORE at power-on, on the DSP2024P STORE + PRESET | yes, by its title | documented (the section exists); inferred (the rest) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update or loader is documented | documented |
| U2 | a new program would go in as a replacement EPROM, if the board is like its relatives' | inferred |
| U3 | back up with a bulk dump first | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The controller, DSP and EPROM parts, and whether the EPROM is socketed and scrambled like the DSP1000P's |
| Q2 | The factory-defaults keys |
| Q3 | Whether a power-on version display exists, as on the DSP1000P |
