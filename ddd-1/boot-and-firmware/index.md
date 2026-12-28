# Korg DDD-1: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM, 27C256 (32 KB), IC5 | main board, `0000`–`7FFF` | none named | documented ([Korg, DDD-1 service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| V2 | Internal voice ROM, two 1 Mbit mask ROMs (IC16, IC18) | main board, on the gate array's sound bus | one | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |

No version list, date or update from Korg was found, and no image is linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit starts in PATTERN PLAY/RECORD with the function set to f-1 | inferred from the mode keys' documented behaviour |
| B2 | ROM cards should not be put in or taken out with the power on | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **+1/YES + −1/NO** held at power-on | SYSTEM RESET: "KORG DDD-1 / SYSTEM RESET !!" shows, every parameter goes to its default | yes: all patterns, songs and instrument settings | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)); reported ([Polynominal](https://www.polynominal.com/Korg-DDD-1)) |

No test mode is documented (the service manual describes none) or reported. DATA TRANSFER f-8, ROM CARD CHECK, tests the cards in the slots
(documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the program EPROM; there is no loader | inferred |
| U2 | Save memory to a RAM card, tape or SysEx first; the internal memory is battery backed, so a chip change alone should keep it | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Korg issued more than one program version |
| Q2 | Whether the program holds a test routine the service manual does not describe |
