# Clavia Nord Rack 2: documented MIDI implementation

What Clavia documents, restated in our own words. Nothing was tried on a unit.

## Sources

Clavia, Nord Lead 2 user manual, OS version 1.0, print edition 1 (it covers the Nord Rack 2), MIDI chapter and MIDI implementation ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads));
Clavia, Nord Lead 2X user manual v1.0, edition 1.1, for the 2X's ten banks ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)). Details in [sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 33 dd 04 tt ss … F7`: Clavia `33`, device ID = the global MIDI channel `0`–`F`, model `04` (the Nord Lead line, the 2X included), message type `tt`, message specification `ss` | documented |
| N2 | Data | every parameter is a signed 8-bit value sent as two bytes, low nibble first; a patch is 66 parameters (132 bytes), a performance 708 bytes | documented |
| N3 | Slots | four program slots A–D, each on its own MIDI channel; the rack version plays slot A from channel 1 by default | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Control change | every knob and switch has a CC (for example cutoff 74, resonance 42, oscillator mix 8, distortion 80); sent and received per slot when controllers are switched on | MIDI implementation | documented |
| C2 | CC 1, 11, 64 | mod wheel; an expression pedal; a sustain pedal | MIDI implementation | documented |
| C3 | Bank select (CC 0, 32), program change | programs; with a card, bank select picks the internal bank or a card bank | MIDI chapter | documented |
| C4 | Aftertouch | received, not sent; each slot assigns it to LFO 1 or 2 amount, cutoff or FM | MIDI chapter | documented |
| C5 | MIDI clock | a Special function starts LFO 1 in step with received clock | Special functions | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 33 dd 04 00 0s <132> F7` | patch to the edit buffer of slot `s` (A–D); not stored | implementation | documented |
| X2 | `F0 33 dd 04 0b pp <132> F7` | patch into bank `b` (1–4 on the Nord Lead 2, 1–10 on the 2X), program `pp` 0–98; a received bank lands in the bank currently selected | implementation | documented |
| X3 | `F0 33 dd 04 tt 10`–`13` or `63`–`6C` `<1056> F7` | percussion kit: an edit buffer, or kit P0–P9 of a card bank; ROM kits can't be overwritten | implementation | documented |
| X4 | `F0 33 dd 04 0A`–`0E ss F7` | patch request: `0A` an edit buffer, `0B`–`0E` banks 1–4; never sent by the unit | implementation | documented |
| X5 | `F0 33 dd 04 1E 00 <708> F7`, `… 1F pp …` | performance to the edit buffer, or to the card's performance bank (2X: banks `1F`–`22`) | implementation | documented |
| X6 | `F0 33 dd 04 28 00 F7`, `… 29 pp F7` | performance request (2X: `29`–`2C`) | implementation | documented |
| X7 | `F0 33 dd 04 14 0s F7` | all controllers request: the unit sends every controller value of slot `s`, for a sequencer to record | implementation | documented |
| X8 | Dump One, Dump All | Shift + Oct Shift + sends the current program or performance; Shift + Oct Shift − the whole bank | MIDI chapter | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. For the 2X, [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) reports that a multi dump never changes the global channel, program change and control switches, master tune, pedal type, local control, octave shift or arpeggiator MIDI out: the OS saves those bytes and puts them back (reported). It also reports start and continue as handled alike, and timing clock received; see [midi-undocumented.md](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md).
