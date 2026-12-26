# Future Retro Zillion: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | The firmware is inside a socketed, pre-programmed processor (U2); a new OS comes as a new chip ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), seen as a search excerpt only) | documented |
| B2 | Versions: the original OS, and **V1.02**, which adds the VL1, VL2, THM and RND MIDI OUT channel modes; the addendum also adds the RND source | documented |
| B3 | No firmware file is published that we could find, so the only copy is in the chip; whether the part allows its memory to be read out is unknown | inferred |

## Boot sequence

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | none | the last saved setup and user scales are recalled | documented |
| K2 | − | **hard reset**: factory settings, and every note of every user scale set to C2; the **serial number** shows while − is held. Nothing is stored until a save | documented |

No test mode is documented.

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Open the unit and swap the processor at U2 for the new one (no update over MIDI) | documented (search excerpt) |
| U2 | Recovery: fit the old chip again | inferred |
| U3 | Custom firmware would need the exact part identified, and either its code read out or a new firmware written from scratch | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which ATmega is at U2, and is its memory read-protected? |
| Q2 | Where the version number shows (none is documented) |
