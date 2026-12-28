# ESI: menu map

For the ESI-32, from the menu map and Special pages of its operation manual
([ManualsLib](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)); the ESI-4000 and ESI-2000 keep the same
interface (documented: [ESI-4000 brochure](https://medias.audiofanzine.com/files/brochure-esi-4000-480200.pdf)). Every
module's numbered functions are listed, and the Master/Global submodules mapped; how a function's own pages run is
not. The diagnostics entry is reported by others; its code check and items are read from OS 3.02 and found in all four versions read. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons: Master/Global, Sample Management, Preset Management, Digital Processing, Preset Definition, Dynamic Processing | open a module, which asks for a function number | none | documented |
| C2 | Ten-key pad | function numbers, values, preset numbers; in Trigger Mode it plays notes | MIDI notes, program change | documented |
| C3 | Data entry (a wheel on the ESI-4000), Inc/Yes, Dec/No | values and answers | none | documented |
| C4 | ENTER, ESCAPE | confirm; leave | none | documented |
| C5 | Cursor/page buttons | move between fields and pages | none | documented |
| C6 | Save Bank, Load Bank, Drive Select, Audition, Trigger Mode, Multimode, Transpose | one-press functions | none | documented |
| C7 | Display | 4 lines of 20 characters | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> master_menu: Master/Global
    master_menu --> special_menu: 8
    special_menu --> diag_code: 0
    diag_code --> diag_tones: 1358
    master_menu --> disk_menu: 7
    master_menu --> midi_menu: 9
    play --> sample_menu: Sample Management
    play --> preset_man_menu: Preset Management
    play --> digital_menu: Digital Processing
    play --> preset_def_menu: Preset Definition
    play --> dynamic_menu: Dynamic Processing
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset | (home) | the preset | documented; the start state inferred |
| S2 | `master.menu` | Master/Global: 1 master tune, 2 rename bank, 3 erase bank, 4 dynamic allocation, 5 save as EIII bank, 6 memory available, 7 disk utilities, 8 special, 9 MIDI, 0 import options | Master/Global | | documented |
| S3 | `master.function` | the page of 1–6 or 0 | Master/Global, function number | | documented |
| S4 | `disk.menu` | Disk Utilities: 0 SCSI setup, 1 mount drives, 2 rename disk bank, 3 erase disk bank, 4 lock bank and drive, 5 disk status, 6 format disk, 7 backup and restore | Master/Global, 7 | | documented |
| S5 | `special.menu` | Special: 1 recalibrate, 2 contrast, 3 headroom, 4 output format, 5 software version, 6 view channels, 7 trigger buttons, 8 RAM test | Master/Global, 8 | | documented |
| S6 | `special.version` | the OS version | Master/Global, 8, 5 | | documented |
| S7 | `special.ram-test` | a test of CPU and sample memory | Master/Global, 8, 8 | | documented |
| S8 | `midi.menu` | MIDI: 1 MIDI mix, 2 globals (basic channel, mode, controllers), 3 MIDI load bank, 4 volume pedal, 5 volume and pan, 6 multimode enable | Master/Global, 9 | | documented |
| S9 | `diag.code` | a request for a code | Master/Global, 8, 0 | | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| S10 | `diag.tones` | the diagnostics menu: panel and keyboard, RAM, serial, jack detection, effects RAM, EEPROM, sine-wave (1 kHz or 19 kHz on all outputs), autotest, disk diagnostics ([boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#the-diagnostics-module-from-os-302)) | Master/Global, 8, 0, 1358 | | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); the items code (OS 3.02; the same menu in 1.04, 2.10 and 3.0, the effects-RAM item from 3.0) |
| S11 | `sample.menu` | Sample Management: 0 select, 1 load, 2 rename, 3 erase, 4 copy, 5 setup, 6 place, 7 arm sampling, 8 force sampling, 9 MIDI sample dump | Sample Management | | documented |
| S12 | `preset-man.menu` | Preset Management: 1 load, 2 rename, 3 erase, 4 copy, 5 create, 6 size, 7 merge | Preset Management | | documented |
| S13 | `digital.menu` | Digital Processing: 0 select sample, 1 setup, 2 loop, 3 truncation, 4 copy, 5 cut, 6 paste, 7 tools I (calculator, taper, gain, reverse, stereo/mono, left/right, DC filter, integrity), 8 tools II (rate conversion, tuning, compressor, EQ, time compression, pitch change, Transform Multiplication, Doppler/pan), 9 undo | Digital Processing | | documented |
| S14 | `preset-def.menu` | Preset Definition: 0 realtime controls, 1 load zone, 2 edit assignment, 3 erase zone, 4 copy zone, 5 crossfade/switch, 6 velocity switch and link, 7 pitch-bend range, 8 portamento and attack | Preset Definition | | documented |
| S15 | `dynamic.menu` | Dynamic Processing: 0 select zone, 1 setup, 2 VCA, 3 VCF, 4 LFO, 5 auxiliary envelope, 6 velocity to, 7 keyboard mode, 8 realtime control enable, 9 output channels | Dynamic Processing | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | the OS starts from its EPROMs, with no disk | none | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)); code (reset vector into the EPROM window, [boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md#F2)) |
| M2 | `play` | Master/Global | `master.menu` | | none | documented |
| M3 | `master.menu` | function number | `master.function` | 1–6 or 0 | none | documented |
| M4 | `master.menu` | 7 | `disk.menu` | | none | documented |
| M5 | `master.menu` | 8 | `special.menu` | the manual adds ENTER after the number | none | documented |
| M6 | `master.menu` | 9 | `midi.menu` | | none | documented |
| M7 | `special.menu` | 5 | `special.version` | | none | documented |
| M8 | `special.menu` | 8 | `special.ram-test` | | none | documented |
| M9 | `special.menu` | 0 | `diag.code` | not on the menu | none | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| M10 | `diag.code` | 1358 | `diag.tones` | | none | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); code (every version compares with `0x54E`); inferred (3.02 asks only once per power-on) |
| M11 | `play` | Sample Management | `sample.menu` | | none | documented |
| M12 | `play` | Preset Management | `preset-man.menu` | | none | documented |
| M13 | `play` | Digital Processing | `digital.menu` | | none | documented |
| M14 | `play` | Preset Definition | `preset-def.menu` | | none | documented |
| M15 | `play` | Dynamic Processing | `dynamic.menu` | | none | documented |
| M16 | `master.*`, `disk.*`, `special.*`, `midi.*`, `diag.*`, `sample.*`, `preset-man.*`, `digital.*`, `preset-def.*`, `dynamic.*` | ESCAPE | `play` | possibly one level at a time | none | inferred |
| M17 | `play` | ten-key pad, preset number | same | another preset | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS version | `special.version` | read it | documented |
| T2 | Check new SIMMs | `special.ram-test` | run it | documented |
| T3 | Line up a mixer's levels | `diag.tones` | choose 1 kHz | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)) |
| T4 | Load an Emax II or Akai disk | `master.function` | 0, Import Options | documented |
| T5 | Send a sample to another sampler | `sample.menu` | 9 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk.menu` | 3 erases a disk bank, 6 formats a disk, 7 can overwrite banks on restore | documented |
| K2 | `master.function` | 3 erases the bank in memory | documented |
| K3 | `diag.tones` | test tones at full level on every output; turn the monitors down (inferred) | inferred |

## Remote navigation

No. No message is documented or reported that presses a key or reads the display; MIDI chooses presets and, with
MIDI Load Bank on, loads disk banks.

## Open questions

| ID | Question |
|---|---|
| Q1 | How each diagnostics page is driven (its own keys), read in the code |
| Q2 | Whether ESCAPE leaves a module at once or one level at a time |
| Q3 | Any differences in the ESI-4000 and ESI-2000 menus, such as Turbo effects pages |
