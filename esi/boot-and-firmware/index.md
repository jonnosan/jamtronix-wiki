# ESI: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Operating system | flash memory; a socketed PLCC-32 chip, by a parts listing | 1.04 is named in the ESI-32 manual; an official ESI-32 upgrade to 2.0 was sold boxed; 3.02 for all three models | documented ([ESI-32 manual](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)); reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/); [emu3fs](https://github.com/dagargo/emu3fs)) |

The 3.02 chip is offered for the ESI-32 as well as the later models, so the three appear to share one OS (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the OS starts from flash, with no disk needed, and shows its version | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| B2 | Master/Global, Special 5 shows the OS version later | documented |

No key held at power-on is documented or reported.

### Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Diagnostics** | Master/Global, Special (8), then 0, which the menu doesn't list, and the code 1358; a page there sends 1 kHz or 19 kHz test tones from every output | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| K2 | RAM test | Master/Global, Special 8: tests CPU and sample memory, to be run after fitting SIMMs | documented |

The Emulator III's hidden diagnostics use the same code from its Special submodule ([Emulator III](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md)), so the
ESI's module very probably descends from it and may hold similar trims and disk tests (inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | how E-mu delivered updates (floppy, SCSI, or a new flash chip) is not stated in the sources read; upgrade kits and flash chips were sold | reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How an OS update is installed, and whether a boot loader survives a failed one |
| Q2 | The pages of the diagnostics module besides the test tones |
| Q3 | The version history and dates |
