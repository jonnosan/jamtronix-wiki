# Yamaha TX16W: undocumented MIDI

## Summary

Yamaha OS 2.06 was read off line ([Ghidra quick start](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#ghidra-quick-start)). Its SysEx receiver takes Yamaha Parameter Change messages that **write any parameter of five groups** (U5 to U7), and bulk and sample dumps sent to it; it never sends anything back on request, and has no screen read or key press (U8). Addresses below are run-time addresses (file offset + `0x400`); the RAM variables are absolute. Also known beyond the manual is
what the replacement OS does, and that its MIDI and RS-422 ports are plain 6850-type UARTs that a program on a floppy can drive as it likes.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Yamaha OS: panel switches, parameter changes, bulk data | the manual says they exist (see [midi-documented.md](https://wiki.jamtronix.com/tx16w/midi-documented/index.md#system-exclusive)) and leaves the bytes to Yamaha; parameter changes and bulk dumps are read from 2.06's code in U5 to U7; no panel-switch message was found there | documented (existence); code (U5 to U7) |
| U2 | Typhoon: Sample Dump Standard | sends a sample when asked from the panel, and goes into receive mode by itself when a computer sends one | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| U3 | Typhoon: any other SysEx | none handled | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| U4 | RS-422 (EXT. PORT) | the manual reserved it for later software. The hardware takes rates from 19.2 to 153.6 kbaud as Yamaha's OS sets them, and higher clocks are selectable | documented; reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w)) |
| U9 | RS-422 in OS 2.06 | the Utility pages offer Ext. port on or off, rates of 38.4k, 76.8k, 154k, 307k and 614k, and Terminal or Controller mode; the port carries the same Yamaha and sample-dump SysEx as MIDI, framed from `F0` to `F7`, with its own cancel and not-ready handshake. U4's rates are the hardware's as reported; these are the ones 2.06 offers | code (strings and the port routines) |
| U5 | Parameter Change, received | `F0 43 1n gg pp cc [dd] F7`: group `gg` must be `20` to `24` (others refused); `pp` is range-checked per group (U6); the value is `cc` masked to 7 bits, and a second byte `dd` is read for the two-byte parameters only. The receiver is `0x595E`, its end-of-message dispatch `0x5B08`; values go through the voice parameter setter `0x284C` that the panel's edit pages also call. Taken only when the device number matches | code |
| U6 | Groups and their `pp` ranges | `20`: 0–40, except 14–16, which are refused; `21`: 0–122; `22`: 0–31; `23`: 0–29; `24`: 0–29. Two-byte parameters seen: `20` 5, 7 and 10; `21` 124; `22` 9 and 31. Which named parameter each `pp` sets is not yet traced (Q4) | code |
| U7 | Bulk dump | `F0 43 0n 7E <count hi> <count lo> "LM  8062" T1 T2 <data> <sum> F7`, a 7-bit two-part count of the data plus 10 and a two's-complement checksum. `T1` is the class letter: `U` (190 bytes), `R` stored or `Q` the edit buffer (72), `T` wave data (7,744), `S`, `W` (8); `T2` the number. Sent from the panel only (Utility, MIDI dump: four all-of jobs and eight single ones); received while the dump page is listening | code; inferred (the pairing of job names and letters) |
| U8 | What it never does | a Yamaha dump request and a sample-dump request both show a notice and send nothing; the classifier `0x5672` takes Yamaha `43` and Universal Non-Realtime `7E` only; nothing reads out the screen or presses keys | code |

Typhoon also uses the RS-422 port to talk to a Macintosh's serial port (reported: [Typhoon FAQ, part 2](http://www.pierregander.com/typhoon/typhoon2.html)).

## How it was found

From the documents and pages linked in each row, and U5 to U9 from a disassembly of OS 2.06 (its receiver, its dump overlay and its strings). Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The panel-switch SysEx the manual mentions (U1): not found in 2.06's receiver, which takes U5 and U7 only. Whether an earlier OS had it is open |
| Q2 | Bulk dumps carry `LM  8062` (U7), not the `LM8953` that starts the wave files. Which class letter goes with which of the twelve dump jobs is inferred from the sizes |
| Q3 | Whether any Yamaha OS version answers an Identity Request (the chart predates it) |
| Q4 | Which named parameter each `pp` of each group sets (U6): tracing the setter `0x284C` against the edit pages, or a unit watched while each is sent, would settle it |
