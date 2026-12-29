# Drum Station 1.4p2: an unofficial firmware with a SysEx monitor

**Firmware 1.4p2** for the Novation Drum Station is Novation's 1.2 or 1.3 program with a SysEx monitor written over the
end of the built-in demo song: a computer can read and write the unit's memory, show its display and press its keys, and
**load new programs into its sound chip** over MIDI, which then receives the unit's notes, controllers, pitch bend and
knob turns. It is not a Novation release, and it is a patch for your own chip's contents, never an image: the page at
[dstatdsp.jamtronix.com](https://dstatdsp.jamtronix.com) makes the image in the browser and has the editor, and
[jonnosan/dstatdsp](https://github.com/jonnosan/dstatdsp) has the source. Tried on one 1.3 unit, 25–27 Dec 2026.

| ID | Link | What is there |
|---|---|---|
| L1 | [dstatdsp.jamtronix.com](https://dstatdsp.jamtronix.com) | the image made from your chip's contents, the install steps, the editor and a demo unit |
| L2 | [jonnosan/dstatdsp](https://github.com/jonnosan/dstatdsp) | the patch's source (`patch/build.py`), the [install guide](https://github.com/jonnosan/dstatdsp/blob/main/INSTALL.md), the page's source, sound chip programs and their assembler (`dsp/`) |

> **It needs a new program chip**: a socketed 28-pin EPROM is swapped, with the case open. The original chip is the way
> back. Refitting it afterwards has not been tried by us. Poke, call and the DSP writes can crash a running unit until it
> is switched off.

## What it changes

| ID | Change | Detail | Tag |
|---|---|---|---|
| C1 | Monitor | 595 bytes at the end of the program ROM, in space freed by shortening the demo song to about 34 bars | code |
| C2 | SysEx | a header of `02 7D` where a program dump has `02 01`; the stock dumps still work | code; measured 25 Dec 2026 (the monitor) |
| C3 | Version | AUDITION at power-on would show 14 (not seen on a unit); ping answers version 14, patch level 2 | code (the display); measured 25 Dec 2026 (the ping) |
| C4 | Notes, controllers, bend, knobs | each is also written to a word of DSP data memory (below), for a loaded sound chip program | code; measured 25 Dec 2026 |
| C5 | Stock sounds | the same in the emulator, starting 1 to 4 samples later | inferred (emulated, 25 Dec 2026) |
| C6 | Starting versions | 1.2 is first given 1.3's six changed bytes, so both give the same image | code |

## Messages

`F0 00 20 29 02 7D <command> <data> F7`, each data byte as two nibbles, high first. A reply has the command + `0x10`.
Addresses are two bytes, high first. Wait for a reply before the next message.

| ID | Command | Does | Reply data | Tag |
|---|---|---|---|---|
| O0 | `60` | ping | version and patch level: `0E 02` | measured 25 Dec 2026 |
| O1 | `61` address, count | read CPU data memory (count 0 = 256) | address, bytes | measured 25 Dec 2026 |
| O2 | `62` address, bytes | write CPU data memory | the address after the last byte | measured 25 Dec 2026 |
| O3 | `63` address | call a routine | address | measured 25 Dec 2026 |
| O4 | `64` address, count | read the program ROM | address, bytes | measured 25 Dec 2026 |
| O5 | `65` address, words | write DSP memory. Address bit 14 set: data memory, 2 bytes a word; clear: program memory, 3 | the address after the last word | measured 25 Dec 2026 |
| O6 | `66` row, columns, flags | hold panel keys until the next `66`; flag bit 0 = AUDITION, bit 1 = Write on Enable | row, columns | measured 25 Dec 2026 |
| O7 | `67` address, words | as `65`, with no reply, so a plain `.syx` file can load the sound chip. CPU data `0x0066`-`0x0067` keep a running sum to check it by | none | measured 25 Dec 2026 |

O1 and O6 together make a **remote panel**: the display and lamps are in CPU data memory ([hardware.md](https://wiki.jamtronix.com/drum-station/hardware/index.md),
A9 and A10).

Command `66` names a key by its row value and a column bit (bit 0 = column 0); 0, 0 releases.

| ID | Row | Column 0 | Column 1 | Column 2 | Column 3 | Tag |
|---|---|---|---|---|---|---|
| R1 | `E0` | 909 kit | 9 | 1 | 5 | inferred (emulated); measured 25 Dec 2026 |
| R2 | `D0` | 808 kit | − | 2 | 6 | inferred (emulated); measured 25 Dec 2026 |
| R3 | `B0` | not used | 0 | 3 | 7 | inferred (emulated); measured 25 Dec 2026 |
| R4 | `70` | MODE | + | 4 | 8 | inferred (emulated); measured 25 Dec 2026 |

## What a sound chip program receives

| ID | DSP data word | Holds | Tag |
|---|---|---|---|
| W1 | `0x3DE0` | note × 256 + velocity of the last note message on the unit's channel; velocity 0 = off. AUDITION's note arrives too, and the demo's notes when its channel is the unit's | measured 25 Dec 2026; code (AUDITION, demo) |
| W2 | `0x3DE1` | controller number × 256 + value, for controllers received and for panel knobs turned | measured 25 Dec 2026 (received); code (knobs) |
| W3 | `0x3DE2` | pitch bend: high 7 bits × 256 + low 7 bits, `0x4000` = centre | measured 25 Dec 2026 |

The program writes `FFFF` to a word when it has taken it; no message makes that value. Loaded programs last until the
unit is switched off, and the stock sounds come back at power-on [code; measured 25 Dec 2026].

## Installing

The [install guide](https://github.com/jonnosan/dstatdsp/blob/main/INSTALL.md) and the page's Firmware tab give the
steps [documented]: read the 28-pin program chip (labelled DRUM, in the middle of the board; the 32-pin chip holds the
samples) twice as a 27C256, let the page (or `patch/build.py`) make the image, burn it, fit it the same way round, and
check it over MIDI, which reads the whole chip back and compares it.

| ID | Image | Size | CRC32 | Sum of bytes | Tag |
|---|---|---|---|---|---|
| K1 | Novation 1.3 | 32 KB | `37FAE871` | `003345B1` | documented |
| K2 | Novation 1.2 | 32 KB | `AB9A8654` | `003345B9` | documented |
| K3 | 1.4p2 for a 27C256 | 32 KB | `4F98A4AD` | `00338495` | documented |
| K4 | 1.4p2 for a 27C512 | 64 KB, the image twice | `D24FCBDA` | `0067092A` | documented; measured 25 Dec 2026 (fitted) |

The SHA-256 of the two Novation images [code, `patch/build.py`]: 1.2
`5a026df5a747447f3b9d65162ace9ef97a04092229fd0979598f335d134c3d7c`, 1.3
`3b5f864fd2138f09d5a0e890387760eddea7bed9336a2786b20335b5cc67a992`.

## On the unit (25–27 Dec 2026)

One rack unit with OS 1.3.

| ID | Test | Result | Tag |
|---|---|---|---|
| T1 | Whole program ROM read back over MIDI | the same as the image, byte for byte; from the page, the whole chip in 68 s | measured 25 Dec 2026; measured 27 Dec 2026 (page) |
| T2 | Remote panel | number keys, kit buttons, AUDITION and the Write switch work, and the display reads back | measured 25 Dec 2026 |
| T3 | Loaded sound chip programs | a ten-voice drum kit, a speech synthesiser with one phoneme a note, and a mono synth, all ours, load, play and leave the stock sounds as they were | measured 25 Dec 2026 |
| T4 | The whole 2 KB user memory written back byte by byte with `62` (at `0xB000`) | works with the WRITE switch in either position: 893 changed bytes in 44 s, all 2048 read back as intended | measured 26 Dec 2026 |
| T5 | The chip used | a 27C512 holding the 32 KB image twice; with it written once, half the chip stays blank ([install guide](https://github.com/jonnosan/dstatdsp/blob/main/INSTALL.md)) | measured 25 Dec 2026 |
| T6 | A dump of all programs sent back as one long message | bytes lost on the way, the shifted rest stored, the unit hung until switched off and on; the page writes them byte by byte with `62` instead (T4) | measured 26 Dec 2026 |
| T7 | Through the page from its public address | ports, panel, keys, knobs followed, a dump of all programs saved (4104 bytes) and put back, a one-program dump, the 606 kit loaded and back to stock | measured 27 Dec 2026 |

What has and has not been tried, part by part, is in the project's
[TESTED.md](https://github.com/jonnosan/dstatdsp/blob/main/TESTED.md) [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Patching from a 1.2 chip on a real unit |
| Q2 | The round trip back to the original chip |
| Q3 | A 32 KB chip, or any chip but the 27C512, on a unit |
