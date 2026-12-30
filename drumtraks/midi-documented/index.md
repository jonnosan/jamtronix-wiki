# Drumtraks: documented MIDI implementation

Sequential's MIDI implementation for the Model 400, restated.

## Sources

Sequential Circuits, "400 Drumtraks MIDI Implementation", 17 December 1983, bound at the back of the Drumtraks operation
manual CM400A (November 1983), with its "Using MIDI" and "Hidden functions" sections
([polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf); also on [Vintage Synth Explorer](https://vintagesynth.com/sites/default/files/2017-05/DrumtraksOperationsManual.pdf)). Details in [sources.md](https://wiki.jamtronix.com/drumtraks/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | basic channel 1–16, kept through power-off; 15 as shipped. Shown while ENTER and 0 are held; INC/DEC change it | documented |
| N2 | Mode | always omni on at power-up; an Omni Off message makes it listen to the basic channel only. Mode messages must come on the basic channel in either mode | documented |
| N3 | Key events out | off at power-up; ENTER + 4 enables, ENTER + 5 disables | documented |
| N4 | Velocity in | 16 levels across the per-instrument volume range (0–175 of 255 final units), so accents still add on top | documented |
| N5 | Velocity out | 1–127 from the programmed volume only; accents and song volume changes are not sent | documented |
| N6 | SysEx | Sequential's maker ID `01`; then `00` (request), `06` (the 400's dump) or `7F` (pattern marker) | documented |
| N7 | Data packing | each byte as two 4-bit nibbles, right-justified, low nibble first | documented |

## Messages

### Notes

Key numbers (documented):

All rows: documented (the operation manual), unless a row says otherwise.

| ID | Keys | Instrument |
|---|---|---|
| K1 | 35, 36 | bass |
| K2 | 37 | rim |
| K3 | 38, 40 | snare |
| K4 | 39 | claps |
| K5 | 41, 43 | tom 1 |
| K6 | 42, 44 | closed hi-hat |
| K7 | 45, 47 | tom 2 |
| K8 | 46 | open hi-hat |
| K9 | 49 | crash |
| K10 | 51 | ride |
| K11 | 54 | tambourine |
| K12 | 56 | cowbell |
| K13 | 58 | cabasa |

Doubled keys allow fast rolls from a keyboard. When sending, the unit uses 36, 40, 43, 44 and 47 for the doubled sounds;
other keys are ignored on receipt (documented).

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| D1 | `9n kk vv` | out | note on when key events are enabled, followed at once by `kk 00` without a new status: five bytes a hit | documented |
| D2 | `9n kk vv` | in | plays the instrument; the channel is checked only with omni off | documented |
| D3 | note off, or note on with velocity 0 | in | ignored | documented |
| D4 | Omni Off (controller `7C`), Omni On (`7D`) | in | mode. The sheet prints the status byte as `1111 nnnn`, not the MIDI standard's `1011 nnnn` (`Bn`); no third byte is shown | documented; that it means `Bn` inferred |

### System messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| S1 | `F3 ss` Song Select | out | the song number 00–99 when a song is chosen | documented |
| S2 | `F3 ss` Song Select | in | switches to song mode and selects song 00–98; only when stopped | documented |
| S3 | `FA` Start | out | just before the first clock when any song or pattern starts | documented |
| S4 | `FA` Start | in | in song mode only: starts the current song from the top and selects MIDI clock | documented |
| S5 | `F8` Clock | out | 24 a quarter note while playing | documented |
| S6 | `F8` Clock | in | followed while playing with MIDI clock selected (by the panel or by Start) | documented |
| S7 | `FC` Stop | out, in | sent on every stop; received, stops a song, and clock is then ignored | documented |
| S8 | `F0 01 7F F7` pattern marker | out | just after the first clock of each pattern, except at the start of a song or pattern | documented |

### Program dump

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| P1 | `F0 01 00 F7` | in | program dump request: the unit sends P2 | documented |
| P2 | `F0 01 06` + 15,360 nibbles + `F7` | out, in | all 7,680 bytes of song and pattern memory; received, it replaces the whole program ([layout](https://wiki.jamtronix.com/drumtraks/file-formats/index.md#program-dump)) | documented |
| P3 | ENTER + 3 | — | the panel sends P1, so one Drumtraks can fetch another's memory | documented |

### Other sockets

| ID | Socket | Signal | Tag |
|---|---|---|---|
| O1 | CASS/CLK IN | cassette data, or a clock of 24, 48 or 96 a quarter note (rising edge, 1.5 V), chosen with both TEMPO keys held and ENTER, then DEC; one more DEC selects MIDI clock | documented |
| O2 | CLOCK OUT, CASSETTE OUT | while playing, 24 a quarter note (square wave, ENTER + 1) or 48 (20 µs pulses, ENTER + 2); disabled while an external clock comes in. CLOCK OUT is DC-coupled, CASSETTE OUT AC-coupled | documented |
| O3 | MET out | the metronome pulse, usable as a slow programmable clock | documented |
| O4 | RUN/STOP, NEXT/REPEAT footswitches | start and stop; next pattern or song, or repeat in a song | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. One OS image was read off line (its version unverified, [R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1)); its MIDI
code agrees with the implementation, and adds the details below.

| ID | Message | What the code does | Tag |
|---|---|---|---|
| W1 | all | one parser at `0x0AF3` takes Note On (`9n`), Note Off (`8n`), Control Change (`Bn`), SysEx (`F0`) and Song Select (`F3`); voice messages pass when on the basic channel (kept at RAM `0x21FD`) or in omni | code |
| W2 | `9n kk vv` in | keys go through a note-to-drum table near `0x1F00` that spans keys 35–84 (`0x23`–`0x54`); the manual assigns 35–58 ([K1](#K1)–[K13](#K13)); what the table gives above 58 has not been read | code |
| W3 | `8n` in | the parser has a branch for it; the manual says note off is ignored ([D3](#D3)); what the branch does has not been traced | code |
| W4 | Omni Off, Omni On | the parser's channel-message branch takes `Bn`, so the mode messages most likely work as `Bn 7C` and `Bn 7D` and the sheet's `1111 nnnn` is a misprint ([D4](#D4)) | code (the `Bn` branch); the rest inferred |
| W5 | `F3 ss` in | taken for song numbers below 100 | code |
| W6 | real-time bytes | skipped by the routine that takes bytes from the receive ring, so they don't break a message in progress | code |
| W7 | `F0 01 00 F7` in | interrupts off, then RAM `0x2200`–`0x3FFF` goes out as `F0 01 06`, nibble pairs and `F7`: 15,360 nibbles, as documented ([P1](#P1), [P2](#P2)) | code |
| W8 | `F0 01 06 …` in | the nibbles are written back into `0x2200`–`0x3FFF`, then the program jumps to its reset routine: the unit restarts with the new memory | code |
| W9 | `F0 01 7F F7` out | built by a routine at `0x0465`; taken to be the documented pattern marker ([S8](#S8)) | code (the message); inferred (that it is S8) |
| W10 | the dump's packing | the nibble routine at `0x0DC2` masks each byte with `0x0F` and sends the low nibble first, right-justified, as documented ([N7](#N7)) | code |
| W11 | dump and request | neither carries a channel or device number, as documented | code |

Within Sequential's own manual the specification page lists Song Position Pointer,
Continue and System Reset among the MIDI functions, but the implementation of 17 December 1983 has none of them
(documented, both); see [midi-undocumented.md](https://wiki.jamtronix.com/drumtraks/midi-undocumented/index.md#messages). The [DMX's Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)
lists the Drumtraks as following MIDI clock and taking a 96-pulse clock from the DMX (documented there).
