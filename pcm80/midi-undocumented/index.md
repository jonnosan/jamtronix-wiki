# Lexicon PCM 80: undocumented MIDI

What the host firmware does beyond the documents that could be had. The User Guide says that SysEx exists and leaves the bytes
to a separate Lexicon document, which was not available; the frame, the command set and a **remote front panel** below were
read from the code of OS 1.10. **None of the commands has been tried on a unit.**

## Summary

- **The frame is `F0 06 07 <device> <command> … F7`**, and the code accepts 23 commands [code].
- **There is a full remote panel**: press any button, turn either knob, read the display as text, and have display and LED
  changes sent as they happen. How to use it is in [menu-map.md](https://wiki.jamtronix.com/pcm80/menu-map/index.md#remote-navigation) [code].
- **Received dumps ignore memory protect.** They can replace or delete registers, maps, chains and setups [code].
- **A small text monitor** answers over SysEx: help, build date, memory dump; it can't write [code].
- **The host ROM is 16-bit x86, not 68000.** The reset vector decodes as `JMP C000:0000` and the whole image decompiles as
  8086-family (NEC V40) code. This is the key to reading any of the rest [code].
- **The ROM 8-bit checksum is 0**: a hand-built EPROM must carry a corrected final byte to pass the power-on test [code].

## Messages

### Frame

`F0 06 07 <device> <command> <data…> F7`

| ID | Byte | Meaning | Tag |
|---|---|---|---|
| N1 | `06` | Lexicon, the maker | code; measured 13 Dec 2026 (the identity reply) |
| N2 | `07` | the PCM 80. The PCM 90 has `08` in [an editor for it](https://cycling74.com/tools/lexicon-pcm90-editor) | code; reported (the PCM 90) |
| N3 | `<device>` | 0–126, the unit's ID (Control 3.7, factory 0), or `7F` for any | code |
| N4 | `<command>` | below. `7F` = a request: the next byte says what is wanted, then five data bytes | code |
| N5 | length | only a minimum is checked: with too few bytes the message is dropped, extra ones are ignored. No checksum on `0C`, `14`, `1E` and `7F` | code |

SysEx receive must be on at Control 3.7, as it is from the factory. The MIDI channel and memory protect play no part. While an
effect loads, messages wait and are then handled all at once [code].

### Commands received

| ID | Command | What it does | Risk | Tag |
|---|---|---|---|---|
| R1 | `0C <n>` | presses a button, `00`–`0B`. **Don't send higher numbers** | `0C 05` is Store | code |
| R2 | `14 <knob> <a b c d>` | turns SELECT (`00`) or ADJUST (`01`) | changes values | code |
| R3 | `7F <what> …` | a request; see below | none seen | code |
| R4 | `1E 02`, `1E 00` | sends display and LED changes as they happen, on and off. Not in OS 1.00 | none seen | code |
| R5 | `01`, `02` | a bank; one register. A special marker in the data **deletes** the register | **overwrites, protect or not** | code |
| R6 | `03`, `04` | a program map; one entry of it | **overwrites, protect or not** | code |
| R7 | `05`, `06`, `07` | chains and chain entries | **overwrites, protect or not** | code |
| R8 | `18` | the running settings, or a stored setup | **overwrites, protect or not** | code |
| R9 | `0B` | sets any parameter or system setting, SysEx off and the device ID included | can end remote control | code |
| R10 | `12`, `13` | a soft-row slot; a patch. `13` was read only in part | changes the running effect | code |
| R11 | `15` | loads an effect | unsaved edits are lost | code |
| R12 | `19` | stores the running effect under a name. Read only in part; no protect check was seen | **overwrites** | code |
| R13 | `23` | sets a value of 0–127, probably the soft knob. Not in OS 1.00 | changes a value | code; inferred |
| R14 | `0D`, `0E`, `0F <text>` | the text monitor: output on, off, and a line of text for it. It knows help, repeat, build date, dump an address and list extensions, and **can't write**. It answers `F0 06 7E 07 <device> <text> F7`. A dump over the hardware windows (`$80000`–`$BFFFF`) could disturb the unit | read only | code; inferred (the disturbance) |
| R15 | `00`, `08` | accepted; not followed | unknown | code |

MIDI Sample Dump Standard messages (`7E <device>` with `01`, `02`, `03`, `05`) reach handlers that do nothing unless an
extension from a card is loaded [code].

### Requests

After `7F` the code accepts: `00`, `02`–`08`, `0A`, `0B`, `12`, `13`, `16`–`18`, `1A`, `21`, `22`, `24` and `87` [code]. A refused
request gets `F0 06 07 <device> 7C F7` [code]. `08` is the display. For the others, the PCM 90 editor gives these names:

| ID | Request | In the PCM 90 | Tag |
|---|---|---|---|
| Q11 | `02` | current program dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q12 | `03` | table dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q13 | `05` | chain dump | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q14 | `0B`, `16`, `17` | parameters | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |
| Q15 | `1A` | algorithm and name | reported ([PCM 90 editor](https://cycling74.com/tools/lexicon-pcm90-editor)) |

Dumps travel as **half-bytes, low one first**, with a 7-bit sum at the end [code].

## How it was found

- The image was read in Ghidra with its **built-in x86 16-bit real-mode** processor module. The reset entry at ROM
  offset `0x3FFF0` is `EA 00 00 00 C0` (`JMP C000:0000`); the init code sets `SS=0x200`, `SP=0x800` and far-jumps
  into the start-up [code].
- Ghidra guesses the code segments wrongly, which hides the jump tables. Taking the segments from the far calls (`C000`, `CF9F`,
  `D8A9`, `F172`, `FE6F`) and disassembling from the MIDI interrupt on leads straight to the parser and its table of 23
  commands; two separate reads agreed [code].
- The button command sets one bit in the word that the front-panel scan also writes, so a remote press and a real one are the same
  thing to the rest of the program [code].
- The image is a **debug build**: it carries assert and debug strings (for example `Z80 is dead`), the build date
  `Aug 10 1995`, and the version string `(C) Lexicon 1994 V1.1`. A second copyright, `Copyright 1990 Lexicon Inc`,
  tags an embedded `V#X2.00` blob, the downloaded DSP/LexiChip microcode [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the commands work on a unit? None has been sent. The display request is the safest first try |
| Q2 | What commands `00` and `08` do when received, and what each byte of the dumps means |
