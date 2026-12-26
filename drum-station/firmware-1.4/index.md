# Drum Station 1.4: an unofficial firmware with a SysEx monitor

**1.4 is not a Novation release.** It is Novation's **1.2 or 1.3** program with a SysEx **monitor** written over the end
of the built-in demo song. The monitor reads and writes memory, presses panel keys and writes the sound chip's memory, so
a computer can show the panel, work it, and load **new programs into the sound chip**. This page is for patch level 2,
**1.4p2**. Both starting versions give the same image.

It is a **patch for your own chip's contents, never an image**: [jonnosan/dstatdsp](https://github.com/jonnosan/dstatdsp)
has the source, and <https://dstatdsp.jamtronix.com> makes the image in the browser and has the editor.

> **It needs a new program chip**: a socketed 28-pin EPROM is swapped, with the case open. The original chip is the way
> back. Refitting it afterwards has not been tried by us. Poke, call and the DSP writes can crash a running unit until it
> is switched off.

## What it changes

| ID | Change | Detail | Tag |
|---|---|---|---|
| C1 | Monitor | 595 bytes at the end of the program ROM, in space freed by shortening the demo song to about 34 bars | code |
| C2 | SysEx | a header of `02 7D` where a program dump has `02 01`; the stock dumps still work | code; measured 25 Dec 2026 (the monitor) |
| C3 | Version | AUDITION at power-on shows 14 | code |
| C4 | Notes, controllers, bend, knobs | from 1.4p2 each is also written to a word of DSP data memory (below) | code; measured 25 Dec 2026 |
| C5 | Stock sounds | the same in the emulator, starting 1 to 4 samples later | inferred (emulated, 25 Dec 2026) |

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
| W1 | `0x3DE0` | note and velocity of the last note message on the unit's channel; velocity 0 = off | measured 25 Dec 2026 |
| W2 | `0x3DE1` | controller number and value, for controllers received and for panel knobs turned | measured 25 Dec 2026 (received); code (knobs) |
| W3 | `0x3DE2` | pitch bend | measured 25 Dec 2026 |

The program writes `FFFF` to a word when it has taken it.

## On the unit (25 Dec 2026)

| ID | Test | Result | Tag |
|---|---|---|---|
| T1 | Whole program ROM read back over MIDI | the same as the image, byte for byte | measured 25 Dec 2026 |
| T2 | Remote panel | number keys, kit buttons, AUDITION and the Write switch work, and the display reads back | measured 25 Dec 2026 |
| T3 | Loaded sound chip programs | a ten-voice drum kit, a speech synthesiser with one phoneme a note, and a mono synth, all ours, load, play and leave the stock sounds as they were | measured 25 Dec 2026 |
| T4 | The whole 2 KB user memory written back byte by byte with `62` (at `0xB000`) | works with the WRITE switch in either position: 893 changed bytes in 44 s, all 2048 read back as intended | measured 26 Dec 2026 |
| T5 | The chip used | a 27C512 holding the 32 KB image twice; with it written once, half the chip stays blank ([install guide](https://github.com/jonnosan/dstatdsp/blob/main/INSTALL.md)) | measured 25 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | Patching from a 1.2 chip on a real unit |
| Q2 | The round trip back to the original chip |
