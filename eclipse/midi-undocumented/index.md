# Eventide Eclipse: undocumented MIDI

## Summary

From the V4.01 code: the SysEx frame that the manual's dumps and Sequence Out use, the received-command dispatch, and an
XML identity reply the manual doesn't mention. The meaning of each command, the dumps' layouts and which commands are the
3.5 remote functions were not traced.

## Messages

| ID | Message | What it does | Tag |
|---|---|---|---|
| U1 | `F0 1C 70` device `…` `F7` | the frame of every SysEx sent and received: `1C` is Eventide's maker ID, `70` the Eclipse, then the device ID set on SETUP ([N3](https://wiki.jamtronix.com/eclipse/midi-documented/index.md#N3)); the manual's dumps and parameter echo ([X1](https://wiki.jamtronix.com/eclipse/midi-documented/index.md#X1)–[X4](https://wiki.jamtronix.com/eclipse/midi-documented/index.md#X4)) use it | code |
| U2 | received commands | the byte after the device ID picks a handler from one of two tables, Y:`0x07743A` for `00`–`1B` and Y:`0x077417` for `1C`–`22` (so up to 35 commands), after a bound check; both tables are filled in RAM at start-up, so which handler a command reaches is not in the system image | code |
| U3 | XML identity reply | an XML document over SysEx: maker Eventide, device Eclipse, serial number, application name, the boot, system, code-generator, algorithm, preset and MIDI versions, the CPU, and a list of download protocols; the request's bytes were not traced | code |
| U4 | the serial port | the same SysEx as MIDI ([N5](https://wiki.jamtronix.com/eclipse/midi-documented/index.md#N5)): both run on the DSP's one SCI | code |

## How it was found

From the V4.01 `system.exe` in Ghidra: the routine that sends the frame loads `F0`, `1C`, `70` and the device ID in
turn; the receive side checks the command byte against the table's size before the jump. The XML reply is a string
block in the program. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | What each of the up to 35 commands does, and the dumps' layouts: the handler tables are built at run time from data outside the update kit, so this needs that data or a trace of a running unit |
| Q2 | Which commands are the 3.5 remote functions: key presses, display read-back, parameter get and set |
| Q5 | The bytes that ask for the XML identity reply, and the download protocols it lists |
| Q3 | Whether a dump can be requested over MIDI or the serial port |
| Q4 | Whether the serial port takes anything beyond the MIDI protocol, outside the update utility |
