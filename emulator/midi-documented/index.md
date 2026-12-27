# Emulator (Emulator I): documented MIDI implementation

**None: the Emulator was built without MIDI** (reported: [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)). This page lists its other control connections.

## Sources

No E-mu owner's manual, MIDI document or service manual for this model was read; the facts here come from a
retrospective review, [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784), and from
[Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu). Details in [sources.md](https://wiki.jamtronix.com/emulator/sources/index.md).

## Conventions

None: no MIDI messages, header bytes or checksums were documented for the stock unit.

## Messages

None. The control connections take their place:

| ID | Connection | What it does | Source | Tag |
|---|---|---|---|---|
| D1 | RS-232, 25-pin D | serial link to a computer; how standard it was on early units is unclear | [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784) | reported |
| D2 | Personal Computer Interface | E-mu's add-on over the RS-232 port; the owner had to write the program for it | [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784) | reported |
| D3 | Sequencer Sync Interface | records a clock on tape through the RS-232 port, to sync the sequencer or several units | [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784) | reported |
| D4 | Analogue interface | software plus an external box over RS-232: eight CV and gate inputs, eight channel selectors | [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784); a polyphonic CV/gate interface is also named by [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu) | reported |
| D5 | Pedal and switch inputs | vibrato pedal, release switch (short or natural release) and the "access" switch that doubles lower notes onto the upper half | [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784) | reported |

## Where the unit differs from the documents

Nothing was tried on a unit, and no maker's document was read.
