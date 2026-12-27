# Emulator III: menu map

For EIII software 1.21 and later. The Master module's Special submodule and the hidden Diagnostics submodule are
mapped in full from E-mu's [Emulator III Diagnostics and Trims](https://archive.org/details/e-mu_Emulator_III_Diagnostics) (1988);
the other modules are named from [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)
and not mapped. Nothing was watched on a unit. The EIIIX's menus are not covered.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons (Master, Sample, Digital Processing, Preset Definition, Analog, Disk Utilities and others) | open a module; pressing the open module's button again leaves it | none | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)); reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| C2 | Keypad 0–9 | choose a submodule by number; enter values | none | documented |
| C3 | Data slider, cursor and increment/decrement buttons (also yes and no) | move through choices and values | none | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| C4 | ENTER | confirm; held down, stops a continuous disk test | none | documented |
| C5 | Transport buttons, volume and sample-input sliders | sequencer; levels | none | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| C6 | Keyboard | plays; in the trims pages the lowest 16 keys pick channels 1–16 and the 17th steps through them all | MIDI notes | documented |
| C7 | LCD, 4 lines of 20 characters | shows the page | none | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> master: Master
    master --> play: Master
    master --> diag: Special, 8, code 1-3-5-8
    diag --> play: Master
    play --> disk_utilities: Disk Utilities
    disk_utilities --> play: Disk Utilities
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset | (home) | choose a preset | inferred |
| S2 | `master.menu` | the Master module | Master | | documented |
| S3 | `master.special` | Special, asking for a submodule; the menu does not offer 8 | Master, 8 | | documented |
| S4 | `master.calibrate` | slider calibration | Master, 8, 3 | slider ends | documented |
| S5 | `master.disable` | channel disable for users | unknown | channels on or off | documented |
| S6 | `diag.code` | Diagnostics, asking for a code | Master, 8, 8 | | documented |
| S7 | `diag.menu` | Diagnostics, asking for a submodule | Master, 8, 8, 1-3-5-8 | | documented |
| S8 | `diag.panel` | Panel/Keyboard Test | Master, 8, 8, 1-3-5-8, 1 | | documented |
| S9 | `diag.ram` | Sound RAM Test: RAM size, then errors | Master, 8, 8, 1-3-5-8, 2 | | documented |
| S10 | `diag.serial` | Serial Test: MIDI, RS-422, SMPTE | Master, 8, 8, 1-3-5-8, 3 | which port | documented |
| S11 | `diag.freq` | Frequency Response: instructions, then good, bad and dead channels | Master, 8, 8, 1-3-5-8, 4 | | documented |
| S12 | `diag.trims.menu` | Analog Trims submenu: 0 exit, 1 manual, 2 all automatic, 3 set-up, 4 volume, 5 cutoff, 6 resonance | Master, 8, 8, 1-3-5-8, 5 | | documented |
| S13 | `diag.trims.manual` | rows of cutoff, resonance and volume trims, two pages for 16 channels | Master, 8, 8, 1-3-5-8, 5, 1 | each channel's trims, 0–99 | documented |
| S14 | `diag.trims.auto` | automatic trim of every channel | Master, 8, 8, 1-3-5-8, 5, 2 | | documented |
| S15 | `diag.adc` | ADC Trims: offset, slope, second harmonic, with bar graphs | Master, 8, 8, 1-3-5-8, 6 | | documented |
| S16 | `diag.gain` | Sample Gain Check: left and right meters | Master, 8, 8, 1-3-5-8, 7 | | documented |
| S17 | `diag.disk.menu` | Disk Diagnostics submenu, 0 to 9 | Master, 8, 8, 1-3-5-8, 8 | | documented |
| S18 | `diag.disk.select` | choose a mounted drive | Master, 8, 8, 1-3-5-8, 8, 1 | drive | documented |
| S19 | `diag.disk.hd-read` | continuous read of the whole hard disk | Master, 8, 8, 1-3-5-8, 8, 2 | | documented |
| S20 | `diag.disk.hd-reassign` | read, with error correction off, reassigning bad blocks | Master, 8, 8, 1-3-5-8, 8, 3 | | documented |
| S21 | `diag.disk.hd-write` | continuous write, read and compare of the whole hard disk | Master, 8, 8, 1-3-5-8, 8, 4 | | documented |
| S22 | `diag.disk.error-correct` | the drive's error-correction state | Master, 8, 8, 1-3-5-8, 8, 5 | on or off | documented |
| S23 | `diag.disk.result` | last SCSI sense key and code, sector, status | Master, 8, 8, 1-3-5-8, 8, 6 | | documented |
| S24 | `diag.disk.defects` | the drive's defect list, in hex | Master, 8, 8, 1-3-5-8, 8, 7 | | documented |
| S25 | `diag.disk.floppy-read` | continuous read of a test floppy | Master, 8, 8, 1-3-5-8, 8, 8 | | documented |
| S26 | `diag.disk.floppy-write` | continuous write and verify of a floppy | Master, 8, 8, 1-3-5-8, 8, 9 | | documented |
| S27 | `diag.disable` | Disable Channels | Master, 8, 8, 1-3-5-8, 9 | channels on or off | documented |
| S28 | `disk-utilities.menu` | the Disk Utilities module | Disk Utilities | | documented |
| S29 | `disk-utilities.save-os` | save the OS and trims from hard disk to floppy | Disk Utilities, 4 | | documented |

All "documented" rows: [E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics).

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | the OS loads | none | inferred |
| M2 | `play` | Master | `master.menu` | | none | documented |
| M3 | `master.menu` | 8 | `master.special` | | none | documented |
| M4 | `master.special` | 3 | `master.calibrate` | | none | documented |
| M5 | `master.special` | 8 | `diag.code` | software 1.21 and later | none | documented |
| M6 | `diag.code` | 1-3-5-8 | `diag.menu` | | none | documented |
| M7 | `diag.menu` | 1 | `diag.panel` | | none | documented |
| M8 | `diag.menu` | 2 | `diag.ram` | | none | documented |
| M9 | `diag.menu` | 3 | `diag.serial` | | none | documented |
| M10 | `diag.menu` | 4 | `diag.freq` | | none | documented |
| M11 | `diag.menu` | 5 | `diag.trims.menu` | | none | documented |
| M12 | `diag.menu` | 6 | `diag.adc` | | none | documented |
| M13 | `diag.menu` | 7 | `diag.gain` | | none | documented |
| M14 | `diag.menu` | 8 | `diag.disk.menu` | | none | documented |
| M15 | `diag.menu` | 9 | `diag.disable` | | none | documented |
| M16 | `diag.trims.menu` | 1 | `diag.trims.manual` | | none | documented |
| M17 | `diag.trims.menu` | 2 | `diag.trims.auto` | | none | documented |
| M18 | `diag.trims.menu` | 0 | `diag.menu` | | none | documented |
| M19 | `diag.trims.manual` | ENTER | same | asks whether to save the new trims | none | documented |
| M20 | `diag.disk.menu` | 1 | `diag.disk.select` | | none | documented |
| M21 | `diag.disk.menu` | 2 | `diag.disk.hd-read` | | none | documented |
| M22 | `diag.disk.menu` | 3 | `diag.disk.hd-reassign` | | none | documented |
| M23 | `diag.disk.menu` | 4 | `diag.disk.hd-write` | | none | documented |
| M24 | `diag.disk.menu` | 5 | `diag.disk.error-correct` | | none | documented |
| M25 | `diag.disk.menu` | 6 | `diag.disk.result` | | none | documented |
| M26 | `diag.disk.menu` | 7 | `diag.disk.defects` | | none | documented |
| M27 | `diag.disk.menu` | 8 | `diag.disk.floppy-read` | | none | documented |
| M28 | `diag.disk.menu` | 9 | `diag.disk.floppy-write` | | none | documented |
| M29 | `diag.disk.menu` | 0 | `diag.menu` | | none | documented |
| M30 | `diag.disk.hd-read`, `diag.disk.hd-reassign`, `diag.disk.hd-write` | hold ENTER | `diag.disk.menu` | stops the test; leaving the read test this way turns error correction on | none | documented; inferred (where it returns) |
| M31 | `diag.*` | Master | `play` | | none | documented |
| M32 | `master.*` | Master | `play` | | none | documented |
| M33 | `play` | Disk Utilities | `disk-utilities.menu` | | none | documented |
| M34 | `disk-utilities.menu` | 4 | `disk-utilities.save-os` | | none | documented |
| M35 | `disk-utilities.*` | Disk Utilities | `play` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Test the buttons, LEDs, LCD and keys | `diag.panel` | press each; watch the name and LED | documented |
| T2 | Find a dead or bad channel | `diag.freq` | patch mono mix to the right sample input, input level 0, ENTER | documented |
| T3 | Back up the OS and trims | `disk-utilities.save-os` | insert a floppy | documented |
| T4 | Silence a faulty channel | `diag.disable` or `master.disable` | choose the channel | documented |
| T5 | Read the last SCSI error | `diag.disk.result` | | documented |

All rows: [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics).

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `diag.disk.hd-write` | erases the whole hard disk; it must be formatted again with the EIII disk utility afterwards | documented |
| K2 | `diag.disk.hd-reassign` | may lose data: turns error correction off and reassigns blocks | documented |
| K3 | `diag.disk.floppy-write` | overwrites the floppy | documented |
| K4 | `diag.ram` | leaves test data in sound RAM; reboot before playing, or sounds may distort | documented |
| K5 | `diag.trims.auto`, `diag.trims.manual` | change the trims stored with the OS | documented |
| K6 | `off` during M30's tests | switching off while a continuous hard-disk test runs leaves error correction off | documented |

All rows: [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics).

## Remote navigation

Not on the EIII by any source read: no key-press or display-read message is documented. For the EIIIX, E-mu's
Mac remote librarian is reported to control every function over MIDI (reported: [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530));
its messages are not known.

## Open questions

| ID | Question |
|---|---|
| Q1 | The other modules' submodules |
| Q2 | Where users find channel disable in Master, Special (its number) |
| Q3 | Whether the EIIIX keeps the same hidden code |
