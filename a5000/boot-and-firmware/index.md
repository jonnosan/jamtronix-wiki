# Yamaha A3000, A4000 and A5000: boot and firmware

## Firmware images

| ID | Build | Where it lives | Tag |
|---|---|---|---|
| V1 | A3000, first version (1997) | ROM chips on the main board | reported ([Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| V2 | A3000 Version 2 (1998) | new chips: sold fitted in new units, and as an upgrade kit for owners (about £100 in the UK); software only, the hardware unchanged | reported ([Sound On Sound, September 1998](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| V3 | A4000/A5000 OS | flash; issued as files, `0475mst1.pgm` for the master CPU and, on the A5000, `0475slv1.pgm` for the second | documented (the update path); reported (the names: [A-Series emulator](https://github.com/finny76/A5005-FB)) |
| V4 | A4000/A5000 OS 1.50 | the last version found; the image reports `V1.50A` for both CPUs | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/what-current-os-for-a5000/), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| V5 | A4000/A5000 boot block | flash below `0x040000`, with an 11-character version string that the OS prints at start-up | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |

### What A3000 Version 2 changes

| ID | Change | Tag |
|---|---|---|
| W1 | Easy Edit reworked over eight pages; knob reset values; input meters on the recording pages | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W2 | Program LFO synced to MIDI clock; effects to any output, digital included | reported (the same review, [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W3 | Loop Divide and Loop Remix; ten more filter types, 16 in all; arrange, move, copy, freeze, stereo to mono | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W4 | Safer saving, quick format, saves across several floppies, AIFF export; disks to 8 GB in partitions of 1 GB at most | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| W5 | Roland sample import, better Akai import | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |

## Boot sequence

A4000/A5000, as the [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) project traced it in emulation.

| ID | Step | Tag |
|---|---|---|
| B1 | The OS copies its vector table to RAM, probes the board (SCSI chip, a jumper byte at `0xF80003`, an expansion probe) and sets flags | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B2 | Prints a boot log (`MST:V… SLV:V… BOOT:…`, then `init` lines and a SIMM check) to its debug console, which is silent unless the jumper byte's bit 3 is set | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B3 | On the A5000, waits for the second CPU through the dual-port RAM and reads its version | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B4 | Loads the settings from EEPROM; asks for a factory set if they are bad | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| B5 | Mounts a floppy in the drive. An A3000 floppy in the drive at power-on is loaded by itself | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | F1 + ASSIGNABLE (A4000/A5000) | factory reset: all memory and settings back to factory values; release when the confirmation shows | yes | documented |
| K2 | COMMAND/EXIT + ASSIGNABLE + AUDITION (A4000/A5000) | firmware update mode: the display shows FIRMWARE VERSION UP MODE and a loader in ROM takes an OS sent as MIDI files to MIDI IN-A, even when the installed OS is corrupt; the A5000's second CPU takes its own file in a second pass | the OS, when one is sent | reported ([Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)) |

K2 is not in Yamaha's documents (reported: [Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)); no other key held at power-on is known. A test mode exists in the A4000 firmware (see [midi-undocumented.md](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#messages)); how a unit enters it was not found.

## Firmware update

### A4000/A5000

| ID | Step | Tag |
|---|---|---|
| U1 | Put the OS file on a disk the sampler reads (floppy, hard disk or CD-ROM) | documented |
| U2 | DISK, then COMMAND/EXIT, then LOAD OS; choose the OS file type and the disk, then run it. Everything in memory is erased | documented |
| U3 | When the file has loaded, the unit asks whether to upgrade; NO leaves the OS as it was and asks for a restart | documented |
| U4 | YES writes the flash; wait until the F1–F6 lamps are all lit red, then switch off and on | documented |
| U5 | Recovery from an interrupted write: not documented by Yamaha. An owner's write-up recovers a unit with a corrupt OS through the update mode ([K2](#K2)): the 1.07 update, the newest found as MIDI files, over MIDI IN-A, then 1.50 from floppy (reported: [Modding Fridays](https://moddingfridays.bleu255.com/Unbrick_Yamaha_A4000_and_A5000_Samplers)). The boot block is separate from the OS in the flash (reported: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)), so it may survive one (inferred) | reported; inferred |

### A3000

| ID | Step | Tag |
|---|---|---|
| U6 | Replace the ROM chips with the Version 2 set; there is no flash and no loader | reported ([Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |

### Hardware options

| ID | Option | What it adds | Tag |
|---|---|---|---|
| O1 | AIEB1 I/O expansion board | S/PDIF optical and coaxial in and out, six more assignable outputs; fits all three models | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000)) |
| O2 | SIMMs | 72-pin, 70 ns or faster, 4–32 MB each, in pairs, 18 chips a module at most | documented |
| O3 | Internal drive | hard disk or ZIP in the bay | documented |
| O4 | Encoder replacement by a mouse | an owner's modification for failed knobs: an Arduino reads a PS/2 mouse in their place | reported ([jonyism/a4000-mouse](https://github.com/jonyism/a4000-mouse)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The A4000/A5000 OS versions before 1.50 and what each changed |
| Q2 | Where Yamaha published the A4000/A5000 OS files, and whether a copy of that page survives |
| Q3 | How to enter the factory test mode, and whether the Test Entry message does it |
| Q4 | The A3000's CPU and version numbering |
