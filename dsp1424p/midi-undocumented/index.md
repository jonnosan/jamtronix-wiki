# Behringer Ultramizer Pro DSP1424P: undocumented MIDI

Everything the firmware accepts or sends that the manual's chart does not describe (it marks SysEx as neither sent
nor received). Read from the code of version 1.3 ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#firmware-builds-read)); nothing was tried on a
unit.

## Summary

- **The DSP1000P family's undocumented SysEx set**, with the DSP1424P's own model byte **`05`**:
  `F0 00 20 32 dd 05 cc F7`, eight bytes from `F0` to `F7`, no arguments, and four commands: `40` identify, `44`
  most likely the meters, `45` the state, `4F` dump the whole unit [code]. The same set, with other model bytes, is
  on the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md) (`07`) and the [DSP1224P](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md)
  (`04`).
- `4F` is a **whole-unit backup on request**, needing no panel action [code].
- Every SysEx command is a query the unit answers; none writes a setting [code]. Parameters are set by the
  documented controllers 70–87 and presets chosen by program change ([midi-documented.md](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md)); the
  code's handlers for those match the manual.

## Messages

Frame: `F0 00 20 32 dd 05 cc F7`. `00 20 32` is Behringer; `05` is the DSP1424P's model byte. `dd` is the device
byte: low nibble = MIDI channel − 1, **bit 5 set = any channel**, **bit 6 set = any model**, so `7F` reaches any unit.
Replies carry the unit's own channel − 1 as `dd` and the model byte `05` [code]. Multi-byte payloads are packed 7
data bytes into 8, a continuous MSB-first bitstream, with no checksum [code].

| ID | Send | Reply | Function | Tag |
|---|---|---|---|---|
| X1 | `F0 00 20 32 7F 05 40 F7` | `F0 00 20 32 dd 05 00 01 01 F7` | **identify**: the same reply as the DSP1000P's and the DSP1224P's, `00 01 01` | code; the meaning of `01 01` inferred |
| X2 | `F0 00 20 32 7F 05 45 F7` | `F0 00 20 32 dd 05 05 aa bb cc F7` | **read the state**: three bytes ([below](#the-45-state-reply)) | code |
| X3 | `F0 00 20 32 7F 05 44 F7` | `F0 00 20 32 dd 05 04` + four packed blocks (32 bytes) `F7` | values from three routines of the level display (`0x2220`, `0x22C3`, `0x2311`); most likely the meters, as `44` reads the meters on the DSP1000P | code; the meaning inferred |
| X4 | `F0 00 20 32 7F 05 4F F7` | `F0 00 20 32 dd 05 0F` + 147 packed blocks (1,176 bytes) `F7`, 1,184 bytes in all | **dump the whole unit**: the 1 KB preset EEPROM from address 0 in 146 blocks, then a last block of its final two bytes and the ASCII marker `AllOK` | code |

### The `45` state reply

| ID | Field | Meaning | Tag |
|---|---|---|---|
| F1 | `aa` | low nibble of a state byte in internal RAM (`0x25`) | code; meaning not traced |
| F2 | `bb` bit 0 | a flag (bit `0x68`) | code; meaning not traced |
| F3 | `cc` bit 5 | store enable (the CC 86 handler stores only when it is set) | code |
| F4 | `cc` bit 4 | Omni on | code |
| F5 | `cc` bits 3–0 | a mode nibble (internal RAM `0x34`); on the DSP1000P the same bits are the program-change and controller modes | code; meaning inferred |

## How it was found

The 32 KB program EPROM image was read with its **data lines D3 and D4 swapped back** (bits 3 and 4 of every byte
exchanged), as on the DSP1000P and DSP1124P: read raw, the reset vector lands on nonsense; swapped, on the
start-up code ([hardware.md](https://wiki.jamtronix.com/dsp1424p/hardware/index.md#memory-map)). The MIDI receive interrupt (`0x573D`) runs a state machine
for SysEx: after `F0` it compares the next three bytes with a table (`00 20 32`), then takes the device byte and
requires the model byte `05` unless the device byte has bit 6 set, and buffers the rest. The main loop dispatches
each complete message through a jump table on the status nibble (`0x0D4B`): `Bx` to the controller handler
(`0x0D9E`, controllers 70–87 through an 18-entry table at `0x0DD3`), `Cx` to the program-change handler
(`0x0D6A`, programs 0–49), `Fx` to the SysEx handler (`0x0F1E`), which compares the command byte with `40`, `45`,
`44` and `4F` and builds each reply. The send routine (`0x58A8`) turns every `F0` it sends into `F0 00 20 32`, and
the packer (`0x58EA`) was run on test bytes to confirm its bit order.

A pitfall worth knowing on this firmware: the controller numbers 70–87 are `0x46`–`0x57`, the ASCII letters `F`
to `W`, so a decompiler's compares in the controller handler can pass for text commands until the dispatch that
reaches them is traced.

## Open questions

| ID | Question |
|---|---|
| Q1 | The `44` reply's fields, and whether they follow the level meters |
| Q2 | The meaning of `aa` and of `bb` bit 0 in the `45` reply |
| Q3 | Whether a received dump is checked at all (the DSP1000P's is not); the receive half is not reached from the SysEx handler and was not traced |
| Q4 | Whether a unit answers as the code says (untried) |
