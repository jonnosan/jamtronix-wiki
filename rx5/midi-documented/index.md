# Yamaha RX5: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI mode chapter (jobs #01–#10) and the MIDI implementation chart (version 1.0, dated 1986) of the
[RX5 owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf) (a scan; read by OCR and
the chart checked on the page image). No SysEx document was found. Details in [sources.md](https://wiki.jamtronix.com/rx5/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Receive channel | 1–16, kept in memory (job #02); mode 3 | documented |
| N2 | Transmit channel | each of the 24 instruments on any of the 16 channels (job #03) | documented |
| N3 | Note assignment | **note number mode**: each note 0–127 plays its assigned voice, shared by transmit and receive; **tunable note mode**: one voice per MIDI channel, played chromatically by notes 36–96 (job #04); job #05 restores the default note numbers of all 64 instruments | documented |
| N4 | Channel messages on/off | job #01 | documented |
| N5 | Device number | job #08: off or 1–16; must be on, and match the other unit, for bulk dumps | documented |
| N6 | SysEx | Yamaha's (`F0 43 …`); "voice and sequence" data, per the chart; bytes not given | documented (chart); `43` code ([U1](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md#U1)) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, out | 0–127, velocity 1–127; the gate time is set by job #07 | chart; job #07 | documented |
| D2 | Note off | not sent and not recognised as a separate message | chart | documented |
| D3 | Note on, in | velocity 1–127; job #06 sets how much velocity changes the envelope | chart; job #06 | documented |
| D4 | Program change, in | recognised when note assignment is on PITCH (tunable note mode); that it then picks the channel's voice is inferred | chart | documented; effect inferred |
| D5 | Control change, pitch bend, aftertouch | not used | chart | documented |
| D6 | Song Position | received, not sent | chart | documented |
| D7 | Song Select 0–19 | sent and received | chart | documented |
| D8 | Clock, Start, Continue, Stop | sent and received; followed when the sync mode is MIDI | chart; sync mode | documented |
| D9 | Active Sensing | sent and received | chart | documented |
| D10 | Bulk dump, out (job #10) | all sequence and voice data, to another RX5 or a QX1 or QX5 sequencer; started with +1/YES, or by a dump request from the other unit; the factory data takes about 10 s | job #10 | documented |
| D11 | Bulk dump request, out (job #09) | +1/YES sends a request; the RX5 then takes the dump that comes back, or one the other unit sends unasked | job #09 | documented |
| D12 | Bulk dump, in | erases all current data, then loads; refused with Memory Protected while utility job #03 has memory protect on; a break shows "checksum error!" | job #09; error messages | documented |

## Where the unit differs from the documents

Read in the code of V1.12 (both EPROMs, off line); nothing was tried on a unit. Yamaha gives no bytes, so these rows
add to the documents rather than contradict them; the bytes themselves are in [midi-undocumented.md](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md).

| ID | Documented | In the code | Tag |
|---|---|---|---|
| X1 | the device number (job #08) must be on for bulk dumps | the SysEx parser drops everything after `F0` while the device number is off, and otherwise needs the byte after `43` to match it | code |
| X2 | a received bulk dump erases all data first; memory protect refuses it | the dump is gathered in a buffer from `0x4000`, and its length and checksum are checked; the order of the erase and the check was not traced | code |
| X3 | messages on screen during a dump: Receiving Bulk, Bulk Received, checksum error | the same messages, plus "wrong signature!" for a dump from another model, "MIDI DATA ERROR!" and "MIDI BUFFER FULL" | code |
| X4 | Clock, Start, Continue, Stop are received | Start, Continue and Stop arrive through the YM3802's real-time message interrupt, apart from the receive buffer | code |
| X5 | Note off is not recognised | the receive handler keeps running status and passes channel messages on to the main loop; note-off handling there not traced | code |
