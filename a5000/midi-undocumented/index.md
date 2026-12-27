# Yamaha A3000, A4000 and A5000: undocumented MIDI

## Summary

Yamaha documented nearly everything, including a remote panel. Two things go beyond the documents: a Test Entry message that Yamaha lists
but never explains, and a debug monitor in the A4000/A5000 firmware that the [A-Series emulator](https://github.com/finny76/A5005-FB) project
found. Neither has been reported tried on a real unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 43 10 58 7F 00 00 F7` | named "Test Entry" in the reception diagram of both manuals, beside the parameter changes; no page describes it, and the device number is fixed at 1. On the [QY70](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md) a similar Yamaha message restarts the unit in its factory test mode | documented (listed); function inferred, untried |
| U2 | A test-mode key table | the A4000 firmware names every panel key in a table it labels as the test mode's; the test mode also has a MIDI test with its own messages ("BOARD NOT EXIST", "NO REPLY FROM BOARD") | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| U3 | Serial debug monitor | with bit 3 of a board jumper or DIP byte set, the firmware prints its boot log and offers a monitor (task, semaphore and flag lists, trace buffer, EEPROM dump, LEDs, switches, an LCD hard copy) on the CPU's first serial channel. An A4000 leaves that channel unconfigured; whether it is wired to a socket is not known | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| U4 | A5000 slave monitor | the A5000's second CPU has the same monitor on its own UART, behind its own jumper byte | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |

## How it was found

U1 is in Yamaha's printed reception diagrams ([A3000](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF),
[A5000/A4000](https://br.yamaha.com/files/download/other_assets/1/328621/A5000E.PDF)). U2 to U4 were read from an A4000/A5000 OS 1.50A image
and run in emulation by the [A-Series emulator](https://github.com/finny76/A5005-FB) project; nothing was read or sent here.

## Open questions

| ID | Question |
|---|---|
| Q1 | What U1 does on a unit, and whether it needs a jumper as well |
| Q2 | Whether the LCD hard copy of U3 is reachable over MIDI, which would complete a remote panel with the documented switch remote |
| Q3 | Whether the A3000's OS has the same monitor |
