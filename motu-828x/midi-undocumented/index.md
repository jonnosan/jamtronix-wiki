# MOTU 828x: undocumented MIDI

## Summary

The control processor **only transmits** MIDI, the same as every mk3-family model that has MIDI ports. The ARM
writes one FPGA register to send a byte and reads back only activity and transmitter status; nothing in the ARM
code reads a received MIDI byte. So the 828x's control processor does not take control over MIDI IN — there is no
handling of control changes, program changes or SysEx in it. The DIN bytes pass through the FPGA, to the host or to
MIDI OUT. Nothing was sent to a unit, and the DSP program and FPGA design were not read, so this is a statement
about the ARM only. [code (the register numbers); inferred (the direction and the path)]

## Messages

None received. On the send side the ARM has an "All Notes Off" panel action, as on the mk3 [code].

## How it was found

In the v1.03 ARM application: the MIDI driver passes the register numbers `0x74` (transmit byte, written),
`0x75`/`0x76` (activity and status, read) and `0x77` to the SPI helper — the same numbers and roles as the mk3.
No code reads `0x74`. The read/write direction through the SPI helper was not re-proven for the 828x in this
initial pass; it is taken from the mk3. [code; inferred]

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a received MIDI byte can reach the DSP through the FPGA (the FPGA design was not decoded; the Spartan-6 netlist read is not yet possible here) |
| Q2 | Whether the vendor-HID debug channel (the "V1HD" ASCII command set, present as on the mk3) offers anything over MIDI |
| Q3 | Anything the unit answers on a real unit (nothing was tried) |
