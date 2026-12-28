# Roland S-770, S-750 and S-760: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

The S-760's System 2.24 was read off line; the S-770 and S-750 systems were not, and nothing was tried on a unit.
**No SysEx command outside Roland's documented set**: the dispatcher's table holds RQ1, DT1, WSD, RQD, DAT, ACK, EOD,
ERR and RJC, and anything else is rejected without a reply ([midi-documented.md](https://wiki.jamtronix.com/s-700/midi-documented/index.md#H1)) [code].
**No remote-panel message**: no command reads the LCD or the screen memory and none presses a key, in the OS or
the boot monitor [code]. What the code adds to the documents is below: an address-area table larger than the
published map, a probable wave-load trigger, a `Remote Mode (MIDI/SCSI)`, and MIDI-routing pages the chart does
not show. The documented messages' behaviour as read from the code (handlers, gates, buffers, the sample dump
standard) is in [midi-documented.md](https://wiki.jamtronix.com/s-700/midi-documented/index.md#where-the-unit-differs-from-the-documents).
[JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) emulates the S-760 running Roland's OS 2.24, so its
MIDI handling can be watched there; the project publishes no findings about undocumented messages, and no public
source reports a SysEx message outside Roland's map (reported).

## Messages

| ID | Message or item | What it does | Tag |
|---|---|---|---|
| U1 | RQ1 / DT1 to the 21 address areas | the OS looks addresses up in a table of 21 areas (RAM `0xafb6`, built at start-up), where the documents list seven parameter blocks and a sample-load request; areas 0 (system, battery-backed RAM `0x8000`), 9 (`0x8bbd`), 10 (`0x57ce`) and 11 (`0xa7c0`) are among them. Which SysEx address range reaches each area is not traced: the table is built in RAM at start-up | code |
| U2 | No key press, no screen read | the screen is drawn through local frame-buffer registers (`0xf800`/`0xf802`) with no dump command; the key path (`func_0x7a14`) is fed only by the key-matrix scan | code |
| U3 | DT1 to area 11 (base `0xa7c0`) | the only write that sets a flag (`DAT_3ac2` = `0xff`) [code]; that the flag is the external trigger for "Load Wave by Exclusive" is inferred, since the screen side is in overlay code beyond the OS region read | code (the flag write); inferred (that it loads a wave) |
| U4 | `Remote Mode (MIDI/SCSI)` | an OS mode named in the resource strings beside `SampleDump`; a remote by MIDI or SCSI without key injection. Its handler is in an overlay not traced, so the messages it takes are not known | code (strings); inferred |
| U5 | MIDI routing | the resource strings name `MIDI Filter1/2/3`, `MIDI Control Channel`, `MIDI Channel Converter` and `Copy MIDI/EQ`: more MIDI routing than the published implementation chart shows | code (strings) |
| U6 | `MIDI Monitor`, `Module Monitor` | on-screen monitors of incoming MIDI and of the voice modules; not a way to read the screen over MIDI | code (strings) |
| U7 | `RC-100+CRT`, `Mouse+CRT`, `Please see your CRT` | the controller choices: the RC-100 or a mouse with a monitor on the OP-760-1 board; a remote panel over a video and controller path, not over MIDI | code (strings) |

## How it was found

| ID | What | How | Tag |
|---|---|---|---|
| L1 | the OS | the System 2.24 floppy image's OS region read as MCS-96 code in Ghidra, module by module; the SysEx path followed from the receive interrupt's ring buffer to the dispatcher and its jump table | code |
| L2 | the remote-panel hunt | every entry of the command table followed to its handler; none reaches the frame buffer or the key path | code |
| L3 | the strings | the resource region of the image (from about `0x87000`) read for page and message names | code |
| L4 | trying messages without a unit | [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)'s MAME build runs the S-760 with Roland's OS | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the S-770/750 accept the S-760's sample-load request? |
| Q2 | What messages does the S-760's `Remote Mode (MIDI/SCSI)` take? Its handler is in an overlay not traced |
| Q3 | What does the "Hacker Menu" or the S-760's "Hacker Mode" ([boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md)) do over MIDI, if anything? |
| Q4 | Which sample dump sub-ID reaches which of the seven sub-handlers? The table is built in RAM at run time ([W8](https://wiki.jamtronix.com/s-700/midi-documented/index.md#W8)) |
| Q5 | Does a DT1 to area 11 load a wave, and which SysEx address is area 11? |
| Q6 | Does the monitor's "waiting for MIDI" self-check respond to a MIDI or SysEx message? |
| Q7 | Are the S-770 and S-750 2.25 systems the same raw MCS-96 code with the same handlers? Not read |
