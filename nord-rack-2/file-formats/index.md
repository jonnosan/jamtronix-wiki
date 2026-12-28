# Clavia Nord Rack 2: file and filesystem formats

What user data the Nord Lead 2 family stores and how. The dumps are in [midi-documented.md](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Nord Lead 2, Rack 2: internal memory | programs 01–40 of the internal bank (41–99 and the percussion kits are ROM), Manual-mode defaults, Shift settings; 100 ROM performances | the panel; SysEx | documented |
| M2 | Nord Lead 2, Rack 2: PCMCIA SRAM card, 64 KB, battery-backed | three program banks with ten percussion kits each, and performances; the unit formats a new card | the card slot; Store | documented |
| M3 | Nord Lead 2X: a 64 KB I²C serial EEPROM | user programs (ten banks of 99), performances and system settings | the panel; SysEx | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)); the banks documented; the 68331 bit-bangs its I²C bus on port pins PGP4 and PGP5 (code) |

A card formatted on the first Nord Lead must be updated by the Nord Lead 2 before use; the update erases programs 1–11 of the card's first bank. A card from the first Nord Lead's original software must first be updated in a Nord Lead running its 2.x software (documented).

## Formats

### Patch

66 signed bytes, each sent as two nibbles (132 bytes); the parameter order is the "Patch Dump Format" table of Clavia's manual (documented); not copied here.

### Percussion kit

Eight percussion sounds, 1,056 bytes in a dump (documented).

### Performance

Five blocks, 708 bytes: the four patches of slots A–D, then the performance's own settings (documented).

### Card and EEPROM layout

Not decoded.
