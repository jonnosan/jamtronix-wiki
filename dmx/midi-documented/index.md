# DMX: documented MIDI implementation

**Early DMX units have no MIDI** (documented: [service manual, March 1982](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)). Oberheim later sold
the MIDI / Memory Expansion, which runs Revision 4 software; late units had it from the factory (documented:
[Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf); reported: [Electrongate, DMX and DX compared](https://www.electrongate.com/dmxfiles/comparison.html)). This page restates
what that addendum says. It describes the functions, not the bytes: there is no implementation chart or SysEx table in it.

## Sources

Oberheim, DMX Revision 4 owner's manual addendum, "DMX MIDI / Memory Expansion" ([Electrongate's copy](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf);
a 1986 scan on the [Internet Archive](https://archive.org/details/JL10288)); Oberheim, DMX service manual, March 1982, for the
non-MIDI sockets. Details in [sources.md](https://wiki.jamtronix.com/dmx/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Receive channel | edit parameter 16, 1–16 | documented |
| N2 | Transmit channel | edit parameter 17, 1–16 | documented |
| N3 | Omni | edit parameter 18: on receives all channels, off only the receive channel | documented |
| N4 | Note map | any MIDI note can be set to any of the 24 drum buttons (parameter 22: play the note while holding the drum); several notes per drum, one drum per note; all within a 32-note range whose bottom note is set by parameter 23. RECORD + COPY in parameter 22 restores the default map, RECORD + ERASE clears it. The default map is a figure in the addendum, not restated here | documented |
| N5 | Notes sent | a drum button sends the highest note mapped to it | documented |
| N6 | SysEx | used for sequence, song and memory dumps; the format is not given | documented |
| N7 | Velocity | not stated | documented |

## Messages

### Notes and modes

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, in | plays the drum mapped to that note; recorded when recording | addendum | documented |
| D2 | Note on, out | sent for drum buttons played | addendum | documented |
| D3 | Omni on / off | parameter 18 sets it from the panel; whether mode messages are obeyed is not stated | addendum | documented |
| D4 | Echo | parameter 20 on: every message the DMX accepts is sent on to MIDI Out; messages it does not accept are not | addendum | documented |

### Clock and transport

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Clock, out | sent at 24 a quarter note whenever the DMX runs on its own clock; parameter 19 (XMIT TIME) can switch it off | addendum | documented |
| C2 | Clock, in | followed when parameter 1 is MIDI CLOCK **and** parameter 0 (AUTO START) is on; otherwise ignored | addendum | documented |
| C3 | Start, in | with AUTO START on, starts play from Select Sequence or Select Song | addendum | documented |
| C4 | Stop, in | stops, even if clock keeps coming | addendum | documented |
| C5 | Start, Stop, out | sent when the DMX starts and stops as master (slaves start when it starts recording) | addendum | documented |
| C6 | Song select, in, out | songs 00–99; received only with parameter 21 (MIDI SONG) on and the DMX stopped. Sequence changes are not sent | addendum | documented |
| C7 | Song position, Continue | not mentioned | addendum | documented |

### Dumps (SysEx)

All are started from cassette mode (the rear CASSETTE ENABLE switch on) (documented).

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | MIDI SEND ALL | TEMPO in cassette mode: the whole memory goes out of MIDI Out; it can't be cancelled once started | addendum | documented |
| X2 | Single sequence | SIGNATURE in cassette mode, then source and target numbers, then SIGNATURE again | addendum | documented |
| X3 | Single song | SIGNATURE held with SONG in cassette mode, then source and target; only the song's list of sequences moves, not the sequences | addendum | documented |
| X4 | Receiving | automatic, whenever the DMX is not playing, recording or in cassette mode. A whole-memory dump replaces the receiver's entire memory | addendum | documented |

### Other sockets

| ID | Socket | Signal | Source | Tag |
|---|---|---|---|---|
| S1 | Clock in | Revision 4: 24, 48 or 96 a quarter note (parameter 1); earlier software: 96 | addendum; [service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf) | documented |
| S2 | Clock out | Revision 4: 24, 48 or 96 (parameter 2); it can't be faster than the clock being followed | addendum | documented |
| S3 | Sync to tape, in and out | a 2,400/4,800 Hz tone whose changes, 40 to 400 a second, carry the tempo; a plug in Sync In selects it | service manual; addendum | documented |
| S4 | Click out | 1 ms pulse at +10 V (after ECO 304); Revision 4 can make it a programmable trigger (parameter 13) | service manual; addendum | documented |
| S5 | Trigger inputs, eight | 1–5 V; play the bottom row of drums on early software; any of the 24 drums from Revision 3 on (parameter 15) | service manual; addendum | documented |
| S6 | CV inputs, eight | pitch (about 2.5 V an octave, falling with rising voltage) or, by a jumper on the card, volume | service manual | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The addendum's interface guide lists, for each other machine, which clock rates and
whether MIDI clock work with the DMX (documented); a few entries:

| ID | Machine | DMX as master, external clock | DMX as slave, external clock | MIDI clock | Tag |
|---|---|---|---|---|---|
| G1 | [Drumulator](https://wiki.jamtronix.com/drumulator/index.md) | 96 | 24 | yes | documented |
| G2 | [Drumtraks](https://wiki.jamtronix.com/drumtraks/index.md) | 96 | no | yes | documented |
| G3 | [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md) | 48 | 96 | no | documented |
| G4 | [Linn 9000](https://wiki.jamtronix.com/linn-9000/index.md) | 48 | 48 | yes | documented |
| G5 | [TR-707](https://wiki.jamtronix.com/tr-707/index.md), [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | no | no | yes | documented |

The LinnDrum row's 96 for the slave direction looks odd against the LinnDrum's 48-a-quarter-note sync (inferred); the
addendum's table is as printed.
