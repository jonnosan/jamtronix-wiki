# Strymon BigSky: undocumented MIDI

Everything here is SysEx that no BigSky manual describes. It comes from the source code of Strymon's own librarian,
[strymon/spl](https://github.com/strymon/spl) (`spl/DcMidiDevDefs.h`, `spl/DcBootControl.h`/`.cpp`,
`spl/DcPresetLib.cpp`, `spl/DcXferMachine.cpp`), which drives the TimeLine, Mobius and BigSky alike, and from the
update files Strymon issues. **Nothing on this page has been sent to a BigSky yet.** Where the code gives only a
name, the row says so.

## Summary

- One header for everything: `F0 00 01 55` (Strymon), then `12 dd` to talk to the running pedal (`dd` = `01`
  TimeLine, `02` Mobius, **`03` BigSky**, `04` a test device) or `42` to talk to the **boot loader**.
- **Presets** can be read and written one at a time (`63` request, `62` write, `65` factory write), so a script can
  back up, restore and edit presets without the panel's Preset Dump menu.
- **Private commands** reset the pedal, re-initialise or replace the factory presets, and read or write an
  electronic serial number. Their names come from the code; their exact data has not been seen.
- **The boot loader** has two firmware banks, recovery mode and a packet-write command; every Strymon update file
  is a recording of it (see [boot-and-firmware.md](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md)).
- Against the usual targets: **test mode**: it exists (the 1.15 release notes add a level test to it), its entry is not known; **screen read**: none known; **button press**: none
  beyond the documented footswitch CCs.

## Messages

### Identity

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 7E 7F 06 01 F7` → `F0 7E cc 06 02 00 01 55 12 00 03 00 v1 v2 v3 v4 F7` | universal identity request and reply: family `12 00`, model `03 00` = BigSky (TimeLine `01`, Mobius `02`), then four version bytes. The librarian's TimeLine example ends `00 3B 31 32 34`, where `31 32 34` is the ASCII of `124`, i.e. 1.24 | code; inferred (the version reading) |
| U2 | `F0 00 01 55 12 03 21 F7` | named "read serial number" (`MIDI_READ_ESN`) in the code. The librarian also sends it as a **ping**: device detection waits for any `F0 00 01 55` reply to it, and on slow MIDI interfaces it sends it around every preset transfer | code |

### Presets

| ID | Message | Function | Tag |
|---|---|---|---|
| U3 | `F0 00 01 55 12 03 63 hi lo F7` | request one preset; `hi lo` = preset number 0–299 as two 7-bit bytes. The reply is a U4 message, or `F0 00 01 55 12 03 62 hi lo 47 F7` if refused | code |
| U4 | `F0 00 01 55 12 03 62 hi lo` + 640 bytes + `F7` (650 bytes in all) | write one preset to slot `hi lo`. Answered `45` (written) or `46` (failed). Layout in [file-formats.md](https://wiki.jamtronix.com/bigsky/file-formats/index.md) | code |
| U5 | `F0 00 01 55 12 03 65 hi lo …` | write one **factory** preset (the copy restored by power-on A+C). Strymon's factory-preset file is 100 of these | code; code (the file) |
| U6 | `F0 00 01 55 12 03 67 hi lo F7` | an alternative preset read: the reply (`67`) carries a 14-bit length at byte 11 and a shorter body, which the librarian pads back to the 650-byte form. Behind a build flag in the librarian; which firmware answers it is unknown | code |
| U7 | `… 12 03 64`, `… 12 03 66` | "enter save mode" and "destination bank name" | code (names only) |

### Private commands

| ID | Message | Function | Tag |
|---|---|---|---|
| U8 | `F0 00 01 55 12 03 1B F7` | **private reset**: restarts the pedal; sent first when entering the boot loader (U14). The bytes after `55` are the family and model from the identity reply | code; code (every update file starts with it) |
| U9 | `… 12 03 1C` | boot option | code (name only) |
| U10 | `… 12 03 1D` | replace the factory presets with the ones in RAM | code (name only) |
| U11 | `… 12 03 1F` | re-initialise the presets (as power-on A+C does, by its name) | code (name only); inferred (the comparison) |
| U12 | `… 12 03 20`, `… 12 03 21` | write and read the electronic serial number (ESN); answered `45` / `46` | code (names only) |
| U13 | `… 12 03 22` | get the current state | code (name only) |

### Boot loader (`F0 00 01 55 42 …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| U14 | `42 11` → `42 11 00` / `01` / `02` | **enable recovery** (acknowledged / rejected / failed): keeps the pedal in its boot loader. Must arrive within about 300 ms of a private reset (U8); the librarian waits 100 ms after the reset, then repeats it every 20 ms, up to 40 times | code |
| U15 | `42 08`, `42 09` → `42 08`/`09` + 14 bytes, or `… 02 F7` | information on **firmware bank 0 / bank 1**; `02` = no valid image. An answer to `42 08` is also how the librarian tells it is talking to the boot loader | code |
| U16 | `42 02`, `42 03` → `… 00 F7` | activate bank 0 / bank 1 | code |
| U17 | `42 04`, `42 05` → `… 00 F7` | deactivate bank 0 / bank 1. The librarian always pairs them: activate one bank, deactivate the other | code |
| U18 | `42 0D 02 00 0F 0F 0F 0F 08` → the same + product id (two bytes) + two more | read the product and firmware ids | code |
| U19 | `42 0C …` → `42 0C 00` / `01` / `02` | **write a firmware packet** (good / bad packet / failed). Byte 8 asks for a status reply (`03` = reply) | code; code (the files: 319-byte packets) |
| U20 | `42 01` | **leave the boot loader** and start the application; the pedal then answers the identity request (U1) | code |

### Status codes

| ID | Byte | Name in the code | Tag |
|---|---|---|---|
| U21 | `45`, `46`, `47` | write succeeded, write failed, request failed | code |
| U22 | `70`–`75` | erase complete, flash program complete, program error, checksum error, transmission error, checksum good | code (names only) |
| U23 | `7A`, `7B` | flash: request packet, program ready | code (names only) |

## How it was found

Every opcode above is a named constant or a literal string in the librarian's source, which Strymon released under
the Apache 2.0 licence. The firmware itself has not been read, so the handlers have not been seen and the meaning
of the name-only rows is the code's naming, not observed behaviour. The update files were split into messages and
counted; their framing matches U8, U14, U19 and U20.

Other projects list some of the same bytes:
[keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) decodes the
preset body for all three pedals (its command table is its own guess, marked unconfirmed);
[gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) sends U3, U4 and a `12 dd 26`
request it calls "update display", whose answer it does not parse; and
[LeeAllenAF/cygnusX2](https://github.com/LeeAllenAF/cygnusX2/blob/main/docs/hardware/devices/strymon-timeline.md)
reports a TimeLine time-set message `12 01 6F` from Strymon support.

## Open questions

| ID | Question |
|---|---|
| Q1 | What do `12 03 26` (which one editor calls "update display") and `22` (current state) return: anything screen-like? |
| Q2 | The data of the private commands U9–U13 and what the pedal answers |
| Q3 | Is the ESN a serial number per unit, and is it checked anywhere (for example by the updater)? |
| Q4 | Does the BigSky answer the alternative read U6? |
| Q5 | The meaning of byte 6 (`00` or `08`) in the firmware packets |
