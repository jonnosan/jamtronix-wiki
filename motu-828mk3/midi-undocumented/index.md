# MOTU 828mk3: undocumented MIDI

## Summary

The control processor **only transmits** MIDI: it writes a byte to one FPGA register to send, and reads back only
activity and transmitter-status flags. To settle whether a received byte could reach it some other way, the two FPGA
bitstreams (FireWire and USB) were decoded off line with an open-source Spartan-3E bit database. The MIDI receiver
*is* in the FPGA, and it does hold each received byte in a register — but no read address exposes that register to
the control processor, so **in stock firmware the unit cannot act on MIDI it receives**. Nothing was sent to a unit.
[code]

## Messages

None received and acted on. On the send side the firmware has an "All Notes Off" panel action. [code]

## What the FPGA does with a received byte

The DIN ports reach the FPGA, not the control processor directly. Decoding the FireWire bitstream (and simulating the
processor's serial register protocol) showed:

| ID | Stage | What | Tag |
|---|---|---|---|
| R1 | MIDI IN | an input pin into a receiver — an input flip-flop, a bit-clock recovered from an oversampling clock, a shift register — and a thru switch to MIDI OUT, controlled by a bit the control processor sets | code |
| R2 | Byte register | the receiver assembles the whole received byte into an 8-bit register in the FPGA | code |
| R3 | Where it goes | into block RAM on the computer-audio side; **neither the byte register nor that RAM is wired to any bit the control processor can read** | code |
| R4 | What the processor learns | one "activity" flag (register `0x75` bit 0), set for any byte except `FE`. Its send register `0x74` and the spare `0x77` read `0xFF`, like every unmapped address, and the stock firmware reads neither | code |

So the received byte reaches the computer over the audio link (documented MIDI-over-FireWire), and the DIN thru path,
but **not** the control processor. Proved for the FireWire image; the USB image simulates the same. Nothing was tested
on a unit. [code]

## Could custom firmware read MIDI in?

Assessed and simulated **off line only** — nothing was built, flashed or tried on a unit. The point was to judge
feasibility, not to make an image. [code; inferred]

Because the FPGA already holds each received byte in a register (R2), exposing it would not need a UART added — only
a path from that register into the control processor's read multiplexer, about ten logic cells (well inside the
roughly 450 spare slices), readable at `0x74` with a "new byte" flag at `0x77`, plus a change to the ARM application
(which has room) to poll, parse and send the mixer messages the panel already uses. Without a small FIFO (which also
fits) the processor would have to read each byte within about 320 µs or lose it.

The catches, in order of weight:

| ID | Catch | Tag |
|---|---|---|
| X1 | **Recovery is the real risk.** The FPGA image lives in the serial flash and is loaded by a boot loader that is not in the update file; no JTAG header is known; a bad image may not be recoverable over USB or FireWire. The serial flash would have to be dumped with a programmer (lid off) before any write | code; inferred |
| X2 | No off-the-shelf tool edits this bitstream, so the change means our own encoder on top of the decode, and there is **no timing analysis** — a long added path could still fail on real silicon | code; inferred |
| X3 | The bitstream carries a CRC (on), so an edited image needs its CRC recomputed, and the update file's byte sums with it | code |
| X4 | The FireWire and USB transports are separate FPGA placements, so the edit is done per image — or once, for whichever runs with no computer attached (the last-selected mode, FireWire by default; see [boot and firmware](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md)) | code |

## How it was found

The FireWire control protocol (not MIDI) is described by the open-source drivers in [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md). The
FPGA findings above come from decoding the two bitstreams in the v1.01 update with the
[prjcombine](https://codeberg.org/prjunnamed/prjcombine/) Spartan-3E bit database and simulating the control
processor's register reads; the work products are kept off line (not published: they include the stock image).

## Open questions

| ID | Question |
|---|---|
| Q1 | Is there a test or service mode (a power-on key combination, or the board's USB header)? |
| Q2 | Can the front-panel display be read, or its keys pressed, over FireWire? |
| Q3 | What the unit answers on real hardware — nothing has been sent to one |
