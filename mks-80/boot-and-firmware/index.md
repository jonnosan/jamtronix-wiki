# Roland MKS-80: boot and firmware

## Firmware images

No image was read here and Roland never published one. From the second-edition service notes (April 1985) and their
later bulletins, as scanned ([Internet Archive](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)),
documented unless a row says otherwise.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | PROM A, 8 KB 2764 (later 27C64) | CPU board, beside the master P8051-319 | 0, 1, 2 in a few early units (to be replaced); 3 and 4 with no significant difference (4 from serial 470650); 5 with Rev 5 | documented |
| V2 | PROM B, 8 KB 2764, one on each module board | module board IC4, beside the slave CPU | 1.0; 2.0 with a new, more reliable auto-tune, a direct replacement that works with any PROM A; 3 with Rev 5 | documented |
| V3 | Rev 5 set | from serial 511800 | new module boards with Roland's IR3R03 VCO and IR3R05 VCF/VCA, PROM A 5 and PROM B 3 (cross-mod and resonance adjustments reprogrammed) | documented |
| V4 | MPG-80 programmer PROM, 27C64 | MPG-80 CPU board IC9 | 4.0, then 5.0 from serial 490900: better noise immunity, so the MPG-80 no longer sends edits when no control moves | documented |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
lists the MKS-80 (searched 28 Dec 2026), and no custom firmware or emulator for it was found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The display shows AUTO TUNE twice while the voices tune, then the play display; patch 11 of the selected memory area is recalled (internal 11 if no cartridge) | documented |
| B2 | Each module board's slave CPU tunes its VCOs: a multiplexer picks one VCO, a comparator feeds the CPU, which corrects that VCO's CV through the DAC, voice by voice | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **AUTO TUNE + WRITE** | shows PROM A's version for a couple of seconds, then normal operation | no | documented |
| K2 | MPG-80: **TONE MANUAL + PATCH MANUAL** at its power-on | the MPG-80's RAM test | not stated | documented |

### Test mode

| ID | Entry | What it does | Tag |
|---|---|---|---|
| T1 | after power-on, CPU board DIP switch SW-1 to JIG | adjustment mode: DAC offset and check, VCF resonance, VCA level and other trims, chosen by panel buttons; SW-1 back afterwards | documented |
| T2 | SW-1 set before power-on | no test mode | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Updates were PROMs fitted by service; no loader is documented | documented (PROMs); the absence of a loader inferred |
| U2 | A custom build would be a 2764 in place of PROM A (control, MIDI, panel) or PROM B (voices, tuning); keep a backup of memory on a cartridge or over MIDI first, as the service notes advise before any work | inferred; the backup documented |
| U3 | PROM A and B, and the module board ICs, belong together on Rev 5; earlier module PROM B 2.0 works with any PROM A | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether PROM A and PROM B are socketed on every board |
| Q2 | The serial protocol between the master and the slave CPUs |
| Q3 | Whether the P8051-319's internal ROM holds anything, or the part is used only as an 8031 |
| Q4 | What test-mode adjustments each panel button selects |
