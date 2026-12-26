# Future Retro Zillion: undocumented MIDI

**No firmware has been read for this device yet**, so nothing here comes from the code. The firmware is only in the
processor itself (no update file exists), so a read needs the chip itself in a programmer: it is an ATmega (measured 24 Dec 2026), the exact part not yet read.

## Summary

- Against the usual targets: **test mode**: none known (the only documented power-on key is the reset, which shows
  the serial number); **screen read** and **button press** over MIDI: none known. **Not yet looked**: no code read.
- No SysEx is documented, so a settings backup over MIDI is not available (documented: absence).

## Messages

None found yet.

## How it was found

Not yet studied.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware handle any SysEx (an identity reply, a settings dump)? |
| Q2 | With clock out on, does it pass the master's clock through or make its own, and does it send Start and Stop? |
| Q3 | Does it act on Continue or Song Position Pointer? |
| Q4 | Which logic does each of the 36 parity types apply? |
