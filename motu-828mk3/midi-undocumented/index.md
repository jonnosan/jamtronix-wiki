# MOTU 828mk3: undocumented MIDI

## Summary

Read from the FireWire model's v1.06 firmware; the debug port's handshake, an FPGA register read and its timer were measured on a unit (28 Dec 2026). **The unit's own processor cannot
receive MIDI.** The FPGA carries DIN MIDI between the sockets and the computer and gives the control processor a
transmit register and an activity flag only, so the firmware answers no SysEx, identity request or any other
message. What the firmware does have is outside MIDI: a text command port on the board's internal USB header, and
a hidden debug menu on the front panel.

## Messages

None: the firmware has no MIDI receive path (code).

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | MIDI IN to the control processor | none. The FPGA's MIDI receiver holds each byte internally; the processor can read only an activity flag (register `0x75` bit 0) | code (firmware and decoded FPGA design) |
| X2 | MIDI OUT from the control processor | a transmit register (`0x74`) with a busy flag (`0x76` bit 0); bit 4 of `0x76` chooses between the computer's MIDI stream and the processor's own bytes | code; inferred (bit 4) |

## Debug port on the internal USB header (not MIDI)

With the application running, the board's USB header is a HID device (`07FD:0003`) that takes text commands.

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Report | 64 bytes: `01`, a tag, a length, `00`, then text. Tag 1 is a command line of at most 33 characters: one letter, then hexadecimal numbers. A letter with no number is ignored. Tag 2 carries two 16-character lines for the display | code |
| D2 | Replies | `OK`, `OK` and a value, or `ERROR` and a code | code |
| D3 | `H 5555 AAAA` | handshake; answers `OK V1HD` | code; measured 28 Dec 2026 |
| D4 | `S bus rw reg [value]` | read (rw 1) or write (rw 0) a register on one of the processor's SPI buses. Bus 3 is the FPGA's register file: `S 3 1 75` reads register `0x75` (answered `OK 20` on a unit). Bus 0 is the serial flash | code; measured 28 Dec 2026 (that read) |
| D5 | `I dev rw sub [value]` | the same for an I2C device | code |
| D6 | `F rw address [value]` | read or write one of the unit's host registers by its full address, e.g. `F 1 F0000B14` | code |
| D7 | `D word` | send one word to the DSP | code |
| D8 | `F 0 F0000B1C 40000` | turns on a stream of the firmware's own log text over the same port; `80000` turns it off | code |

`S`, `I`, `F` and `D` can write: a wrong value can stop the audio or the FPGA until the next power cycle.

## Hidden debug menu

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | Entry | in SETUP, on Factory Defaults: hold PAGE and release VALUE. A debug menu of 28 pages appears and stays until power-off | code |
| G2 | Front Panel Test | shows the eight knob counters and the switch byte | code |
| G3 | **Pages that destroy or change saved data** | Format CrlFlash erases the saved settings; Save Test writes to them; Start Up with TEST PANEL is saved and changes the next start | code |
| G4 | Power-on keys read by the application | PAGE held: saved settings are not restored. PAGE and VALUE held: a test FireWire GUID is used | code |

## How it was found

By reading the v1.06 application (ARM7) and decoding the FPGA design from the same update file; see
[boot-and-firmware.md](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md) and [hardware.md](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md). The FireWire control protocol (not
MIDI) is described by the open-source drivers listed in [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md): register reads and writes for
clock and optical modes, and a command-DSP message stream for the mixer.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do the debug menu and the debug port's other commands behave on a unit as the code reads? The handshake and one FPGA register read do |
| Q2 | Can the front-panel display be read, or its keys pressed, over FireWire? The firmware keeps no copy of the screen, and the knobs are free-running counters read by polling, so nothing in v1.06 offers it |
