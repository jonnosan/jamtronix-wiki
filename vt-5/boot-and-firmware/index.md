# Fairlight Voicetracker VT-5: boot and firmware

## Firmware images

| ID | Build | What is known | Tag |
|---|---|---|---|
| V1 | Launch software (1985) | version not found; a reviewer in 1986 was told new software was due that would track faster | reported ([IM&RW, June 1986](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| V2 | Harmony software (by 1986) | adds up to seven harmony notes in a chosen scale, six set-ups switched live; version not found | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| V3 | Rev 8.0, dated 12-86 | two images of 32,768 bytes each, named `fairlight vt5r1 rev 8.0 12-86 2048F2` and `fairlight vt5r2 rev 8.0 12-86 218150`, in the zip `Fairlight Voicetracker VT-5 (rev 8).zip` (31,652 bytes, SHA-1 `a33994d9fb6d76438b57a52385808d3399d24caa` as the archive lists it) in the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the archive's file list); not downloaded; code (read, [B1, B2](https://wiki.jamtronix.com/vt-5/sources/index.md#firmware-builds-read)); its start-up screen says Version 3 |

The six hex digits at the end of each name (`2048F2`, `218150`) are probably checksums written on the chip labels or
by the person who read them (inferred). The software was written in 68008 assembler and revised often (reported:
[Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); "rev 8" implies at least seven earlier revisions
(inferred). The two images' SHA-256 will go in [sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md) when they are read.

## Interesting strings

From rev 8.0, `vt5r1` and `vt5r2` joined ([B3](https://wiki.jamtronix.com/vt-5/sources/index.md#B3)); curated, not every string. Addresses are CPU addresses
(the joined image runs at 0, [J1](#J1), [J3](#J3)), given for the text itself: many screen lines follow two bytes that
very likely place them on the monitor (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x23E | version | V O I C E T R A C K E R, Press any key to start | the title screen |
| W2 | 0x1E8 | version | Version 3 | the version the screen shows for rev 8.0 |
| W3 | 0x11E | status | WARNING: POSSIBLE PRESET CORRUPTION, KEY 9 TO CONTINUE | shown at start-up when the presets in RAM fail their check ([B3](#B3), inferred) |
| W4 | 0xC16E | credit | THE CREDITS, Surprise, The Voicetracker was first devised by David Warrender, Andrew Henderson, Andrew Tolmie, Wayne Connolly and Michael Topic developed it. … We hope it serves you well. | the hidden credits screen ([README F10](https://wiki.jamtronix.com/vt-5/index.md#F10)); how it is reached: entry not found |
| W5 | 0xC068 | menu | Total reset, 1 Self destruct, 5 RESET ALL | the Utilities page's total reset; "Self destruct" is very likely the way to the credits screen, which follows it (inferred) |
| W6 | 0xBADC | menu | No soft return beyond this point; Restore Factory System Presets, … Restore Factory Internal Synth Voices | the reset index and its restores ([Power-on keys](#power-on-keys)) |
| W7 | 0x5FEA | debug | ADDRESS ERROR, TRACE, TRAP0, DIVIDE BY ZERO, ILLEGAL INSTR, VT5 EXCEPTION HANDLER, Current P.C. >, !!! DONT PANIC !!! | the CPU exception screen ([Power-on keys](#power-on-keys)) |
| W8 | 0x620E | menu | VOICETRACKER  MENU INDEX PAGE, 0 Synth Parameters, 1 System Presets, 2 Internal Synth, 3 Metronome, 4 Utilities, 5 Trigger Options, 6 Correlation, 7 Gate Threshold, 8 Harmony, 9 Tracking Optimisation | the monitor menu's index ([menu-map S6](https://wiki.jamtronix.com/vt-5/menu-map/index.md#S6)) |
| W9 | 0x6A35 | parameters | Roland Super Jupiter, Roland Juno 106, Fairlight CMI, Ensoniq Mirage, Ensoniq ESQ-1, Roland Alpha Juno 1, Oberheim Xpander, Oberheim Matrix 6, EMu Emulator II | pitch-bend maps for these synths, each with its bend range |
| W10 | 0xC9E6 | menu | Screen Dumps, H/P Laserjet, Epson FX 80/FX 100, Okidata 93, … Screen goes blank for a while. STAY CALM. | printing the monitor screen through the serial port |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The 68008 takes its stack (`0x12000`) and start address (`0x0084`) from `vt5r1` at address 0 | code |
| B2 | Start-up reads the PAL/NTSC switch (bit 2 of the panel row at `0x50000`) and sets the video for it | code |
| B3 | A word in RAM (`0x55AA55AA` at `0x1073A`) decides whether the presets in RAM are kept or set back to the factory's | code |

### Power-on keys

None found: the code has no test, service or calibration mode. Its only special screens are the Utilities page's preset restores
and a CPU exception screen that shows the registers and the address where it stopped (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Not documented. The program lives in two PROMs, so an update is a new pair from Fairlight | code (the storage); inferred (the route) |
| U2 | No update over MIDI or the serial port: the code has no loader | code |
| U3 | Recovery: refit the old pair (inferred) | inferred |

## Ghidra quick start

For your own session on your own copy of rev 8.0 ([B1, B2](https://wiki.jamtronix.com/vt-5/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/vt-5/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `vt5r1` then `vt5r2`, joined end to end (not interleaved: the 68008 has an 8-bit bus) into one 65,536-byte image; hashes in [sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md#firmware-builds-read) | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x0000`–`0xFFFF`, the image; RAM from `0x10000`; uninitialised blocks for the I/O: pitch detector `0x18000`, synth `0x40000`, panel `0x50000`/`0x58000`, video controller `0x70000`, the two ACIAs at `0x78000`, framebuffer `0x80000` ([hardware.md](https://wiki.jamtronix.com/vt-5/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the reset vector: stack `0x12000`, start `0x0084` | code |
| J5 | Where to start | the MIDI ACIA at `0x78000`/`0x78002` and the receive ring at `0x10F48`; the serial ACIA at `0x78004`/`0x78006`; the warm-boot word at `0x1073A` | code |
| J6 | Traps | the routine that empties the MIDI ring is reached through a jump address held in RAM, so analysis doesn't find it by itself | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The PROM part (a 27256-type EPROM fits 32 KB) and whether they are socketed |
| Q2 | The revisions before 8.0, and whether any came later |
