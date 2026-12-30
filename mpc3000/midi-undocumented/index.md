# Akai MPC3000: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**Nothing confirmed beyond the manual.** No published source reports MIDI behaviour beyond it for Akai's OS, and no remote-panel or screen-dump
message. The 3.12 code was read here: it frames and checks SysEx with Akai's ID `47`, branches on the universal IDs `7E` and `7F`
(the documented Sample Dump and MMC), and has a command-letter dispatcher with no path from MIDI found ([From the 3.12 code](#from-the-312-code)).
A third-party OS, [3K PLUS](https://altstrument.org/firmware/akai-mpc3000/3k-plus), adds screen mirroring over MIDI (reported); Akai's 3.12 has no such message found. Two places in the hardware are worth knowing for anyone who does read it
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)):

| ID | Item | What it is | Tag |
|---|---|---|---|
| U1 | The panel link | the panel processor's serial output is wired to two receive channels of the quad UART, beside MIDI IN 1 and 2; keys and pads reach the main CPU as serial bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| U2 | Four MIDI outputs | all four transmit channels of the same UART are MIDI OUT A–D | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

So the panel's messages and MIDI arrive through the same chip, but nothing is known to let MIDI reach the panel channel (inferred).

## Messages

None found.

## From the 3.12 code

| ID | Item | What the code does | Tag |
|---|---|---|---|
| C1 | Receive | the quad UART's bytes go to a running-status dispatcher (`0xDAE36`) that masks the status with `F8` and branches on SysEx (`F0`), real-time (`F8`) and the channel messages | code |
| C2 | A command-letter dispatcher | `0xDF14A` switches on a byte in RAM (`0xD5DE`) with the values `47` (`G`), `4A` (`J`), `4C` (`L`), `4D` (`M`) and `74` (`t`), with a further handler for `J` at `0xCC71C`. The byte is written in one function, which is called near start-up and takes it as a parameter, and is read in over 25 places; no path from the MIDI receive dispatcher [C1](#C1) or the event framer leads to the dispatcher. Where its input comes from, and what each letter does, is not traced | code |
| C3 | Akai and universal SysEx | an event framer (`0xDCE14`) builds `F0 47` with the channel; a check (`0xE546F`) compares the ID with `47`; a branch (`0xF13AE`) takes `7E`, `7F` and `7D`, which fits the documented Sample Dump and MMC ([midi-documented.md](https://wiki.jamtronix.com/mpc3000/midi-documented/index.md)) | code |
| C4 | No remote panel | no message found that reads the display (HD61830 at I/O `0xE0`) or presses a key; keys reach the main CPU from the panel processor over the UART ([U1](#U1)) | code |

## How it was found

The manual, the service manual, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), reviews and owners'
pages were read, then the 3.12 image in Ghidra, from the reset vector and the quad UART's receive path. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | What SysEx, if any, the OS acts on rather than records: the receive dispatcher [C1](#C1) is the place to look |
| Q4 | Where the command letter at RAM `0xD5DE` comes from, and what each of `G`, `J`, `L`, `M`, `t` does |
| Q2 | Exactly what the Vailixi 3.50 OS changes in MIDI: its product page lists clock and MTC on all four outputs and better MIDI input ([mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)) |
| Q3 | Whether a test or diagnostic mode exists, as on the [MPC2000](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#boot-sequence) |
