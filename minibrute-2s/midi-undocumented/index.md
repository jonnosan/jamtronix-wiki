# Arturia MiniBrute 2S: undocumented MIDI

## Summary

Arturia ship no MIDI implementation chart and no SysEx specification for the MiniBrute 2/2S, yet the firmware implements the modern
Arturia **"MCC v2" SysEx control protocol** in full. From the code of `1.0.18.73`:

- **some commands erase or write flash** (U4, U5, U7, U11, U23): don't send unknown commands to a unit you care about;
- the command set, with what each command does on this device;
- the settings page (`41`): the 56 ids published by [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls), five more, and a
  panel lock;
- pattern transfer by bank, pattern and step;
- messages for single LEDs, all LEDs, display segments and a factory test;
- the **Identity Reply**.

Nothing was sent to a unit, so no item is "measured".

## Frame

`F0 00 20 6B <dev> 42 <cmd> <pr> <p> <c> [value…] F7` (code). `<dev>` is the stored device id (default `10`) or `7F`. Messages are
accepted on USB and on DIN; **all answers leave on USB only**. Answers carry `7F` in the `<dev>` place; no code that changes it was
found. After a read, and after a write with two or more values, an ACK follows: `F0 00 20 6B 7F 42 1C 00 F7`. A write with one value
gets none. Several `<c> <value>` pairs can follow one another in one write. (code)

The parser is a 42-state machine (`0x08010DBC`, jump table `0x08010DD0`, byte input `0x08011938`). Messages are dispatched at
`0x08010498`; writes are handled at `0x080102F4`, reads at `0x08010200`. (code)

## Messages

### Commands

| ID | Cmd | Function | Flash | Tag |
|---|---|---|---|---|
| U1 | `01` | read a setting: `01 <pr> 41 <c>`, answered by `02 <pr> 41 <c> <v>` and the ACK | – | code |
| U2 | `02` | write; the page decides what (next table) | depends | code |
| U3 | `03` | `03 <pr> 6D 10` reads the USB serial text; answered with command `04` | – | code |
| U4 | `04` | `04 <pr> 6D 10 <text> 00` **writes the USB serial text**. Every other page, `41` and `60` included, does nothing | **writes** | code |
| U5 | `06` | `06 41` stores the 16 pad thresholds, `06 40` the MiniBrute 2 wheel and strip calibration | **writes** | code |
| U6 | `08` | `08 <pr> 32 <70–7F>` takes the present reading of one pad as its threshold, until power-off unless U5 follows; pages `32`–`34` with `41`/`42` do the same for the MiniBrute 2 wheel and strip | – | code |
| U7 | `0B` / `0C` | read / write pattern data (below) | **saves patterns** | code |
| U8 | `05` `07` `09` `0A` `0F` | accepted, no action | – | code |
| U9 | `1C` | the ACK the unit sends; ignored when received | – | code |
| U10 | `20`–`25` | answered with the ACK, no other action | – | code |
| U11 | **`26`** | the same action as `F0 5A 57 6E 28 3C 4E 44 F7`: erases a page of the unit's program flash and writes the update marker, see [boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md). **Don't send** | **erases and writes** | code |

`0D` and `0E` are parsed but not dispatched. Commands whose last byte is a value: `02 0A 0C 21 23 25` (table `0x08010D5A`). (code)

### Pages of command `02`

| ID | Message after `42` | Function | Tag |
|---|---|---|---|
| U19 | `02 00 41 <c> <v>` | write a setting; the block goes to flash 1 s after the last change. Ids `02` and `7C` are validity marks: changing one brings factory defaults at the next power-on | code |
| U20 | `02 00 41 7D <v>` | panel lock: `01` on, `00` off; off after every power-on | code; untried |
| U21 | `02 00 10 <led> <v>` | set one LED or group: `15`–`18`, `57`, `5B`–`5E`, `70`–`7F` (the 16 pads), `6A` (5 LEDs), `6E` (4), `6B` (all 60 display segments) | code; untried |
| U17 | `02 7D 7D 0B <v>` | **all** LEDs and display segments on (`v` not 0) or off (`00`) | code; untried |
| U22 | `02 7D 7D 09 <v>`, `v` above `40` | factory test until power-off: CV outputs and LEDs off, panel lock on, and every button, encoder and knob sent as a CC, the pads as notes from `24` and channel pressure, on USB channel 1 | code; untried |
| U23 | **`02 00 0F <c> <v>`** | self test of the pattern flash. **Erases pattern D-01.** Answers `B0 02 0F` if good. **Don't send** | code |
| U24 | `02 00 4E`–`54` | production tests: clock and gate toggles, DIN and pin loopbacks (answers `B0 02 50` to `B0 02 53`), CV outputs | code; untried |

### Pattern data

`0B <pr> <p> <n> <n+1 index bytes> <len>` reads and `0C`, with `<len>` data bytes added, writes. `<n>` is 0 to 3. The index gives bank
(`4D` B, `4E` C, `4F` D, anything else A), pattern from 1, and first step from 1. Page `5F` selects a bank, `60`–`6B` are per-track
values, `6C`–`76` blocks of 16 step values, `77`–`79` the tempo, `7A` the empty/used mark [code].

**Even a read changes the unit.** The first message stops playback, leaves record mode and locks the panel. Two seconds after the
last one the unit saves every non-empty pattern of the loaded bank and reloads the bank. Edited patterns you had left are therefore
saved over the old ones, and unsaved edits of the current pattern are lost [code].

### Five more settings

The defaults constructor (`0x0800A904`) sets 61 ids: the 56 in the [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls) map and
these five.

| ID | Id | Default | Note | Tag |
|---|---|---|---|---|
| U12 | `16` | 0 | no code that uses it was found | code |
| U13 | `18` | 0 | response curve of keyboard pressure on the MiniBrute 2: 0 square, 2 cube, else linear | code |
| U14 | `24` | 1 | no code that uses it was found | code |
| U15 | `3A` | 0 | pick-up behaviour of the MiniBrute 2's tempo knob | code |
| U16 | `51` | 0 | no code that uses it was found | code |

### Identity

| ID | Message | Function | Tag |
|---|---|---|---|
| U18 | `F0 7E 7F 06 01 F7` → `F0 7E 7F 06 02 00 20 6B 04 00 04 01 49 12 00 01 F7` | Family `04 00`, member `04 01`, version low byte first (1.0.18.73). Constants in the code, the same for both models | code |

## What is NOT present

- No command asks for panel, LED or display state. The factory test (U22) does send panel events as they happen. (code)
- No command injects a key press. Keys are read from shift registers over SPI, and nothing received writes there. (code)
- No message writes a text on the display. Page `60` text is parsed and dropped; only raw segments can be set. (code)
- Program change is ignored. (code)

## How it was found

The file was unpacked record by record and loaded at `0x08004000`. The receive machine, its tables and the dispatch were read in the
disassembly, and each command was followed to its action. The settings were taken from the defaults constructor (`0x0800A904`) and
compared with the [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls) map.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do `16`, `24` and `51` do anything? |
| Q2 | Do U17, U20, U21 and U22 work on a unit as read? |
| Q3 | Does clearing the panel lock during the factory test bring the buttons back while they are still sent? By the code it should |
