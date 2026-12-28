# Alesis QSR: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 512 KB | one 16-bit EPROM; the QS7's is a 2-31-0069 part labelled with its version, date and checksum, the QS6.1's 1.01 is dated March 1999 with checksum `1C56` | QSR builds not found; QS7 1.02 (Sept 1996), QS6.1 1.01 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp), [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| V2 | Sound ROM, 16 MB | mask ROMs on the SG chip's bus | one | documented (size) |
| V3 | Effects microcode | in the program; uploaded to the FX chip for each configuration | — | reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61)) |

Alesis published no image and no version list for the QSR.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the H8/510 starts at the vector in `000000`; on the QS6.1 1.01 that is `0001F4` | reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| B2 | the last program or mix comes back | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **both CURSOR keys** held at switch-on | reinitialises: Global settings to defaults, the program, mix and effects edit buffers cleared; stored programs, mixes and effects kept | settings and edit buffers only | documented |
| K2 | both CURSOR keys pressed together while running (not at power-on) | shows the software version for a moment | no | documented |
| K3 | MIX held, then BANK SELECT UP | the demo songs | no | documented |

No service test mode is documented for the QSR.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in an EPROM and no loader is documented, so an update is a new chip | inferred |
| U2 | Save the user bank to a card or by MIDI first | documented |
| U3 | The serial port and the Flash-card SysEx write cards, not the program | documented (Sound Bridge); reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The QSR's builds and the last one; whether a 2.00 build exists for the rack |
| Q2 | Whether the QSR's EPROM is socketed, and its part number |
| Q3 | Whether the QSR has a hidden test mode like other Alesis units |
