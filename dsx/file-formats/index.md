# Oberheim DSX: file and filesystem formats

What user data the DSX stores and how. The DSX has no MIDI, so the only ways in and out are the cassette jacks and
the panel.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed 6116 RAM, 16 KB or 30 KB | 10 sequences of tracks 0–9, 10 merges, and from 3.01 the options and the power-off state | the panel; a rear switch protects it | documented |
| M2 | Cassette | the whole memory; from 3.01 one sequence or one merge can be loaded back | cassette mode ([menu-map.md](https://wiki.jamtronix.com/dsx/menu-map/index.md#states)) | documented |

## Formats

### Cassette

From the service manual's cassette description ([page](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=9)) and the
[3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=9).

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Bit cells | a 1 is one cycle of 4800 Hz, a 0 one cycle of 2400 Hz; reading times each positive half-period | documented |
| C2 | Polarity | the recorder must not invert the signal; from 2.22 lighting STEP before the tape starts reads an inverted one | documented |
| C3 | Order on tape | leader (6 s of 2400 Hz); sync byte `55` (`01010101`); version number; 16 zero bytes; sync byte; length; pointer data; checksum; 17 zero bytes; sync byte; length; sequence data; checksum; trailer of 2400 Hz | documented |
| C4 | Checksum | checked at the end of a read; a mismatch shows ERROR IN DATA. Its rule is not stated | documented |
| C5 | 3.01 format | each track carries an ID, so single sequences and merges load, and a damaged tape loses only the bad tracks. Older software can't read it; 3.01 reads every older tape, and re-saving converts it | documented |
| C6 | Bit and byte order, length width | not stated | — |
| C7 | Merges | a merge holds only a list of sequences to play, no notes | documented |

[DSX Hack](https://defectiverecords.com/?p=1847) writes sequences and merges converted from MIDI files as audio for this input, for DSX software 3.0 and later (reported).

### Sequence data

Not decoded. About 4.7 bytes a note, from 3,000 notes in about 14 KB and 6,000 in about 28 KB (inferred). Notes on
the synth's voices use 6-bit note numbers with a hold and a gate bit when written to the synth ([A5](https://wiki.jamtronix.com/dsx/hardware/index.md#A5),
documented); how a stored event is laid out is not documented.
