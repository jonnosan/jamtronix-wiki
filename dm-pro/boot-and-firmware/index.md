# Alesis DM Pro: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Main and trigger programs | not known | main 1.00 and trigger 1.00 (the manual's example); 1.02 named by Alesis | documented |

Alesis published no image or update file.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | KIT, then both sides of CURSOR held, shows the main and trigger versions until released | documented |
| B2 | unsaved edits often survive a power cycle | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **< CURSOR >** (both sides) held at power-on, released after a few seconds | re-initialise | edit buffers only; the user bank and trigger setups stay | documented |

Not at power-on: the Store functions restore the user bank, single kits or the trigger setups from the factory set
(documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no file, no loader message, no card update | documented (none named); inferred (a chip change) |
| U2 | the card protocol (`11`, `12`, `13`) writes and reads card memory, which holds samples, banks and sequences, not code | documented |
| U3 | back up first: SysEx `0C` returns the whole user memory | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The main and trigger processors, and where each program lives |
| Q2 | What changed in 1.02, and whether it went out as chips |
| Q3 | Whether the unit can boot or update from a card, as some Alesis units of its time could not |
