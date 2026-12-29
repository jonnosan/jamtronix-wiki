# Yamaha SPX990: undocumented MIDI

## Summary

Nothing beyond Yamaha's documents. The receiver (code) takes exactly the documented SysEx: the header `F0 43`, the
channel and request bits, `7E`, then `LM  8A21` and a data name, of which it accepts only `M`, `T`, `S` and `I`, and
`U` through the bank-change path; anything else is dropped. There is no firmware download, no key press and no display
read over MIDI.

## Messages

None.

## How it was found

From the revision F image: the SysEx parser at `$F6CB`, its header match at `$F78D`, the data-name dispatch at `$F7AB`
and the program handler at `$F7EA`, which checks the documented count of one user program (X1). See the
[Ghidra quick start](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#ghidra-quick-start).

## Open questions

| ID | Question |
|---|---|
| Q2 | The All request's bytes |
| Q3 | Whether a parameter-change message exists, as on later Yamaha effects, or only controllers 1–95 |
| Q4 | What the 18 system setup bytes and the 298 program bytes hold |
