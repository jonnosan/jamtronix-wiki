# Behringer Ultramizer Pro DSP1424P: undocumented MIDI

Everything the firmware accepts or sends that the manual's chart does not describe (it marks SysEx as neither sent
nor received). Read from the code of version 1.3 ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#firmware-builds-read)); nothing was tried on a
unit.

## Summary

- **The DSP1000P family's undocumented SysEx set**, with the DSP1424P's own model byte **`05`**:
  `F0 00 20 32 dd 05 cc F7`, eight bytes from `F0` to `F7`, no arguments, and four commands: `40` identify, `44`
  the meters, `45` the state, `4F` dump the whole unit [code]. The same set, with other model bytes, is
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
| X3 | `F0 00 20 32 7F 05 44 F7` | `F0 00 20 32 dd 05 04` + four packed blocks (32 bytes) `F7` | **read the front panel's meters live**: eight 16-bit values, input, output and both gain reductions for each channel ([below](#the-44-meter-reply)) | code |
| X4 | `F0 00 20 32 7F 05 4F F7` | `F0 00 20 32 dd 05 0F` + 147 packed blocks (1,176 bytes) `F7`, 1,184 bytes in all | **dump the whole unit**: the 1 KB preset EEPROM from address 0 in 146 blocks, then a last block of its final two bytes and the ASCII marker `AllOK` | code |

### The `44` meter reply

Each of the four blocks unpacks to 7 bytes: two 16-bit values, high byte first, then three zeros.

| ID | Block | First value | Second value | Tag |
|---|---|---|---|---|
| G1 | 1 | left input | right input | code; input and output told apart by their LED columns' order on the panel (inferred) |
| G2 | 2 | left output | right output | code; as G1 |
| G3 | 3 | left gain reduction, low band | the same, high band | code |
| G4 | 4 | right gain reduction, low band | the same, high band; with the channels coupled, block 4 repeats the left's readings | code |

The values are linear with `0x8000` as full scale: the LED routine lights the input and output bars at `0x7215`,
`0x5A9E`, `0x4027`, `0x287A`, `0x16C3`, `0x0CCD`, `0x040C` and `0x0147`, which are −1, −3, −6, −10, −15, −20, −30 and
−40 dB, the panel's own scale [code; the scale: documented, the front photo]. The gain-reduction values are the gain
itself, so less reduction reads higher [code].

### The `45` state reply

| ID | Field | Meaning | Tag |
|---|---|---|---|
| F1 | `aa` | the band mutes: bit 0 low band left, bit 1 high band left, bit 2 low band right, bit 3 high band right | code |
| F2 | `bb` bit 0 | in/out, as CC 87: 1 is in | code |
| F3 | `cc` bit 5 | store enable (the CC 86 handler stores only when it is set) | code |
| F4 | `cc` bit 4 | Omni on | code |
| F5 | `cc` bits 3–0 | a mode nibble (internal RAM `0x34`); on the DSP1000P the same bits are the program-change and controller modes | code; meaning inferred |

## Loading a dump back

The unit takes a whole-unit dump only from its own receive page (`d` at 1, then PRESET); sent at any other time, a dump
is ignored [code]. What the receiver (`0x10FC`) does with it:

| ID | Point | Tag |
|---|---|---|
| L1 | the device byte is ignored, so a dump from a unit on another channel loads; the model byte must be `05` and the command `0F` | code |
| L2 | the 147 blocks are held in the DSP's memory and internal RAM until the `F7`; **only then is the EEPROM written**, all 1,024 bytes, and the unit restarts | code |
| L3 | a dump that is cut off, has a byte missing or holds a byte above `7F` is dropped, with nothing written | code |
| L4 | **the content is not checked**: there is no checksum and the `AllOK` marker is not compared. A damaged dump of the right length is stored as it is, so a program should check the length, the marker and the values ([file-formats.md](https://wiki.jamtronix.com/dsp1424p/file-formats/index.md#a-preset)) before sending | code |
| L5 | any front-panel key while the unit waits restarts it, with nothing written | code |
| L6 | the write has no second copy to fall back on: keep the power on until the unit has restarted | code; inferred (the risk) |

If a load goes wrong, the [factory reset](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#K1) rewrites the whole memory [code]. None of this was
tried on a unit.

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
| Q1 | Whether a unit answers as the code says (untried) |
