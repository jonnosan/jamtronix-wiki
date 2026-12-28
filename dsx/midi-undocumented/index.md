# Oberheim DSX: undocumented MIDI

## Summary

None: the DSX has no MIDI. The nearest thing to an undocumented command surface is the parallel computer interface,
and Oberheim documents its protocol in the service manual ([midi-documented.md](https://wiki.jamtronix.com/dsx/midi-documented/index.md#computer-interface-vectors)).
What a firmware writer gains from it is a DSX that can read and write any address of the synth's memory while it
holds the bus (inferred from the documented protocol, [F1](https://wiki.jamtronix.com/dsx/index.md#F1)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Oberheim's DSX service manual, its ECOs and the 3.01 software guide (all from [Electrongate](https://www.electrongate.com/obfiles/index.html)),
and the schematics. No firmware was read, and no DSX emulator is known; [MAME's OB-8 driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/ob8.cpp)
models the synth, not the interface.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the DSX program touches synth addresses beyond those the service manual names, and whether it reads the synth's program memory |
| Q2 | How the DSX recognises which synth model is connected (the OB-Xa-only vector, the OB-X's and OB-SX's smaller program ranges) |
| Q3 | Whether any of the stock clock, sync or cassette inputs accept anything beyond what Oberheim describes |
