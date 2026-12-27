# Emulator III: menu map

For EIII software 1.21 and later. The Master module's Special submodule and the hidden Diagnostics submodule are
mapped in full from E-mu's [Emulator III Diagnostics and Trims](https://archive.org/details/e-mu_Emulator_III_Diagnostics) (1988);
E-mu's 1988 [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual) adds the Master module's numbers (erase 3, Disk Utilities 7) and the 1.21 additions; the other
modules are named from it and [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)
but not mapped. Nothing was watched on a unit. The EIIIX's Master/Globals module is mapped briefly from its
[EIIIX reference manual](https://archive.org/details/eiiix-operations-manual) (states `x.*`).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons: Master, Sample, Digital Processing, Preset Management, Preset Definition, Analog Processing, Sequencer Setup, Sequencer Management, Sequencer Edit; function buttons Load Bank, Save Bank, Enter, Transpose | open a module; pressing the open module's button again leaves it | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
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
    play --> x_globals: Master/Globals (EIIIX)
    x_globals --> play: Master/Globals
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset | (home) | choose a preset | inferred |
| S2 | `master.menu` | the Master module | Master | | documented |
| S3 | `master.special` | Special, asking for a submodule; the menu does not offer 8 | Master, 8 | | documented |
| S3a | `master.erase-all` | asks Yes to clear the whole bank from memory | Master, 3 | | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S3b | `master.disk-utilities` | Disk Utilities | Master, 7 | | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S3c | `master.mount-drives` | Mount Drives: check for SCSI drives (1.21; Install Drive in 1.13) | Master, 7, 1 | | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S3d | `master.backup` | Backup, interactive or automatic | Master, 7, 8 | | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| S3e | `master.midi-globals` | MIDI Globals, overriding each preset's MIDI settings (1.21) | Master, 8, 7 | on or off, channel, mode | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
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
| S29 | `master.save-os` | copy the OS, with the trims, between hard disk and floppy | Master, 7, 4 | from, to | documented |
| S30 | `x.globals` | EIIIX Master/Globals: 1 master tune, 2 rename bank, 3 erase bank, 4 dynamic allocation, 5 save as EIII bank, 6 memory, 7 disk utilities, 8 special, 9 MIDI, 0 import | Master/Globals | | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| S31 | `x.disk-utilities` | 0 SCSI set-up, 1 mount, 2 rename, 3 erase disk bank, 4 copy software, 5 lock, 6 status, 7 format, 8 backup, 9 erase software | Master/Globals, 7 | | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| S32 | `x.special` | 1 audition key, 2 recalibrate, 3 contrast, 4 headroom, 5 output format, 6 software version, 7 disable channels, 8 volume curve, 9 effects modes | Master/Globals, 8 | | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| S33 | `x.midi` | 1 MIDI mix, 2 MIDI globals, 3 MIDI load bank, 4 volume pedal, 5 volume and pan, 6 multimode enable | Master/Globals, 9 | | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| S34 | `x.import` | 0 Akai S1000/S1100 import, 1 Emax II import, over SCSI | Master/Globals, 0 | | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |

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
| M33 | `master.menu` | 7 | `master.disk-utilities` | | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| M34 | `master.disk-utilities` | 4 | `master.save-os` | | none | documented |
| M35 | `master.menu` | 3 | `master.erase-all` | | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| M36 | `master.disk-utilities` | 1 | `master.mount-drives` | | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| M37 | `master.disk-utilities` | 8 | `master.backup` | | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| M38 | `master.special` | 7 | `master.midi-globals` | software 1.21 | none | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| M39 | `play` | Master/Globals | `x.globals` | EIIIX | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| M40 | `x.globals` | 7 | `x.disk-utilities` | | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| M41 | `x.globals` | 8 | `x.special` | | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| M42 | `x.globals` | 9 | `x.midi` | | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| M43 | `x.globals` | 0 | `x.import` | | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| M44 | `x.*` | Master/Globals | `play` | | none | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Test the buttons, LEDs, LCD and keys | `diag.panel` | press each; watch the name and LED | documented |
| T2 | Find a dead or bad channel | `diag.freq` | patch mono mix to the right sample input, input level 0, ENTER | documented |
| T3 | Back up the OS and trims | `master.save-os` | to floppy | documented |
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
| K7 | `master.erase-all`, `x.disk-utilities` (format, erase software) | erase memory, a disk or its OS | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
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
| Q3 | Whether the EIIIX keeps the same hidden code (one past the last Special entry would be 0 or 10 there) |
