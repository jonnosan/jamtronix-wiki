# Yamaha A3000, A4000 and A5000: undocumented MIDI

## Summary

Yamaha documented nearly everything, including a remote panel's key presses. Beyond the documents: the Test Entry message, which Yamaha lists
but never explains and which very probably starts the factory test program; the SysEx of the 1.07 MIDI update; and a serial debug monitor in
the A4000/A5000 firmware, found first by the [A-Series emulator](https://github.com/finny76/A5005-FB) project. The 1.50 OS was read here; nothing
has been tried on a real unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 43 10 58 7F 00 00 F7` | named "Test Entry" in the reception diagram of both manuals, beside the parameter changes; no page describes it, and the device number is fixed at 1. In the 1.50 code a routine stores a test-entry mode in EEPROM (1 MIDI test, 2 manual test) and restarts the unit; at the next start the factory test program (version 1.02) runs, in MIDI mode driven over MIDI. The message very probably calls it, as a similar one does on the [QY70](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md); the path from the message to the routine was not traced | documented (listed); code (the routine); inferred (the link); untried |
| U2 | The factory test program | the A4000 firmware names every panel key in a table it labels as the test mode's; the test program has MIDI and manual modes and a MIDI test with its own error messages, and a test of an mLAN8E board | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (its strings and routines in 1.50) |
| U3 | Serial debug monitor | with bit 3 of a board jumper or DIP byte set, the firmware prints its boot log and offers a monitor (task, semaphore and flag lists, trace buffer, EEPROM dump, LEDs, switches, an LCD hard copy) on the CPU's first serial channel. An A4000 leaves that channel unconfigured; whether it is wired to a socket is not known. The LCD hard copy goes to this monitor or to a floppy file, never to MIDI | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (the hard copy's two outputs) |
| U4 | A5000 slave monitor | the A5000's second CPU has the same monitor on its own UART, behind its own jumper byte | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (the monitor in the 1.50 second-CPU image) |
| U5 | `F0 43 10 58 08` … `0F` | the 1.07 MIDI update's control messages, in the update mode ([K2](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#K2)): a handshake (`08`), a block name (`0F`), and others that frame the data packets `F0 43 00 58 00 …`; Yamaha's MIDI data format lists only `00` to `04` and `7F` under `58`. The boot block's loader that receives them was not read | code (read from Yamaha's files) |

## How it was found

U1 is in Yamaha's printed reception diagrams ([A3000](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF),
[A5000/A4000](https://br.yamaha.com/files/download/other_assets/1/328621/A5000E.PDF)); its routine was found in the 1.50 master image read here.
U2 to U4 were first read from the same build and run in emulation by the [A-Series emulator](https://github.com/finny76/A5005-FB) project, and are
confirmed in the code here. U5 is read from Yamaha's 1.07 MIDI update files. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether U1 is what sets the test-entry flag, and what it does on a unit |
| Q2 | The meaning of each U5 sub-command, from the boot block's loader, which no public file holds |
| Q3 | Whether the A3000's OS has the same monitor |
