# E-mu Proteus: undocumented MIDI

## Summary

The Proteus/1 2.05 has **no undocumented SysEx command**: its 40-slot command table holds only the published E-mu
Proteus set and the reject path (code; the set is in [midi-documented.md](https://wiki.jamtronix.com/proteus/midi-documented/index.md#where-the-unit-differs-from-the-documents)).
It has no remote front panel either: no display read-back and no key press by message (code).

The one undocumented find is not MIDI: the **Proteus/1 XR 2.00 carries a complete 68000 serial monitor** on the 6850
serial port at `0xD00000`, dormant in normal use and removed from the 1992 firmware
([boot-and-firmware.md](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#a-serial-monitor-in-the-proteus1-xr-200), code).

E-mu's [SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) documents a
front-panel request (`17`), its reply (`18`) and a switch press (`19`) under the Proteus product ID, and the
[Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md), a later member of the family, answers exactly those (code, in this
repo). The Proteus/1 2.05 rejects them (code).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 04 dd 17 F7` | front panel request on the SoundEngine: the display text and LEDs come back as `18 …`. The Proteus/1 2.05 rejects it | documented for the SoundEngine; code (2.05) |
| U2 | `F0 18 04 dd 19 0s F7` | switch press on the SoundEngine. The Proteus/1 2.05 rejects it | documented for the SoundEngine; code (2.05) |
| U3 | `F0 18 04 dd 23 F7` | system reset to the power-on state on the SoundEngine. The Proteus/1 2.05 rejects it | documented for the SoundEngine; code (2.05) |
| U4 | serial status and data at `0xD00001` / `0xD00003` | the 6850 serial port on the XR's bus; bit 0 receive ready, bit 1 transmit ready. In XR 2.00 only the serial monitor drives it ([D3](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#D3)) | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); code (who drives it) |
| U5 | single-letter commands at 9600 baud, 8N1, on that port | the XR 2.00 monitor's letter set `! g s i x w r c p l d f a t m v q b`: eleven do something (boot, resume, registers, display, fill, load and deposit memory, examine and alter, write, go, step) and `i x r t m v !` are no-ops in this build ([monitor commands](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#monitor-commands)); entered only through the trace exception ([D1](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#D1)–[D3](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#D3)) | code |

## How it was found

A read of the Proteus/1 2.05 firmware: the SysEx gate and its 40-entry command table at `0x1E74`, every slot traced to
a handler or the reject path; the Proteus/1 XR 2.00 and Proteus/2 XR 2.20 read beside it for the serial port and
its monitor only, their command tables not enumerated. Earlier work by others: [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)'s
disassembly of XR 2.00 and 2.30, and E-mu's documents. Nothing was sent to a unit.

## Practical notes

- Receiving is a resumable byte stream off a 512-byte ring buffer, with no fixed SysEx buffer, so a long or malformed
  message has nothing to overflow (code, 2.05).
- A command number of `0x28` or more is ignored (code, 2.05).
- The XR's monitor cannot be reached over MIDI, nor by a fault: only by the trace exception (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the XR builds and the Proteus/2 and /3 firmware accept commands `17`, `19` and `23`; the 2.05 table is the only one mapped |
| Q2 | Whether a header for the 6850 serial port is on the XR board |
| Q3 | Whether the version reply (`0B`) and configuration reply (`0D`) carry the same fields as on the SoundEngine |
