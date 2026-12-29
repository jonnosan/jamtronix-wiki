# Behringer Feedback Destroyer Pro DSP1100P: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program memory | not known; the DSP1000P's is a socketed 32 KB EPROM with two data lines swapped on the board, and the DSP1124P's 1.4 exists for a 27C256 or a 27C512 | none named | inferred |

**No dump is public anywhere we checked**, on 29 Dec 2026:

| ID | Source | What was searched | Result | Tag |
|---|---|---|---|---|
| W1 | collection | the file list of the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection), 972 files | nothing for the DSP1100P; it has the DSP1124P, DSP1224P, DSP1424P and DSP2024P | reported |
| W2 | MAME | the [MAME source](https://github.com/mamedev/mame) | no driver, and no Behringer machine at all | reported |
| W3 | maker | Behringer's [DSP1100P product page](https://www.behringer.com/en/products/0822-AAH) | two manual files and one firmware file, `DSP9024Firmware1-3.zip`, with `DSP9024WinEditor10Final.zip` under drivers; by their names these are for the DSP9024 Ultra-Curve Pro, a different unit; not downloaded | documented (the listing); inferred (the model) |
| W4 | archive.org | one search of the Internet Archive for "DSP1100P" | seven items, all manuals; a large EPROM pack whose file list names other Behringer units but not this one | reported |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the display shows the last preset used, and that preset is recalled; active automatic filters flash | documented |
| B2 | store enable is cleared at power-off | documented |
| B3 | a newly chosen preset takes effect about a second later, marked by a dot in the display | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | FILTER SELECT + STORE, held through switch-on and about a second after | the program numbers count up and every preset returns to its factory setting | all ten presets | documented |

No version display or test mode is documented. On the DSP1000P, EFFECT alone at power-on shows the version
([DSP1000P](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)); whether this unit has one is an open question (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update procedure, loader or update file is documented, though the manual says the system software can be updated | documented |
| U2 | a new program would go in as a replacement EPROM, if the board is like its relatives'; read the original first, since no copy exists elsewhere | inferred |
| U3 | back up with a bulk dump first (`d` page set to 2, STORE) | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The controller, the two DSPs and the program chip, and whether it is socketed and scrambled like the DSP1000P's |
| Q2 | Whether the DSP1124P's 1.4 program runs on a DSP1100P board, given the same controls and MIDI table but different converters |
| Q3 | Whether a power-on key shows the version or opens a test |
