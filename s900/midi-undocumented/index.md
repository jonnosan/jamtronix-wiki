# Akai S900: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. No firmware was read and no unit
tried for this page: every row is someone else's report.

## Summary

The stock OS answers three **service messages** under the S900's own header: read up to 64 bytes of memory, write
up to 16, and jump to an address. They are described by [SuperOS303](https://superos303.com/doc/s900), who keep
them unchanged in their replacement OS, and so are present in the Akai OS they started from (reported). With them a
computer can read the running sampler's memory over MIDI, which is the start of any screen read or remote control;
nothing like a key press or display message is known.

## Messages

`F0 47 cc op 40 00 00 payload checksum F7`, where `cc` is the basic MIDI channel less one (`00` at start-up).
Each payload byte is sent as two, low seven bits then the top bit (the same as Akai's DB, [V4](https://wiki.jamtronix.com/s900/midi-documented/index.md#conventions)),
and the checksum is the exclusive-OR of the payload bytes as sent (reported: [SuperOS303](https://superos303.com/doc/s900)).

| ID | op | Name | Payload | Reply | Tag |
|---|---|---|---|---|---|
| U1 | `0E` | PEEK | address low, high; length low, high | the memory, as a message with op `0C`. At most 64 bytes a time; a length of 0 sends all 64 KB | reported ([SuperOS303](https://superos303.com/doc/s900)) |
| U2 | `0C` | POKE | address low, high; `00`, `00`; the data | none. At most 16 bytes a message | reported ([SuperOS303](https://superos303.com/doc/s900)) |
| U3 | `0D` | CALL | address low, high | none: it jumps there | reported ([SuperOS303](https://superos303.com/doc/s900)) |

The addresses are 16 bits, so they reach one 64 KB segment of the V30's memory; which segment is not stated
(inferred). Function codes `00` to `0A` are Akai's documented ones ([midi-documented.md](https://wiki.jamtronix.com/s900/midi-documented/index.md#messages)),
so `0C` to `0E` follow straight on from them; whether `0B` does anything is not known.

## How it was found

Read from [SuperOS303's manual for SuperOS-900](https://superos303.com/doc/s900), section 16, which says the S900
answers these three messages and that SuperOS keeps them as they are. The same manual says that in the stock OS a
machine fault leads to a service engineer's memory monitor, which SuperOS removes (reported). Nothing here was read in
an image or tried on a unit by us.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which ROM and disk OS versions have the three service messages (1.2 ROM, disk 2.0, 4.0) |
| Q2 | Which segment PEEK and POKE address, and whether `0B` is a fourth command |
| Q3 | What the service memory monitor shows, whether it takes commands over MIDI or RS-232, and whether it can be reached without a fault |
| Q4 | Whether the [S950](https://wiki.jamtronix.com/s950/midi-undocumented/index.md) answers the same messages |
| Q5 | Whether the CAT function code (illegible in the scan read) and the sample dump request code match the later [S950](https://wiki.jamtronix.com/s950/index.md) and the MIDI Sample Dump Standard |
