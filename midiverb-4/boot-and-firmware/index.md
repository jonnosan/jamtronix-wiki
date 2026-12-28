# Alesis MidiVerb 4: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | very probably an external ROM beside the 8051-type CPU | 1.03 (the SysEx document's version, March 1995) | documented (the version); inferred (the ROM) |
| V2 | Effects microcode | inside the program; loaded into the M4's writable control store by the CPU | — | inferred |

No list of versions and no image from Alesis was found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The display shows the Alesis MidiVerb 4 name briefly, then the last selected program and bank | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PROG + D** held while switching on | reinitialises: Utility settings to defaults, Preset 01 recalled | yes: the 128 user programs | documented |

Not at power-on: **PROG + EDIT** shows the software version briefly; **PROG + UTIL** toggles bypass (documented). No
test mode is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No loader, update message, card or disk is documented; the program is in a ROM, so an update is a chip change | inferred |
| U2 | Back up the user bank with Send MIDI Sysex: All before opening the unit or reinitialising | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program ROM's part, size and socket, and the versions in the field |
| Q2 | Whether a test or service mode exists, and its keys |
| Q3 | Whether the M4 microcode is fixed per configuration in the program or built from parts |
