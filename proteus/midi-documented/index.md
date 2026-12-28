# E-mu Proteus: documented MIDI implementation

What E-mu documents, restated in our own words, with what the Proteus/1 2.05 firmware does with it (code). Nothing was
tried on a unit.

## Sources

The MIDI specification chapter of the Proteus operation manual, Revision 4 of March 1992, covering Proteus/1, /2 and
/3 ([manualslib.com](https://www.manualslib.com/manual/895817/E-Mu-Proteus.html), its pages 120–130); and E-mu's
[Proteus SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt), written for a
screenless module that uses the same product ID, for the commands the manual's pages seen here do not list. Details in
[sources.md](https://wiki.jamtronix.com/proteus/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 18 04 dd cc … F7`: E-mu ID `18`, product `04` (Proteus), device ID, command | documented |
| V2 | Device ID | `dd`, set in the Master menu (the SysEx ID); 0 by default in editors | documented; the default reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) |
| V3 | Values | every data word is 14 bits as two bytes, bits 0–6 first, then bits 7–13; signed two's complement, sign-extended to bit 13, whatever the parameter's range | documented |
| V4 | Checksum | preset data ends with a checksum byte, the sum of the data bytes | documented; its width not stated |
| V5 | Instrument numbers | bits 8–12 the sound set (0–31), bits 0–7 the instrument in it (1 first, 0 = none). Proteus/1 is set 0; Proteus/2 holds sets 1 and 2 | documented |
| V6 | Edit buffer | parameter edits act on the preset of the receiving channel | documented |

## Messages

### Channel messages (received)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | `8n`, `9n` | notes; release velocity ignored; velocity 0 is note off | manual | documented |
| C2 | `An`, `Dn` | key and channel pressure, as modulation sources | manual | documented |
| C3 | `Cn` | program change, through the program map to a preset | manual | documented |
| C4 | `En` | pitch bend | manual | documented |
| C5 | `Bn 00`–`1F` | realtime controllers, assignable to the four controller slots | manual | documented |
| C6 | `Bn 40`–`4F` | footswitches, on at 64 and above | manual | documented |
| C7 | `Bn 07`, `Bn 0A` | volume; pan, 0 left to 127 right | manual | documented |
| C8 | `Bn 79`, `7B`, `7D`, `7E`, `7F` | reset controllers, all notes off, omni, mono, poly | manual | documented |

### SysEx (received; the unit answers requests with the matching data command)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 18 04 dd 00 ll mm F7` | preset data request; `7F 7F` asks for every user preset, `7E 7F` for every factory preset | manual | documented; in 2.05 `00` is a preset change with no reply ([W7](#W7), code) |
| X2 | `F0 18 04 dd 01 ll mm … cs F7` | preset data: replaces that preset | manual | documented |
| X3 | `F0 18 04 dd 02 pl pm F7` | parameter value request | manual | documented |
| X4 | `F0 18 04 dd 03 pl pm vl vm F7` | parameter value: sets one parameter of the edit buffer | manual | documented |
| X5 | `F0 18 04 dd 04 F7`, `05 …` | user tuning table request and data: 128 keys, each in 1/64 semitone from key 0, 256 bytes | manual | documented |
| X6 | `F0 18 04 dd 06 F7`, `07 …` | program map request and data | manual | documented |
| X7 | `F0 18 04 dd 08 F7` | master settings request | [SoundEngine spec](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | documented for the SoundEngine; on the Proteus/1 2.05 code ([W9](#W9)) |
| X8 | `F0 18 04 dd 0A F7` → `0B 01 r1 r2 r3` | version request and reply | [SoundEngine spec](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | documented for the SoundEngine; on the Proteus/1 2.05 code, the fields not compared ([W10](#W10)) |
| X9 | `F0 18 04 dd 0C F7` → `0D …` | configuration: preset count and the sound sets fitted | [SoundEngine spec](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | documented for the SoundEngine; on the Proteus reported ([proteusctrl](https://github.com/dangermccann/proteusctrl) reads it); code (2.05, [W10](#W10)) |
| X10 | `F0 18 04 dd 0E F7` → `0F …` | instrument list, 14 bytes an instrument; changed in the manual's Revision 4 | [SoundEngine spec](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt); manual | documented; 2.05 answers `0E` with preset names ([W11](#W11), code) |
| X11 | `F0 18 04 dd 12 F7` → `13 …` | preset name list | [SoundEngine spec](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | documented for the SoundEngine; on the Proteus/1 2.05 code, as instrument names ([W11](#W11)) |

A front panel function sends one or all user presets as SysEx, for a sequencer to record and play back (documented).

## Where the unit differs from the documents

### From the code of the Proteus/1 2.05

The whole command table was read on 2.05 only; the Proteus/1 XR 2.00 and Proteus/2 XR 2.20 were read beside it for
the serial monitor, and their command tables were not enumerated.

| ID | Item | Tag |
|---|---|---|
| W5 | the gate: manufacturer `18`, product `04` and a matching device ID, or the message is dropped. The device ID is held at `0xFFFFE00B`. Commands run from a 40-entry table at `0x1E74`; a command of `0x28` or more is ignored | code |
| W6 | 13 commands are live: `00`, `01`, `02`, `03`, `04`, `05`, `06`, `07`, `08`, `0A`, `0C`, `0E`, `12`; every other slot of the table goes to the reject path | code |
| W7 | `00` (handler `0x1F14`) is a preset change: it selects the edit preset by a 14-bit number, range-checked, and sends no reply. It does not answer `7F 7F` or `7E 7F` with `01` data, so the manual's request form ([X1](#X1)) does not work as a request in 2.05: the code and the manual differ here. `01` (handler `0x1F40`) takes a preset's data, 128 words with a running checksum, and sends no reply. There is no request that dumps one preset: preset dumps start from the panel (Master menu send) | code |
| W8 | `02` is answered with `03`, which is also the edit form ([X3](#X3), [X4](#X4)); `04` with `05`, the 128-entry tuning table; `06` with `07`, the 128-entry program map. A received `05` is taken as data and written to the key-tuning table at `0xFFFFE09A` | code |
| W9 | `08` ([X7](#X7)) is handled: it sends the master settings as a stream of `03` parameter messages | code |
| W10 | `0A` ([X8](#X8)) is answered with `0B`, version and configuration; `0C` ([X9](#X9)) with `0D`, the hardware limits. Their fields were not compared with the SoundEngine's | code |
| W11 | `0E` (handler `0x701C`) is answered with `0F`, a list of preset names of 11 characters; `12` (handler `0x7100`) with `13`, a list of instrument names of 12 characters. The published spec labels them the other way round ([X10](#X10), [X11](#X11)) | code |
| W12 | the universal MIDI Tuning Standard bulk tuning dump (`F0 7E dd 08 01 …`, handler `0x246E`) is received as data, with no reply: it skips the 16-character name, reads 128 three-byte entries (`7F 7F 7F` leaves a key unchanged) and writes the key-tuning table at `0xFFFFE09A`, the table `05` also writes. The documents seen here don't list it | code |
| W13 | SysEx is received as a resumable byte stream off a 512-byte ring buffer at `0xFFFFF4EC`; there is no fixed SysEx buffer | code |
| W14 | the front-panel and switch messages of the SoundEngine (`17`, `19`) and its reset (`23`) are not handled ([U1](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md#U1)–[U3](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md#U3)) | code |

### Reported by others

Nothing was tried on a unit. Others report:

| ID | Item | Tag |
|---|---|---|
| W1 | there is no command to read or write the current (unsaved) preset; an editor has to write a stored preset to audition it | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) |
| W2 | the Proteus/1 takes chorus only as off or on; the /2 and /3 take off or 1–15 | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) |
| W3 | the program map cannot be changed one entry at a time, so a program change to a chosen preset means sending a whole map | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus)) |
| W4 | 64 user presets sent and read back unchanged on the XR firmware in an emulator | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus)) |
