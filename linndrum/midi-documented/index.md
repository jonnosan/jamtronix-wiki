# LinnDrum: documented MIDI implementation

**None: the LinnDrum has no MIDI.** This page restates its other control sockets.

## Sources

The LinnDrum owner's manual and service manual (details in [sources.md](https://wiki.jamtronix.com/linndrum/sources/index.md)).

## Conventions

None: no messages, header bytes or checksums. The timing base is 48 pulses to a quarter note (documented).

## Messages

None. The signals on the control sockets take their place:

| ID | Socket | Signal | Tag |
|---|---|---|---|
| D1 | Sync out, in | 0 to 5 V square wave, 48 to the quarter note; it can be recorded on tape. EXT SYNC selects it | documented |
| D2 | Trigger out | 5 V pulses at a chosen note value, 24 to the quarter note on HI, or whenever the cowbell is programmed | documented |
| D3 | Trigger in, five | each plays a drum, with its own sensitivity trimmer. As delivered: snare, mid tom, low tom, bass, crash. To change one, hold the drum's button and send the input a pulse | documented |
| D4 | CV in, two | 0 to 5 V: one bends the pitch of the snare, the other the toms and congas | documented; which drum, reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| D5 | Remote play/stop | footswitch | documented |

## Where the unit differs from the documents

Read from the code, not tried on a unit:

| ID | The manual | The program | Tag |
|---|---|---|---|
| X1 | 49 patterns | 98, in two banks ([U1](https://wiki.jamtronix.com/linndrum/midi-undocumented/index.md#messages)) | code (2.1, 3.1) |
